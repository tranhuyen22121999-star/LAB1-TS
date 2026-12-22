"""
outliers.py - Phát hiện outliers (giá trị bất thường)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 4, bước 4)
====================================================================================
Đề bài yêu cầu phát hiện outliers bằng Rolling mean/variance, Z-score hoặc IQR:
1. detect_zscore: điểm có |z| lớn hơn ngưỡng (mặc định 3) so với trung bình toàn chuỗi.
2. detect_iqr: điểm nằm ngoài [Q1 - 1.5*IQR, Q3 + 1.5*IQR].
3. detect_rolling: điểm lệch khỏi rolling mean quá k lần rolling std; phù hợp chuỗi có
   xu hướng và mùa vụ vì so sánh với mức "địa phương" thay vì trung bình toàn cục.
4. Mỗi hàm trả về Series boolean (True là outlier) để dễ đếm, lọc và vẽ lên biểu đồ.
Lưu ý: chuỗi có xu hướng tăng thì Z-score/IQR toàn cục có thể bỏ sót hoặc báo nhầm.
"""
import pandas as pd


def detect_zscore(series: pd.Series, threshold: float = 3.0) -> pd.Series:
    """Phát hiện outlier bằng Z-score: |z| > threshold."""
    std = series.std()
    if std == 0 or pd.isna(std):
        return pd.Series(False, index=series.index, dtype=bool)

    z_scores = (series - series.mean()) / std
    return (z_scores.abs() > threshold).fillna(False)


def detect_iqr(series: pd.Series, factor: float = 1.5) -> pd.Series:
    """Phát hiện outlier bằng IQR: nằm ngoài [Q1 - factor*IQR, Q3 + factor*IQR]."""
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1

    lower = q1 - factor * iqr
    upper = q3 + factor * iqr

    return ((series < lower) | (series > upper)).fillna(False)


def detect_rolling(
    series: pd.Series, window: int = 12, k: float = 2.0
) -> pd.Series:
  """Phát hiện outlier bằng Rolling mean/std (so với các điểm trước đó)."""
  rolling_mean = series.rolling(window=window, min_periods=1).mean().shift(1)
  rolling_std = series.rolling(window=window, min_periods=1).std().shift(1)

  lower = rolling_mean - k * rolling_std
  upper = rolling_mean + k * rolling_std

  return ((series < lower) | (series > upper)).fillna(False)