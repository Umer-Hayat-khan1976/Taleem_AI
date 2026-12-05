import json
import os
import requests
from crewai.tools import tool


def _gemini_generate(prompt: str) -> str:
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
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


@tool("MCQ Generator")
def mcq_generator_tool(topic: str, question_count: int = 5, difficulty: str = "Medium") -> str:
    """Generate original four-option MCQs as JSON using Gemini. Each question has one correct answer and an explanation."""
    count = max(1, min(int(question_count), 20))
    difficulty = difficulty if difficulty in {"Easy", "Medium", "Hard"} else "Medium"
    prompt = f"""
Create {count} original {difficulty} multiple-choice questions about: {topic}.
Return ONLY valid JSON with this schema:
{{
  "topic": "topic",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "question": "question text",
      "options": {{"A":"...", "B":"...", "C":"...", "D":"..."}},
      "correct_answer": "A",
      "explanation": "short explanation",
      "subtopic": "specific subtopic"
    }}
  ]
}}
Rules: exactly four options A-D, exactly one correct answer, no ambiguous questions,
no duplicate options, answer must be one of A/B/C/D, explanations must be factual.
"""
    try:
        raw = _gemini_generate(prompt)
        data = json.loads(raw)
        valid = []
        for item in data.get("questions", []):
            options = item.get("options", {})
            answer = item.get("correct_answer")
            if (
                item.get("question")
                and all(k in options and str(options[k]).strip() for k in "ABCD")
                and answer in {"A", "B", "C", "D"}
                and item.get("explanation")
            ):
                valid.append(item)
        data["questions"] = valid[:count]
        if not data["questions"]:
            return "Gemini returned no valid MCQs. Try a more specific topic."
        return json.dumps(data, ensure_ascii=False)
    except Exception as exc:
        return f"MCQ generation failed: {exc}"


@tool("Deterministic Quiz Evaluation")
def quiz_evaluation_tool(answer_key_json: str, responses_json: str) -> str:
    """Evaluate submitted answers against the supplied answer key using deterministic Python logic."""
    try:
        key = json.loads(answer_key_json)
        responses = json.loads(responses_json)
        correct = sum(
            1 for qid, answer in key.items()
            if str(responses.get(qid, "")).upper() == str(answer).upper()
        )
        total = len(key)
        wrong = total - correct
        score = round((correct / total) * 100, 2) if total else 0
        return json.dumps({
            "total_questions": total,
            "correct": correct,
            "incorrect_or_unanswered": wrong,
            "percentage": score,
        })
    except (ValueError, TypeError, json.JSONDecodeError) as exc:
        return f"Could not evaluate quiz data: {exc}"
