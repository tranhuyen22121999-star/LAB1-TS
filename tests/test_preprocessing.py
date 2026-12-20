"""
test_preprocessing.py - Kiểm thử tiền xử lý dữ liệu
(src/preprocessing/missing_values.py và src/preprocessing/outliers.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4)
====================================================================================
Các nhóm kiểm thử:
1. Tạo missing: đúng tỷ lệ NaN, không sửa chuỗi gốc, tái lập theo seed, giữ nguyên điểm đầu.
2. Xử lý missing: Forward-fill và Interpolation đều loại hết NaN, giữ nguyên giá trị đã có.
3. Chất lượng xử lý: với chuỗi có xu hướng, Interpolation sai số nhỏ hơn Forward-fill.
4. Phát hiện outliers (Z-score, IQR, Rolling): bắt được điểm bất thường chèn thêm,
   kết quả là Series boolean cùng index, và chuỗi sạch không bị báo nhầm (Z-score, IQR).
"""
