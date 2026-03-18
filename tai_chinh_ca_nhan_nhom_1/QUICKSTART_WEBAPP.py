"""
🎯 QUICK START GUIDE - Chạy Giao Diện Web Streamlit
Hướng dẫn từ A → Z để chạy ứng dụng web
"""

def show_guide():
    guide = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                  🚀 QUICK START - CHẠY WEB APP STREAMLIT                       ║
╚════════════════════════════════════════════════════════════════════════════════╝

BƯỚC 1: MỞ COMMAND PROMPT / POWERSHELL
═════════════════════════════════════════════════════════════════════════════════

Windows:
  • Nhấn Windows Key
  • Gõ: cmd hoặc powershell
  • Nhấn Enter


BƯỚC 2: CHUYỂN ĐẾN THƯ MỤC PROJECT
═════════════════════════════════════════════════════════════════════════════════

Gõ:
  cd "C:\\Users\\Admin\\Downloads\\tai_chinh_ca_nhan_nhom_1 (3)\\tai_chinh_ca_nhan_nhom_1"

Hoặc:
  cd path/to/project/directory


BƯỚC 3: CHẠY STREAMLIT APP
═════════════════════════════════════════════════════════════════════════════════

Gõ:
  streamlit run app.py

Kết quả:
  • Terminal sẽ hiển thị:
    Local URL: http://localhost:8501
    Network URL: http://192.168.x.x:8501

  • Browser sẽ tự động mở


╔════════════════════════════════════════════════════════════════════════════════╗
║                          📊 GIAO DIỆN WEB CÓ 5 TRANG                           ║
╚════════════════════════════════════════════════════════════════════════════════╝

1️⃣  📊 DASHBOARD (Trang chủ)
    ┌─────────────────────────────────────────────────────────────┐
    │ • Tổng quan tài chính                                       │
    │   - Thu nhập tổng cộng                                      │
    │   - Chi tiêu tổng cộng                                      │
    │   - Số dư (Thu - Chi)                                       │
    │   - Tỷ lệ tiết kiệm (%)                                     │
    │                                                              │
    │ • Biểu đồ chi tiêu theo danh mục (Pie Chart)               │
    │ • Xu hướng tài chính theo tháng (Line Chart)               │
    │ • Thống kê cơ bản (avg, max, total)                       │
    └─────────────────────────────────────────────────────────────┘

2️⃣  💡 AI INSIGHTS (Phân tích thông minh)
    ┌─────────────────────────────────────────────────────────────┐
    │ 7 TAB PHÂN TÍCH (sử dụng AI modules):                       │
    │                                                              │
    │ • 📋 TỔNG QUAN: Thu/Chi/Số dư, tỷ lệ tiết kiệm            │
    │ • 💸 CHI TIÊU: Pattern, weekday, category analysis         │
    │ • 📈 XU HƯỚNG: Trend, forecasting, seasonality             │
    │ • 🎯 PARETO: 20/80 analysis, cơ hội tiết kiệm             │
    │ • 💡 KHUYẾN NGHỊ: Smart recommendations từ AI              │
    │ • 🛡️ RỦI RO: Risk assessment, alerts                      │
    │ • 💚 SỨC KHỎE: Financial health score (0-100)             │
    │                                                              │
    │ Nút: 🎯 Tạo câu chuyện dữ liệu                            │
    └─────────────────────────────────────────────────────────────┘

3️⃣  📈 PHÂN TÍCH
    ┌─────────────────────────────────────────────────────────────┐
    │ • Pareto Analysis (20/80 rule visualization)               │
    │ • Distribution Analysis (histogram chi tiêu)               │
    └─────────────────────────────────────────────────────────────┘

4️⃣  📉 DỰ BÁO
    ┌─────────────────────────────────────────────────────────────┐
    │ • Dự báo chi tiêu 12 tháng (Linear Regression)            │
    │ • Biểu đồ đường: Thực tế + Dự báo                         │
    │ • Thống kê: Trung bình thực tế, dự báo, tỷ lệ thay đổi  │
    └─────────────────────────────────────────────────────────────┘

5️⃣  📋 LỊCH SỬ
    ┌─────────────────────────────────────────────────────────────┐
    │ • Xem tất cả giao dịch                                     │
    │ • Bộ lọc:                                                   │
    │   - Loại (Tất cả, Thu nhập, Chi tiêu)                     │
    │   - Danh mục (multi-select)                               │
    │   - Sắp xếp (Ngày mới/cũ, Số tiền)                       │
    │                                                              │
    │ • Nút: Tải CSV                                            │
    └─────────────────────────────────────────────────────────────┘


