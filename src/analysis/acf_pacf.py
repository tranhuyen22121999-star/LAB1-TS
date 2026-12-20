"""
acf_pacf.py - Tính và phân tích ACF/PACF
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1)
====================================================================================
Đề bài yêu cầu tính ACF, PACF đến 40 lags và rút ra kết luận:
1. ACF (Autocorrelation Function):
   - Đo tương quan giữa chuỗi và chính nó trễ k bước (lag k).
   - ACF giảm chậm cho thấy chuỗi có xu hướng; đỉnh lặp ở lag 12, 24, 36 cho thấy mùa vụ.
2. PACF (Partial Autocorrelation Function):
   - Tương quan riêng của lag k sau khi loại ảnh hưởng của các lag trung gian.
   - Dùng để xác định lag nào thật sự quan trọng.
3. Ba câu hỏi cần trả lời:
   - Chuỗi có tự tương quan mạnh không? (compute_acf_pacf)
   - Có xu hướng/mùa vụ thể hiện qua ACF/PACF không? (plot_acf_pacf)
   - Lag nào quan trọng nhất? (top_lags)
"""
