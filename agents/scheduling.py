import json
from datetime import datetime, timedelta

def scheduling_agent(memo, user_email):
    """
    Generates a scheduled call plan for the founder.
    (Prototype: just simulates scheduling)
    """

    # Example: schedule call 2 days from now at 10 AM
    scheduled_time = (datetime.now() + timedelta(days=2)).replace(hour=10, minute=0, second=0, microsecond=0)
    
    schedule = {
        "user_email": user_email,
        "founder_call_time": scheduled_time.strftime("%Y-%m-%d %H:%M"),
        "memo_reference": "outputs/memo.json",
        "status": "Scheduled",
        "notes": "Ensure memo and background info are reviewed before the call."
    }

    # Save schedule locally
    with open("outputs/scheduled_call.json", "w") as f:
        json.dump(schedule, f, indent=4)

    return schedule
