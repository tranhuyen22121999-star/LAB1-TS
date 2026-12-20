"""
plots.py - Trực quan hóa dữ liệu chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4 bước 5 và Bài 5)
====================================================================================
Gom các hàm vẽ dùng chung cho notebook và báo cáo (mỗi hàm trả về Figure):
1. plot_line: line chart toàn bộ chuỗi (Bài 5.1).
2. plot_rolling: rolling mean (window=12) và rolling std (Bài 5.2).
3. plot_seasonal: seasonal plot theo tháng, mỗi năm một đường (Bài 5.3).
4. plot_heatmap: heatmap seasonality (month x year) (Bài 5.4).
5. plot_before_after: so sánh chuỗi trước và sau khi xử lý missing (Bài 4.5).
6. save_fig: lưu hình vào results/figures/ để chèn vào báo cáo (Bài 6).
Kết luận từ các hình: xu hướng chung, các mùa vụ nổi bật, bất thường (nếu có).
"""
