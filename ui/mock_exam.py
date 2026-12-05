import streamlit as st
from ui.components import render_header


def render_mock_exam(generate_quiz, evaluate_quiz):
    render_header("Mock Examination", "Practice with AI-generated questions and get an evidence-based score report.")
    if "active_quiz" not in st.session_state:
        st.session_state.active_quiz = None
    if "quiz_result" not in st.session_state:
        st.session_state.quiz_result = None

    if st.session_state.active_quiz is None:
        with st.form("quiz_setup"):
            topic = st.text_input("Subject or topic", placeholder="e.g. Computer Networks: TCP/IP")
            c1, c2 = st.columns(2)
            count = c1.selectbox("Number of questions", [5, 10, 15, 20], index=1)
            difficulty = c2.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)
            start = st.form_submit_button("Generate examination", type="primary", use_container_width=True)
        if start:
            if not topic.strip():
                st.warning("Enter a topic first.")
            else:
                with st.spinner("Generating your examination with Gemini..."):
                    try:
                        st.session_state.active_quiz = generate_quiz(topic, count, difficulty)
                        st.session_state.quiz_result = None
                        st.rerun()
                    except Exception as exc:
                        st.error(f"Quiz generation failed: {exc}")
        return

    quiz = st.session_state.active_quiz
    st.markdown(f"**{quiz['topic']}** · {quiz['difficulty']} · {len(quiz['questions'])} questions")
    if st.session_state.quiz_result is None:
        with st.form("active_quiz_form"):
            answers = {}
            for i, question in enumerate(quiz["questions"]):
                st.markdown(f"**{i+1}. {question['question']}**")
                answers[str(i)] = st.radio(
                    "Choose one answer",
                    options=["A", "B", "C", "D"],
                    format_func=lambda key, q=question: f"{key}. {q['options'][key]}",
                    key=f"answer_{i}",
                    index=None,
                    label_visibility="collapsed",
                )
                st.divider()
            submit = st.form_submit_button("Submit examination", type="primary", use_container_width=True)
        if submit:
            result = evaluate_quiz(quiz, answers)
            st.session_state.quiz_result = result
            st.rerun()
    else:
        result = st.session_state.quiz_result
        c1, c2, c3 = st.columns(3)
        c1.metric("Score", f"{result['percentage']}%")
        c2.metric("Correct", f"{result['correct']} / {result['total_questions']}")
        c3.metric("Incorrect / blank", result["incorrect"])
        st.progress(result["percentage"] / 100)
        st.subheader("Answer review")
        for i, item in enumerate(result["review"], 1):
            st.markdown(f"**{i}. {item['question']}**")
            st.caption(f"Your answer: {item['selected']} · Correct answer: {item['correct_answer']}")
            st.markdown("Correct" if item["is_correct"] else "Review this question")
            st.write(item["explanation"])
            st.divider()
        if st.button("Start another examination", type="primary"):
            st.session_state.active_quiz = None
            st.session_state.quiz_result = None
            st.rerun()
