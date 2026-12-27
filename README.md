# Bài tập thực hành chương 2 - Time Series (AirPassengers)

## 1. Giới thiệu

Đây là khung dự án phục vụ bài tập thực hành chương 2 - Time Series với bộ dữ liệu **AirPassengers**.

Ở phiên bản ban đầu, dự án chỉ gồm các file Python chứa docstring mô tả vai trò, yêu cầu theo đề bài và các hàm cần triển khai. Các notebook mới có tiêu đề và phần nhận xét cần hoàn thiện.

Các thành viên trong nhóm sẽ tự triển khai code theo phần việc được phân công. Những notebook chỉ đóng vai trò thực hành, gọi các hàm đã được xây dựng trong thư mục `src/` và trình bày kết quả phân tích.

## 2. Cấu trúc dự án

```text
LAB1-TS/
│
├── configs/
│   └── settings.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── data/
│   ├── analysis/
│   ├── preprocessing/
│   └── visualization/
│
├── notebooks/
│
├── tests/
│
├── results/
│   ├── figures/
│   └── tables/
│
├── docs/
│   └── bao_cao.md
│
├── main.py
├── requirements.txt
└── README.md
```

### Vai trò các thành phần

| Thành phần | Chức năng |
|---|---|
| `configs/settings.py` | Khai báo các tham số dùng chung như `N_LAGS = 40`, `WINDOW = 12`, `SEED`... |
| `src/` | Chứa mã nguồn xử lý dữ liệu, phân tích, tiền xử lý và trực quan hóa chuỗi thời gian. |
| `notebooks/` | Mỗi bài thực hành được triển khai trong một notebook. Notebook gọi các hàm từ `src/` và trình bày kết quả, nhận xét. |
| `tests/` | Chứa các bài kiểm thử cho những chức năng được triển khai trong `src/`. |
| `main.py` | Điều phối và thực thi toàn bộ pipeline của dự án. |
| `results/` | Lưu trữ hình ảnh và bảng kết quả sau khi thực hiện phân tích. |
| `docs/bao_cao.md` | Chứa nội dung báo cáo của nhóm. |

## 3. Dữ liệu sử dụng

Dự án sử dụng bộ dữ liệu **AirPassengers**, bao gồm số lượng hành khách hàng không quốc tế theo từng tháng trong giai đoạn 1949–1960.

Đặt file `AirPassengers.csv` vào thư mục:

```text
data/raw/AirPassengers.csv
```

Dữ liệu cần có thông tin về:
- Thời gian (tháng).
- Số lượng hành khách.

## 4. Yêu cầu triển khai

Các thành viên thực hiện phần việc được phân công theo yêu cầu của đề bài:

1. Đọc và tìm hiểu cấu trúc dữ liệu AirPassengers.
2. Triển khai các hàm xử lý dữ liệu trong `src/`.
3. Thực hiện các phương pháp phân tích chuỗi thời gian.
4. Tiền xử lý dữ liệu khi cần thiết.
5. Trực quan hóa dữ liệu và kết quả phân tích.
6. Xây dựng các notebook để thực hành và nhận xét.
7. Kiểm thử các chức năng đã triển khai.
8. Tích hợp các thành phần thông qua `main.py`.
9. Tổng hợp kết quả vào báo cáo `docs/bao_cao.md`.

## 5. Nguyên tắc thực hiện

- Các thành viên triển khai code theo đúng phần việc được phân công.
- Những notebook ưu tiên gọi lại các hàm trong `src/`, tránh viết lại cùng một chức năng ở nhiều nơi.
- Các tham số dùng chung được khai báo trong `configs/settings.py`.
- Kết quả trực quan hóa và bảng phân tích được lưu trong `results/`.
- Các thành phần cần được kiểm thử và tích hợp để bảo đảm hoạt động thống nhất.

## 6. Kết quả mong đợi

Sau khi hoàn thành, dự án cần có:
- Các module xử lý và phân tích chuỗi thời gian.
- Các notebook thực hành có kết quả và nhận xét.
- Các hình ảnh và bảng kết quả phân tích.
- Các bài kiểm thử cho những chức năng đã triển khai.
- File `main.py` điều phối pipeline.
- Báo cáo tổng hợp quá trình thực hiện và kết quả.