"""
decomposition.py - Phân rã chuỗi thời gian (Decomposition)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 3)
====================================================================================
Đề bài yêu cầu chọn chuỗi theo tháng/quý, phân rã và vẽ 4 thành phần:
1. Hai phương pháp hỗ trợ:
   - STL (Seasonal-Trend decomposition using Loess): linh hoạt, bền với outlier.
   - Classical decomposition (additive/multiplicative): đơn giản, dễ diễn giải.
2. Bốn thành phần: Observed, Trend, Seasonal, Residual (additive: Observed = T + S + R;
   multiplicative: Observed = T × S × R).
3. Các câu hỏi cần mô tả:
   - Xu hướng tăng/giảm? (nhìn thành phần Trend, đo bằng trend_strength)
   - Mùa vụ mạnh hay yếu? (nhìn Seasonal, đo bằng seasonal_strength)
   - Residual có giống white noise không? (kiểm tra ACF/Ljung-Box của Residual)

Người phụ trách: Trung Hiếu (T2.4).

Quy ước dữ liệu trả về
----------------------
Mọi hàm phân rã trả về DataFrame cùng index với chuỗi đầu vào, gồm 4 cột
``observed``, ``trend``, ``seasonal``, ``resid``. Với dạng nhân, seasonal và resid
là hệ số dao động quanh 1. ``df.attrs["model"]`` và ``df.attrs["method"]`` ghi lại
cách phân rã để các hàm phía sau tự xử lý đúng dạng cộng hay nhân.

Hàm chính:
- stl_decompose, classical_decompose, decompose(method="stl"|"classical")
- trend_strength, seasonal_strength, seasonal_factors
- residual_series: residual trên thang cộng, đầu vào cho white_noise.ljung_box
- decomposition_strength: bảng so sánh 4 tổ hợp phương pháp × dạng
- plot_components: vẽ 4 thành phần, trả về Figure
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL, seasonal_decompose

try:
    from configs.settings import PERIOD
except ImportError:          # settings.py chưa điền
    PERIOD = 12
MODELS = ("additive", "multiplicative")
COMPONENTS = ["observed", "trend", "seasonal", "resid"]


# ---------------------------------------------------------------- kiểm tra đầu vào
def _validate(series: pd.Series, period: int, model: str) -> pd.Series:
    if model not in MODELS:
        raise ValueError(f"model phải là một trong {MODELS}, nhận được {model!r}")
    if not isinstance(series, pd.Series):
        raise TypeError("series phải là pandas.Series")
    if not isinstance(series.index, pd.DatetimeIndex):
        raise TypeError("series phải có DatetimeIndex (dùng load_series())")
    if series.isna().any():
        raise ValueError("series còn giá trị thiếu, hãy xử lý missing trước khi phân rã")
    if period < 2 or len(series) < 2 * period:
        raise ValueError(f"cần ít nhất 2 chu kỳ ({2 * period} điểm) để phân rã")
    if model == "multiplicative" and (series <= 0).any():
        raise ValueError("phân rã nhân cần mọi giá trị > 0")
    return series.astype(float)


def _to_frame(series, trend, seasonal, resid, model, method) -> pd.DataFrame:
    df = pd.DataFrame(
        {"observed": series, "trend": trend, "seasonal": seasonal, "resid": resid},
        index=series.index,
    )
    df.attrs.update(model=model, method=method)
    return df


# ---------------------------------------------------------------- phân rã
def stl_decompose(series: pd.Series, period: int = PERIOD,
                  model: str = "multiplicative", robust: bool = True) -> pd.DataFrame:
    """Phân rã STL.

    STL chỉ hỗ trợ dạng cộng, nên với model="multiplicative" ta chạy STL trên
    log(series) rồi lấy mũ: log Y = T + S + R  <=>  Y = e^T × e^S × e^R.
    Không có NaN ở hai đầu chuỗi.
    """
    series = _validate(series, period, model)
    x = np.log(series) if model == "multiplicative" else series
    res = STL(x, period=period, robust=robust).fit()
    parts = [res.trend, res.seasonal, res.resid]
    if model == "multiplicative":
        parts = [np.exp(p) for p in parts]
    return _to_frame(series, *parts, model=model, method="STL")


def classical_decompose(series: pd.Series, period: int = PERIOD,
                        model: str = "multiplicative") -> pd.DataFrame:
    """Phân rã cổ điển (moving average).

    Trend và resid bị thiếu period/2 điểm ở mỗi đầu (edge effect), đây là đặc
    điểm của phương pháp, không phải lỗi.
    """
    series = _validate(series, period, model)
    res = seasonal_decompose(series, model=model, period=period)
    return _to_frame(series, res.trend, res.seasonal, res.resid,
                     model=model, method="Classical")


def decompose(series: pd.Series, method: str = "stl", **kwargs) -> pd.DataFrame:
    """Điểm vào chung cho main.py: method = "stl" hoặc "classical"."""
    methods = {"stl": stl_decompose, "classical": classical_decompose}
    if method.lower() not in methods:
        raise ValueError(f"method phải là một trong {tuple(methods)}")
    return methods[method.lower()](series, **kwargs)


# ---------------------------------------------------------------- độ mạnh thành phần
def _additive_parts(df: pd.DataFrame) -> pd.DataFrame:
    """Đưa các thành phần về thang cộng (log nếu là phân rã nhân), bỏ NaN ở biên."""
    parts = df[["trend", "seasonal", "resid"]].dropna()
    return np.log(parts) if df.attrs.get("model") == "multiplicative" else parts


def trend_strength(df: pd.DataFrame) -> float:
    """F_T = max(0, 1 − Var(R) / Var(T + R)), theo Hyndman & Athanasopoulos.

    0 = không có xu hướng, càng gần 1 xu hướng càng mạnh.
    """
    p = _additive_parts(df)
    return float(max(0.0, 1 - p["resid"].var() / (p["trend"] + p["resid"]).var()))


def seasonal_strength(df: pd.DataFrame) -> float:
    """F_S = max(0, 1 − Var(R) / Var(S + R)). Trên 0,64 thường coi là mùa vụ mạnh."""
    p = _additive_parts(df)
    return float(max(0.0, 1 - p["resid"].var() / (p["seasonal"] + p["resid"]).var()))


def seasonal_factors(df: pd.DataFrame) -> pd.Series:
    """Hệ số mùa vụ trung bình theo tháng (index 1..12)."""
    s = df["seasonal"].dropna()
    return s.groupby(s.index.month).mean().rename_axis("month")


def residual_series(df: pd.DataFrame) -> pd.Series:
    """Residual trên thang cộng, bỏ NaN: đầu vào cho hàm kiểm định White Noise.

    Với phân rã nhân, trả về log(resid) để residual dao động quanh 0.
    """
    return _additive_parts(df)["resid"].rename("resid")


def decomposition_strength(series: pd.Series, period: int = PERIOD) -> pd.DataFrame:
    """Bảng so sánh các cách phân rã (bàn giao cho báo cáo mục 4).

    Mỗi hàng là một tổ hợp phương pháp × dạng phân rã.
    """
    rows = []
    for method in ("stl", "classical"):
        for model in MODELS:
            df = decompose(series, method=method, period=period, model=model)
            rows.append({
                "method": df.attrs["method"],
                "model": model,
                "trend_strength": trend_strength(df),
                "seasonal_strength": seasonal_strength(df),
                "resid_std": residual_series(df).std(),
            })
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- vẽ
def plot_components(df: pd.DataFrame, title: str | None = None,
                    unit: str = "nghìn người", color: str = "#257de0"):
    """Vẽ 4 thành phần Observed, Trend, Seasonal, Residual. Trả về Figure."""
    mult = df.attrs.get("model") == "multiplicative"
    base = 1.0 if mult else 0.0
    labels = {
        "observed": f"Observed ({unit})",
        "trend": f"Trend ({unit})",
        "seasonal": "Seasonal" + (" (hệ số nhân)" if mult else f" ({unit})"),
        "resid": "Residual" + (" (hệ số nhân)" if mult else f" ({unit})"),
    }
    fig, axes = plt.subplots(4, 1, figsize=(9, 8), sharex=True, constrained_layout=True)
    for ax, col in zip(axes, COMPONENTS):
        ax.plot(df.index, df[col], color=color, lw=1.6)
        ax.set_title(labels[col], loc="left", fontsize=10, fontweight="bold")
        ax.grid(color="#e7e7e7", lw=.7)
        ax.spines[["top", "right"]].set_visible(False)
        if col in ("seasonal", "resid"):
            ax.axhline(base, color="#666666", lw=.8)
    fig.suptitle(title or f"{df.attrs.get('method', '')} – phân rã "
                 f"{'nhân' if mult else 'cộng'}", x=0.01, ha="left", fontweight="bold")
    return fig
