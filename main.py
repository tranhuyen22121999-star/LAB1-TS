"""
main.py - Entry point điều phối toàn bộ pipeline phân tích chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - AirPassengers)
====================================================================================
Quy trình thực thi gồm 4 giai đoạn, ứng với 6 bài tập của đề:

GIAI ĐOẠN 1: DATA LOADING & EDA (TẢI & KHÁM PHÁ DỮ LIỆU)
  - Bước 1.1: Khởi tạo môi trường, kiểm tra cấu hình và hệ thống thư mục lưu trữ.
  - Bước 1.2: Nạp AirPassengers.csv, chuẩn hóa index datetime tần suất tháng.
  - Bước 1.3: Xem trước dữ liệu (head, info, describe), vẽ chuỗi toàn bộ (Bài 1.1).

GIAI ĐOẠN 2: TIME SERIES ANALYSIS (PHÂN TÍCH CẤU TRÚC CHUỖI)
  - Bước 2.1: Tính và vẽ ACF, PACF đến 40 lags; tìm lag quan trọng nhất (Bài 1).
  - Bước 2.2: Sinh white noise 1000 điểm, kiểm tra ngưỡng tin cậy 95% và Ljung-Box (Bài 2).
  - Bước 2.3: So sánh ACF của white noise với ACF của AirPassengers (Bài 2).
  - Bước 2.4: Phân rã STL thành Observed, Trend, Seasonal, Residual (Bài 3).
  - Bước 2.5: Kiểm tra Residual có giống white noise không (Bài 3).

GIAI ĐOẠN 3: DATA QUALITY (KIỂM TRA & XỬ LÝ CHẤT LƯỢNG DỮ LIỆU)
  - Bước 3.1: Tạo dữ liệu thiếu (NaN) giả lập và kiểm tra bằng isna().sum() (Bài 4).
  - Bước 3.2: Xử lý missing bằng 2 cách: Forward-fill và Interpolation (Bài 4).
  - Bước 3.3: Phát hiện outliers: Rolling mean/std, Z-score, IQR (Bài 4).
  - Bước 3.4: Vẽ so sánh trước và sau khi xử lý; lưu dữ liệu vào data/processed/ (Bài 4).

GIAI ĐOẠN 4: VISUALIZATION & REPORT OUTPUT (TRỰC QUAN HÓA & XUẤT KẾT QUẢ)
  - Bước 4.1: Line chart toàn bộ chuỗi (Bài 5).
  - Bước 4.2: Rolling mean (window=12) và rolling std (Bài 5).
  - Bước 4.3: Seasonal plot theo tháng và heatmap seasonality (month x year) (Bài 5).
  - Bước 4.4: Lưu toàn bộ hình vào results/figures/ và bảng vào results/tables/
              để tổng hợp vào docs/bao_cao.md (Bài 6).
"""

from __future__ import annotations

import matplotlib

# Dùng backend Agg để chạy ổn định từ dòng lệnh, không mở cửa sổ đồ họa
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf

from configs.settings import (
    AIRPASSENGERS_FILE,
    ALPHA,
    FIG_DIR,
    IQR_K,
    MISSING_RATIO,
    N_LAGS,
    PERIOD,
    PROCESSED_DATA_DIR,
    SEED,
    TABLE_DIR,
    WINDOW,
    WN_SIZE,
    Z_THRESHOLD,
    create_project_dirs,
)
from src.analysis.acf_pacf import compute_acf_pacf, plot_acf_pacf, top_lags
from src.analysis.decomposition import (
    classical_decompose,
    decomposition_strength,
    plot_components,
    residual_series,
    seasonal_factors,
    stl_decompose,
)
from src.analysis.eda import describe_series, get_info, preview
from src.analysis.white_noise import (
    generate_white_noise,
    ljung_box,
    plot_acf_compare,
    white_noise_summary,
)
from src.data.loader import load_series
from src.preprocessing.missing_values import (
    count_missing,
    fill_ffill,
    fill_interpolate,
    inject_missing,
)
from src.preprocessing.outliers import detect_iqr, detect_rolling, detect_zscore
from src.visualization.plots import (
    plot_before_after,
    plot_heatmap,
    plot_line,
    plot_rolling,
    plot_seasonal,
    save_fig,
)


