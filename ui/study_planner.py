import json
import streamlit as st
from datetime import date
from database.db_manager import save_study_plan
from ui.components import render_header


def render_study_planner(build_plan):
    render_header("Study Planner", "Create a manageable study schedule around your subjects and available time.")
    with st.form("planner_form"):
        title = st.text_input("Plan title", "My examination preparation plan")
        subjects = st.text_area("Subjects (comma-separated)", placeholder="Pakistan Affairs, English, Computer Science")
        c1, c2, c3 = st.columns(3)
        days = c1.number_input("Days available", min_value=1, max_value=90, value=30)
        hours = c2.number_input("Study hours per day", min_value=0.5, max_value=12.0, value=3.0, step=0.5)
        level = c3.selectbox("Preparation level", ["Beginner", "Intermediate", "Advanced"])
        exam_date = st.date_input("Examination date (optional)", value=None)
        submit = st.form_submit_button("Generate study plan", type="primary", use_container_width=True)
    if submit:
        if not subjects.strip():
            st.warning("Add at least one subject.")
        else:
            try:
                raw = build_plan(subjects, days, hours, level)
                data = json.loads(raw)
                save_study_plan(title, data)
                st.session_state.study_plan_result = data
            except Exception as exc:
                st.error(f"Could not build the study plan: {exc}")
    if st.session_state.get("study_plan_result"):
        data = st.session_state.study_plan_result
        st.subheader("Your study schedule")
        st.caption(f"{data['days']} days · {data['hours_per_day']} hours per day · {data['preparation_level']}")
        st.dataframe(data["schedule"], use_container_width=True, hide_index=True)
        st.info(data.get("advice", "Review your progress weekly and adjust the schedule."))

