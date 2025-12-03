# 📅 AI Schedule Assistant

Trợ lý lịch thông minh sử dụng AI để phân tích mô tả sự kiện bằng tiếng Việt tự nhiên và tự động tạo lịch với thông báo nhắc nhở.

## ✨ Tính năng

- 🤖 Phân tích ngôn ngữ tự nhiên tiếng Việt bằng Ollama (Llama 3.1)
- 📅 Tự động trích xuất thông tin sự kiện (tên, thời gian, địa điểm, nhắc nhở)
- 🔔 Thông báo nhắc nhở tự động với âm thanh
- 💾 Lưu trữ sự kiện vào SQLite database
- 🎨 Giao diện web thân thiện với Streamlit
- 📊 Quản lý sự kiện sắp tới và đã qua

## 📁 Cấu trúc thư mục

```
.
├── app.py                      # Ứng dụng Streamlit chính
├── cron.py                     # Service kiểm tra và gửi thông báo
├── config.py                   # Cấu hình tập trung
├── requirements.txt            # Dependencies Python
├── schedule.db                 # SQLite database (tự động tạo)
├── notification.mp3            # File âm thanh thông báo
├── start.sh                    # Script khởi động tự động
├── stop.sh                     # Script dừng tất cả services
│
├── components/                 # UI components
│   ├── __init__.py
│   ├── display.py             # Format hiển thị sự kiện
│   └── sidebar.py             # Sidebar với danh sách sự kiện
│
├── services/                   # Business logic
│   ├── __init__.py
│   ├── database.py            # Quản lý SQLite database
│   └── llm.py                 # Tích hợp Ollama API
│
├── utils/                      # Utilities
│   ├── __init__.py
│   └── processing.py          # Xử lý và validate dữ liệu
│
└── tests/                      # Test scripts
    ├── create_test_event.py   # Tạo sự kiện test
    ├── cleanup_test_event.py  # Xóa sự kiện test
    ├── test_db.py             # Test database
    └── verify_past_events.py  # Kiểm tra sự kiện đã qua
```

## Cài đặt

1.  Clone repository này.
2.  Cài đặt các thư viện cần thiết:
    ```bash
    pip install -r requirements.txt
    ```
