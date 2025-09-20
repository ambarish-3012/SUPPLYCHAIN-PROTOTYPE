import json

def fetch_event(path="data/events.json"):
    with open(path, "r", encoding="utf-8") as f:
        events = json.load(f)
    return events[0]
