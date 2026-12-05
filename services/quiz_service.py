import json
import os
import requests
from database.db_manager import save_quiz_result


def _generate_with_gemini(prompt):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")
    model = os.getenv("GEMINI_MODEL", "gemini/gemini-2.5-flash").split("/")[-1]
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    response = requests.post(
        url,
        params={"key": api_key},
        json={
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"},
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]


def generate_quiz(topic, question_count=10, difficulty="Medium"):
    count = max(1, min(int(question_count), 20))
    if not topic.strip():
        raise ValueError("Enter a subject or topic.")
    prompt = f"""
Generate {count} original {difficulty} MCQs about {topic}.
Return valid JSON only:
{{"topic":"{topic}","difficulty":"{difficulty}","questions":[
{{"question":"...","options":{{"A":"...","B":"...","C":"...","D":"..."}},
"correct_answer":"A","explanation":"...","subtopic":"..."}}]}}
Ensure exactly four options, one correct answer, and a short accurate explanation.
"""
    data = json.loads(_generate_with_gemini(prompt))
    questions = []
    for item in data.get("questions", []):
        opts = item.get("options", {})
        answer = item.get("correct_answer")
        if item.get("question") and all(k in opts and opts[k] for k in "ABCD") and answer in {"A", "B", "C", "D"}:
            questions.append({
                "question": item["question"],
                "options": {k: str(opts[k]) for k in "ABCD"},
                "correct_answer": answer,
                "explanation": str(item.get("explanation", "")),
                "subtopic": str(item.get("subtopic", topic)),
            })
    if not questions:
        raise ValueError("The model did not return valid MCQs. Try again with a more specific topic.")
    return {"topic": topic, "difficulty": difficulty, "questions": questions[:count]}


def evaluate_quiz(quiz, responses, student_name="Student"):
    questions = quiz["questions"]
    correct = 0
    review = []
    for index, question in enumerate(questions):
        selected = responses.get(str(index), "")
        is_correct = selected == question["correct_answer"]
        correct += int(is_correct)
        review.append({
            "question": question["question"],
            "selected": selected or "Not answered",
            "correct_answer": question["correct_answer"],
            "is_correct": is_correct,
            "explanation": question["explanation"],
            "subtopic": question["subtopic"],
        })
    total = len(questions)
    percentage = round(correct / total * 100, 2) if total else 0
    result = {
        "student_name": student_name,
        "topic": quiz["topic"],
        "difficulty": quiz["difficulty"],
        "total_questions": total,
        "correct": correct,
        "incorrect": total - correct,
        "percentage": percentage,
        "review": review,
    }
    save_quiz_result(result)
    return result