3.  Cài đặt Ollama và tải model Llama 3:
    -   Tải Ollama tại [ollama.ai](https://ollama.ai).
    -   Chạy lệnh: `ollama pull llama3.1`

## Sử dụng

### Cách 1: Chạy tự động (Khuyến nghị)

1. Chạy Ollama server:
   ```bash
   ollama serve
   ```

2. Chạy script tự động (chạy cả app và notification):
   ```bash
   ./start.sh
   ```

3. Mở trình duyệt và truy cập `http://localhost:8501`

4. Để dừng tất cả:
   ```bash
   ./stop.sh
   ```
   Hoặc nhấn `Ctrl+C` trong terminal

### Cách 2: Chạy thủ công

1. Chạy Ollama server:
   ```bash
   ollama serve
   ```

2. **Terminal 1** - Khởi động Web App:
   ```bash
   streamlit run app.py
   ```

3. **Terminal 2** - Khởi động dịch vụ thông báo:
   ```bash
   python cron.py
   ```
   *Lưu ý: Trên Linux, bạn có thể cần cài đặt thêm `dbus-python` hoặc `libnotify-bin` nếu thông báo không hiện.*

4. Mở trình duyệt và truy cập `http://localhost:8501`

## Cách sử dụng dự án

### 1. Tạo sự kiện mới

Nhập mô tả sự kiện bằng tiếng Việt tự nhiên vào ô "Mô tả sự kiện", sau đó nhấn nút **"🚀 Phân tích & Lưu"**.

**Ví dụ:**
- `Sáng mai 8 giờ có bài kiểm tra ở trường, nhắc trước 30 phút`
- `Tuần sau thứ hai họp ở công ty lúc 2 giờ chiều, nhắc trước 1 tiếng`
- `Hôm nay 5 giờ chiều đi ăn với bạn`
- `Họp gấp` (sẽ tự động set thời gian hiện tại)

**Thông tin được trích xuất:**
- 📅 **Tên sự kiện** (bắt buộc): Tên hoạt động/công việc
- ⏰ **Thời gian bắt đầu**: Tự động tính toán từ "mai", "tuần sau", "thứ hai", v.v.
- 🕐 **Thời gian kết thúc**: Nếu có đề cập
- 📍 **Địa điểm**: Trường, công ty, nhà, v.v.
- 🔔 **Nhắc nhở**: Số phút nhắc trước (30 phút, 1 tiếng, 2 tiếng, v.v.)

### 2. Xem sự kiện

**Sidebar bên trái:**
- **📅 Sự kiện sắp tới**: Danh sách các sự kiện chưa diễn ra
- **📅 Sự kiện đã qua**: Danh sách 5 sự kiện gần nhất đã qua

**Nút chuông 🔔 (góc trên bên phải):**
- Nhấn để xem sự kiện sắp tới được sắp xếp theo thời gian báo thức
- Hiển thị cả sự kiện đã qua

**Phần lịch sử (dưới cùng):**
- Xem tất cả các sự kiện đã phân tích
- Sự kiện mới nhất hiển thị ở đầu và tự động mở

### 3. Quản lý sự kiện

- **Xóa sự kiện**: Nhấn nút 🗑️ bên cạnh sự kiện trong sidebar
- **Tải JSON**: Nhấn nút "💾 Tải JSON" để tải thông tin sự kiện

### 4. Nhận thông báo

Khi đến thời gian nhắc nhở (thời gian bắt đầu - số phút nhắc trước), hệ thống sẽ:
- 🔔 Hiển thị thông báo popup trên màn hình
- 🔊 Phát âm thanh nhắc nhở (nếu có file `notification.mp3`)

**Lưu ý:** 
- Dịch vụ thông báo (`cron.py`) phải đang chạy
- Trên Linux cần cài `libnotify-bin` để hiển thị popup

### 5. Các tính năng khác

- **Thời gian hiện tại**: Hiển thị ở sidebar để tham khảo
- **Hướng dẫn sử dụng**: Có sẵn trong sidebar
- **JSON Output**: Xem cấu trúc JSON của sự kiện sau khi phân tích


## 🔧 Chi tiết kỹ thuật

### Kiến trúc

- **Frontend**: Streamlit (Python web framework)
- **Backend**: Python 3.8+
- **Database**: SQLite
- **AI Model**: Ollama (Llama 3.1)
- **Notification**: Linux notify-send + pygame

### Các module chính

#### 1. `config.py`
Tập trung tất cả cấu hình:
- Database path
- Ollama API settings
- Time formats
- UI constants

#### 2. `services/database.py`
Quản lý database với context manager:
- `init_db()`: Khởi tạo database
- `add_event()`: Thêm sự kiện
- `get_pending_events()`: Lấy sự kiện chưa thông báo
- `get_past_events()`: Lấy sự kiện đã qua
- `mark_notified()`: Đánh dấu đã thông báo
- `delete_event()`: Xóa sự kiện

#### 3. `services/llm.py`
Tích hợp Ollama API:
- Phân tích ngôn ngữ tự nhiên
- Trích xuất thông tin sự kiện
- Validate và format dữ liệu

#### 4. `components/`
UI components cho Streamlit:
- `display.py`: Format hiển thị sự kiện
- `sidebar.py`: Sidebar với danh sách sự kiện

#### 5. `utils/processing.py`
Utilities xử lý dữ liệu:
- Clean JSON response từ LLM
- Validate event data
- Format time

### Tối ưu hóa đã thực hiện

✅ **Code organization**
- Tách constants vào `config.py`
- Sử dụng type hints (Dict, List, Optional)
- Context manager cho database connections

✅ **Performance**
- Tối ưu database queries với ORDER BY
- Sử dụng connection pooling
- Giảm số lần kết nối database

✅ **Error handling**
- Try-catch cho tất cả database operations
- Validate input data
- Graceful fallback cho errors

✅ **Code quality**
- Loại bỏ code trùng lặp
- Tách functions nhỏ, dễ test
- Consistent naming conventions

✅ **Maintainability**
- Clear separation of concerns
- Docstrings cho tất cả functions
- Organized file structure

## 🧪 Testing

Chạy các test scripts:

```bash
# Test database
python tests/test_db.py

# Tạo sự kiện test (1 phút sau)
python tests/create_test_event.py

# Kiểm tra sự kiện đã qua
python tests/verify_past_events.py

# Xóa sự kiện test
python tests/cleanup_test_event.py
```

## 📝 Lưu ý

- Ollama server phải chạy trước khi sử dụng
- Trên Linux cần cài `libnotify-bin` cho thông báo
- File `notification.mp3` cần có trong thư mục gốc
- Database tự động tạo khi chạy lần đầu

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng:
1. Fork repository
2. Tạo branch mới
3. Commit changes
4. Push và tạo Pull Request

## 📄 License

MIT License - Xem file LICENSE để biết thêm chi tiết.
