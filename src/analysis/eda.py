"""
eda.py - Khám phá dữ liệu ban đầu (Exploratory Data Analysis)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1.1 và Bài 6.1)
====================================================================================
Phục vụ "Tải và xem trước dữ liệu (head, info, plot)" và mục "Mô tả dataset" của báo cáo:
1. describe_series: bảng thống kê mô tả (count, mean, std, min, max...) kèm số quan sát,
   số giá trị thiếu, thời điểm bắt đầu/kết thúc và tần suất của chuỗi.
2. preview: xem nhanh vài dòng đầu của dữ liệu (tương đương head()).
3. Các hàm chỉ đọc dữ liệu, không làm thay đổi chuỗi đầu vào.
"""
import io
import pandas as pd

def preview(series: pd.Series, n: int = 5) -> pd.Series:
    """Xem nhanh n dòng đầu (tương đương head()). Không sửa chuỗi đầu vào."""
    return series.head(n).copy()


def get_info(series: pd.Series) -> str:
    """Trả về chuỗi mô tả cấu trúc dữ liệu (tương đương info())."""
    buffer = io.StringIO()
    series.info(buf=buffer)
    return buffer.getvalue()


def describe_series(series: pd.Series) -> pd.Series:
    """Thống kê mô tả của chuỗi thời gian.

    Gồm: n_obs, n_missing, start, end, freq, count, mean, std, min, q25,
    median, q75, max, skew, kurtosis, cv (= std / mean).
    Hàm chỉ đọc, không làm thay đổi chuỗi đầu vào.
    """
    if series.empty:
        raise ValueError("Chuỗi rỗng, không thể thống kê mô tả.")

    q = series.quantile([0.25, 0.5, 0.75])
    mean, std = series.mean(), series.std()
    freq = series.index.freqstr if isinstance(series.index, pd.DatetimeIndex) else None

    return pd.Series(
        {
            "n_obs": int(len(series)),
            "n_missing": int(series.isna().sum()),
            "start": series.index.min(),
            "end": series.index.max(),
            "freq": freq,
            "count": int(series.count()),
            "mean": mean,
            "std": std,
            "min": series.min(),
            "q25": q[0.25],
            "median": q[0.5],
            "q75": q[0.75],
            "max": series.max(),
            "skew": series.skew(),
            "kurtosis": series.kurt(),
            "cv": std / mean if mean else float("nan"),
        },
        name=series.name,
        dtype=object,
    )