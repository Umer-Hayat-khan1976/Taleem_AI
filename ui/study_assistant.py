import streamlit as st
from database.db_manager import save_activity
from ui.components import render_header, render_agent_status


def render_study_assistant(run_workflow):
    render_header("AI Study Assistant", "Ask a question, learn a difficult concept, and build understanding step by step.")
    with st.form("study_form"):
        topic = st.text_area("What would you like to learn?", placeholder="Example: Explain neural networks from beginner to intermediate level.", height=110)
        c1, c2 = st.columns(2)
        level = c1.selectbox("Academic level", ["Beginner", "Intermediate", "Advanced", "CSS / PMS aspirant"])
        depth = c2.selectbox("Explanation depth", ["Quick overview", "Detailed lesson", "Exam-focused notes"])
        submitted = st.form_submit_button("Ask TaleemAI", type="primary", use_container_width=True)
    if submitted:
        if not topic.strip():
            st.warning("Enter a topic or question first.")
        else:
            st.session_state.agent_status = {"Manager Agent": "Running", "Subject Tutor": "Assigned"}
            render_agent_status(st.session_state.agent_status)
            with st.spinner("TaleemAI is coordinating your learning session..."):
                try:
                    result = run_workflow(
                        f"Teach this topic: {topic}\nAcademic level: {level}\nRequested depth: {depth}",
                        student_context=f"Academic level: {level}. Preferred depth: {depth}.",
                    )
                    st.session_state.study_result = result
                    save_activity("Study assistant", topic[:120])
                    st.session_state.agent_status = {"Manager Agent": "Completed", "Subject Tutor": "Completed"}
                except Exception as exc:
                    st.error(f"Could not complete the learning session: {exc}")
                    st.session_state.agent_status = {"Manager Agent": "Failed"}
    if st.session_state.get("study_result"):
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.subheader("Your learning response")
        st.markdown(st.session_state.study_result)
        st.markdown("</div>", unsafe_allow_html=True)
        render_agent_status(st.session_state.get("agent_status"))
