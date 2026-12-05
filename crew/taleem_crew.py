from crewai import Crew, Process, Task

from agents.agent_factory import build_agents, build_manager
from tools.research_tools import tavily_educational_search, educational_research_organizer
from tools.tutor_tools import concept_explanation_framework, study_notes_generator
from tools.quiz_tools import mcq_generator_tool, quiz_evaluation_tool
from tools.performance_tools import student_performance_analyzer, personalized_study_plan_builder


def create_taleem_crew(llm):
    tools_by_agent = {
        "research": [tavily_educational_search, educational_research_organizer],
        "tutor": [concept_explanation_framework, study_notes_generator],
        "quiz": [mcq_generator_tool, quiz_evaluation_tool],
        "performance": [student_performance_analyzer, personalized_study_plan_builder],
    }
    workers = build_agents(llm, tools_by_agent)
    manager = build_manager(llm)

    task = Task(
        description=(
            "Handle this student's educational request using hierarchical delegation.\n\n"
            "STUDENT REQUEST:\n{student_request}\n\n"
            "STUDENT CONTEXT:\n{student_context}\n\n"
            "DOCUMENT CONTEXT, IF PROVIDED:\n{document_context}\n\n"
            "Delegate only the work relevant to the request. For a comprehensive exam "
            "preparation request, coordinate research, tutoring, quiz design and study "
            "planning. For a simple concept question, prioritize the tutor and use research "
            "only when current or source-specific facts are needed. For performance analysis, "
            "use only supplied records. Review outputs for factual consistency, useful "
            "structure, and clear limitations. Provide a consolidated response with headings, "
            "practical next steps, and source URLs if web research actually returned them."
        ),
        expected_output=(
            "A complete, student-friendly educational response. Include relevant research "
            "findings and actual URLs where available, a clear lesson or preparation outline, "
            "practice recommendations, and a realistic action plan as appropriate. State "
            "when live research or student history was unavailable. Do not fabricate data."
        ),
    )

    return Crew(
        agents=workers,
        tasks=[task],
        process=Process.hierarchical,
        manager_agent=manager,
        verbose=True,
        memory=False,
    )
