"""
white_noise.py - Kiểm tra White Noise
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 2)
====================================================================================
Đề bài yêu cầu sinh white noise, kiểm tra bằng ACF và so sánh với AirPassengers:
1. White noise là chuỗi các giá trị ngẫu nhiên độc lập, cùng phân phối (kỳ vọng 0,
   phương sai không đổi), không có tự tương quan -> không thể dự báo từ quá khứ.
2. generate_white_noise: sinh 1000 điểm bằng NumPy (phân phối chuẩn, có seed để tái lập).
3. fraction_outside_ci: đếm tỷ lệ các lag nằm ngoài ngưỡng tin cậy 95% (+-1.96/sqrt(n)).
   White noise thật chỉ có khoảng 5% lag vượt ngưỡng do ngẫu nhiên.
4. ljung_box: kiểm định Ljung-Box (H0: chuỗi là white noise; p-value < 0.05 thì bác bỏ H0).
5. plot_acf_compare: đặt ACF của white noise cạnh ACF của AirPassengers để viết
   5 dòng mô tả sự khác nhau.
"""
