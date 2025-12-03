import streamlit as st
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import DATETIME_FORMAT
from services.database import get_pending_events, get_past_events, delete_event

def render_sidebar():
    with st.sidebar:
        st.header("📖 Hướng dẫn sử dụng")
        st.markdown("""
        **Cách nhập:**
        - "Sáng mai 8 giờ có bài kiểm tra ở trường, nhắc trước 30 phút"
        - "Tuần sau thứ hai họp ở công ty, nhắc trước 1 tiếng"
        
        **Thông tin trích xuất:**
        - 📅 Tên sự kiện
        - ⏰ Thời gian
        - 🔔 Nhắc nhở
        """)
        
        st.markdown("---")
        
        st.header("🕐 Thời gian hiện tại")
        current_time = datetime.now().strftime(DATETIME_FORMAT)
        st.info(f"**{current_time}**")
        
        st.markdown("---")
        
        st.header("📅 Sự kiện sắp tới")
        
        # Lấy sự kiện từ DB
        events = get_pending_events()
        
        if not events:
            st.info("Chưa có sự kiện nào.")
        else:
            for event in events:
                with st.expander(f"📌 {event['event']}"):
                    st.write(f"⏰ **Thời gian:** {event['start_time']}")
                    if event['location']:
                        st.write(f"📍 **Địa điểm:** {event['location']}")
                    if event['reminder_minutes'] > 0:
                        st.write(f"🔔 **Nhắc trước:** {event['reminder_minutes']} phút")
                    
                    if st.button("🗑️ Xóa", key=f"del_{event['id']}"):
                        delete_event(event['id'])
                        st.rerun()
        
        st.markdown("---")
        
        st.header("📅 Sự kiện đã qua")
        
        # Lấy sự kiện đã qua
        past_events = get_past_events(limit=5)
        
        if not past_events:
            st.info("Chưa có sự kiện nào.")
        else:
            for event in past_events:
                with st.expander(f"✅ {event['event']}"):
                    st.write(f"⏰ **Thời gian:** {event['start_time']}")
                    if event['location']:
                        st.write(f"📍 **Địa điểm:** {event['location']}")
                    
                    if st.button("🗑️ Xóa", key=f"del_past_{event['id']}"):
                        delete_event(event['id'])
                        st.rerun()
