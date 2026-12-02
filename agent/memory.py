import json
import os
from datetime import datetime

HISTORY_FILE = "data/history.json"


def save_execution(goal, results, decision=None):
    """
    Save an agent execution to persistent memory.
    """

    os.makedirs("data", exist_ok=True)

    history = []

    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

        except (json.JSONDecodeError, OSError):
            history = []

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "goal": goal,
        "sources_collected": len(results),
        "decision": decision
    }

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)

    return record


def get_history():
    """
    Retrieve previously saved executions.
    """

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []