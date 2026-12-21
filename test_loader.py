"""
test_loader.py - Kiểm thử module tải dữ liệu (src/data/loader.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1, bước 1)
====================================================================================
Các nhóm kiểm thử:
1. Index là DatetimeIndex, tần suất tháng (MS) để ACF/STL/rolling hoạt động đúng.
2. Số quan sát đúng, giá trị không bị thay đổi khi đọc.
3. Dữ liệu gốc không có giá trị thiếu.
4. Không phụ thuộc tên cột trong file CSV (ví dụ "#Passengers" hay tên khác).
"""

import pandas as pd
import pytest

from src.data.loader import load_series

# 1. KIỂM TRA INDEX VÀ TẦN SUẤT

def test_index_is_datetime():
    """Index phải là DatetimeIndex."""

    series = load_series()

    assert isinstance(series.index, pd.DatetimeIndex)


def test_index_frequency_is_month_start():
    """Tần suất dữ liệu phải là đầu mỗi tháng (MS)."""

    series = load_series()

    assert series.index.freqstr == "MS"

# 2. KIỂM TRA SỐ QUAN SÁT VÀ GIÁ TRỊ

def test_number_of_observations():
    """AirPassengers phải có 144 quan sát."""

    series = load_series()

    assert len(series) == 144


def test_values_are_preserved():
    """Giá trị hành khách không bị thay đổi khi đọc dữ liệu."""

    series = load_series()

    assert series.iloc[0] == 112
    assert series.iloc[-1] == 432
    assert series.sum() == 40363

# 3. KIỂM TRA GIÁ TRỊ THIẾU

def test_original_data_has_no_missing_values():
    """Dữ liệu gốc không có giá trị thiếu."""

    series = load_series()

    assert series.isna().sum() == 0

# 4. KIỂM TRA KHÔNG PHỤ THUỘC TÊN CỘT CSV


@pytest.mark.parametrize(
    "date_col, value_col",
    [
        ("Month", "#Passengers"),
        ("Date", "Passengers"),
        ("Time", "Value"),
        ("month", "passengers"),
    ],
)
def test_loader_supports_different_column_names(
    tmp_path,
    date_col,
    value_col,
):
    """Loader phải đọc được CSV với tên cột khác nhau."""

    # Tạo dữ liệu CSV mẫu
    df = pd.DataFrame({
        date_col: [
            "1949-01-01",
            "1949-02-01",
            "1949-03-01",
        ],
        value_col: [112, 118, 132],
    })

    file_path = tmp_path / "test_data.csv"
    df.to_csv(file_path, index=False)

    # Nạp dữ liệu bằng tên cột tương ứng
    series = load_series(
        file_path=file_path,
        date_col=date_col,
        value_col=value_col,
    )

    assert isinstance(series, pd.Series)
    assert isinstance(series.index, pd.DatetimeIndex)
    assert len(series) == 3
    assert series.iloc[0] == 112
    assert series.iloc[-1] == 132
    assert series.index.freqstr == "MS"
