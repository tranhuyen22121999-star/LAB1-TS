"""
test_decomposition.py - Kiểm thử phân rã chuỗi (src/analysis/decomposition.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 3)
====================================================================================
Các nhóm kiểm thử:
1. Cấu trúc kết quả: 4 thành phần Observed, Trend, Seasonal, Residual, đúng độ dài chuỗi.
2. Tính chất additive: Observed = Trend + Seasonal + Residual.
3. Mùa vụ có chu kỳ 12: thành phần Seasonal lặp lại sau mỗi 12 tháng (classical).
4. Độ mạnh xu hướng/mùa vụ nằm trong [0, 1] và cao với chuỗi giả lập có cấu trúc rõ.
5. Phương pháp không hợp lệ phải báo lỗi; hàm vẽ trả về Figure 4 biểu đồ.
"""
