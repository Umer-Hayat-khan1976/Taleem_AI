import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from database.db_manager import init_db, get_dashboard_stats, get_recent_activity
from services.crew_service import run_learning_workflow
from services.document_processor import extract_document_text
from services.quiz_service import generate_quiz, evaluate_quiz
from services.study_service import build_study_plan
from ui.components import inject_css, render_header, render_agent_status
from ui.dashboard import render_dashboard
from ui.study_assistant import render_study_assistant
from ui.exam_prep import render_exam_prep
from ui.mock_exam import render_mock_exam
from ui.analytics import render_analytics
from ui.study_planner import render_study_planner
from ui.document_learning import render_document_learning

load_dotenv()
st.set_page_config(
    page_title="TaleemAI | Intelligent Learning",
    page_icon="T",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()
init_db()

PAGES = [
    "Dashboard",
    "AI Study Assistant",
    "Examination Preparation",
    "Mock Examination",
    "Performance Analytics",
    "Study Planner",
    "Document Learning",
    "Settings",
]

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
if "agent_status" not in st.session_state:
    st.session_state.agent_status = {}

with st.sidebar:
    st.markdown(
        '<div class="brand-lockup"><div class="brand-mark">T</div>'
        '<div><div class="brand-name">TaleemAI</div>'
        '<div class="brand-caption">YOUR INTELLIGENT LEARNING COMPANION</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sidebar-label">WORKSPACE</div>', unsafe_allow_html=True)
    for page in PAGES:
        icon = {
            "Dashboard": "⌂",
            "AI Study Assistant": "✳",
            "Examination Preparation": "▤",
            "Mock Examination": "◷",
            "Performance Analytics": "↗",
            "Study Planner": "▦",
            "Document Learning": "▧",
            "Settings": "⚙",
        }[page]
        if st.button(f"{icon}   {page}", key=f"nav_{page}", use_container_width=True,
                     type="primary" if st.session_state.page == page else "secondary"):
            st.session_state.page = page
            st.rerun()
    st.markdown('<div class="sidebar-bottom">', unsafe_allow_html=True)
    gemini_ready = bool(os.getenv("GEMINI_API_KEY"))
    tavily_ready = bool(os.getenv("TAVILY_API_KEY"))
    st.markdown(
        f'<div class="connection-row"><span class="status-dot {"online" if gemini_ready else "offline"}"></span>'
        f'Gemini API <span class="connection-state">{"Connected" if gemini_ready else "Not configured"}</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="connection-row"><span class="status-dot {"online" if tavily_ready else "optional"}"></span>'
        f'Web research <span class="connection-state">{"Connected" if tavily_ready else "Optional"}</span></div>',
        unsafe_allow_html=True,
    )
    st.caption("TaleemAI · Personalized learning")
    st.markdown("</div>", unsafe_allow_html=True)

page = st.session_state.page

if page == "Dashboard":
    render_dashboard()
elif page == "AI Study Assistant":
    render_study_assistant(run_learning_workflow)
elif page == "Examination Preparation":
    render_exam_prep(run_learning_workflow)
elif page == "Mock Examination":
    render_mock_exam(generate_quiz, evaluate_quiz)
elif page == "Performance Analytics":
    render_analytics()
elif page == "Study Planner":
    render_study_planner(build_study_plan)
elif page == "Document Learning":
    render_document_learning(extract_document_text, run_learning_workflow)
elif page == "Settings":
    render_header("Settings", "Configure your learning workspace.")
    st.markdown('<div class="surface-card">', unsafe_allow_html=True)
    st.subheader("API configuration")
    st.write("Add your Gemini API key to the `.env` file in the project root, then restart Streamlit.")
    st.code("GEMINI_API_KEY=your_gemini_api_key\nTAVILY_API_KEY=your_tavily_api_key  # optional", language="bash")
    st.write("Gemini is required for AI-powered workflows. Tavily is optional and enables live web research.")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('<div class="surface-card">', unsafe_allow_html=True)
    st.subheader("Application information")
    st.write("TaleemAI uses CrewAI hierarchical orchestration, four specialist agents, eight tools, Streamlit, and SQLite.")
    st.markdown("</div>", unsafe_allow_html=True)
