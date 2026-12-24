"""
Tests for src/analysis/acf_pacf.py.
"""
import numpy as np
import pandas as pd
import pytest
from matplotlib.figure import Figure

from src.analysis.acf_pacf import compute_acf_pacf, plot_acf_pacf, top_lags


@pytest.fixture
def structured_series() -> pd.Series:
    index = pd.date_range("1949-01-01", periods=144, freq="MS")
    trend = np.linspace(100.0, 220.0, 144)
    seasonal = 20.0 * np.sin(2 * np.pi * np.arange(144) / 12)
    noise = np.random.default_rng(42).normal(0.0, 1.0, 144)
    return pd.Series(trend + seasonal + noise, index=index)


def test_acf_pacf_size_and_lag_zero(structured_series: pd.Series) -> None:
    acf_df, pacf_df = compute_acf_pacf(structured_series, nlags=40)
    assert len(acf_df) == 41
    assert len(pacf_df) == 41
    assert acf_df.loc[acf_df["lag"] == 0, "acf"].iloc[0] == pytest.approx(1.0)
    assert pacf_df.loc[pacf_df["lag"] == 0, "pacf"].iloc[0] == pytest.approx(1.0)


def test_trend_produces_strong_lag_one(structured_series: pd.Series) -> None:
    acf_df, _ = compute_acf_pacf(structured_series, nlags=40)
    assert acf_df.loc[acf_df["lag"] == 1, "acf"].iloc[0] > 0.8


def test_differenced_seasonal_lag(structured_series: pd.Series) -> None:
    index = pd.date_range("2000-01-01", periods=144, freq="MS")
    seasonal = 20.0 * np.sin(2 * np.pi * np.arange(144) / 12)
    acf_df, _ = compute_acf_pacf(pd.Series(seasonal, index=index), nlags=40)
    lag_12 = acf_df.loc[acf_df["lag"] == 12, "acf"].iloc[0]
    lag_6 = acf_df.loc[acf_df["lag"] == 6, "acf"].iloc[0]
    assert lag_12 > lag_6


def test_top_lags_excludes_zero(structured_series: pd.Series) -> None:
    acf_df, pacf_df = compute_acf_pacf(structured_series, nlags=40)
    top = top_lags(acf_df, pacf_df, k=5)
    assert len(top["acf"]) == 5
    assert len(top["pacf"]) == 5
    assert 0 not in top["acf"]["lag"].values
    assert 0 not in top["pacf"]["lag"].values


def test_plot_returns_figure(structured_series: pd.Series) -> None:
    fig = plot_acf_pacf(structured_series, nlags=40)
    assert isinstance(fig, Figure)