╔════════════════════════════════════════════════════════════════════════════════╗
║                          ❓ GIẢI QUYẾT VẤNĐỀ THƯỜNG GẶP                        ║
╚════════════════════════════════════════════════════════════════════════════════╝

❌ LỖI: "streamlit: The term 'streamlit' is not recognized"
✅ GIẢI PHÁP:
   streamlit chưa được cài. Chạy:
   pip install streamlit


❌ LỖI: Port 8501 đã bị sử dụng
✅ GIẢI PHÁP:
   streamlit run app.py --server.port=8502


❌ LỖI: "No module named 'plotly'"
✅ GIẢI PHÁP:
   pip install -r requirements.txt --upgrade


❌ LỖI: "FileNotFoundError: du_lieu/tai_chinh.csv"
✅ GIẢI PHÁP:
   • Kiểm tra file tồn tại ở đường dẫn đúng
   • Hoặc tạo file mẫu:
     - Tên: du_lieu/tai_chinh.csv
     - Format: date,amount,description,auto_category
     - Ví dụ:
       2024-01-01,100000,Lương,Lương
       2024-01-02,-50000,Ăn uống,Ăn uống


❌ LỖI: "ModuleNotFoundError: No module named 'modules'"
✅ GIẢI PHÁP:
   • Đảm bảo bạn đang ở thư mục dự án
   • Chạy từ thư mục chứa folder modules/


❌ LỖI: Giao diện không hiển thị dữ liệu
✅ GIẢI PHÁP:
   • Kiểm tra file CSV có dữ liệu hay không
   • Thử load lại: F5 hoặc Ctrl+R
   • Kiểm tra format: date, amount là bắt buộc


╔════════════════════════════════════════════════════════════════════════════════╗
║                          💡 MẸO VÀ TÍNH NĂNG PHỤ                              ║
╚════════════════════════════════════════════════════════════════════════════════╝

🔄 TỰ ĐỘNG TẢI LẠI
   • Streamlit tự động refresh khi bạn lưu file
   • Hoặc bấm "R" trong ứng dụng

📱 RESPONSIVE DESIGN
   • Ứng dụng hoạt động trên máy tính, tablet, di động
   • Tự động điều chỉnh giao diện

🌙 DARK MODE
   • Click ≡ (menu) ở góc trên phải
   • Settings → Theme → Dark

📥 XÃ DỮNGS CSV
   • Mỗi trang Lịch Sử có nút tải CSV
   • Để lưu dữ liệu đã lọc

⏱️ PERFORMANCE
   • @st.cache_data tối ưu hóa tốc độ
   • Giảm loading time


╔════════════════════════════════════════════════════════════════════════════════╗
║                          🎯 EXPECTED OUTPUT                                    ║
╚════════════════════════════════════════════════════════════════════════════════╝

Khi chạy "streamlit run app.py", bạn sẽ thấy:

  Collecting telemetry data...
  
    You can now view your Streamlit app in your browser.
  
    Local URL: http://localhost:8501
    Network URL: http://192.168.1.xxx:8501
  
    For better security, please update secrets in .streamlit/secrets.toml.
    
  2024-XX-XX XX:XX:XX.XXX Hydrating client session state from server...

→ Browser tự động mở ứng dụng


╔════════════════════════════════════════════════════════════════════════════════╗
║                          ⏹️  DỪNG ỨNG DỤNG                                    ║
╚════════════════════════════════════════════════════════════════════════════════╝

Nhấn: Ctrl + C trong command prompt/terminal


╔════════════════════════════════════════════════════════════════════════════════╗
║                      🎊 CHÚC MỪNG! BẠN ĐÃ SẴN SÀNG                             ║
╚════════════════════════════════════════════════════════════════════════════════╝

Các bước tiếp theo:
  1. Chạy: streamlit run app.py
  2. Khám phá các trang: Dashboard, AI Insights, Phân Tích, Dự Báo, Lịch Sử
  3. Thử các tính năng lọc & phân tích
  4. Tải dữ liệu CSV nếu cần

Có vấn đề? Kiểm tra:
  • README_COMPLETE.md - Tài liệu chi tiết
  • requirements.txt - Đúng packages?
  • du_lieu/ - Có dữ liệu CSV không?

Happy analyzing! 🚀💰

"""
    print(guide)

if __name__ == "__main__":
    show_guide()
