"""
🚀 HƯỚNG DẪN CHẠY GIAO DIỆN WEB - WEB APP DEPLOYMENT GUIDE
Giải pháp toàn bộ cho việc chạy Streamlit Financial Dashboard
"""

import subprocess
import sys
import os
from pathlib import Path

def check_streamlit():
    """Kiểm tra xem streamlit đã cài hay chưa"""
    try:
        import streamlit
        print("✅ Streamlit đã cài đặt")
        print(f"   Version: {streamlit.__version__}")
        return True
    except ImportError:
        print("❌ Streamlit chưa cài đặt")
        return False

def install_streamlit():
    """Cài đặt streamlit"""
    print("\n🔧 Cài đặt Streamlit...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit", "-q"])
        print("✅ Streamlit cài đặt thành công")
        return True
    except Exception as e:
        print(f"❌ Lỗi cài đặt: {e}")
        return False

def check_app_file():
    """Kiểm tra file app.py tồn tại"""
    if Path("app.py").exists():
        print("✅ File app.py tồn tại")
        return True
    else:
        print("❌ File app.py không tồn tại")
        return False

def check_data_file():
    """Kiểm tra file dữ liệu"""
    data_files = ["tai_chinh.csv", "du_lieu/tai_chinh.csv", "du_lieu/tai_chinh_clean.csv"]
    
    for file in data_files:
        if Path(file).exists():
            print(f"✅ Tìm thấy dữ liệu: {file}")
            return True
    
    print("⚠️  Cảnh báo: Không tìm thấy file dữ liệu")
    print("   Dự kiến: tai_chinh.csv hoặc du_lieu/tai_chinh.csv")
    return False

def main():
    print("="*70)
    print("🚀 HƯỚNG DẪN CHẠY GIAO DIỆN WEB STREAMLIT")
    print("="*70)
    print()
    
    # 1. Kiểm tra Streamlit
    print("📋 Bước 1: Kiểm tra Streamlit...")
    if not check_streamlit():
        print("\n💡 Cài đặt Streamlit...")
        if not install_streamlit():
            print("❌ Không thể cài đặt Streamlit")
            return False
    
    # 2. Kiểm tra app.py
    print("\n📋 Bước 2: Kiểm tra file app.py...")
    if not check_app_file():
        print("❌ File app.py không tồn tại")
        return False
    
    # 3. Kiểm tra dữ liệu
    print("\n📋 Bước 3: Kiểm tra file dữ liệu...")
    check_data_file()
    
    # 4. Hướng dẫn chạy
    print("\n" + "="*70)
    print("✅ SẴN SÀNG CHẠY!")
    print("="*70)
    print()
    print("📖 CÁCH CHẠY WEB APP:")
    print()
    print("1️⃣  Mở Command Prompt / PowerShell")
    print()
    print("2️⃣  Di chuyển đến thư mục project:")
    print(f"    cd \"{os.getcwd()}\"")
    print()
    print("3️⃣  Chạy Streamlit app:")
    print("    streamlit run app.py")
    print()
    print("4️⃣  Browser sẽ tự động mở tại:")
    print("    http://localhost:8501")
    print()
    print("="*70)
    print("💡 MẸO & GIẢI QUYẾT VẤN ĐỀ")
    print("="*70)
    print()
    print("❓ Port 8501 đã được sử dụng?")
    print("   → streamlit run app.py --logger.level=error --server.port=8502")
    print()
    print("❓ Giao diện không tải dữ liệu?")
    print("   → Đảm bảo file tai_chinh.csv ở đúng vị trí")
    print()
    print("❓ Lỗi 'ModuleNotFoundError'?")
    print("   → pip install -r requirements.txt --upgrade")
    print()
    print("❓ Muốn dừng ứng dụng?")
    print("   → Nhấn Ctrl + C trong command prompt")
    print()
    print("="*70)
    print("🎯 TÍNH NĂNG WEB APP")
    print("="*70)
    print()
    print("✨ Dashboard (Trang Chủ)")
    print("   • Tổng quan tài chính (Thu/Chi/Số dư)")
    print("   • Biểu đồ chi tiêu theo danh mục")
    print("   • Xu hướng tài chính theo tháng")
    print()
    print("➕ Thêm Giao Dịch")
    print("   • Nhập giao dịch mới")
    print("   • Lưu vào file CSV")
    print()
    print("📋 Lịch Sử")
    print("   • Xem tất cả giao dịch")
    print("   • Lọc theo loại/danh mục")
    print()
    print("📈 Dự Báo")
    print("   • Dự báo chi tiêu tháng tới")
    print("   • Phân tích xu hướng")
    print()
    print("="*70)
    return True

if __name__ == "__main__":
    try:
        if main():
            print("\n✅ Hãy chạy: streamlit run app.py")
        else:
            print("\n❌ Có lỗi xảy ra. Vui lòng thử lại.")
    except KeyboardInterrupt:
        print("\n\n⚠️  Bị dừng bởi người dùng")
    except Exception as e:
        print(f"\n❌ Lỗi: {e}")
