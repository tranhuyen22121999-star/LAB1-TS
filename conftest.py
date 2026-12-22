"""
conftest.py - Fixture dùng chung cho toàn bộ bộ test
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Time Series)
====================================================================================
Các test không phụ thuộc vào đường dẫn file trên máy, nên dùng dữ liệu tự sinh:
1. sample_series: chuỗi giả lập 144 tháng (1949-01 đến 1960-12), cùng độ dài và tần suất
   với AirPassengers, gồm xu hướng tăng tuyến tính + mùa vụ chu kỳ 12 + nhiễu nhỏ.
   Nhờ cấu trúc đã biết trước, ta kiểm tra được kết quả mong đợi của ACF, phân rã, outlier.
2. Dùng seed cố định để kết quả test luôn tái lập.
"""
import numpy as np
import pandas as pd
import pytest

from configs.settings import SEED


@pytest.fixture
def sample_series() -> pd.Series:
    """144 tháng (1949-01 -> 1960-12): xu hướng tuyến tính + mùa vụ chu kỳ 12 + nhiễu nhỏ."""
    rng = np.random.default_rng(SEED)
    idx = pd.date_range("1949-01-01", periods=144, freq="MS", name="date")
    t = np.arange(144)
    values = 100 + 2.0 * t + 20 * np.sin(2 * np.pi * t / 12) + rng.normal(0, 1, 144)
    return pd.Series(values, index=idx, name="value")


@pytest.fixture
def series_with_nan(sample_series) -> pd.Series:
    """Bản sao của sample_series có NaN tại vị trí 5, 6, 20 (chuỗi gốc không đổi)."""
    s = sample_series.copy()
    s.iloc[[5, 6, 20]] = np.nan
    return s


@pytest.fixture
def white_noise_series() -> pd.Series:
    """White noise 1000 điểm, seed cố định."""
    rng = np.random.default_rng(SEED)
    return pd.Series(rng.normal(size=1000), name="white_noise")


@pytest.fixture
def csv_path(tmp_path, sample_series):
    """CSV tạm cùng định dạng file gốc (cột date, value)."""
    path = tmp_path / "sample.csv"
    sample_series.rename_axis("date").reset_index().to_csv(path, index=False)
    return path


@pytest.fixture(scope="session")
def air_passengers() -> pd.Series:
    """AirPassengers thật nạp từ data/raw (chỉ đọc)."""
    from src.data.loader import load_series

    return load_series()
