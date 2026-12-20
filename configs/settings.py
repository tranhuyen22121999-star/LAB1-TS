"""
settings.py - Cấu hình chung cho toàn bộ bài thực hành
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Time Series)
====================================================================================
Gom các hằng số vào một nơi để notebook và src/ dùng chung, không "hard-code":
1. Đường dẫn:
   - DATA_RAW: file AirPassengers.csv gốc (không sửa).
   - DATA_PROCESSED: dữ liệu sau khi xử lý missing/outlier (Bài 4).
   - FIG_DIR, TABLE_DIR: nơi lưu hình và bảng kết quả cho báo cáo (Bài 6).
2. Tham số theo đề bài:
   - N_LAGS = 40: tính ACF/PACF đến 40 lags (Bài 1).
   - WN_SIZE = 1000: sinh white noise 1000 điểm bằng NumPy (Bài 2).
   - PERIOD = 12: chu kỳ mùa vụ của dữ liệu theo tháng (Bài 3).
   - WINDOW = 12: cửa sổ rolling mean/std (Bài 4, Bài 5).
   - ALPHA = 0.05: mức ý nghĩa, tương ứng ngưỡng tin cậy 95% (Bài 2).
3. Tham số kỹ thuật: SEED (tái lập kết quả), MISSING_RATIO (tỷ lệ NaN giả lập),
   Z_THRESHOLD, IQR_K (ngưỡng phát hiện outlier).
"""
