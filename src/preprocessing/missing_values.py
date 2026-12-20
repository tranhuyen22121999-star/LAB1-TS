"""
missing_values.py - Tạo và xử lý dữ liệu thiếu (Missing values)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4, bước 1 đến 3)
====================================================================================
Đề bài yêu cầu tạo dữ liệu thiếu giả lập, kiểm tra và xử lý bằng 2 cách:
1. inject_missing: xóa ngẫu nhiên một tỷ lệ giá trị (NaN) để mô phỏng dữ liệu thiếu.
2. count_missing: kiểm tra missing, tương đương isna().sum().
3. Hai cách xử lý:
   - fill_ffill (Forward-fill): lấp bằng giá trị liền trước; đơn giản nhưng làm
     "phẳng" chuỗi tại chỗ thiếu.
   - fill_interpolate (Interpolation): nội suy giữa các điểm lân cận; giữ được xu hướng
     tốt hơn với chuỗi có xu hướng như AirPassengers.
4. Mọi hàm trả về bản sao, không sửa chuỗi gốc.
"""
