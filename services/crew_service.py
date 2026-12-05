import os
from dotenv import load_dotenv

from agents.agent_factory import create_gemini_llm
from crew.taleem_crew import create_taleem_crew

load_dotenv()


def run_learning_workflow(request: str, student_context: str = "", document_context: str = ""):
    if not request or not request.strip():
        raise ValueError("Please enter a learning request.")
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("Gemini API key is missing. Add GEMINI_API_KEY to your .env file.")
    llm = create_gemini_llm()
    crew = create_taleem_crew(llm)
    result = crew.kickoff(inputs={
        "student_request": request.strip(),
        "student_context": student_context or "No additional student context provided.",
        "document_context": document_context or "No document supplied.",
    })
    return str(result)
