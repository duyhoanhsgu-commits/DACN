"""Configuration constants for the application"""
import os

# Database
DB_PATH = os.path.join(os.path.dirname(__file__), "schedule.db")

# Ollama API
OLLAMA_API_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3.1"
API_TIMEOUT = 60

# Notification
NOTIFICATION_CHECK_INTERVAL = 60  # seconds
SOUND_FILE = "notification.mp3"

# Time format
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
DISPLAY_TIME_FORMAT = "%H:%M %d/%m"

# UI
PAGE_TITLE = "Schedule Parser"
PAGE_ICON = "📅"