def run_stage_1_load_eda() -> tuple[pd.Series, list[str], list[str]]:
    """Giai đoạn 1: Khởi tạo thư mục, nạp dữ liệu và thống kê mô tả (EDA)."""
    print("\n=== GIAI ĐOẠN 1: DATA LOADING & EDA ===")
    saved_figs: list[str] = []
    saved_tables: list[str] = []

    create_project_dirs()
    series = load_series(AIRPASSENGERS_FILE)

    print(
        f"Đã nạp {len(series)} quan sát "
        f"({series.index.min():%Y-%m} -> {series.index.max():%Y-%m}, "
        f"freq={series.index.freqstr}, missing={count_missing(series)})"
    )
    print("\n5 dòng đầu (preview):")
    print(preview(series).to_string())
    print("\nThông tin chuỗi (info):")
    print(get_info(series).strip())

    eda_table = describe_series(series)
    eda_path = TABLE_DIR / "eda_summary.csv"
    eda_table.to_csv(eda_path, header=True)
    saved_tables.append(eda_path.name)
    print(f"\nĐã lưu bảng thống kê EDA: {eda_path}")

    return series, saved_figs, saved_tables


def run_stage_2_analysis(series: pd.Series) -> tuple[list[str], list[str]]:
    """Giai đoạn 2: Phân tích ACF/PACF, kiểm tra White Noise và phân rã chuỗi."""
    print("\n=== GIAI ĐOẠN 2: TIME SERIES ANALYSIS ===")
    saved_figs: list[str] = []
    saved_tables: list[str] = []

    # 2.1 ACF / PACF (Bài 1)
    acf_df, pacf_df = compute_acf_pacf(series, nlags=N_LAGS)
    top = top_lags(acf_df, pacf_df, k=5)

    acf_path = TABLE_DIR / "acf_pacf.csv"
    acf_df.to_csv(acf_path, index=False)
    saved_tables.append(acf_path.name)

    combined_path = TABLE_DIR / "acf_pacf_combined.csv"
    pd.DataFrame(
        {"lag": acf_df["lag"], "acf": acf_df["acf"], "pacf": pacf_df["pacf"]}
    ).to_csv(combined_path, index=False)
    saved_tables.append(combined_path.name)

    print("Top 5 lag ACF mạnh nhất:")
    print(top["acf"].to_string(index=False))
    print("Top 5 lag PACF mạnh nhất:")
    print(top["pacf"].to_string(index=False))

    fig_acf_pacf = plot_acf_pacf(series, nlags=N_LAGS)
    save_fig(fig_acf_pacf, "01_acf_pacf.png")
    plt.close(fig_acf_pacf)
    saved_figs.append("01_acf_pacf.png")

    # 2.2 - 2.3 White Noise (Bài 2)
    noise = generate_white_noise(n=WN_SIZE, seed=SEED)
    print(
        f"\nWhite noise: n={len(noise)}, mean={noise.mean():.4f}, std={noise.std():.4f}"
    )

    fig_wn, ax_wn = plt.subplots(figsize=(12, 3))
    noise.plot(
        ax=ax_wn,
        lw=0.8,
        title=f"White noise N(0, 1), {WN_SIZE} điểm",
        xlabel="Thời điểm",
        ylabel="Giá trị",
    )
    fig_wn.tight_layout()
    save_fig(fig_wn, "02_white_noise.png")
    plt.close(fig_wn)
    saved_figs.append("02_white_noise.png")

    fig_compare = plot_acf_compare(noise, series, nlags=N_LAGS, alpha=ALPHA)
    save_fig(fig_compare, "02_acf_compare.png")
    plt.close(fig_compare)
    saved_figs.append("02_acf_compare.png")

    wn_summary = white_noise_summary(
        {"White noise": noise, "AirPassengers": series},
        nlags=N_LAGS,
        alpha=ALPHA,
    )
    wn_path = TABLE_DIR / "white_noise_summary.csv"
    wn_summary.to_csv(wn_path, index=False)
    saved_tables.append(wn_path.name)
    print("\nTóm tắt White Noise vs AirPassengers:")
    print(wn_summary.to_string(index=False))
    print("\nLjung-Box của White Noise (lags mặc định):")
    print(ljung_box(noise).to_string())

    # 2.4 - 2.5 Decomposition (Bài 3)
    stl = stl_decompose(series, period=PERIOD, model="multiplicative", robust=True)
    classical = classical_decompose(series, period=PERIOD, model="multiplicative")

    fig_stl = plot_components(stl, title="STL – phân rã nhân, AirPassengers")
    save_fig(fig_stl, "03_stl_components.png")
    plt.close(fig_stl)
    saved_figs.append("03_stl_components.png")

    fig_cls = plot_components(
        classical, title="Classical – phân rã nhân, AirPassengers"
    )
    save_fig(fig_cls, "03_classical_components.png")
    plt.close(fig_cls)
    saved_figs.append("03_classical_components.png")

    strength = decomposition_strength(series, period=PERIOD)
    strength_path = TABLE_DIR / "decomposition_strength.csv"
    strength.to_csv(strength_path, index=False)
    saved_tables.append(strength_path.name)

    factors = pd.DataFrame(
        {"STL": seasonal_factors(stl), "Classical": seasonal_factors(classical)}
    )
    factors_path = TABLE_DIR / "seasonal_factors.csv"
    factors.to_csv(factors_path)
    saved_tables.append(factors_path.name)

    res_lb = pd.concat(
        {
            "STL": ljung_box(residual_series(stl), lags=[PERIOD, 2 * PERIOD]),
            "Classical": ljung_box(
                residual_series(classical), lags=[PERIOD, 2 * PERIOD]
            ),
        }
    )
    res_lb_path = TABLE_DIR / "residual_ljung_box.csv"
    res_lb.to_csv(res_lb_path)
    saved_tables.append(res_lb_path.name)

    fig_res, axes = plt.subplots(1, 2, figsize=(11, 3.2), constrained_layout=True)
    for ax, (name, df) in zip(
        axes, {"STL": stl, "Classical": classical}.items()
    ):
        plot_acf(
            residual_series(df),
            lags=N_LAGS,
            ax=ax,
            title="",
            color="#257de0",
            vlines_kwargs={"colors": "#257de0"},
        )
        ax.set_title(f"ACF residual – {name}", loc="left", fontweight="bold")
        ax.set_xlabel("Lag (tháng)")
    save_fig(fig_res, "03_residual_acf.png")
    plt.close(fig_res)
    saved_figs.append("03_residual_acf.png")

    print("\nĐộ mạnh xu hướng / mùa vụ:")
    print(strength.to_string(index=False))
    print("\nKiểm định Ljung-Box trên residual:")
    print(res_lb.to_string())

    return saved_figs, saved_tables


