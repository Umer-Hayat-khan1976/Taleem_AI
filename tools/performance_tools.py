import json
from datetime import date, timedelta
from crewai.tools import tool


@tool("Student Performance Analyzer")
def student_performance_analyzer(results_json: str) -> str:
    """Analyze actual quiz result records and summarize scores, strengths and weak areas."""
    try:
        records = json.loads(results_json)
        if isinstance(records, dict):
            records = [records]
        if not records:
            return "No quiz history is available. Ask the student to complete a quiz first."
        scores = [float(r["percentage"]) for r in records if "percentage" in r]
        if not scores:
            return "No valid percentage scores were found in the supplied records."
        average = round(sum(scores) / len(scores), 2)
        latest = scores[-1]
        return json.dumps({
            "attempts_analyzed": len(scores),
            "average_score": average,
            "latest_score": latest,
            "best_score": max(scores),
            "lowest_score": min(scores),
            "trend": "improving" if len(scores) > 1 and scores[-1] > scores[0]
                     else "declining" if len(scores) > 1 and scores[-1] < scores[0]
                     else "insufficient evidence of a trend",
            "interpretation": (
                "Scores below 60% suggest revisiting fundamentals."
                if average < 60 else
                "Continue targeted practice and review mistakes."
                if average < 80 else
                "Strong results; focus on timed practice and difficult subtopics."
            ),
        }, ensure_ascii=False)
    except Exception as exc:
        return f"Performance analysis could not be completed: {exc}"


@tool("Personalized Study Plan Builder")
def personalized_study_plan_builder(
    subjects: str,
    days_available: int = 14,
    hours_per_day: float = 3.0,
    preparation_level: str = "Intermediate",
) -> str:
    """Build a realistic rotating study schedule from subjects, available days, hours and preparation level."""
    subject_list = [s.strip() for s in subjects.split(",") if s.strip()]
    if not subject_list:
        return "Provide at least one subject, separated by commas."
    days = max(1, min(int(days_available), 90))
    hours = max(0.5, min(float(hours_per_day), 12.0))
    level = preparation_level if preparation_level in {"Beginner", "Intermediate", "Advanced"} else "Intermediate"
    plan = []
    for day in range(1, days + 1):
        subject = subject_list[(day - 1) % len(subject_list)]
        secondary = subject_list[day % len(subject_list)] if len(subject_list) > 1 else subject
        plan.append({
            "day": day,
            "main_subject": subject,
            "main_hours": round(hours * 0.6, 1),
            "secondary_subject": secondary,
            "secondary_hours": round(hours * 0.25, 1),
            "revision_and_practice_hours": round(hours * 0.15, 1),
            "focus": "Build fundamentals" if level == "Beginner"
                     else "Practice and close gaps" if level == "Intermediate"
                     else "Timed practice and advanced revision",
        })
    return json.dumps({
        "days": days,
        "hours_per_day": hours,
        "preparation_level": level,
        "schedule": plan,
        "advice": "Reserve one review block each week and adjust the plan using actual quiz results.",
    }, ensure_ascii=False)
