
def create_plan(goal):
    """
    Converts a user goal into an actionable task plan.
    """

    goal = goal.strip()

    if not goal:
        return []

    plan = [
        "Analyze the user's goal and identify the main objective.",
        "Break the objective into smaller research tasks."
    ]

    # Determine whether calculation is required
    calculation_keywords = [
        "calculate",
        "calculation",
        "compute",
        "sum",
        "average",
        "percentage",
        "multiply",
        "divide",
        "subtract",
        "add",
        "total"
    ]

    if any(keyword in goal.lower() for keyword in calculation_keywords):
        plan.append("Perform the required calculation using the Calculator tool.")

    # Determine whether web research is required
    research_keywords = [
        "research",
        "latest",
        "news",
        "trend",
        "compare",
        "find",
        "search",
        "information",
        "explain",
        "applications",
        "developments"
    ]

    if any(keyword in goal.lower() for keyword in research_keywords):
        plan.append("Collect relevant information using available tools.")

    plan.extend([
        "Analyze and organize the collected information.",
        "Validate the results for completeness and relevance.",
        "Generate a structured final report."
    ])

    return plan
