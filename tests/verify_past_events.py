import sys
import os
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from services.database import add_event, get_past_events

# Add a past event
past_time = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
event = {
    "event": "Test Past Event",
    "start_time": past_time,
    "end_time": "",
    "location": "Test Location",
    "reminder_minutes": 10
}

print(f"Adding past event: {event}")
add_event(event)

# Verify
print("Fetching past events...")
past_events = get_past_events()
found = False
for e in past_events:
    print(f"Found event: {e['event']} at {e['start_time']}")
    if e['event'] == "Test Past Event" and e['start_time'] == past_time:
        found = True

if found:
    print("SUCCESS: Past event found.")
else:
    print("FAILURE: Past event not found.")
