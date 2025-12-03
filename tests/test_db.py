import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from services.database import init_db, add_event, get_pending_events

print("Initializing DB...")
init_db()

event = {
    "event": "Test Event",
    "start_time": "2025-12-25 08:00:00",
    "end_time": "",
    "location": "Test Location",
    "reminder_minutes": 30
}

print(f"Adding event: {event}")
event_id = add_event(event)
print(f"Event ID: {event_id}")

print("Pending events:")
events = get_pending_events()
for e in events:
    print(e)
