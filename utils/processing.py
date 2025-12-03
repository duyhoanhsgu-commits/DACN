import re
import sys
import os
from datetime import datetime
from typing import Dict

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import DATETIME_FORMAT

def clean_json_response(response: str) -> str:
    """Làm sạch response từ LLM để lấy JSON thuần"""
    # Xóa markdown code block
    response = re.sub(r'```(?:json)?\s*', '', response)
    
    # Tìm { đầu tiên và } cuối cùng
    start = response.find('{')
    end = response.rfind('}')
    
    if start != -1 and end != -1:
        return response[start:end+1].strip()
    
    return response.strip()


def validate_event_data(data: Dict) -> Dict:
    """
    Validate và làm sạch dữ liệu event
    """
    # Chuyển đổi reminder sang reminder_minutes nếu có
    if "reminder" in data and "reminder_minutes" not in data:
        data["reminder_minutes"] = data["reminder"]
    
    # Đảm bảo có đủ các field
    required_fields = ["event", "start_time", "end_time", "location", "reminder_minutes"]
    for field in required_fields:
        if field not in data:
            data[field] = "" if field != "reminder_minutes" else 0
    
    # Xóa trường reminder nếu có (chỉ giữ reminder_minutes)
    if "reminder" in data:
        del data["reminder"]
    
    # KIỂM TRA BẮT BUỘC: Tên sự kiện phải có
    if not data.get("event") or not data["event"].strip():
        raise ValueError("Tên sự kiện là bắt buộc! Vui lòng mô tả rõ sự kiện cần tạo.")
    
    # Validate reminder_minutes là số
    try:
        data["reminder_minutes"] = int(data["reminder_minutes"])
    except (ValueError, TypeError):
        data["reminder_minutes"] = 0
    
    # Validate và format thời gian
    data["start_time"] = _validate_time(data.get("start_time", ""))
    data["end_time"] = _validate_time(data.get("end_time", ""), allow_empty=True)
    
    return data


def _validate_time(time_str: str, allow_empty: bool = False) -> str:
    """Validate và format thời gian"""
    if not time_str or not time_str.strip():
        if allow_empty:
            return ""
        return datetime.now().strftime(DATETIME_FORMAT)
    
    try:
        datetime.strptime(time_str, DATETIME_FORMAT)
        return time_str
    except ValueError:
        if allow_empty:
            return ""
        return datetime.now().strftime(DATETIME_FORMAT)
