def plan_tasks(goal: str):
    """
    Breaks a user goal into actionable steps
    """
    tasks = []

    if "research" in goal.lower():
        tasks.append("Search relevant topics")
        tasks.append("Summarize findings")
        tasks.append("Prepare structured report")
    else:
        tasks.append("Analyze user request")
        tasks.append("Provide best possible answer")

    return tasks
