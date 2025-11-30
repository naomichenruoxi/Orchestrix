# backend/app/core/scheduler.py

from datetime import datetime

# (Optional) if you plan to use a real scheduler later, you can import APScheduler etc. here.

def start_scheduler() -> None:
    """
    Start the background scheduler.

    For now this is just a stub so the app can start.
    Replace with real scheduling logic later.
    """
    print(f"[Scheduler] start_scheduler called at {datetime.utcnow().isoformat()}Z")
