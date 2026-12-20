"""
conftest.py - Fixture dùng chung cho toàn bộ bộ test
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Time Series)
====================================================================================
Các test không phụ thuộc vào đường dẫn file trên máy, nên dùng dữ liệu tự sinh:
1. sample_series: chuỗi giả lập 144 tháng (1949-01 đến 1960-12), cùng độ dài và tần suất
   với AirPassengers, gồm xu hướng tăng tuyến tính + mùa vụ chu kỳ 12 + nhiễu nhỏ.
   Nhờ cấu trúc đã biết trước, ta kiểm tra được kết quả mong đợi của ACF, phân rã, outlier.
2. Dùng seed cố định để kết quả test luôn tái lập.
"""
