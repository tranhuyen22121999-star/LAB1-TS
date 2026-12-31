"""
test_white_noise.py - Kiểm thử white noise (src/analysis/white_noise.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 2)
====================================================================================
Các nhóm kiểm thử:
1. Sinh dữ liệu: đúng 1000 điểm, tái lập được theo seed, seed khác cho kết quả khác.
2. Tính chất thống kê: trung bình gần 0, độ lệch chuẩn gần 1.
3. Ngưỡng tin cậy 95%: white noise chỉ có tỷ lệ nhỏ lag vượt ngưỡng (khoảng 5%),
   còn chuỗi có xu hướng/mùa vụ thì vượt ngưỡng rất nhiều.
4. Ljung-Box: white noise không bị bác bỏ (p-value lớn), chuỗi có cấu trúc bị bác bỏ.
"""

import matplotlib
import numpy as np
import pandas as pd
import pytest
from matplotlib import pyplot as plt

from src.analysis.white_noise import (
    fraction_outside_ci,
    generate_white_noise,
    ljung_box,
    plot_acf_compare,
    white_noise_summary,
)

matplotlib.use("Agg")


def test_generate_size_and_reproducible(white_noise_series):
    noise = generate_white_noise()
    assert len(noise) == 1000
    pd.testing.assert_series_equal(noise, white_noise_series)
    pd.testing.assert_series_equal(noise, generate_white_noise())
    assert not noise.equals(generate_white_noise(seed=7))


def test_generate_mean_and_std():
    noise = generate_white_noise()
    assert abs(noise.mean()) < 0.1
    assert noise.std() == pytest.approx(1.0, abs=0.1)


@pytest.mark.parametrize("kwargs", [{"n": 0}, {"std": 0}])
def test_generate_invalid(kwargs):
    with pytest.raises(ValueError):
        generate_white_noise(**kwargs)


def test_fraction_small_for_noise_large_for_air(white_noise_series, air_passengers):
    assert fraction_outside_ci(white_noise_series) <= 0.1
    assert fraction_outside_ci(air_passengers) > 0.5


def test_fraction_matches_hand_calculation():
    # x = 1..10: r1 = 0.7 > 1.96/sqrt(10) = 0.62; r2 = 0.412 < 0.62
    series = pd.Series(np.arange(1.0, 11.0))
    assert fraction_outside_ci(series, nlags=2) == pytest.approx(0.5)


def test_ljung_box_matches_hand_calculation():
    # Q(1) = n(n+2) r1^2 / (n-1) = 10 * 12 * 0.49 / 9
    result = ljung_box(pd.Series(np.arange(1.0, 11.0)), lags=[1])
    assert result.loc[1, "lb_stat"] == pytest.approx(10 * 12 * 0.49 / 9)


def test_ljung_box_noise_vs_structured(white_noise_series, sample_series):
    assert (ljung_box(white_noise_series)["lb_pvalue"] > 0.05).all()
    assert (ljung_box(sample_series)["lb_pvalue"] < 0.05).all()


def test_ljung_box_columns_and_index(white_noise_series):
    result = ljung_box(white_noise_series, lags=[12, 24])
    assert list(result.columns) == ["lb_stat", "lb_pvalue"]
    assert list(result.index) == [12, 24]


@pytest.mark.parametrize("bad", [
    pd.Series([1.0, np.nan] * 40),
    pd.Series([1.0, 2.0, 3.0]),
    pd.Series(np.ones(100)),
])
def test_rejects_bad_series(bad):
    with pytest.raises(ValueError):
        fraction_outside_ci(bad)


def test_rejects_non_series():
    with pytest.raises(TypeError):
        ljung_box(np.arange(100.0))


def test_summary_table(white_noise_series, air_passengers):
    table = white_noise_summary({"wn": white_noise_series, "air": air_passengers})
    assert list(table["series"]) == ["wn", "air"]
    assert list(table["reject_h0"]) == [False, True]


def test_plot_returns_two_panels(white_noise_series, air_passengers):
    fig = plot_acf_compare(white_noise_series, air_passengers)
    assert len(fig.axes) == 2
    plt.close(fig)
