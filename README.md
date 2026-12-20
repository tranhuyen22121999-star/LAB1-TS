# Bài tập thực hành chương 2 - Time Series (AirPassengers)

Đây là **khung dự án chỉ gồm docstring**: mỗi file `.py` mô tả vai trò, yêu cầu theo đề và các hàm cần viết;
các notebook chỉ có tiêu đề và phần nhận xét cần điền. Các thành viên tự triển khai code theo phân công.

## Cấu trúc
- `configs/settings.py`: tham số chung (N_LAGS=40, WINDOW=12, SEED...)
- `src/`: logic (data, analysis, preprocessing, visualization)
- `notebooks/`: mỗi bài một notebook, chỉ gọi hàm từ `src/` và viết nhận xét
- `tests/`: kiểm tra phần `src/`
- `main.py`: điều phối toàn bộ pipeline
- `results/`: hình và bảng xuất ra; `docs/bao_cao.md`: báo cáo

## Dữ liệu
Đặt `AirPassengers.csv` (cột tháng và số hành khách) vào `data/raw/`.
