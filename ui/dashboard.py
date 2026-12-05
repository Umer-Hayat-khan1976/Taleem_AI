import streamlit as st
from database.db_manager import get_dashboard_stats, get_recent_activity
from ui.components import render_header


def render_dashboard():
    render_header("Good to see you.", "Your learning workspace, progress, and next steps in one place.")
    stats = get_dashboard_stats()
    cols = st.columns(4)
    metrics = [
        ("QUIZ ATTEMPTS", stats["attempts"], "Completed assessments"),
        ("AVERAGE SCORE", f'{stats["average_score"]}%', "Across completed quizzes"),
        ("STUDY PLANS", stats["plans"], "Plans saved"),
        ("LEARNING ACTIVITIES", stats["activity"], "Recorded activities"),
    ]
    for col, (label, value, note) in zip(cols, metrics):
        col.markdown(
            f'<div class="metric-card"><div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
            unsafe_allow_html=True,
        )
    st.markdown(" ")
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown('<div class="surface-card">', unsafe_allow_html=True)
        st.subheader("Your learning toolkit")
        st.caption("Choose a workflow to get started.")
        cards = [
            ("✳", "AI Study Assistant", "Understand complex concepts with a guided AI tutor."),
            ("▤", "Examination Preparation", "Build a focused roadmap for your next examination."),
            ("◷", "Mock Examination", "Test your knowledge with generated MCQs."),
            ("↗", "Performance Analytics", "Review your scores and identify learning gaps."),
        ]
        for icon, title, desc in cards:
            st.markdown(
                f'<div style="display:flex;gap:13px;padding:12px 0;border-bottom:1px solid #eef1f5">'
                f'<div class="quick-icon">{icon}</div><div><b>{title}</b>'
                f'<div class="quick-desc">{desc}</div></div></div>',
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown('<div class="surface-card">', unsafe_allow_html=True)
        st.subheader("Recent activity")
        activity = get_recent_activity()
        if activity:
            for item in activity:
                st.markdown(f"**{item['title']}**")
                st.caption(f"{item['activity_type']} · {item['created_at'][:16]}")
                st.divider()
        else:
            st.info("Your activity will appear here after your first learning session or quiz.")
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown(
        '<div class="surface-card"><div class="page-kicker">HOW IT WORKS</div>'
        '<h3 style="margin-top:0">One manager. Four academic specialists.</h3>'
        '<span class="agent-pill">Manager Agent</span><span class="agent-pill">Research Agent</span>'
        '<span class="agent-pill">Subject Tutor</span><span class="agent-pill">Quiz Agent</span>'
        '<span class="agent-pill">Performance Analyst</span>'
        '<p class="quick-desc" style="margin-top:12px">TaleemAI uses CrewAI hierarchical orchestration to delegate relevant tasks, review specialist outputs, and return one consolidated learning response.</p></div>',
        unsafe_allow_html=True,
    )
