"""
white_noise.py - Kiểm tra White Noise
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 2)
====================================================================================
Đề bài yêu cầu sinh white noise, kiểm tra bằng ACF và so sánh với AirPassengers:
1. White noise là chuỗi các giá trị ngẫu nhiên độc lập, cùng phân phối (kỳ vọng 0,
   phương sai không đổi), không có tự tương quan -> không thể dự báo từ quá khứ.
2. generate_white_noise: sinh 1000 điểm bằng NumPy (phân phối chuẩn, có seed để tái lập).
3. fraction_outside_ci: đếm tỷ lệ các lag nằm ngoài ngưỡng tin cậy 95% (+-1.96/sqrt(n)).
   White noise thật chỉ có khoảng 5% lag vượt ngưỡng do ngẫu nhiên.
4. ljung_box: kiểm định Ljung-Box (H0: chuỗi là white noise; p-value < 0.05 thì bác bỏ H0).
5. plot_acf_compare: đặt ACF của white noise cạnh ACF của AirPassengers để viết
   5 dòng mô tả sự khác nhau.
"""

from __future__ import annotations

from collections.abc import Sequence
from statistics import NormalDist

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from statsmodels.graphics.tsaplots import plot_acf
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import acf

from configs.settings import ALPHA, N_LAGS, PERIOD, SEED, WN_SIZE

DEFAULT_LAGS = (PERIOD, 2 * PERIOD, N_LAGS)


def _validate(series: pd.Series, max_lag: int) -> None:
    """Báo lỗi nếu chuỗi sai kiểu, thiếu giá trị, quá ngắn hoặc là hằng số."""
    if not isinstance(series, pd.Series):
        raise TypeError("series phải là pandas.Series")
    if series.isna().any():
        raise ValueError("series còn giá trị thiếu, hãy xử lý missing trước")
    if max_lag < 1 or len(series) <= max_lag:
        raise ValueError(f"lag phải từ 1 đến {len(series) - 1}, nhận được {max_lag}")
    if series.nunique() < 2:
        raise ValueError("series là hằng số, không tính được tự tương quan")


def generate_white_noise(n: int = WN_SIZE, seed: int = SEED, std: float = 1.0) -> pd.Series:
    """Sinh white noise Gauss: n điểm, trung bình 0, độ lệch chuẩn std."""
    if n < 1 or std <= 0:
        raise ValueError("cần n >= 1 và std > 0")
    rng = np.random.default_rng(seed)
    return pd.Series(rng.normal(0.0, std, n), name="white_noise")


def fraction_outside_ci(series: pd.Series, nlags: int = N_LAGS, alpha: float = ALPHA) -> float:
    """Tỷ lệ lag 1..nlags có |ACF| vượt ngưỡng z/sqrt(n) (bỏ qua lag 0)."""
    _validate(series, nlags)
    bound = NormalDist().inv_cdf(1 - alpha / 2) / np.sqrt(len(series))
    values = acf(series, nlags=nlags, fft=False)[1:]
    return float(np.mean(np.abs(values) > bound))


def ljung_box(series: pd.Series, lags: Sequence[int] = DEFAULT_LAGS) -> pd.DataFrame:
    """Kiểm định Ljung-Box. Index là lag, cột lb_stat và lb_pvalue.

    H0: không có tự tương quan đến lag đang xét. p-value < ALPHA thì bác bỏ H0.
    """
    lags = list(lags)
    if not lags or min(lags) < 1:
        raise ValueError("lags phải là danh sách số nguyên dương")
    _validate(series, max(lags))
    return acorr_ljungbox(series, lags=lags)


def white_noise_summary(
    series_map: dict[str, pd.Series], nlags: int = N_LAGS, alpha: float = ALPHA
) -> pd.DataFrame:
    """Bảng tóm tắt cho báo cáo, mỗi hàng là một chuỗi, Ljung-Box tại lag nlags."""
    rows = []
    for name, series in series_map.items():
        fraction = fraction_outside_ci(series, nlags, alpha)
        test = ljung_box(series, lags=[nlags]).iloc[0]
        rows.append({
            "series": name,
            "n_obs": len(series),
            "nlags": nlags,
            "fraction_outside_ci": fraction,
            "lb_stat": test["lb_stat"],
            "lb_pvalue": test["lb_pvalue"],
            "reject_h0": bool(test["lb_pvalue"] < alpha),
        })
    return pd.DataFrame(rows)


def plot_acf_compare(
    white_noise: pd.Series,
    series: pd.Series,
    nlags: int = N_LAGS,
    alpha: float = ALPHA,
) -> Figure:
    """Vẽ ACF của white noise và của AirPassengers cạnh nhau, cùng thang trục tung."""
    _validate(white_noise, nlags)
    _validate(series, nlags)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
    panels = ((white_noise, "ACF - White noise"), (series, "ACF - AirPassengers"))
    for ax, (data, title) in zip(axes, panels):
        # bartlett_confint=False: dải tin cậy đúng bằng ngưỡng của fraction_outside_ci
        plot_acf(data, lags=nlags, alpha=alpha, ax=ax, bartlett_confint=False)
        ax.set_title(title)
        ax.set_xlabel("Lag")
    axes[0].set_ylabel("Hệ số tự tương quan")
    fig.tight_layout()
    return fig
