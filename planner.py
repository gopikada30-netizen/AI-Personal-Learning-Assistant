def create_study_plan(subject, days):

    activities = [
        "Read Notes",
        "Watch Tutorial",
        "Practice Questions",
        "Revision",
        "Take Quiz",
        "Review Weak Topics",
        "Final Assessment"
    ]

    plan = []

    for i in range(days):

        activity = activities[i % len(activities)]

        plan.append(
            f"Day {i+1}: {activity} - {subject}"
        )

    return plan