
from unittest.mock import patch
from tools.web_search import search_web


class FakeDDGS:
    """Simulates a search tool that times out once."""

    calls = 0

    def __init__(self, timeout=10):
        pass

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    def text(self, query, max_results=5):
        FakeDDGS.calls += 1

        # Deliberately fail on the first attempt
        if FakeDDGS.calls == 1:
            raise TimeoutError("Simulated search timeout")

        # Return successful results on the next attempt
        return [
            {
                "title": "AI in Healthcare",
                "href": "[https://example.com/ai-health](https://example.com/ai-health)",
                "body": "AI supports healthcare research and diagnosis."
            }
        ]


def test_failure_recovery():
    FakeDDGS.calls = 0

    with patch("tools.web_search.DDGS", FakeDDGS):
        results = search_web("AI in healthcare")

    print("\nRECOVERY TEST RESULT:")

    if isinstance(results, list) and results:
        print("Status: SUCCESS")
        print("First attempt: Simulated timeout")
        print("Second attempt: Successful recovery")
        print("Results collected:", len(results))
        print("Source URL:", results[0]["url"])
    else:
        print("Status: FAILED")
        print("Recovery did not work.")


if __name__ == "__main__":
    test_failure_recovery()
