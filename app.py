import streamlit as st
import sys
import os
import json
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(__file__))
from config import PAGE_TITLE, PAGE_ICON, DATETIME_FORMAT, DISPLAY_TIME_FORMAT
from services.llm import Chat_schedule
from services.database import init_db, add_event, get_sorted_pending_events, get_past_events
from components.display import format_event_display
from components.sidebar import render_sidebar

# Khởi tạo DB
init_db()

# Cấu hình trang
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide"
)

# CSS tùy chỉnh
st.markdown("""
<style>
    .event-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #4CAF50;
        margin: 10px 0;
    }
    .json-output {
        background-color: #1e1e1e;
        color: #d4d4d4;
        padding: 15px;
        border-radius: 5px;
        font-family: 'Courier New', monospace;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)


def _calculate_alarm_time(event: dict) -> str:
    """Tính toán thời gian báo thức"""
    try:
        start = datetime.strptime(event['start_time'], DATETIME_FORMAT)
        reminder = event.get('reminder_minutes', 0)
        alarm_time = start - timedelta(minutes=reminder)
        return alarm_time.strftime(DISPLAY_TIME_FORMAT)
    except (ValueError, TypeError):
        return "N/A"

def main():
    # Header with Bell
    col_header, col_bell = st.columns([10, 1])
    with col_header:
        st.title("✨ AI Schedule Assistant")
    with col_bell:
        # Toggle button for notifications
        if st.button("🔔", key="bell_btn", help="Xem thông báo nhắc nhở"):
            st.session_state.show_notifications = not st.session_state.get("show_notifications", False)

    # Notification Area
    if st.session_state.get("show_notifications", False):
        with st.container():
            st.markdown("### 🔔 Sự kiện sắp tới (Theo thời gian nhắc)")
            pending_events = get_sorted_pending_events()
            if not pending_events:
                st.info("Không có sự kiện nào sắp tới.")
            else:
                for event in pending_events:
                    alarm_str = _calculate_alarm_time(event)
                    st.info(
                        f"**{event['event']}**\n\n"
                        f"⏰ Bắt đầu: {event['start_time']}\n\n"
                        f"🔔 Báo thức lúc: **{alarm_str}** ({event['reminder_minutes']}p trước)"
                    )

            
            # Past Events Section
            st.markdown("### 🔕 Sự kiện đã qua")
            past_events = get_past_events(limit=5)
            if not past_events:
                st.info("Không có sự kiện đã qua.")
            else:
                for event in past_events:
                    st.markdown(
                        f"""
                        <div style="background-color: #e0e0e0; padding: 10px; border-radius: 5px; margin-bottom: 10px; color: #666;">
                            <strong>{event['event']}</strong><br>
                            <small>⏰ {event['start_time']}</small>
                        </div>
                        """, 
                        unsafe_allow_html=True
                    )
            st.markdown("---")
    st.markdown("Trợ lý ảo giúp bạn quản lý lịch trình thông minh. Nhập mô tả sự kiện bằng tiếng Việt, hệ thống sẽ tự động trích xuất và lưu vào lịch.")
    st.markdown("---")
    
    # Khởi tạo session state
    if "history" not in st.session_state:
        st.session_state.history = []
    
    # Render Sidebar
    render_sidebar()
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Nhập sự kiện mới")
        
        # Text input
        user_input = st.text_area(
            "Mô tả sự kiện:",
            height=150,
            placeholder="Ví dụ: Sáng mai 8 giờ có bài kiểm tra ở trường, nhắc trước 30 phút...",
            key="user_input_area"
        )
        
        # Parse button
        parse_button = st.button("🚀 Phân tích & Lưu", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("📊 Kết quả")
        
        if parse_button and user_input.strip():
            with st.spinner("Đang phân tích..."):
                try:
                    # Gọi API (mặc định llama3.1)
                    result = Chat_schedule(user_input, model="llama3.1")
                    
                    # Lưu vào lịch sử
                    st.session_state.history.append({
                        "input": user_input,
                        "result": result,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
                    
                    # Lưu vào database
                    event_id = add_event(result)
                    if event_id != -1:
                        st.success("✅ Đã lưu vào lịch!")
                        # Rerun để cập nhật sidebar
                        st.rerun()
                    else:
                        st.error("❌ Lỗi khi lưu vào database")
                    
                    # Hiển thị kết quả dạng card
                    st.markdown('<div class="event-card">', unsafe_allow_html=True)
                    st.markdown(format_event_display(result))
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    st.success("✅ Phân tích thành công!")
                    
                    # Hiển thị JSON
                    st.subheader("📄 JSON Output")
                    st.json(result)
                    
                    # Copy button
                    json_str = json.dumps(result, indent=2, ensure_ascii=False)
                    st.code(json_str, language="json")
                    
                    # Download button
                    st.download_button(
                        label="💾 Tải JSON",
                        data=json_str,
                        file_name=f"event_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json"
                    )
                    
                except Exception as e:
                    st.error(f"❌ Lỗi: {str(e)}")
                    
                    if "Không thể kết nối" in str(e):
                        st.warning("""
                        **Hướng dẫn khắc phục:**
                        1. Cài đặt Ollama: https://ollama.ai
                        2. Chạy server: `ollama serve`
                        3. Tải model: `ollama pull llama3.1`
                        """)
        
        elif parse_button:
            st.warning("⚠️ Vui lòng nhập mô tả sự kiện!")
    
    # Hiển thị tất cả lịch sử ở dưới
    if st.session_state.history:
        st.markdown("---")
        st.header("📚 Tất cả sự kiện đã phân tích")
        
        for idx, item in enumerate(reversed(st.session_state.history)):
            # Mở expander đầu tiên (mới nhất)
            is_expanded = (idx == 0)
            with st.expander(f"#{len(st.session_state.history) - idx}: {item['input']}", expanded=is_expanded):
                col_a, col_b = st.columns([1, 1])
                
                with col_a:
                    st.markdown("**Input:**")
                    st.info(item['input'])
                    st.caption(f"Thời gian: {item['timestamp']}")
                
                with col_b:
                    st.markdown("**Output:**")
                    st.markdown('<div class="event-card">', unsafe_allow_html=True)
                    st.markdown(format_event_display(item['result']))
                    st.markdown('</div>', unsafe_allow_html=True)
                
                st.json(item['result'])


if __name__ == "__main__":
    main()
