"""
main.py - Entry point điều phối toàn bộ pipeline phân tích chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - AirPassengers)
====================================================================================
Quy trình thực thi gồm 4 giai đoạn, ứng với 6 bài tập của đề:

GIAI ĐOẠN 1: DATA LOADING & EDA (TẢI & KHÁM PHÁ DỮ LIỆU)
  - Bước 1.1: Khởi tạo môi trường, kiểm tra cấu hình và hệ thống thư mục lưu trữ.
  - Bước 1.2: Nạp AirPassengers.csv, chuẩn hóa index datetime tần suất tháng.
  - Bước 1.3: Xem trước dữ liệu (head, info, describe), vẽ chuỗi toàn bộ (Bài 1.1).

GIAI ĐOẠN 2: TIME SERIES ANALYSIS (PHÂN TÍCH CẤU TRÚC CHUỖI)
  - Bước 2.1: Tính và vẽ ACF, PACF đến 40 lags; tìm lag quan trọng nhất (Bài 1).
  - Bước 2.2: Sinh white noise 1000 điểm, kiểm tra ngưỡng tin cậy 95% và Ljung-Box (Bài 2).
  - Bước 2.3: So sánh ACF của white noise với ACF của AirPassengers (Bài 2).
  - Bước 2.4: Phân rã STL thành Observed, Trend, Seasonal, Residual (Bài 3).
  - Bước 2.5: Kiểm tra Residual có giống white noise không (Bài 3).

GIAI ĐOẠN 3: DATA QUALITY (KIỂM TRA & XỬ LÝ CHẤT LƯỢNG DỮ LIỆU)
  - Bước 3.1: Tạo dữ liệu thiếu (NaN) giả lập và kiểm tra bằng isna().sum() (Bài 4).
  - Bước 3.2: Xử lý missing bằng 2 cách: Forward-fill và Interpolation (Bài 4).
  - Bước 3.3: Phát hiện outliers: Rolling mean/std, Z-score, IQR (Bài 4).
  - Bước 3.4: Vẽ so sánh trước và sau khi xử lý; lưu dữ liệu vào data/processed/ (Bài 4).

GIAI ĐOẠN 4: VISUALIZATION & REPORT OUTPUT (TRỰC QUAN HÓA & XUẤT KẾT QUẢ)
  - Bước 4.1: Line chart toàn bộ chuỗi (Bài 5).
  - Bước 4.2: Rolling mean (window=12) và rolling std (Bài 5).
  - Bước 4.3: Seasonal plot theo tháng và heatmap seasonality (month x year) (Bài 5).
  - Bước 4.4: Lưu toàn bộ hình vào results/figures/ và bảng vào results/tables/
              để tổng hợp vào docs/bao_cao.md (Bài 6).
"""
