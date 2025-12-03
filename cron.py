import time
import sys
import os
import subprocess
from datetime import datetime, timedelta
from typing import Optional
import pygame

sys.path.append(os.path.dirname(__file__))
from config import SOUND_FILE, NOTIFICATION_CHECK_INTERVAL, DATETIME_FORMAT
from services.database import init_db, get_pending_events, mark_notified

def init_sound() -> Optional[pygame.mixer.Sound]:
    """Khởi tạo âm thanh thông báo"""
    try:
        pygame.mixer.init()
        sound_path = os.path.join(os.path.dirname(__file__), SOUND_FILE)
        if os.path.exists(sound_path):
            print(f"🔊 Sound file found: {sound_path}")
            return pygame.mixer.Sound(sound_path)
        else:
            print("⚠️ Sound file not found!")
            return None
    except Exception as e:
        print(f"⚠️ Error initializing sound: {e}")
        return None

def send_notification(title: str, message: str) -> bool:
    """Gửi thông báo hệ thống"""
    try:
        subprocess.run([
            'notify-send',
            '-u', 'critical',
            '-t', '10000',
            '-i', 'appointment-soon',
            title,
            message
        ], check=False)
        return True
    except Exception as e:
        print(f"⚠️ Error sending notification: {e}")
        return False

def play_sound(sound: Optional[pygame.mixer.Sound]) -> None:
    """Phát âm thanh thông báo"""
    if sound:
        try:
            sound.play()
            time.sleep(2)
        except Exception as e:
            print(f"⚠️ Error playing sound: {e}")

def check_notifications():
    print("🚀 Starting notification checker...")
    
    notification_sound = init_sound()
    init_db()
    
    while True:
        try:
            current_time = datetime.now()
            events = get_pending_events()
            
            for event in events:
                try:
                    start_time = datetime.strptime(event['start_time'], DATETIME_FORMAT)
                    reminder_minutes = event.get('reminder_minutes', 0)
                    notify_time = start_time - timedelta(minutes=reminder_minutes)
                    
                    if current_time >= notify_time:
                        print(f"🔔 Notifying: {event['event']}")
                        
                        # Tạo nội dung thông báo
                        title = f"⏰ Nhắc nhở: {event['event']}"
                        message = f"Thời gian: {event['start_time']}"
                        if event.get('location'):
                            message += f"\nĐịa điểm: {event['location']}"
                        
                        # Gửi thông báo và phát âm thanh
                        send_notification(title, message)
                        play_sound(notification_sound)
                        mark_notified(event['id'])
                        
                except ValueError as e:
                    print(f"Error parsing time for event {event['id']}: {e}")
                    continue
            
            time.sleep(NOTIFICATION_CHECK_INTERVAL)
            
        except KeyboardInterrupt:
            print("\n🛑 Stopping notification checker...")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(NOTIFICATION_CHECK_INTERVAL)

if __name__ == "__main__":
    check_notifications()
