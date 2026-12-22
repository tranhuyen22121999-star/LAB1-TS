"""
test_eda.py - Kiểm thử khám phá dữ liệu (src/analysis/eda.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành chương 2 - Bài 1.1 và Bài 6.1)
====================================================================================
Các nhóm kiểm thử:
1. describe_series trả về đủ thống kê cần cho mục "Mô tả dataset" của báo cáo.
2. Số giá trị thiếu được đếm đúng.
3. Các hàm không làm thay đổi chuỗi đầu vào.
4. preview trả về đúng số dòng yêu cầu (tương đương head()).
"""
import pandas as pd
import pytest
from src.analysis.eda import describe_series, get_info, preview

# 1. describe_series TRẢ VỀ ĐỦ THỐNG KÊ


def test_describe_series_has_all_fields(sample_series):
    d = describe_series(sample_series)
    for key in ["n_obs", "n_missing", "start", "end", "freq", "mean", "std",
                "min", "q25", "median", "q75", "max", "skew", "kurtosis", "cv"]:
        assert key in d.index


def test_describe_series_values(sample_series):
    d = describe_series(sample_series)
    assert d["n_obs"] == 144
    assert d["freq"] == "MS"
    assert d["start"] == pd.Timestamp("1949-01-01")
    assert d["end"] == pd.Timestamp("1960-12-01")
    assert d["mean"] == pytest.approx(sample_series.mean())
    assert d["min"] <= d["q25"] <= d["median"] <= d["q75"] <= d["max"]
    assert d["cv"] == pytest.approx(sample_series.std() / sample_series.mean())


def test_describe_air_passengers(air_passengers):
    d = describe_series(air_passengers)
    assert d["n_obs"] == 144
    assert d["mean"] == pytest.approx(280.2986, abs=1e-3)
    assert (d["min"], d["max"]) == (104, 622)

# 2. ĐẾM ĐÚNG SỐ GIÁ TRỊ THIẾU


def test_describe_counts_missing(series_with_nan):
    d = describe_series(series_with_nan)
    assert d["n_missing"] == 3
    assert d["count"] == 141


def test_describe_empty_raises():
    with pytest.raises(ValueError):
        describe_series(pd.Series([], dtype=float))

# 3. KHÔNG THAY ĐỔI CHUỖI ĐẦU VÀO


def test_functions_do_not_modify_input(sample_series):
    before = sample_series.copy()
    describe_series(sample_series)
    preview(sample_series)
    get_info(sample_series)
    pd.testing.assert_series_equal(sample_series, before)


def test_preview_returns_copy(sample_series):
    head = preview(sample_series)
    head.iloc[0] = -999
    assert sample_series.iloc[0] != -999

# 4. preview TRẢ VỀ ĐÚNG SỐ DÒNG (TƯƠNG ĐƯƠNG head())


@pytest.mark.parametrize("n", [1, 5, 10])
def test_preview_n_rows(sample_series, n):
    assert len(preview(sample_series, n)) == n


def test_preview_default_is_5(sample_series):
    assert len(preview(sample_series)) == 5


def test_get_info_mentions_datetime_index(sample_series):
    assert "DatetimeIndex" in get_info(sample_series)
