"""
test_white_noise.py - Kiểm thử white noise (src/analysis/white_noise.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 2)
====================================================================================
Các nhóm kiểm thử:
1. Sinh dữ liệu: đúng 1000 điểm, tái lập được theo seed, seed khác cho kết quả khác.
2. Tính chất thống kê: trung bình gần 0, độ lệch chuẩn gần 1.
3. Ngưỡng tin cậy 95%: white noise chỉ có tỷ lệ nhỏ lag vượt ngưỡng (khoảng 5%),
   còn chuỗi có xu hướng/mùa vụ thì vượt ngưỡng rất nhiều.
4. Ljung-Box: white noise không bị bác bỏ (p-value lớn), chuỗi có cấu trúc bị bác bỏ.
"""
