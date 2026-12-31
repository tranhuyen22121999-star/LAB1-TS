"""
loader.py - Tải và chuẩn bị dữ liệu chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1, bước 1)
====================================================================================
Đề bài yêu cầu "Tải và xem trước dữ liệu (head, info, plot)". Module này lo phần tải:
1. Đọc file AirPassengers.csv (số hành khách hàng không quốc tế theo tháng).
2. Chuyển cột tháng sang kiểu datetime và đặt làm index (DatetimeIndex).
3. Ép tần suất tháng (asfreq("MS")) để các bước sau (ACF/PACF, phân rã STL,
   rolling window) làm việc đúng trên chuỗi đều đặn theo thời gian.
4. Trả về pandas Series để mọi module khác dùng chung một định dạng dữ liệu.
"""
from pathlib import Path
from typing import Union

import pandas as pd

from configs.settings import (
    AIRPASSENGERS_FILE,
    DATE_COLUMN,
    FREQUENCY,
    VALUE_COLUMN,
)

PathLike = Union[str, Path]


def load_series(
    file_path: PathLike = AIRPASSENGERS_FILE,
    date_col: str = DATE_COLUMN,
    value_col: str = VALUE_COLUMN,
    freq: str = FREQUENCY,
) -> pd.Series:
    """Đọc CSV và trả về pandas Series có DatetimeIndex theo tháng.

    Dữ liệu gốc chỉ được đọc, không chỉnh sửa. Tên cột mặc định lấy từ
    configs/settings.py (``date``, ``value``). Nếu CSV dùng tên khác, ví dụ
    ``Month`` và ``#Passengers``, truyền qua ``date_col`` và ``value_col``.
    """
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file dữ liệu: {file_path}")

    df = pd.read_csv(file_path)
    if date_col not in df.columns:
        raise ValueError(
            f"Không tìm thấy cột thời gian '{date_col}'. "
            f"Các cột hiện có: {list(df.columns)}"
        )
    if value_col not in df.columns:
        raise ValueError(
            f"Không tìm thấy cột giá trị '{value_col}'. "
            f"Các cột hiện có: {list(df.columns)}"
        )

    dates = pd.to_datetime(df[date_col], errors="coerce")
    values = pd.to_numeric(df[value_col], errors="coerce")

    if dates.isna().any():
        raise ValueError("Cột thời gian có giá trị không thể chuyển sang datetime.")
    if values.isna().any():
        raise ValueError("Cột dữ liệu có giá trị rỗng hoặc không phải dạng số.")

    series = pd.Series(values.to_numpy(), index=dates, name=value_col)
    series = series.sort_index()

    if series.index.has_duplicates:
        raise ValueError("Dữ liệu có tháng bị trùng lặp.")

    # Chuẩn hóa index về đầu tháng và gắn tần suất tháng.
    series.index = series.index.to_period("M").to_timestamp(how="start")
    series = series.asfreq(freq)
    series.index.name = date_col
    return series