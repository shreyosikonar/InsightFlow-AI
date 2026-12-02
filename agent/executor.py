
import re

from agent.validator import validate_results
from agent.planner import create_plan
from agent.decision import make_decision
from agent.memory import save_execution
from agent.analyzer import analyze_results

from tools.web_search import search_web
from tools.calculator import calculate


def extract_expression(goal):
    """
    Converts simple natural-language calculations
    into mathematical expressions.
    """

    text = goal.lower().strip()

    # Extract numbers from the goal
    numbers = re.findall(r"\d+(?:\.\d+)?", text)

    # Percentage calculation: 10% of 500
    percentage = re.search(
        r"(\d+(?:\.\d+)?)\s*%\s*of\s*(\d+(?:\.\d+)?)",
        text
    )

    if percentage:
        percent = percentage.group(1)
        number = percentage.group(2)
        return f"({number} * {percent} / 100)"

    # Multiplication
    if len(numbers) >= 2 and any(
        word in text for word in ["multiply", "multiplied", "times"]
    ):
        return f"{numbers[0]} * {numbers[1]}"

    # Addition
    if len(numbers) >= 2 and any(
        word in text for word in ["add", "plus", "sum"]
    ):
        return f"{numbers[0]} + {numbers[1]}"

    # Subtraction
    if len(numbers) >= 2 and any(
        word in text for word in ["subtract", "minus", "difference"]
    ):
        return f"{numbers[0]} - {numbers[1]}"

    # Division
    if len(numbers) >= 2 and any(
        word in text for word in ["divide", "divided"]
    ):
        return f"{numbers[0]} / {numbers[1]}"

    # Direct mathematical expression
    direct_expression = re.search(
        r"\d+(?:\.\d+)?\s*[+\-*/]\s*\d+(?:\.\d+)?",
        text
    )

    if direct_expression:
        return direct_expression.group(0)

    return None


def execute_goal(goal):
    """
    Executes the agent plan, uses available tools,
    validates results, makes a decision,
    and saves execution memory.
    """

    plan = create_plan(goal)

    execution_log = []
    collected_results = []
    tool_results = []

    for step_number, task in enumerate(plan, start=1):

        log_entry = {
            "step": step_number,
            "task": task,
            "status": "running"
        }

        execution_log.append(log_entry)

        # -------------------------------
        # WEB SEARCH TOOL
        # -------------------------------
        if "Collect relevant information" in task:

            max_attempts = 2
            search_results = None

            for attempt in range(1, max_attempts + 1):

                try:
                    log_entry["attempt"] = attempt

                    search_results = search_web(
                        goal,
                        max_results=5
                    )

                    if isinstance(search_results, list) and search_results:

                        collected_results.extend(search_results)
                        log_entry.pop("error", None)

                        log_entry["status"] = "completed"
                        log_entry["tool"] = "Web Search"
                        log_entry["attempts_used"] = attempt

                        tool_results.append({
                            "tool": "Web Search",
                            "success": True,
                            "result": (
                                f"{len(search_results)} sources collected"
                            )
                        })

                        break

                    else:
                        log_entry["error"] = (
                            "Search returned no usable results."
                        )

                except Exception as error:

                    log_entry["error"] = str(error)

            if log_entry["status"] != "completed":

                log_entry["status"] = "failed"
                log_entry["attempts_used"] = max_attempts

                tool_results.append({
                    "tool": "Web Search",
                    "success": False,
                    "result": log_entry.get(
                        "error",
                        "Search failed."
                    )
                })

        # -------------------------------
        # CALCULATOR TOOL
        # -------------------------------
        elif (
            "calculate" in task.lower()
            or "calculation" in task.lower()
            or "calculator" in task.lower()
        ):

            expression = extract_expression(goal)

            if expression is None:

                calculation_result = {
                    "success": False,
                    "result": (
                        "Could not extract a mathematical expression."
                    )
                }

            else:

                calculation_result = calculate(expression)

            log_entry["tool"] = "Calculator"
            log_entry["expression"] = expression
            log_entry["status"] = (
                "completed"
                if calculation_result["success"]
                else "failed"
            )
            log_entry["result"] = calculation_result["result"]

            tool_results.append({
                "tool": "Calculator",
                "success": calculation_result["success"],
                "expression": expression,
                "result": calculation_result["result"]
            })

        # -------------------------------
        # OTHER PLANNING STEPS
        # -------------------------------
        else:

            log_entry["status"] = "completed"

    # -------------------------------
    # VALIDATION
    # -------------------------------
    validation = validate_results(
        goal,
        collected_results,
        tool_results
    )

    # -------------------------------
    # DECISION ENGINE
    # -------------------------------
    decision = make_decision(
        validation,
        collected_results,
        tool_results
    )

    # -------------------------------
    # PERSISTENT MEMORY
    # -------------------------------
    saved_execution = save_execution(
        goal,
        collected_results,
        decision
    )

    analysis = analyze_results(
    goal,
    collected_results
    )

    # -------------------------------
    # FINAL OUTPUT
    # -------------------------------
    return {
        "goal": goal,
        "plan": plan,
        "execution_log": execution_log,
        "search_results": collected_results,
        "analysis": analysis,
        "tool_results": tool_results,
        "validation": validation,
        "decision": decision,
        "memory": saved_execution
    }
