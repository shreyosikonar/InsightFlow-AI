from unittest.mock import patch
from agent.executor import execute_goal


def test_agent_failure_recovery():

    with patch(
        "agent.executor.search_web",
        side_effect=[
            TimeoutError("Simulated timeout"),
            [
                {
                    "title": "AI in Healthcare",
                    "url": "https://example.com/healthcare",
                    "snippet": "AI supports healthcare research."
                },
                {
                    "title": "AI in Medical Diagnosis",
                    "url": "https://example.com/diagnosis",
                    "snippet": "AI helps detect diseases."
                },
                {
                    "title": "AI in Medical Imaging",
                    "url": "https://example.com/imaging",
                    "snippet": "AI assists medical image analysis."
                }
            ]
        ]
    ):

        result = execute_goal("Research AI in healthcare")

        print("SEARCH RESULTS:", result["search_results"])
        print("VALIDATION:", result["validation"])

    print("\nAGENT FAILURE RECOVERY TEST")

    print("DECISION:", result["decision"])
    print("EXECUTION LOG:", result["execution_log"])
    print("TOOL RESULTS:", result["tool_results"])

    search_step = next(
        step for step in result["execution_log"]
        if step.get("tool") == "Web Search"
    )

    if search_step["status"] == "completed" and search_step["attempts_used"] == 2:
        print("\nSTATUS: SUCCESS")
        print("The agent recovered after the first attempt failed.")
    else:
        print("\nSTATUS: FAILED")


if __name__ == "__main__":
    test_agent_failure_recovery()