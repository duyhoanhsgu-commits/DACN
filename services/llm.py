import requests
import json
import sys
import os
from datetime import datetime
from typing import Dict

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import OLLAMA_API_URL, DEFAULT_MODEL, API_TIMEOUT, DATETIME_FORMAT
from utils.processing import clean_json_response, validate_event_data

def Chat_schedule(text: str, model: str = DEFAULT_MODEL) -> Dict:
    """
    Chuyển đổi text tự nhiên thành JSON format cho lịch sự kiện
    """
    current = datetime.now().strftime(DATETIME_FORMAT)
    
    # Keywords cho từng trường JSON
    field_keywords = {
        'event': {
            'keywords': [
                # Công việc
                'họp', 'meeting', 'conference', 'hội nghị', 'hội thảo',
                'làm', 'làm việc', 'work', 'working',
                'dự án', 'project', 'task', 'nhiệm vụ',
                'deadline', 'hạn chót', 'nộp', 'submit', 'hoàn thành', 'finish', 'complete',
                'báo cáo', 'report', 'thuyết trình', 'presentation', 'present',
                
                # Học tập
                'học', 'study', 'class', 'lớp', 'buổi học',
                'kiểm tra', 'test', 'exam', 'thi', 'quiz',
                'bài tập', 'homework', 'assignment', 'exercise',
                'ôn tập', 'review', 'revision',
                
                # Gặp gỡ
                'gặp', 'meet', 'hẹn', 'appointment', 'date',
                'phỏng vấn', 'interview',
                'đi', 'go', 'visit', 'thăm',
                
                # Sự kiện
                'sinh nhật', 'birthday', 'party', 'tiệc', 'celebration',
                'lễ', 'ceremony', 'event', 'sự kiện',
                
                # Đào tạo
                'đào tạo', 'training', 'workshop', 'seminar', 'khóa học', 'course',
                
                # Sức khỏe
                'khám', 'doctor', 'bác sĩ', 'nha sĩ', 'dentist', 'bệnh viện', 'hospital',
                
                # Thể thao
                'tập', 'gym', 'exercise', 'workout', 'chạy', 'bơi', 'yoga', 'sport',
                
                # Giải trí
                'xem', 'watch', 'phim', 'movie', 'concert', 'ca nhạc', 'biểu diễn', 'show',
                
                # Liên lạc
                'gọi', 'call', 'liên hệ', 'contact', 'gửi', 'send', 'email', 'mail'
            ]
        },
        'start_time': {
            'keywords': [
                # Thời gian tương đối
                'hôm nay', 'today', 'mai', 'tomorrow', 'ngày mai',
                'tuần sau', 'next week', 'tháng sau', 'next month',
                'thứ hai', 'thứ ba', 'thứ tư', 'thứ năm', 'thứ sáu', 'thứ bảy', 'chủ nhật',
                'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday',
                
                # Giờ
                'sáng', 'morning', 'trưa', 'noon', 'chiều', 'afternoon', 'tối', 'evening', 'đêm', 'night',
                'giờ', 'hour', 'phút', 'minute',
                'lúc', 'at', 'vào', 'bắt đầu', 'start', 'từ', 'from'
            ]
        },
        'end_time': {
            'keywords': [
                'đến', 'to', 'until', 'till', 'tới',
                'kết thúc', 'end', 'finish', 'xong',
                'giờ', 'hour', 'phút', 'minute',
                'trong', 'khoảng', 'duration'
            ]
        },
        'location': {
            'keywords': [
                'ở', 'tại', 'at', 'in', 'on',
                'trường', 'school', 'university', 'đại học',
                'công ty', 'company', 'office', 'văn phòng',
                'nhà', 'home', 'phòng', 'room',
                'quán', 'cafe', 'restaurant', 'nhà hàng',
                'bệnh viện', 'hospital', 'phòng khám', 'clinic',
                'sân', 'stadium', 'gym', 'phòng tập',
                'online', 'zoom', 'meet', 'teams',
                'địa chỉ', 'address', 'nơi', 'place', 'location'
            ]
        },
        'reminder': {
            'keywords': [
                'nhắc', 'remind', 'reminder', 'thông báo', 'notify', 'notification',
                'trước', 'before', 'sớm',
                'phút', 'minute', 'minutes',
                'giờ', 'hour', 'hours',
                'ngày', 'day', 'days'
            ]
        }
    }
    
    # Kiểm tra nhanh: phải có ít nhất 1 từ khóa event
    text_lower = text.lower()
    has_action = any(keyword in text_lower for keyword in field_keywords['event']['keywords'])
    
    # Nếu không có từ khóa hành động → không phải sự kiện
    if not has_action:
        raise ValueError("Không tìm thấy sự kiện. Vui lòng mô tả hoạt động cụ thể.")
    
    prompt = f"""Bạn là trợ lý phân tích lịch. Thời gian hiện tại: {current}

Phân tích câu sau và trả về JSON với ĐÚNG 5 trường:

Câu: "{text}"

Quy tắc:
1. event: tên sự kiện (bắt buộc)
2. start_time: "YYYY-MM-DD HH:MM:SS" hoặc "" nếu không có
   - mai = +1 ngày, hôm nay = ngày hiện tại
   - 8h sáng = 08:00:00, 2h chiều = 14:00:00
3. end_time: "YYYY-MM-DD HH:MM:SS" hoặc "" nếu không có
4. location: địa điểm hoặc "" nếu không có
5. reminder: số phút (30 phút = 30, 1 tiếng = 60) hoặc 0 nếu không có

Ví dụ 1:
Input: "Mai 8h kiểm tra ở trường nhắc 30 phút"
Output: {{"event":"kiểm tra","start_time":"2025-12-03 08:00:00","end_time":"","location":"trường","reminder":30}}

Ví dụ 2:
Input: "Họp team lúc 2h chiều"
Output: {{"event":"Họp team","start_time":"2025-12-02 14:00:00","end_time":"","location":"","reminder":0}}

CHỈ trả về JSON, KHÔNG thêm text khác:"""

    try:
        response = requests.post(
            OLLAMA_API_URL,
            json={
                "model": model,
                "prompt": prompt,
                "format": "json",
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "top_p": 0.9
                }
            },
            timeout=API_TIMEOUT
        )
        
        if response.status_code != 200:
            raise Exception(f"API error: {response.status_code}")
        
        data_raw = response.json()["response"]
        data_clean = clean_json_response(data_raw).strip()
        
        if data_clean.lower() == "null" or data_clean == "":
            raise ValueError("Không thể phân tích sự kiện. Vui lòng mô tả rõ hơn.")
        
        data = json.loads(data_clean)
        
        if data is None:
            raise ValueError("Không thể phân tích sự kiện. Vui lòng mô tả rõ hơn.")
        
        data = validate_event_data(data)
        return data
        
    except requests.exceptions.ConnectionError:
        raise Exception("Không thể kết nối đến Ollama server. Vui lòng kiểm tra server đang chạy.")
    except requests.exceptions.Timeout:
        raise Exception("Timeout khi gọi API. Vui lòng thử lại.")
    except json.JSONDecodeError as e:
        raise Exception(f"Không thể parse JSON: {e}\nResponse: {data_clean}")
    except Exception as e:
        raise Exception(f"Lỗi: {str(e)}")


