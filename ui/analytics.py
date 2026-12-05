import pandas as pd
import plotly.express as px
import streamlit as st
from database.db_manager import get_quiz_history
from ui.components import render_header


def render_analytics():
    render_header("Performance Analytics", "Track completed assessments and identify where to focus your revision.")
    rows = get_quiz_history()
    if not rows:
        st.info("No quiz results yet. Complete a mock examination to start building your performance history.")
        return
    df = pd.DataFrame(rows)
    c1, c2, c3 = st.columns(3)
    c1.metric("Attempts", len(df))
    c2.metric("Average score", f"{df['percentage'].mean():.1f}%")
    c3.metric("Best score", f"{df['percentage'].max():.1f}%")
    left, right = st.columns(2)
    with left:
        fig = px.line(df, x="created_at", y="percentage", markers=True, title="Score progression",
                      hover_data=["topic", "difficulty"])
        fig.update_layout(yaxis_range=[0, 100], height=340, paper_bgcolor="white", plot_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        grouped = df.groupby("topic", as_index=False)["percentage"].mean()
        fig = px.bar(grouped, x="topic", y="percentage", title="Average score by topic")
        fig.update_layout(yaxis_range=[0, 100], height=340, paper_bgcolor="white", plot_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Assessment history")
    st.dataframe(df.sort_values("created_at", ascending=False), use_container_width=True, hide_index=True)
    scores = df["percentage"].tolist()
    if len(scores) >= 2:
        trend = "improving" if scores[-1] > scores[0] else "declining" if scores[-1] < scores[0] else "stable"
        st.markdown(f'<div class="surface-card"><b>Observed trend:</b> Your scores are {trend} across the recorded attempts. '
                    'Use question-level feedback to decide what to revise next.</div>', unsafe_allow_html=True)
