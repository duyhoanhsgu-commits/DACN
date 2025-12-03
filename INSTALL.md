# 📦 Hướng dẫn cài đặt chi tiết

## 🔧 Yêu cầu hệ thống

### Hệ điều hành
- ✅ Linux (Ubuntu, Debian, Fedora, etc.)
- ⚠️ macOS (cần cài thêm `terminal-notifier`)
- ❌ Windows (cần điều chỉnh notification system)

### Phần mềm cần thiết
- Python 3.8 trở lên
- pip (Python package manager)
- Ollama (AI model server)

---

## 📥 Cài đặt từng bước

### Bước 1: Clone repository

```bash
git clone <repository-url>
cd <project-folder>
```

### Bước 2: Tạo virtual environment (khuyến nghị)

```bash
# Tạo virtual environment
python3 -m venv venv

# Kích hoạt
source venv/bin/activate  # Linux/macOS
# hoặc
venv\Scripts\activate     # Windows
```

### Bước 3: Cài đặt dependencies

```bash
# Cài đặt packages cơ bản
pip install -r requirements.txt

# Hoặc cài đặt bản development (có thêm tools)
pip install -r requirements-dev.txt
```

### Bước 4: Cài đặt Ollama

#### Linux:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

#### macOS:
```bash
brew install ollama
```

#### Hoặc tải từ: https://ollama.ai/download

### Bước 5: Tải AI model

```bash
# Khởi động Ollama server
ollama serve

# Mở terminal mới và tải model
ollama pull llama3.1
```

### Bước 6: Cài đặt notification system (Linux)

```bash
# Ubuntu/Debian
sudo apt-get install libnotify-bin

# Fedora
sudo dnf install libnotify

# Arch
sudo pacman -S libnotify
```

### Bước 7: Thêm file âm thanh (tùy chọn)

Đặt file `notification.mp3` vào thư mục gốc của project để có âm thanh nhắc nhở.

---

## ✅ Kiểm tra cài đặt

### Test Python packages:
```bash
python3 -c "import streamlit, requests, pygame; print('✅ All packages installed!')"
```

### Test Ollama:
```bash
ollama list  # Kiểm tra models đã cài
curl http://localhost:11434/api/tags  # Test API
```

### Test notification:
```bash
notify-send "Test" "Notification works!"
```

---

## 🚀 Chạy ứng dụng

### Cách 1: Tự động (khuyến nghị)
```bash
chmod +x start.sh stop.sh  # Chỉ cần chạy 1 lần
./start.sh
```

### Cách 2: Thủ công

**Terminal 1 - Ollama:**
```bash
ollama serve
```

**Terminal 2 - Web App:**
```bash
streamlit run app.py
```

**Terminal 3 - Notification Service:**
```bash
python3 cron.py
```

---

## 🐛 Xử lý lỗi thường gặp

### Lỗi: "Module not found"
```bash
# Đảm bảo đã activate virtual environment
source venv/bin/activate

# Cài lại packages
pip install -r requirements.txt
```

### Lỗi: "Cannot connect to Ollama"
```bash
# Kiểm tra Ollama đang chạy
ps aux | grep ollama

# Khởi động lại
ollama serve
```

### Lỗi: "Notification not showing"
```bash
# Cài đặt libnotify
sudo apt-get install libnotify-bin

# Test
notify-send "Test" "Hello"
```

### Lỗi: "pygame.mixer error"
```bash
# Cài đặt SDL dependencies (Linux)
sudo apt-get install libsdl2-mixer-2.0-0

# Hoặc cài lại pygame
pip uninstall pygame
pip install pygame
```

### Lỗi: "Permission denied" cho .sh files
```bash
chmod +x start.sh stop.sh
```

---

## 🔄 Cập nhật

```bash
# Pull code mới
git pull

# Cập nhật dependencies
pip install -r requirements.txt --upgrade

# Cập nhật Ollama model
ollama pull llama3.1
```

---

## 🗑️ Gỡ cài đặt

```bash
# Xóa virtual environment
deactivate
rm -rf venv/

# Xóa database
rm schedule.db

# Gỡ Ollama (nếu muốn)
# Linux:
sudo rm -rf /usr/local/bin/ollama
sudo rm -rf ~/.ollama

# macOS:
brew uninstall ollama
```

---

## 📞 Hỗ trợ

Nếu gặp vấn đề:
1. Kiểm tra logs trong terminal
2. Đọc phần "Xử lý lỗi thường gặp" ở trên
3. Tạo issue trên GitHub với thông tin:
   - OS version
   - Python version
   - Error message đầy đủ
   - Steps to reproduce

---

## ✨ Tips

- Sử dụng virtual environment để tránh conflict
- Chạy `ollama serve` trong tmux/screen để giữ server chạy
- Backup file `schedule.db` định kỳ
- Kiểm tra disk space cho Ollama models (mỗi model ~4-7GB)
