"""
plots.py - Trực quan hóa dữ liệu chuỗi thời gian
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4 bước 5 và Bài 5)
====================================================================================
Gom các hàm vẽ dùng chung cho notebook và báo cáo (mỗi hàm trả về Figure):
1. plot_line: line chart toàn bộ chuỗi (Bài 5.1).
2. plot_rolling: rolling mean (window=12) và rolling std (Bài 5.2).
3. plot_seasonal: seasonal plot theo tháng, mỗi năm một đường (Bài 5.3).
4. plot_heatmap: heatmap seasonality (month x year) (Bài 5.4).
5. plot_before_after: so sánh chuỗi trước và sau khi xử lý missing (Bài 4.5).
6. save_fig: lưu hình vào results/figures/ để chèn vào báo cáo (Bài 6).
Kết luận từ các hình: xu hướng chung, các mùa vụ nổi bật, bất thường (nếu có).
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import cửa sổ trượt và đường dẫn lưu hình từ cấu hình chung
from configs.settings import WINDOW, FIG_DIR

# 1. LINE CHART - BIỂU ĐỒ ĐƯỜNG (BÀI 5.1)

def plot_line(series):
    """Vẽ biểu đồ đường của toàn bộ chuỗi thời gian."""

    # Khởi tạo biểu đồ với kích thước 12 x 5 inch
    fig, ax = plt.subplots(figsize=(12, 5))

    # Vẽ số lượng hành khách theo thời gian
    ax.plot(
        series.index,
        series,
        color="#2563eb",
        linewidth=2
    )

    # Thiết lập tiêu đề và tên các trục
    ax.set_title("AirPassengers - Monthly Airline Passengers")
    ax.set_xlabel("Year")
    ax.set_ylabel("Passengers (thousands)")

    # Hiển thị đường lưới để dễ quan sát
    ax.grid(alpha=0.3)

    # Tự động căn chỉnh bố cục biểu đồ
    fig.tight_layout()

    # Trả về Figure để notebook hiển thị hoặc lưu hình
    return fig

# 2. ROLLING MEAN VÀ ROLLING STD (BÀI 5.2)
def plot_rolling(series, window=WINDOW):
    """Vẽ trung bình trượt và độ lệch chuẩn trượt."""

    # Tính trung bình trượt trong cửa sổ 12 tháng
    rolling_mean = series.rolling(window=window).mean()

    # Tính độ lệch chuẩn trượt trong cửa sổ 12 tháng
    rolling_std = series.rolling(window=window).std()

    # Khởi tạo biểu đồ
    fig, ax = plt.subplots(figsize=(12, 5))

    # Vẽ chuỗi dữ liệu gốc
    ax.plot(series, label="Original", color="#2563eb")

    # Vẽ đường trung bình trượt
    ax.plot(rolling_mean, label="Rolling Mean", color="#dc2626")

    # Vẽ đường độ lệch chuẩn trượt
    ax.plot(rolling_std, label="Rolling Std", color="#16a34a")

    # Thiết lập tiêu đề và tên các trục
    ax.set_title(f"Rolling Statistics (Window = {window})")
    ax.set_xlabel("Year")
    ax.set_ylabel("Passengers (thousands)")

    # Hiển thị chú thích và đường lưới
    ax.legend()
    ax.grid(alpha=0.3)

    # Căn chỉnh và trả về biểu đồ
    fig.tight_layout()
    return fig

# 3. SEASONAL PLOT - BIỂU ĐỒ MÙA VỤ (BÀI 5.3)

def plot_seasonal(series):
    """Vẽ biểu đồ mùa vụ, mỗi năm được biểu diễn bằng một đường."""

    # Chuyển Series thành DataFrame
    df = series.to_frame(name="Passengers")

    # Tách thông tin năm và tháng từ DatetimeIndex
    df["Year"] = df.index.year
    df["Month"] = df.index.month

    # Khởi tạo biểu đồ
    fig, ax = plt.subplots(figsize=(12, 6))

    # Nhóm dữ liệu theo từng năm
    # Mỗi năm được biểu diễn bằng một đường riêng
    for year, group in df.groupby("Year"):
        ax.plot(
            group["Month"],
            group["Passengers"],
            marker="o",
            label=str(year)
        )

    # Thiết lập tiêu đề và tên các trục
    ax.set_title("Seasonal Plot by Year")
    ax.set_xlabel("Month")
    ax.set_ylabel("Passengers (thousands)")

    # Hiển thị đầy đủ 12 tháng trên trục X
    ax.set_xticks(range(1, 13))

    # Hiển thị chú thích các năm thành 3 cột
    ax.legend(title="Year", ncol=3)

    # Hiển thị đường lưới
    ax.grid(alpha=0.3)

    # Căn chỉnh và trả về biểu đồ
    fig.tight_layout()
    return fig

# 4. HEATMAP - BẢN ĐỒ NHIỆT MÙA VỤ (BÀI 5.4)
def plot_heatmap(series):
    """Vẽ bản đồ nhiệt số lượng hành khách theo tháng và năm."""

    # Chuyển Series thành DataFrame
    df = series.to_frame(name="Passengers")

    # Tách thông tin năm và tháng
    df["Year"] = df.index.year
    df["Month"] = df.index.month

    # Chuyển dữ liệu thành ma trận tháng x năm
    # Hàng: tháng, cột: năm, giá trị: số hành khách
    heatmap_data = df.pivot(
        index="Month",
        columns="Year",
        values="Passengers"
    )

    # Khởi tạo biểu đồ
    fig, ax = plt.subplots(figsize=(13, 7))

    # Vẽ Heatmap bằng thư viện Seaborn
    sns.heatmap(
        heatmap_data,
        cmap="YlOrRd",       # Màu vàng đến đỏ
        annot=True,          # Hiển thị giá trị trong từng ô
        fmt=".0f",           # Hiển thị số không có phần thập phân
        linewidths=0.5,      # Đường phân cách giữa các ô
        ax=ax
    )

    # Thiết lập tiêu đề và tên các trục
    ax.set_title("AirPassengers - Seasonal Heatmap")
    ax.set_xlabel("Year")
    ax.set_ylabel("Month")

    # Căn chỉnh và trả về biểu đồ
    fig.tight_layout()
    return fig

# 5. SO SÁNH TRƯỚC VÀ SAU XỬ LÝ MISSING VALUES (BÀI 4.5)

def plot_before_after(before, after):
    """So sánh chuỗi dữ liệu trước và sau khi xử lý."""

    # Khởi tạo hai biểu đồ theo chiều dọc, dùng chung trục X
    fig, axes = plt.subplots(
        2, 1,
        figsize=(12, 7),
        sharex=True
    )

    # Biểu đồ thứ nhất: dữ liệu trước khi xử lý
    axes[0].plot(before, color="#dc2626")
    axes[0].set_title("Before Processing")
    axes[0].set_ylabel("Passengers (thousands)")
    axes[0].grid(alpha=0.3)

    # Biểu đồ thứ hai: dữ liệu sau khi xử lý
    axes[1].plot(after, color="#16a34a")
    axes[1].set_title("After Processing")
    axes[1].set_ylabel("Passengers (thousands)")
    axes[1].grid(alpha=0.3)

    # Thiết lập tên trục thời gian
    axes[1].set_xlabel("Year")

    # Căn chỉnh và trả về biểu đồ
    fig.tight_layout()
    return fig

# 6. SAVE FIGURE - LƯU BIỂU ĐỒ PHỤC VỤ BÁO CÁO (BÀI 6)

def save_fig(fig, filename):
    """Lưu biểu đồ vào thư mục results/figures."""

    # Tạo đường dẫn lưu hình từ cấu hình chung
    path = FIG_DIR / filename

    # Tạo thư mục nếu chưa tồn tại
    path.parent.mkdir(parents=True, exist_ok=True)

    # Lưu hình với độ phân giải 300 DPI
    # bbox_inches="tight" giúp loại bỏ khoảng trắng thừa
    fig.savefig(
        path,
        dpi=300,
        bbox_inches="tight"
    )

    # Trả về đường dẫn của hình đã lưu
    return path