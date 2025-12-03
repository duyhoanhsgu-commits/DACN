import sqlite3
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import DB_PATH, DATETIME_FORMAT

def get_connection():
    """Get database connection with row factory"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Khởi tạo database và bảng events"""
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT,
                location TEXT,
                reminder_minutes INTEGER DEFAULT 0,
                is_notified BOOLEAN DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

def add_event(event_data: Dict) -> int:
    """Thêm sự kiện mới vào database"""
    try:
        with get_connection() as conn:
            cursor = conn.execute('''
                INSERT INTO events (event, start_time, end_time, location, reminder_minutes)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                event_data['event'],
                event_data['start_time'],
                event_data.get('end_time', ''),
                event_data.get('location', ''),
                event_data.get('reminder_minutes', 0)
            ))
            conn.commit()
            return cursor.lastrowid
    except Exception as e:
        print(f"Error adding event: {e}")
        return -1

def get_pending_events() -> List[Dict]:
    """Lấy các sự kiện chưa được thông báo"""
    with get_connection() as conn:
        cursor = conn.execute('''
            SELECT * FROM events 
            WHERE is_notified = 0 
            AND start_time != ""
            ORDER BY start_time ASC
        ''')
        return [dict(row) for row in cursor.fetchall()]

def get_sorted_pending_events() -> List[Dict]:
    """
    Lấy các sự kiện chưa được thông báo, sắp xếp theo thời gian báo thức.
    Thời gian báo thức = start_time - reminder_minutes
    """
    events = get_pending_events()
    
    def get_alarm_time(event: Dict) -> datetime:
        try:
            start = datetime.strptime(event['start_time'], DATETIME_FORMAT)
            reminder = event.get('reminder_minutes', 0)
            return start - timedelta(minutes=reminder)
        except (ValueError, TypeError):
            return datetime.max

    return sorted(events, key=get_alarm_time)

def get_past_events(limit: int = 10) -> List[Dict]:
    """Lấy các sự kiện đã qua (start_time < now)"""
    now = datetime.now().strftime(DATETIME_FORMAT)
    
    with get_connection() as conn:
        cursor = conn.execute('''
            SELECT * FROM events 
            WHERE start_time < ? 
            AND start_time != ""
            ORDER BY start_time DESC
            LIMIT ?
        ''', (now, limit))
        return [dict(row) for row in cursor.fetchall()]

def mark_notified(event_id: int) -> bool:
    """Đánh dấu sự kiện đã được thông báo"""
    try:
        with get_connection() as conn:
            conn.execute('UPDATE events SET is_notified = 1 WHERE id = ?', (event_id,))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error marking event as notified: {e}")
        return False

def delete_event(event_id: int) -> bool:
    """Xóa sự kiện khỏi database"""
    try:
        with get_connection() as conn:
            conn.execute('DELETE FROM events WHERE id = ?', (event_id,))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error deleting event: {e}")
        return False
