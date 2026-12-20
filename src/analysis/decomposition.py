"""
decomposition.py - Phân rã chuỗi thời gian (Decomposition)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 3)
====================================================================================
Đề bài yêu cầu chọn chuỗi theo tháng/quý, phân rã và vẽ 4 thành phần:
1. Hai phương pháp hỗ trợ:
   - STL (Seasonal-Trend decomposition using Loess): linh hoạt, bền với outlier.
   - Classical decomposition (additive/multiplicative): đơn giản, dễ diễn giải.
2. Bốn thành phần: Observed, Trend, Seasonal, Residual (additive: Observed = T + S + R).
3. Các câu hỏi cần mô tả:
   - Xu hướng tăng/giảm? (nhìn thành phần Trend, đo bằng trend_strength)
   - Mùa vụ mạnh hay yếu? (nhìn Seasonal, đo bằng seasonal_strength)
   - Residual có giống white noise không? (kiểm tra ACF/Ljung-Box của Residual)
"""
