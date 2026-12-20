"""
test_acf_pacf.py - Kiểm thử ACF/PACF (src/analysis/acf_pacf.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1)
====================================================================================
Các nhóm kiểm thử dựa trên chuỗi giả lập có xu hướng + mùa vụ chu kỳ 12:
1. Kích thước: ACF/PACF đến 40 lags -> 41 giá trị (lag 0 đến 40).
2. Tính chất toán học: ACF tại lag 0 luôn bằng 1.
3. Chuỗi có xu hướng -> ACF lag 1 rất cao (tự tương quan mạnh).
4. Chuỗi có mùa vụ chu kỳ 12 -> sau khi lấy sai phân để loại xu hướng, ACF tại lag 12
   dương và cao hơn lag 6 (xu hướng mạnh sẽ che đỉnh mùa vụ nếu chưa loại bỏ).
5. top_lags trả về đúng k lag và không bao gồm lag 0.
6. plot_acf_pacf trả về Figure có 2 biểu đồ (ACF và PACF).
"""
