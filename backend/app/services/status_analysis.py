import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TASKS_PATH = os.path.join(BASE_DIR, "..", "data", "tasks", "tasks.json")
SNAPSHOT_PATH = os.path.join(BASE_DIR, "..", "data", "status", "last_snapshot.json")

def load_tasks():
    with open(TASKS_PATH) as f:
        return json.load(f)

def load_previous_snapshot():
    if not os.path.exists(SNAPSHOT_PATH):
        return None
    with open(SNAPSHOT_PATH) as f:
        return json.load(f)

def save_snapshot(snapshot):
    os.makedirs(os.path.dirname(SNAPSHOT_PATH), exist_ok=True)
    with open(SNAPSHOT_PATH, "w") as f:
        json.dump(snapshot, f, indent=2)

def analyze_status():
    tasks = load_tasks()
    prev = load_previous_snapshot()
    today = datetime.today()

    snapshot = {t["id"]: t["status"] for t in tasks}

    diff = {
        "overdue": [],
        "new_completed": [],
        "new_blocked": [],
        "status_changes": []
    }

    if prev is not None:
        for t in tasks:
            tid = t["id"]
            old = prev.get(tid)
            new = t["status"]

            if old != new:
                diff["status_changes"].append({
                    "task": tid,
                    "from": old,
                    "to": new
                })

            if new == "Done" and old != "Done":
                diff["new_completed"].append(tid)

            if new == "Blocked" and old != "Blocked":
                diff["new_blocked"].append(tid)
    else:
        diff["status_changes"] = []

    for t in tasks:
        try:
            due = datetime.fromisoformat(t["due_date"])
            if due < today and t["status"] != "Done":
                diff["overdue"].append(t["id"])
        except:
            pass

    save_snapshot(snapshot)
    return tasks, diff
