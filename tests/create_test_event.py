import sys
import os
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from services.database import init_db, add_event

# Init DB
init_db()

# Create event for 1 minute from now
now = datetime.now()
trigger_time = now + timedelta(minutes=1)
e = {
    "event": "🔔 TEST SOUND CHECK 🔔",
    "start_time": trigger_time.strftime("%Y-%m-%d %H:%M:%S"),
    "end_time": "",
    "location": "Tại chỗ",
    "reminder_minutes": 0
}

print(f"Adding test event for: {e['start_time']}")
add_event(e)
print("Done. Wait for the sound!")
