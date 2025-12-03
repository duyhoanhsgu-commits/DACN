from typing import Dict

def format_event_display(event_data: Dict) -> str:
    """Format event data thành string dễ đọc"""
    lines = [f"📅 Sự kiện: {event_data['event']}"]
    
    if event_data.get('start_time'):
        lines.append(f"⏰ Bắt đầu: {event_data['start_time']}")
    
    if event_data.get('end_time'):
        lines.append(f"⏱️  Kết thúc: {event_data['end_time']}")
    
    if event_data.get('location'):
        lines.append(f"📍 Địa điểm: {event_data['location']}")
    
    reminder = event_data.get('reminder_minutes', 0)
    if reminder > 0:
        lines.append(_format_reminder(reminder))
    
    return "\n".join(lines)

def _format_reminder(minutes: int) -> str:
    """Format thời gian nhắc nhở"""
    if minutes >= 60:
        hours = minutes // 60
        remaining_minutes = minutes % 60
        if remaining_minutes > 0:
            return f"🔔 Nhắc trước: {hours} giờ {remaining_minutes} phút"
        return f"🔔 Nhắc trước: {hours} giờ"
    return f"🔔 Nhắc trước: {minutes} phút"
