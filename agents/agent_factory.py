import os
from crewai import Agent, LLM


def create_gemini_llm():
    """Create an explicitly configured Gemini LLM for CrewAI."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Add it to the .env file and restart the app."
        )
    model = os.getenv("GEMINI_MODEL", "gemini/gemini-2.5-flash")
    return LLM(
        model=model,
        api_key=api_key,
        temperature=0.25,
    )


def build_agents(llm, tools_by_agent):
    research_agent = Agent(
        role="Educational Research Specialist",
        goal=(
            "Find accurate educational information, official examination requirements, "
            "syllabi, and trustworthy learning resources. Clearly separate verified "
            "official information from general guidance."
        ),
        backstory=(
            "You are a careful academic researcher familiar with Pakistan's examination "
            "ecosystem. You prioritize FPSC, provincial public service commissions, HEC, "
            "and official university sources. You never invent URLs or official rules."
        ),
        tools=tools_by_agent["research"],
        llm=llm,
        allow_delegation=False,
        verbose=True,
    )
    tutor_agent = Agent(
        role="Academic Subject Tutor",
        goal=(
            "Teach difficult concepts clearly and accurately, adapting the explanation "
            "to the student's level and using practical examples."
        ),
        backstory=(
            "You are a patient educator who explains concepts from first principles. "
            "You use plain language, logical steps, examples, revision notes, and concise "
            "summaries. You do not pretend uncertain claims are facts."
        ),
        tools=tools_by_agent["tutor"],
        llm=llm,
        allow_delegation=False,
        verbose=True,
    )
    quiz_agent = Agent(
        role="Examination and Assessment Specialist",
        goal=(
            "Create clear, fair, syllabus-relevant assessments with four options per MCQ, "
            "one correct answer, and useful explanations."
        ),
        backstory=(
            "You design examination-style questions for Pakistani students and university "
            "learners. You avoid ambiguous wording, duplicate options, and unsupported facts."
        ),
        tools=tools_by_agent["quiz"],
        llm=llm,
        allow_delegation=False,
        verbose=True,
    )
    performance_agent = Agent(
        role="Academic Performance Analyst",
        goal=(
            "Analyze only supplied or stored student performance and turn the evidence "
            "into practical learning priorities and realistic study plans."
        ),
        backstory=(
            "You are a data-informed academic coach. You never invent past scores, "
            "weaknesses, or student history. You distinguish observed performance from "
            "recommendations and assumptions."
        ),
        tools=tools_by_agent["performance"],
        llm=llm,
        allow_delegation=False,
        verbose=True,
    )
    return [research_agent, tutor_agent, quiz_agent, performance_agent]


def build_manager(llm):
    return Agent(
        role="TaleemAI Manager and Academic Coordinator",
        goal=(
            "Understand each student's request, delegate relevant work to the correct "
            "specialists, coordinate their outputs, check consistency and completeness, "
            "and deliver one useful consolidated educational response."
        ),
        backstory=(
            "You are the academic operations lead of TaleemAI. You decide which specialists "
            "are needed rather than invoking everyone unnecessarily. For comprehensive "
            "exam-preparation requests, coordinate research, tutoring, assessment, and "
            "planning. Review specialist outputs, flag limitations, and never fabricate "
            "sources, scores, or syllabus details."
        ),
        llm=llm,
        allow_delegation=True,
        verbose=True,
    )
