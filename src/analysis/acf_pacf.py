"""ACF and PACF analysis for AirPassengers."""

import pandas as pd
from matplotlib.figure import Figure
from matplotlib import pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.stattools import acf, pacf


def compute_acf_pacf(
    series: pd.Series, nlags: int = 40
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute ACF/PACF values through nlags inclusive."""
    clean = series.dropna()
    nlags = min(nlags, len(clean) - 1)
    acf_values = acf(clean, nlags=nlags, fft=False)
    pacf_values = pacf(clean, nlags=nlags, method="ywm")
    acf_df = pd.DataFrame({"lag": range(nlags + 1), "acf": acf_values})
    pacf_df = pd.DataFrame({"lag": range(nlags + 1), "pacf": pacf_values})
    return acf_df, pacf_df


def top_lags(
    acf_df: pd.DataFrame,
    pacf_df: pd.DataFrame | int | None = None,
    k: int = 5,
):
    """Return the k strongest non-zero lags by absolute ACF and PACF."""
    if isinstance(pacf_df, int):
        k = pacf_df
        pacf_df = None
    if pacf_df is None:
        result = acf_df.loc[acf_df["lag"] != 0].copy()
        result["abs_value"] = result["acf"].abs()
        return result.nlargest(k, "abs_value")[["lag", "acf"]]

    acf_result = acf_df.loc[acf_df["lag"] != 0].copy()
    acf_result["abs_value"] = acf_result["acf"].abs()
    acf_result = acf_result.nlargest(k, "abs_value")

    pacf_result = pacf_df.loc[pacf_df["lag"] != 0].copy()
    pacf_result["abs_value"] = pacf_result["pacf"].abs()
    pacf_result = pacf_result.nlargest(k, "abs_value")

    return {
        "acf": acf_result[["lag", "acf"]],
        "pacf": pacf_result[["lag", "pacf"]],
    }


def plot_acf_pacf(series: pd.Series, nlags: int = 40) -> Figure:
    """Plot ACF and PACF in separate side-by-side panels."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    plot_acf(series.dropna(), lags=nlags, ax=axes[0])
    plot_pacf(series.dropna(), lags=nlags, ax=axes[1], method="ywm")
    axes[0].set_title("ACF")
    axes[1].set_title("PACF")
    fig.tight_layout()
    return fig
