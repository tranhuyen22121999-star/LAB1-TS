"""
test_preprocessing.py - Kiểm thử tiền xử lý dữ liệu
(src/preprocessing/missing_values.py và src/preprocessing/outliers.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4)
====================================================================================
Các nhóm kiểm thử:
1. Tạo missing: đúng tỷ lệ NaN, không sửa chuỗi gốc, tái lập theo seed, giữ nguyên điểm đầu.
2. Xử lý missing: Forward-fill và Interpolation đều loại hết NaN, giữ nguyên giá trị đã có.
3. Chất lượng xử lý: với chuỗi có xu hướng, Interpolation sai số nhỏ hơn Forward-fill.
4. Phát hiện outliers (Z-score, IQR, Rolling): bắt được điểm bất thường chèn thêm,
   kết quả là Series boolean cùng index, và chuỗi sạch không bị báo nhầm (Z-score, IQR).
"""
import numpy as np
import pandas as pd
import pytest

from src.preprocessing.missing_values import (
feat/task_1
    count_missing,

 main
    fill_ffill,
    fill_interpolate,
    inject_missing,
)
from src.preprocessing.outliers import (
    detect_iqr,
    detect_rolling,
    detect_zscore,
)


@pytest.fixture
def clean_trend_series() -> pd.Series:
    """Chuỗi có xu hướng tuyến tính sạch, có DatetimeIndex theo tháng."""
    idx = pd.date_range(start="2020-01-01", periods=50, freq="MS")
    values = np.linspace(100.0, 200.0, 50)
    return pd.Series(values, index=idx, dtype=float)


@pytest.fixture
def series_with_outlier(clean_trend_series: pd.Series) -> pd.Series:
    """Chuỗi sạch được chèn thêm 1 điểm bất thường rõ rệt ở giữa."""
    s = clean_trend_series.copy()
    s.iloc[25] = 1000.0
    return s


# ==============================================================================
# 1. Nhóm kiểm thử tạo missing (inject_missing)
# ==============================================================================
def test_inject_missing_ratio_and_immutability(clean_trend_series: pd.Series):
    original = clean_trend_series.copy()
    frac = 0.1
    s_na = inject_missing(clean_trend_series, frac=frac, seed=42)

    assert clean_trend_series.equals(original)
    expected_n = int(round(len(clean_trend_series) * frac))
    assert abs(s_na.isna().sum() - expected_n) <= 1


def test_inject_missing_reproducible_by_seed(clean_trend_series: pd.Series):
    s_na_1 = inject_missing(clean_trend_series, frac=0.1, seed=42)
    s_na_2 = inject_missing(clean_trend_series, frac=0.1, seed=42)

    pd.testing.assert_series_equal(s_na_1, s_na_2)


def test_inject_missing_keeps_first_point(clean_trend_series: pd.Series):
    s_na = inject_missing(clean_trend_series, frac=0.2, seed=42)

    assert pd.notna(s_na.iloc[0])


# ==============================================================================
# 2. Nhóm kiểm thử xử lý missing (Forward-fill và Interpolation)
# ==============================================================================
def test_fill_methods_remove_all_nans_and_keep_existing(
    clean_trend_series: pd.Series,
):
    s_na = clean_trend_series.copy()
    s_na.iloc[[5, 10, 20]] = np.nan
    valid_mask = s_na.notna()

    s_ffill = fill_ffill(s_na)
    s_interp = fill_interpolate(s_na)

    assert s_ffill.isna().sum() == 0
    assert s_interp.isna().sum() == 0

    # Giữ nguyên các giá trị đã có
    pd.testing.assert_series_equal(s_ffill[valid_mask], s_na[valid_mask])
    pd.testing.assert_series_equal(s_interp[valid_mask], s_na[valid_mask])


# ==============================================================================
# 3. Nhóm kiểm thử chất lượng xử lý
# ==============================================================================
def test_interpolation_better_than_ffill_on_trend(clean_trend_series: pd.Series):
    s_na = clean_trend_series.copy()
    missing_idx = [5, 10, 15, 25, 35]
    s_na.iloc[missing_idx] = np.nan

    s_ffill = fill_ffill(s_na)
    s_interp = fill_interpolate(s_na)

    mae_ffill = (s_ffill - clean_trend_series).abs().mean()
    mae_interp = (s_interp - clean_trend_series).abs().mean()

    assert mae_interp < mae_ffill


# ==============================================================================
# 4. Nhóm kiểm thử phát hiện outliers (Z-score, IQR, Rolling)
# ==============================================================================
@pytest.mark.parametrize(
    "func,kwargs",
    [
        (detect_zscore, {"threshold": 3.0}),
        (detect_iqr, {"factor": 1.5}),
        (detect_rolling, {"window": 12, "k": 2.0}),
    ],
)
def test_outlier_detectors_flag_injected_outlier(
    series_with_outlier: pd.Series, func, kwargs
):
    result = func(series_with_outlier, **kwargs)

    assert isinstance(result, pd.Series)
    assert result.dtype == bool
    assert result.index.equals(series_with_outlier.index)
    # Bắt đúng điểm bất thường đã chèn ở index 25
    assert bool(result.iloc[25]) is True


def test_clean_series_no_false_positives_zscore_iqr(clean_trend_series: pd.Series):
    res_z = detect_zscore(clean_trend_series, threshold=3.0)
    res_iqr = detect_iqr(clean_trend_series, factor=1.5)

    assert res_z.sum() == 0
 feat/task_1
    assert res_iqr.sum() == 0


def test_count_missing(clean_trend_series: pd.Series):
    s_na = clean_trend_series.copy()
    s_na.iloc[[3, 7]] = np.nan

    assert count_missing(clean_trend_series) == 0
    assert count_missing(s_na) == 2

    assert res_iqr.sum() == 0
main
