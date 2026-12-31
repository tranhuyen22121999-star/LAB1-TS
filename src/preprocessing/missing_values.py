"""
missing_values.py - Tạo và xử lý dữ liệu thiếu (Missing values)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4, bước 1 đến 3)
====================================================================================
Đề bài yêu cầu tạo dữ liệu thiếu giả lập, kiểm tra và xử lý bằng 2 cách:
1. inject_missing: xóa ngẫu nhiên một tỷ lệ giá trị (NaN) để mô phỏng dữ liệu thiếu.
2. count_missing: kiểm tra missing, tương đương isna().sum().
3. Hai cách xử lý:
   - fill_ffill (Forward-fill): lấp bằng giá trị liền trước; đơn giản nhưng làm
     "phẳng" chuỗi tại chỗ thiếu.
   - fill_interpolate (Interpolation): nội suy giữa các điểm lân cận; giữ được xu hướng
     tốt hơn với chuỗi có xu hướng như AirPassengers.
4. Mọi hàm trả về bản sao, không sửa chuỗi gốc.
"""
import numpy as np
import pandas as pd


def inject_missing(
    series: pd.Series,
    frac: float = 0.05,
    seed: int = 42,
) -> pd.Series:
    """
    Xóa ngẫu nhiên một tỷ lệ giá trị (NaN) trên bản sao của chuỗi gốc.
    Luôn giữ nguyên điểm đầu tiên (index 0) để Forward-fill có thể lấp đầy hết NaN.
    """
    s_copy = series.copy().astype(float)
    rng = np.random.default_rng(seed)

    n_missing = max(1, int(len(s_copy) * frac))
    missing_indices = rng.choice(
        np.arange(1, len(s_copy)), size=n_missing, replace=False
    )
    s_copy.iloc[missing_indices] = np.nan
    return s_copy


def count_missing(series: pd.Series) -> int:
    """
    Kiểm tra missing, tương đương isna().sum().
    """
    return int(series.isna().sum())


def fill_ffill(series: pd.Series) -> pd.Series:
    """
    Xử lý giá trị thiếu bằng Forward-fill (lấp bằng giá trị liền trước) trên bản sao.
    """
    return series.copy().ffill()


def fill_interpolate(series: pd.Series, method: str = "time") -> pd.Series:
    """
    Xử lý giá trị thiếu bằng Interpolation (nội suy giữa các điểm lân cận) trên bản sao.
    """
    s_copy = series.copy()
    if not isinstance(s_copy.index, pd.DatetimeIndex) and method == "time":
        method = "linear"
    return s_copy.interpolate(method=method)