from tools.performance_tools import personalized_study_plan_builder


def build_study_plan(subjects, days_available, hours_per_day, preparation_level):
    """Call the deterministic schedule-building tool with validated keyword inputs."""
    return personalized_study_plan_builder.run(
        subjects=subjects,
        days_available=int(days_available),
        hours_per_day=float(hours_per_day),
        preparation_level=preparation_level,
    )
