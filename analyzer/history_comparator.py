import json
import os
from datetime import datetime

def update_history(ticker, new_data):
    history_file = f"data/history/{ticker}.json"
    os.makedirs(os.path.dirname(history_file), exist_ok=True)

    history = []
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            history = json.load(f)

    history.append({
        "date": new_data["date"],
        "rating": new_data["rating"],
        "outlook": new_data["outlook"]
    })

    with open(history_file, "w") as f:
        json.dump(history, f, indent=2)

def compare_with_history(ticker, current):
    history_file = f"data/history/{ticker}.json"
    if not os.path.exists(history_file):
        return {}

    with open(history_file, "r") as f:
        history = json.load(f)

    previous = history[-2] if len(history) >= 2 else None
    diff = {}

    if previous:
        if previous["rating"] != current["rating"]:
            diff["rating_change"] = f"{previous['rating']} -> {current['rating']}"
        if previous["outlook"] != current["outlook"]:
            diff["outlook_change"] = f"{previous['outlook']} -> {current['outlook']}"

    return diff