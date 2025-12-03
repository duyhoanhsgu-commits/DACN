# Changelog

## [2.0.0] - 2025-12-03

### ✨ Tối ưu hóa lớn

#### 🏗️ Cấu trúc code
- ✅ Tạo file `config.py` tập trung tất cả constants
- ✅ Thêm type hints (Dict, List, Optional) cho tất cả functions
- ✅ Sử dụng context manager cho database connections
- ✅ Tách logic thành các functions nhỏ, dễ maintain

#### 🚀 Performance
- ✅ Tối ưu database queries với ORDER BY
- ✅ Giảm số lần kết nối database bằng context manager
- ✅ Loại bỏ code trùng lặp
- ✅ Cải thiện error handling

#### 📁 Tổ chức thư mục
- ✅ Di chuyển test scripts vào folder `tests/`
- ✅ Thêm `.gitignore` cho Python project
- ✅ Cập nhật `requirements.txt` với versions cụ thể

#### 📝 Documentation
- ✅ Thêm cấu trúc thư mục chi tiết vào README
- ✅ Thêm phần "Chi tiết kỹ thuật"
- ✅ Thêm phần "Tối ưu hóa đã thực hiện"
- ✅ Cải thiện docstrings

#### 🔧 Code quality
- ✅ Consistent import statements
- ✅ Better error messages
- ✅ Cleaner function signatures
- ✅ Removed debug print statements

### 🐛 Bug fixes
- ✅ Fix import paths trong test scripts
- ✅ Cải thiện validation cho event data
- ✅ Better handling cho empty/null values

### 📦 Dependencies
- Cập nhật `requirements.txt`:
  - streamlit>=1.28.0
  - requests>=2.31.0
  - pygame>=2.5.0 (thay thế plyer)

---

## [1.0.0] - Initial Release

### Features
- Phân tích ngôn ngữ tự nhiên tiếng Việt
- Tự động trích xuất thông tin sự kiện
- Thông báo nhắc nhở với âm thanh
- Giao diện web với Streamlit
- SQLite database
