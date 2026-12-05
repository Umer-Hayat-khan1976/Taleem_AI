import streamlit as st
from database.db_manager import save_activity
from ui.components import render_header, render_agent_status


EXAMS = ["CSS", "PMS", "University admission test", "University semester examination", "Other competitive examination"]
COMMON_SUBJECTS = ["English Essay", "English Precis & Composition", "Pakistan Affairs", "Current Affairs", "General Science & Ability", "Computer Science", "Computer Networks", "Artificial Intelligence", "Mathematics", "Other"]


def render_exam_prep(run_workflow):
    render_header("Examination Preparation", "Turn a broad examination goal into a structured preparation roadmap.")
    with st.form("exam_prep_form"):
        exam = st.selectbox("Examination", EXAMS)
        subject = st.selectbox("Subject", COMMON_SUBJECTS)
        custom = st.text_input("Specific topic or focus (optional)", placeholder="e.g. Constitutional development of Pakistan")
        level = st.selectbox("Current preparation level", ["Beginner", "Intermediate", "Advanced"])
        timeframe = st.selectbox("Preparation timeframe", ["2 weeks", "30 days", "60 days", "90 days", "Flexible"])
        submitted = st.form_submit_button("Build my preparation roadmap", type="primary", use_container_width=True)
    if submitted:
        request = (
            f"Create an examination preparation roadmap for {exam}. Subject: {subject}. "
            f"Specific focus: {custom or 'the full subject'}. Level: {level}. Timeframe: {timeframe}. "
            "Research official syllabus or requirements where possible, explain topic priorities, "
            "suggest practice questions and provide a realistic weekly study schedule. Cite real URLs "
            "only if research tools return them. Clearly mark anything that needs official verification."
        )
        st.session_state.agent_status = {"Manager Agent": "Running", "Research Agent": "Assigned", "Subject Tutor": "Assigned", "Quiz Agent": "Assigned", "Performance Analyst": "Assigned"}
        with st.spinner("The Manager Agent is coordinating your preparation team..."):
            try:
                result = run_workflow(request, student_context=f"Exam: {exam}; Subject: {subject}; Level: {level}; Timeframe: {timeframe}")
                st.session_state.exam_result = result
                save_activity("Examination preparation", f"{exam}: {subject}")
                st.session_state.agent_status = {k: "Completed" for k in st.session_state.agent_status}
            except Exception as exc:
                st.error(f"Could not create the roadmap: {exc}")
                st.session_state.agent_status = {"Manager Agent": "Failed"}
    if st.session_state.get("exam_result"):
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.subheader("Your preparation roadmap")
        st.markdown(st.session_state.exam_result)
        st.markdown("</div>", unsafe_allow_html=True)
        render_agent_status(st.session_state.get("agent_status"))