def run_stage_3_data_quality(series: pd.Series) -> tuple[list[str], list[str]]:
    """Giai đoạn 3: Giả lập/xử lý missing, phát hiện outlier và xuất dữ liệu sạch."""
    print("\n=== GIAI ĐOẠN 3: DATA QUALITY ===")
    saved_figs: list[str] = []
    saved_tables: list[str] = []

    # 3.1 - 3.2 Missing values (Bài 4)
    s_missing = inject_missing(series, frac=MISSING_RATIO, seed=SEED)
    s_ffill = fill_ffill(s_missing)
    s_interp = fill_interpolate(s_missing, method="time")

    missing_summary = pd.DataFrame(
        {
            "Giai đoạn": [
                "Dữ liệu gốc",
                "Sau khi giả lập NaN",
                "Sau Forward-fill",
                "Sau Interpolation",
            ],
            "Số lượng NaN": [
                count_missing(series),
                count_missing(s_missing),
                count_missing(s_ffill),
                count_missing(s_interp),
            ],
        }
    )
    missing_path = TABLE_DIR / "missing_summary.csv"
    missing_summary.to_csv(missing_path, index=False)
    saved_tables.append(missing_path.name)

    mask_na = s_missing.isna()
    mae_ffill = (series[mask_na] - s_ffill[mask_na]).abs().mean()
    mae_interp = (series[mask_na] - s_interp[mask_na]).abs().mean()
    print(missing_summary.to_string(index=False))
    print(f"MAE Forward-fill : {mae_ffill:.2f}")
    print(f"MAE Interpolation: {mae_interp:.2f}")

    # 3.3 Outliers (giữ nguyên k mặc định = 2.0 của detect_rolling để khớp 04_data_quality.ipynb)
    out_zscore = detect_zscore(series, threshold=Z_THRESHOLD)
    out_iqr = detect_iqr(series, factor=IQR_K)
    out_rolling = detect_rolling(series, window=WINDOW)

    outlier_summary = pd.DataFrame(
        {
            "Phương pháp": [
                "Z-score (toàn cục)",
                "IQR (toàn cục)",
                "Rolling mean/std",
            ],
            "Số lượng outlier": [
                int(out_zscore.sum()),
                int(out_iqr.sum()),
                int(out_rolling.sum()),
            ],
        }
    )
    outlier_path = TABLE_DIR / "outlier_summary.csv"
    outlier_summary.to_csv(outlier_path, index=False)
    saved_tables.append(outlier_path.name)
    print("\nPhát hiện outlier:")
    print(outlier_summary.to_string(index=False))
    rolling_by_month = series[out_rolling].index.month.value_counts().sort_index()
    print("Outlier Rolling theo tháng:", rolling_by_month.to_dict())

    # 3.4 Hình so sánh trước/sau & chi tiết xử lý; lưu data/processed/
    fig_ba = plot_before_after(s_missing, s_interp)
    save_fig(fig_ba, "05_before_after.png")
    plt.close(fig_ba)
    saved_figs.append("05_before_after.png")

    fig_miss, axes = plt.subplots(2, 1, figsize=(13, 8), sharex=True)
    axes[0].plot(
        series.index, series, label="Dữ liệu gốc", color="steelblue", alpha=0.8
    )
    axes[0].scatter(
        series.index[mask_na],
        series[mask_na],
        color="red",
        s=45,
        zorder=5,
        label=f"Điểm bị giả lập NaN ({mask_na.sum()} điểm)",
    )
    axes[0].set_title("Dữ liệu AirPassengers gốc và các vị trí bị thiếu giả lập")
    axes[0].set_ylabel("Số hành khách")
    axes[0].grid(alpha=0.3)
    axes[0].legend()

    axes[1].plot(
        series.index,
        series,
        label="Dữ liệu gốc",
        color="black",
        linestyle="--",
        alpha=0.5,
    )
    axes[1].plot(
        s_ffill.index,
        s_ffill,
        label=f"Forward-fill (MAE={mae_ffill:.2f})",
        color="darkorange",
        alpha=0.85,
    )
    axes[1].plot(
        s_interp.index,
        s_interp,
        label=f"Interpolation (MAE={mae_interp:.2f})",
        color="seagreen",
        alpha=0.9,
    )
    axes[1].set_title("So sánh sau khi xử lý: Forward-fill vs. Interpolation")
    axes[1].set_xlabel("Thời gian")
    axes[1].set_ylabel("Số hành khách")
    axes[1].grid(alpha=0.3)
    axes[1].legend()
    fig_miss.tight_layout()
    save_fig(fig_miss, "04_missing_comparison.png")
    plt.close(fig_miss)
    saved_figs.append("04_missing_comparison.png")

    fig_out, ax_out = plt.subplots(figsize=(13, 5))
    ax_out.plot(series.index, series, label="AirPassengers", color="steelblue")
    if out_zscore.any():
        ax_out.scatter(
            series.index[out_zscore],
            series[out_zscore],
            color="red",
            s=60,
            marker="o",
            label="Z-score",
            zorder=5,
        )
    if out_iqr.any():
        ax_out.scatter(
            series.index[out_iqr],
            series[out_iqr],
            color="purple",
            s=80,
            marker="x",
            label="IQR",
            zorder=6,
        )
    if out_rolling.any():
        ax_out.scatter(
            series.index[out_rolling],
            series[out_rolling],
            color="darkorange",
            s=60,
            marker="^",
            label="Rolling",
            zorder=7,
        )
    ax_out.set_title("Phát hiện điểm ngoại lai (Outlier) theo 3 phương pháp")
    ax_out.set_xlabel("Thời gian")
    ax_out.set_ylabel("Số hành khách")
    ax_out.grid(alpha=0.3)
    ax_out.legend()
    fig_out.tight_layout()
    save_fig(fig_out, "04_outliers.png")
    plt.close(fig_out)
    saved_figs.append("04_outliers.png")

    quality_df = pd.DataFrame(
        {
            "original": series,
            "missing_simulated": s_missing,
            "filled_ffill": s_ffill,
            "filled_interpolate": s_interp,
            "outlier_zscore": out_zscore,
            "outlier_iqr": out_iqr,
            "outlier_rolling": out_rolling,
        }
    )
    quality_path = PROCESSED_DATA_DIR / "airpassengers_quality.csv"
    quality_df.to_csv(quality_path)
    print(f"\nĐã lưu dữ liệu chất lượng tại: {quality_path}")

    return saved_figs, saved_tables


