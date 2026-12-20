"""
test_loader.py - Kiểm thử module tải dữ liệu (src/data/loader.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1, bước 1)
====================================================================================
Các nhóm kiểm thử:
1. Index là DatetimeIndex, tần suất tháng (MS) để ACF/STL/rolling hoạt động đúng.
2. Số quan sát đúng, giá trị không bị thay đổi khi đọc.
3. Dữ liệu gốc không có giá trị thiếu.
4. Không phụ thuộc tên cột trong file CSV (ví dụ "#Passengers" hay tên khác).
"""
