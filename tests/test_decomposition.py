"""
test_decomposition.py - Kiểm thử phân rã chuỗi (src/analysis/decomposition.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 3)
====================================================================================
Các nhóm kiểm thử:
1. Cấu trúc kết quả: 4 thành phần Observed, Trend, Seasonal, Residual, đúng độ dài chuỗi.
2. Tính chất additive: Observed = Trend + Seasonal + Residual.
3. Mùa vụ có chu kỳ 12: thành phần Seasonal lặp lại sau mỗi 12 tháng (classical).
4. Độ mạnh xu hướng/mùa vụ nằm trong [0, 1] và cao với chuỗi giả lập có cấu trúc rõ.
5. Phương pháp không hợp lệ phải báo lỗi; hàm vẽ trả về Figure 4 biểu đồ.
"""



import numpy as np
import pandas as pd
import pytest

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.analysis.decomposition import (
    COMPONENTS, classical_decompose, decompose, decomposition_strength,
    plot_components, residual_series, seasonal_factors, seasonal_strength,
    stl_decompose, trend_strength,
)

N_YEARS, PERIOD = 10, 12
TRUE_FACTORS = np.array([.9, .88, 1.0, .98, .97, 1.1, 1.25, 1.24, 1.06, .93, .8, .89])


@pytest.fixture
def mult_series():
    """Trend tăng × mùa vụ cố định × nhiễu nhỏ: chuỗi giống AirPassengers."""
    rng = np.random.default_rng(0)
    n = N_YEARS * PERIOD
    idx = pd.date_range("2000-01", periods=n, freq="MS")
    trend = np.linspace(100, 500, n)
    season = np.tile(TRUE_FACTORS / TRUE_FACTORS.mean(), N_YEARS)
    noise = np.exp(rng.normal(0, .01, n))
    return pd.Series(trend * season * noise, index=idx, name="y")


@pytest.fixture
def noise_series():
    rng = np.random.default_rng(1)
    idx = pd.date_range("2000-01", periods=120, freq="MS")
    return pd.Series(100 + rng.normal(0, 1, 120), index=idx)


# ---------------------------------------------------------------- cấu trúc kết quả
@pytest.mark.parametrize("method", ["stl", "classical"])
@pytest.mark.parametrize("model", ["additive", "multiplicative"])
def test_output_shape(mult_series, method, model):
    df = decompose(mult_series, method=method, model=model)
    assert list(df.columns) == COMPONENTS
    assert df.index.equals(mult_series.index)
    assert df.attrs["model"] == model
    pd.testing.assert_series_equal(df["observed"], mult_series, check_names=False)


def test_stl_has_no_edge_nan(mult_series):
    assert not stl_decompose(mult_series).isna().any().any()


def test_classical_edge_effect(mult_series):
    df = classical_decompose(mult_series)
    assert df["trend"].isna().sum() == PERIOD   # 6 điểm mỗi đầu
    assert df["trend"].iloc[PERIOD // 2:-PERIOD // 2].notna().all()


# ---------------------------------------------------------------- tính đúng
@pytest.mark.parametrize("method", ["stl", "classical"])
def test_multiplicative_reconstruction(mult_series, method):
    df = decompose(mult_series, method=method, model="multiplicative").dropna()
    np.testing.assert_allclose(df.trend * df.seasonal * df.resid, df.observed, rtol=1e-8)


@pytest.mark.parametrize("method", ["stl", "classical"])
def test_additive_reconstruction(mult_series, method):
    df = decompose(mult_series, method=method, model="additive").dropna()
    np.testing.assert_allclose(df.trend + df.seasonal + df.resid, df.observed, rtol=1e-8)


@pytest.mark.parametrize("method", ["stl", "classical"])
def test_recovers_seasonal_factors(mult_series, method):
    df = decompose(mult_series, method=method, model="multiplicative")
    f = seasonal_factors(df)
    assert list(f.index) == list(range(1, 13))
    np.testing.assert_allclose(f.values, TRUE_FACTORS / TRUE_FACTORS.mean(), atol=.02)
    assert f.idxmax() == 7 and f.idxmin() == 11


def test_strengths_high_for_structured_series(mult_series):
    df = stl_decompose(mult_series)
    assert trend_strength(df) > .95
    assert seasonal_strength(df) > .9


def test_strengths_low_for_noise(noise_series):
    df = stl_decompose(noise_series, model="additive")
    assert 0 <= seasonal_strength(df) < .5
    assert 0 <= trend_strength(df) < .5


def test_residual_series_is_additive_scale(mult_series):
    r = residual_series(stl_decompose(mult_series))
    assert abs(r.mean()) < .01            # log(resid) quanh 0, không phải quanh 1
    assert r.notna().all()
    assert len(residual_series(classical_decompose(mult_series))) == len(mult_series) - PERIOD


def test_decomposition_strength_table(mult_series):
    t = decomposition_strength(mult_series)
    assert len(t) == 4
    assert {"method", "model", "trend_strength", "seasonal_strength", "resid_std"} <= set(t.columns)
    assert t[["trend_strength", "seasonal_strength"]].apply(lambda c: c.between(0, 1)).all().all()


# ---------------------------------------------------------------- đầu vào sai
def test_invalid_model(mult_series):
    with pytest.raises(ValueError):
        stl_decompose(mult_series, model="mult")


def test_invalid_method(mult_series):
    with pytest.raises(ValueError):
        decompose(mult_series, method="x13")


def test_rejects_missing(mult_series):
    s = mult_series.copy()
    s.iloc[5] = np.nan
    with pytest.raises(ValueError):
        stl_decompose(s)


def test_rejects_nonpositive_for_multiplicative(mult_series):
    s = mult_series.copy()
    s.iloc[0] = 0
    with pytest.raises(ValueError):
        classical_decompose(s, model="multiplicative")


def test_rejects_too_short(mult_series):
    with pytest.raises(ValueError):
        stl_decompose(mult_series.iloc[:20])


def test_rejects_non_datetime_index(mult_series):
    with pytest.raises(TypeError):
        stl_decompose(mult_series.reset_index(drop=True))


# ---------------------------------------------------------------- chu kỳ 12 và hàm vẽ
@pytest.mark.parametrize("model", ["additive", "multiplicative"])
def test_classical_seasonal_repeats_every_12(mult_series, model):
    s = classical_decompose(mult_series, model=model)["seasonal"].values
    np.testing.assert_allclose(s[PERIOD:], s[:-PERIOD])


def test_plot_components_returns_4_axes(mult_series):
    fig = plot_components(stl_decompose(mult_series))
    assert isinstance(fig, plt.Figure)
    assert len(fig.axes) == 4
    plt.close(fig)


# ---------------------------------------------------------------- fixture chung (conftest.py)
def _sample_series(request):
    try:
        return request.getfixturevalue("sample_series")
    except pytest.FixtureLookupError:
        pytest.skip("conftest.py chưa có fixture sample_series")


@pytest.mark.parametrize("method", ["stl", "classical"])
def test_sample_series_additive(request, method):
    """Chuỗi giả lập của conftest: trend tuyến tính + mùa vụ 12 + nhiễu nhỏ."""
    y = _sample_series(request)
    df = decompose(y, method=method, model="additive")
    assert list(df.columns) == COMPONENTS and len(df) == len(y)
    d = df.dropna()
    np.testing.assert_allclose(d.trend + d.seasonal + d.resid, d.observed, rtol=1e-8)
    assert 0 <= trend_strength(df) <= 1 and trend_strength(df) > .9
    assert 0 <= seasonal_strength(df) <= 1 and seasonal_strength(df) > .7
