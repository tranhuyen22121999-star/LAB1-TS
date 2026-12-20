"""
loader.py - Tải và chuẩn bị dữ liệu chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1, bước 1)
====================================================================================
Đề bài yêu cầu "Tải và xem trước dữ liệu (head, info, plot)". Module này lo phần tải:
1. Đọc file AirPassengers.csv (số hành khách hàng không quốc tế theo tháng).
2. Chuyển cột tháng sang kiểu datetime và đặt làm index (DatetimeIndex).
3. Ép tần suất tháng (asfreq("MS")) để các bước sau (ACF/PACF, phân rã STL,
   rolling window) làm việc đúng trên chuỗi đều đặn theo thời gian.
4. Trả về pandas Series để mọi module khác dùng chung một định dạng dữ liệu.
"""
