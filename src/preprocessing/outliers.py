"""
outliers.py - Phát hiện outliers (giá trị bất thường)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4, bước 4)
====================================================================================
Đề bài yêu cầu phát hiện outliers bằng Rolling mean/variance, Z-score hoặc IQR:
1. detect_zscore: điểm có |z| lớn hơn ngưỡng (mặc định 3) so với trung bình toàn chuỗi.
2. detect_iqr: điểm nằm ngoài [Q1 - 1.5*IQR, Q3 + 1.5*IQR].
3. detect_rolling: điểm lệch khỏi rolling mean quá k lần rolling std; phù hợp chuỗi có
   xu hướng và mùa vụ vì so sánh với mức "địa phương" thay vì trung bình toàn cục.
4. Mỗi hàm trả về Series boolean (True là outlier) để dễ đếm, lọc và vẽ lên biểu đồ.
Lưu ý: chuỗi có xu hướng tăng thì Z-score/IQR toàn cục có thể bỏ sót hoặc báo nhầm.
"""