def run_stage_4_visualization(series: pd.Series) -> list[str]:
    """Giai đoạn 4: Trực quan hóa toàn bộ chuỗi thời gian (Bài 5)."""
    print("\n=== GIAI ĐOẠN 4: VISUALIZATION & REPORT OUTPUT ===")
    saved_figs: list[str] = []

    charts = [
        ("05_line_chart.png", plot_line(series)),
        ("05_rolling_statistics.png", plot_rolling(series, window=WINDOW)),
        ("05_seasonal_plot.png", plot_seasonal(series)),
        ("05_heatmap.png", plot_heatmap(series)),
    ]
    for filename, fig in charts:
        save_fig(fig, filename)
        plt.close(fig)
        saved_figs.append(filename)

    return saved_figs


def main() -> None:
    """Điều phối toàn bộ pipeline từ nạp dữ liệu đến xuất kết quả."""
    series, figs_1, tables_1 = run_stage_1_load_eda()
    figs_2, tables_2 = run_stage_2_analysis(series)
    figs_3, tables_3 = run_stage_3_data_quality(series)
    figs_4 = run_stage_4_visualization(series)

    all_figs = figs_1 + figs_2 + figs_3 + figs_4
    all_tables = tables_1 + tables_2 + tables_3

    print("\n=== HOÀN TẤT PIPELINE ===")
    print(f"Hình đã xuất vào {FIG_DIR} ({len(all_figs)} file):")
    for name in all_figs:
        print(f"  - {name}")
    print(f"Bảng đã xuất vào {TABLE_DIR} ({len(all_tables)} file):")
    for name in all_tables:
        print(f"  - {name}")
    print(f"Dữ liệu xử lý: {PROCESSED_DATA_DIR / 'airpassengers_quality.csv'}")


if __name__ == "__main__":
    main()