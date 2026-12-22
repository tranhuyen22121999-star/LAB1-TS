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


def describe_series(series: pd.Series) -> pd.Series:
    """Thống kê mô tả của chuỗi (không làm thay đổi chuỗi đầu vào)."""
    if series.empty:
        raise ValueError("Chuỗi rỗng, không thể mô tả.")

    freq = None
    if isinstance(series.index, pd.DatetimeIndex):
        freq = series.index.freqstr
        if freq is None and len(series) >= 3:
            freq = pd.infer_freq(series.index)

    mean, std = series.mean(), series.std()
    return pd.Series(
        {
            "n_obs": len(series),
            "count": int(series.count()),
            "n_missing": int(series.isna().sum()),
            "start": series.index.min(),
            "end": series.index.max(),
            "freq": freq,
            "mean": mean,
            "std": std,
            "min": series.min(),
            "q25": series.quantile(0.25),
            "median": series.median(),
            "q75": series.quantile(0.75),
            "max": series.max(),
            "skew": series.skew(),
            "kurtosis": series.kurt(),
            "cv": std / mean if mean != 0 else float("nan"),
        },
        name=series.name,
        dtype=object,
    )


def preview(series: pd.Series, n: int = 5) -> pd.Series:
    """Trả về bản sao n dòng đầu (tương đương head())."""
    return series.head(n).copy()


def get_info(series: pd.Series) -> str:
    """Trả về nội dung info() của chuỗi dưới dạng text."""
    buffer = io.StringIO()
    series.info(buf=buffer)
    return buffer.getvalue()
