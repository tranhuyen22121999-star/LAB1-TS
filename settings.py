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

"""
settings.py - Cấu hình chung cho toàn bộ bài thực hành
Bài tập thực hành chương 2 - Time Series
"""

from pathlib import Path
# 1. PROJECT ROOT

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. ĐƯỜNG DẪN DỮ LIỆU

DATA_DIR = PROJECT_ROOT / "data"

DATA_RAW = DATA_DIR / "raw"
DATA_PROCESSED = DATA_DIR / "processed"

AIRPASSENGERS_FILE = DATA_RAW / "AirPassengers.csv"

# Tương thích với các module đang sử dụng tên cũ
RAW_DATA_DIR = DATA_RAW
PROCESSED_DATA_DIR = DATA_PROCESSED

# 3. ĐƯỜNG DẪN KẾT QUẢ

RESULTS_DIR = PROJECT_ROOT / "results"

FIG_DIR = RESULTS_DIR / "figures"
TABLE_DIR = RESULTS_DIR / "tables"

# Tương thích với tên cũ
FIGURES_DIR = FIG_DIR
TABLES_DIR = TABLE_DIR

# 4. THÔNG TIN CỘT DỮ LIỆU

DATE_COLUMN = "date"
VALUE_COLUMN = "value"

FREQUENCY = "MS"

# 5. THAM SỐ 

# Bài 1: ACF/PACF
N_LAGS = 40

# Bài 2: White Noise
WN_SIZE = 1000
ALPHA = 0.05

# Bài 3: Decomposition
PERIOD = 12

# Bài 4 và Bài 5: Rolling statistics
WINDOW = 12

# 6. THAM SỐ KỸ THUẬT

# Tái lập kết quả
SEED = 42

# Tỷ lệ missing giả lập
MISSING_RATIO = 0.05

# Ngưỡng phát hiện outlier
Z_THRESHOLD = 3.0
IQR_K = 1.5

# 7. TẠO THƯ MỤC TỰ ĐỘNG

def create_project_dirs():
    """Tạo các thư mục cần thiết nếu chưa tồn tại."""

    directories = [
        DATA_RAW,
        DATA_PROCESSED,
        FIG_DIR,
        TABLE_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)