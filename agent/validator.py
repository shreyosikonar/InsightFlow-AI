def validate_results(goal, results, tool_results=None):
    """
    Validates research and calculator results.
    """

    if tool_results is None:
        tool_results = []

    checks = {
        "goal_present": bool(goal.strip()),
        "results_present": False,
        "sources_present": False,
        "execution_success": False
    }

    # Check web research results
    if results:
        checks["results_present"] = True

        checks["sources_present"] = any(
            item.get("url") for item in results
        )

        checks["execution_success"] = any(
            item.get("title") and item.get("snippet")
            for item in results
        )

    # Check calculator results
    calculator_results = [
        item for item in tool_results
        if item.get("tool") == "Calculator"
    ]

    calculation_success = any(
        item.get("success") for item in calculator_results
    )

    # Identify task type
    is_calculation = bool(calculator_results)
    is_research = bool(results)

    # Validate calculation-only task
    if is_calculation and not is_research:
        checks["results_present"] = calculation_success
        checks["sources_present"] = True
        checks["execution_success"] = calculation_success

    # Validate research task
    elif is_research:
        pass

    # Validate combined task
    if is_calculation and is_research:
        checks["execution_success"] = (
            checks["execution_success"] and calculation_success
        )

    passed = all(checks.values())

    return {
        "valid": passed,
        "checks": checks,
        "message": (
            "Validation passed."
            if passed
            else "Some validation checks failed."
        )
    }