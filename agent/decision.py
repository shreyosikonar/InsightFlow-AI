def make_decision(validation, results, tool_results=None):
    """
    Makes a final decision based on validation,
    research results, and tool execution.
    """

    if tool_results is None:
        tool_results = []

    if not validation["valid"]:
        return {
            "decision": "execution_failed",
            "reason": "Validation failed. Results could not be verified."
        }

    calculator_results = [
        item for item in tool_results
        if item.get("tool") == "Calculator"
    ]

    calculator_success = any(
        item.get("success") for item in calculator_results
    )

    # 1. Combined research + calculation task
    if calculator_results and results:
        if calculator_success and len(results) >= 3:
            return {
                "decision": "task_successful",
                "reason": "Research and calculation completed successfully."
            }

        return {
            "decision": "partial_success",
            "reason": "Some parts of the task were completed successfully."
        }

    # 2. Calculation-only task
    if calculator_results and not results:
        if calculator_success:
            return {
                "decision": "calculation_successful",
                "reason": "Calculation completed and validated successfully."
            }

    # 3. Research-only task
    if results:
        if len(results) < 3:
            return {
                "decision": "insufficient_information",
                "reason": "Not enough sources were collected."
            }

        return {
            "decision": "research_successful",
            "reason": "Sufficient sources were collected and validated."
        }

    # 4. No useful results
    return {
        "decision": "insufficient_information",
        "reason": "No sufficient results were produced."
    }