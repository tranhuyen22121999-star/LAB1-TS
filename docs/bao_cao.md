# Báo cáo bài tập thực hành chương 2

## 1. Mô tả dataset

## 2. Kiểm tra ACF/PACF

## 3. Kiểm tra white noise

## 4. Phân rã chuỗi

## 5. Vấn đề chất lượng dữ liệu

## 6. Ý nghĩa trực quan hóa

## 7. Kết luận

# Báo cáo bài tập thực hành chương 2

## 1. Mô tả dataset

### 1.1. Tổng quan nguồn dữ liệu và cấu trúc
Tập dữ liệu **AirPassengers** (`data/raw/AirPassengers.csv`) ghi nhận số lượng hành khách hàng không quốc tế theo tháng (đơn vị: nghìn người). Dữ liệu được nạp thông qua `src/data/loader.py` với `DatetimeIndex` chuẩn hóa về ngày đầu tháng (`freq = "MS"`), sắp xếp tăng dần và không trùng lặp thời gian.

- **Khoảng thời gian:** `01/1949` đến `12/1960` (12 năm).
- **Số quan sát:** `144` tháng (`count = 144`).
- **Giá trị thiếu trong dữ liệu gốc:** `0` (`n_missing = 0`).
- **Cột dữ liệu gốc:** `date` (mốc thời gian), `value` (số hành khách, tổng toàn bộ 144 tháng đạt `40.363` nghìn người).
- **Giá trị đầu và cuối chuỗi:** tháng `01/1949` đạt `112` nghìn hành khách; tháng `12/1960` đạt `432` nghìn hành khách.

### 1.2. Thống kê mô tả
Số liệu được trích từ `results/tables/eda_summary.csv` (sinh bởi `describe_series()` trong `src/analysis/eda.py`):

| Chỉ số | Giá trị | Ý nghĩa ngắn gọn |
|---|---:|---|
| Số quan sát (`n_obs`) | 144 | Đầy đủ 12 chu kỳ năm |
| Số giá trị thiếu (`n_missing`) | 0 | Dữ liệu gốc hoàn chỉnh |
| Trung bình (`mean`) | 280,30 | Mức bình quân hàng tháng (nghìn người) |
| Độ lệch chuẩn (`std`) | 119,97 | Độ phân tán lớn do xu hướng tăng và mùa vụ |
| Hệ số biến thiên (`cv`) | 0,4280 | Độ lệch chuẩn bằng 42,8% trung bình |
| Nhỏ nhất (`min`) | 104 | Rơi vào tháng 11/1949 |
| Tứ phân vị Q1 (`q25`) | 180,0 | 25% số tháng ≤ 180 nghìn người |
| Trung vị (`median`) | 265,5 | Thấp hơn trung bình do phân phối lệch phải nhẹ |
| Tứ phân vị Q3 (`q75`) | 360,5 | 75% số tháng ≤ 360,5 nghìn người |
| Lớn nhất (`max`) | 622 | Rơi vào tháng 07/1960 |
| Độ lệch (`skew`) | 0,5832 | Lệch phải nhẹ |
| Độ nhọn (`kurtosis`) | -0,3649 | Hơi dẹt hơn phân phối chuẩn |

*Bảng 1.1. Thống kê mô tả chuỗi thời gian AirPassengers (1949–1960).*

### 1.3. Biến động biên độ theo năm
Từ thống kê theo năm trong `notebooks/03_decomposition.ipynb`:

| Năm | Trung bình | Thấp nhất | Cao nhất | Biên độ (`max - min`) | Biên độ / Trung bình |
|---|---:|---:|---:|---:|---:|
| 1949 | 126,667 | 104,0 | 148,0 | 44,0 | 0,347 |
| 1952 | 197,000 | 171,0 | 242,0 | 71,0 | 0,360 |
| 1956 | 328,250 | 271,0 | 413,0 | 142,0 | 0,433 |
| 1960 | 476,167 | 390,0 | 622,0 | 232,0 | 0,487 |

*Bảng 1.2. Mức trung bình và biên độ mùa vụ của một số năm đại diện.*

Biên độ dao động trong năm tăng từ `44,0` nghìn người (1949) lên `232,0` nghìn người (1960), đồng thời tỷ lệ `biên độ / trung bình` tăng từ `0,347` lên `0,487`. Điều này cho thấy độ lớn mùa vụ phụ thuộc vào mức của chuỗi — dấu hiệu quan trọng khi chọn mô hình phân rã dạng nhân và cân nhắc biến đổi log trước khi dự báo.

---

## 2. Kiểm tra ACF/PACF

Hàm tự tương quan (**ACF**) và tự tương quan riêng phần (**PACF**) được tính đến `N_LAGS = 40` độ trễ bằng `src/analysis/acf_pacf.py` (`acf(..., fft=False)` và `pacf(..., method="ywm")`). Với `n = 144`, ngưỡng tin cậy 95% xấp xỉ `±1,96 / √144 ≈ ±0,163`.

![Biểu đồ ACF và PACF đến 40 lag của AirPassengers](../results/figures/01_acf_pacf.png)
*Hình 2.1. Biểu đồ ACF và PACF đến 40 lag của chuỗi AirPassengers (xuất khi chạy `main.py`).*

### 2.1. Các lag nổi bật nhất
Kết quả 5 lag có giá trị tuyệt đối lớn nhất (loại trừ lag 0 = 1,000) từ `notebooks/01_acf_pacf.ipynb`:

| Hạng | Lag (ACF) | Giá trị ACF | Lag (PACF) | Giá trị PACF |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0,948047 | 1 | 0,948047 |
| 2 | 2 | 0,875575 | 13 | -0,539691 |
| 3 | 3 | 0,806681 | 9 | 0,232489 |
| 4 | 12 | 0,760395 | 2 | -0,229422 |
| 5 | 4 | 0,752625 | 11 | 0,171274 |

*Bảng 2.1. Năm lag mạnh nhất theo trị tuyệt đối của ACF và PACF (chuỗi AirPassengers gốc).*

### 2.2. Kết luận từ ACF/PACF
1. **Chuỗi có tự tương quan mạnh không?** Có, rất mạnh. `ACF(1) = 0,948` và cả 40 lag đều vượt xa ngưỡng tin cậy 95% (`±0,163`).
2. **Có xu hướng và mùa vụ thể hiện qua ACF/PACF không?**
   - **Xu hướng:** ACF giảm rất chậm qua nhiều lag liên tiếp (`0,948 → 0,876 → 0,807 → 0,753`), phản ánh chuỗi có xu hướng mạnh và **chưa dừng**.
   - **Mùa vụ:** ACF nhô cao rõ ở `lag 12` (`0,760`) và lặp lại quanh các bội số 12 tháng (`lag 24, 36`), khẳng định chu kỳ mùa vụ năm.
3. **Lag nào quan trọng nhất?**
   - **Lag 1** là lag quan trọng nhất: cả `ACF(1)` và `PACF(1)` đều xấp xỉ **`0,948`**, thể hiện số hành khách tháng hiện tại phụ thuộc rất mạnh vào tháng liền trước.
   - Ở PACF, **`lag 13`** nổi bật thứ hai (`-0,540`, vượt ngưỡng tin cậy). Lưu ý riêng **`PACF(12) ≈ -0,135`** nằm *trong* khoảng tin cậy 95% (`±0,163`), do đó **không kết luận `PACF(12)` có ý nghĩa thống kê** trên chuỗi gốc chưa lấy sai phân.

---

## 3. Kiểm tra white noise

### 3.1. Sinh chuỗi white noise tham chiếu
Theo `src/analysis/white_noise.py`, nhóm sinh `WN_SIZE = 1000` điểm từ phân phối chuẩn chuẩn tắc `N(0, 1)` bằng NumPy với `SEED = 42` để đảm bảo tái lập:

| Thống kê | Giá trị |
|---|---:|
| Số điểm (`count`) | 1.000 |
| Trung bình (`mean`) | -0,0289 |
| Độ lệch chuẩn (`std`) | 0,9892 |
| Nhỏ nhất (`min`) | -3,6484 |
| Q1 (25%) | -0,6963 |
| Trung vị (50%) | 0,0062 |
| Q3 (75%) | 0,5899 |
| Lớn nhất (`max`) | 3,1789 |

*Bảng 3.1. Thống kê mô tả của chuỗi white noise giả lập 1.000 điểm (`SEED = 42`).*

![Chuỗi white noise 1000 điểm](../results/figures/02_white_noise.png)
*Hình 3.1. Chuỗi white noise N(0, 1) gồm 1.000 điểm (xuất khi chạy `main.py`).*

### 3.2. Kiểm tra ngưỡng tin cậy 95% và kiểm định Ljung-Box
So sánh ACF (dùng `bartlett_confint=False`, ngưỡng `±z_{0,975}/√n`) và kiểm định **Ljung-Box** (`H0`: chuỗi không có tự tương quan đến lag đang xét; `α = 0,05`):

![So sánh ACF của White noise và AirPassengers](../results/figures/02_acf_compare.png)
*Hình 3.2. So sánh ACF đến 40 lag giữa White noise và AirPassengers (xuất khi chạy `02_white_noise.ipynb` hoặc `main.py`).*

| Chuỗi | `n_obs` | `nlags` | Ngưỡng 95% | Tỷ lệ lag vượt ngưỡng | `lb_stat` (lag 40) | `lb_pvalue` (lag 40) | Bác bỏ H0? |
|---|---:|---:|---:|---:|---:|---:|:---:|
| White noise | 1.000 | 40 | ±0,062 | 0,025 (1/40) | 38,0066 | 0,5603 | Không |
| AirPassengers | 144 | 40 | ±0,163 | 1,000 (40/40) | 1.912,3756 | 0,0000 (< 0,001) | Có |

*Bảng 3.2. So sánh kết quả kiểm tra White Noise tại lag 40 (`notebooks/02_white_noise.ipynb`).*

Kiểm định Ljung-Box trên chuỗi white noise tại nhiều lag cũng đều không bác bỏ `H0`:

| Lag | `lb_stat` | `lb_pvalue` | Kết luận (`α = 0,05`) |
|---:|---:|---:|---|
| 12 | 12,4459 | 0,4106 | Chưa bác bỏ H0 |
| 24 | 26,9942 | 0,3047 | Chưa bác bỏ H0 |
| 40 | 38,0066 | 0,5603 | Chưa bác bỏ H0 |

*Bảng 3.3. Kiểm định Ljung-Box của chuỗi white noise ở lag 12, 24 và 40.*

### 3.3. Năm dòng mô tả sự khác nhau giữa White noise và AirPassengers
1. **Độ lớn ACF:** white noise có ACF gần `0` (lớn nhất khoảng `0,087`), còn AirPassengers đạt `0,948` ở lag 1 và `0,760` ở lag 12.
2. **Ngưỡng 95%:** white noise chỉ có `1/40` lag (`2,5%`) vượt ngưỡng `±0,062`, còn AirPassengers có `40/40` lag (`100%`) vượt ngưỡng `±0,163`.
3. **Hình dạng:** ACF white noise dao động ngẫu nhiên quanh `0`; ACF AirPassengers giảm chậm (xu hướng) và nhô lên quanh lag `12, 24, 36` (mùa vụ 12 tháng).
4. **Ljung-Box tại lag 40:** white noise có `p ≈ 0,56` nên chưa bác bỏ `H0`; AirPassengers có `p < 0,001` nên bác bỏ `H0`.
5. **Dự báo:** quá khứ của white noise không giúp dự báo tuyến tính giá trị tiếp theo; AirPassengers có cấu trúc tự tương quan rõ rệt để mô hình hóa.

---

## 4. Phân rã chuỗi

Nhóm áp dụng đồng thời hai phương pháp trong `src/analysis/decomposition.py` với chu kỳ `PERIOD = 12`: **STL** (`robust=True`; dạng nhân được thực hiện bằng cách phân rã cộng trên `log(series)` rồi lấy mũ) và **Classical decomposition** (`seasonal_decompose`, mất 6 tháng ở mỗi đầu do hiệu ứng biên của trung bình trượt).

### 4.1. Lựa chọn dạng cộng hay dạng nhân và so sánh độ mạnh thành phần
Kết quả tổng hợp từ `results/tables/decomposition_strength.csv` (độ mạnh theo Hyndman & Athanasopoulos: `F = max(0, 1 − Var(R) / Var(thành phần + R))`):

| Phương pháp | Dạng mô hình | `trend_strength` | `seasonal_strength` | `resid_std` |
|---|---|---:|---:|---:|
| STL | additive | 0,9962 | 0,9753 | 6,9164 |
| STL | multiplicative | 0,9961 | 0,9593 | 0,0265 |
| Classical | additive | 0,9655 | 0,7787 | 19,3405 |
| Classical | multiplicative | 0,9927 | 0,9337 | 0,0334 |

*Bảng 4.1. So sánh độ mạnh xu hướng, mùa vụ và độ lệch chuẩn phần dư giữa 4 tổ hợp.*

Kiểm tra độ ổn định phương sai của phần dư STL giữa giai đoạn đầu (`1949–1952`) và cuối (`1957–1960`) trong `notebooks/03_decomposition.ipynb`:

| Dạng STL | `std 1949–1952` | `std 1957–1960` | Tỷ lệ `cuối / đầu` |
|---|---:|---:|---:|
| additive | 4,057 | 9,093 | 2,241 |
| multiplicative | 0,027 | 0,020 | 0,732 |

*Bảng 4.2. So sánh độ ổn định biên độ residual STL giữa đầu và cuối chuỗi.*

Do biên độ mùa vụ phình to theo mức của chuỗi và phần dư STL dạng cộng có độ lệch chuẩn giai đoạn cuối gấp `2,241` lần giai đoạn đầu (trong khi dạng nhân giữ tỷ lệ `0,732` ổn định hơn), **dạng nhân (`Y = T × S × R`) phù hợp hơn** với AirPassengers.

### 4.2. Biểu đồ 4 thành phần (Observed, Trend, Seasonal, Residual)

![Phân rã STL dạng nhân AirPassengers](../results/figures/03_stl_components.png)
*Hình 4.1. Phân rã STL dạng nhân của chuỗi AirPassengers (không mất điểm ở hai đầu).*

![Phân rã Classical dạng nhân AirPassengers](../results/figures/03_classical_components.png)
*Hình 4.2. Phân rã Classical dạng nhân của chuỗi AirPassengers (thiếu 6 tháng ở mỗi đầu do hiệu ứng biên).*

### 4.3. Hệ số mùa vụ trung bình theo tháng
Trích từ `results/tables/seasonal_factors.csv` (dạng nhân, mốc cơ sở = `1,00`):

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **STL** | 0,925 | 0,907 | 1,005 | 0,990 | 0,984 | 1,118 | **1,243** | **1,231** | 1,065 | 0,929 | **0,808** | 0,904 |
| **Classical** | 0,910 | 0,884 | 1,007 | 0,976 | 0,981 | 1,113 | **1,227** | **1,220** | 1,060 | 0,922 | **0,801** | 0,899 |

*Bảng 4.3. Hệ số mùa vụ trung bình theo 12 tháng của STL và Classical (chênh lệch không quá 0,03).*

### 4.4. Kiểm tra Residual có giống white noise không?
Residual trên thang cộng (`log(resid)` đối với dạng nhân) được kiểm định bằng `ljung_box()` (`results/tables/residual_ljung_box.csv`):

| Phương pháp | Lag | `lb_stat` | `lb_pvalue` | Bác bỏ H0 (`α = 0,05`)? |
|---|---:|---:|---:|:---:|
| STL | 12 | 41,7094 | `3,73e-05` | Có |
| STL | 24 | 50,0447 | `1,40e-03` | Có |
| Classical | 12 | 89,9468 | `5,06e-14` | Có |
| Classical | 24 | 147,7954 | `8,50e-20` | Có |

*Bảng 4.4. Kiểm định Ljung-Box trên residual của STL và Classical (dạng nhân).*

![ACF của residual STL và Classical](../results/figures/03_residual_acf.png)
*Hình 4.3. Biểu đồ ACF của residual sau phân rã STL (trái) và Classical (phải).*

### 4.5. Trả lời các câu hỏi mô tả
- **Xu hướng tăng hay giảm?** Tăng liên tục trong suốt 12 năm, từ khoảng `121` lên `489` nghìn người (gấp `4,0` lần), độ mạnh `trend_strength = 0,996` (STL). Tốc độ tăng trend theo năm thường đạt `10–18%` (chậm nhất năm 1958 với `5,9%`, tăng lại `10,2%` năm 1959 và `11,6%` năm 1960).
- **Mùa vụ mạnh hay yếu?** Rất mạnh: `seasonal_strength = 0,959` (STL dạng nhân) và `0,934` (Classical dạng nhân), vượt xa ngưỡng `0,64`. Cao điểm rơi vào **tháng 7–8** (cao hơn trend khoảng `23–24%`), thấp điểm vào **tháng 11** (thấp hơn khoảng `19%`), có đỉnh phụ nhỏ ở tháng 3.
- **Residual có giống white noise không?** **Chưa.** Phần dư STL nhỏ (`mean = 0,0003`, `std = 0,0265` tức khoảng `2,7%` mức trend), nhưng kiểm định Ljung-Box bác bỏ `H0` với cả STL (`p = 3,73e-05` ở lag 12) lẫn Classical (`p = 5,06e-14` ở lag 12); ACF residual STL vẫn vượt ngưỡng ở **lag 1 và lag 2**. Một số tháng lệch đáng kể gồm `04/1953 (+12,2%)`, `05/1953 (+9,2%)`, `02/1954 (−10,7%)`, `01/1950 (−6,7%)`.
- **So sánh hai phương pháp:** **STL tốt hơn Classical** trên AirPassengers vì phần dư nhỏ hơn (`0,0265` so với `0,0334`), ít tự tương quan hơn và không mất 6 tháng ở mỗi đầu chuỗi.

## 5. Vấn đề chất lượng dữ liệu
### 5.1. Kiểm tra giá trị thiếu (Missing Values)
- Tập dữ liệu AirPassengers gồm 144 quan sát theo tháng, từ tháng 01/1949 đến tháng 12/1960. Kết quả kiểm tra ban đầu cho thấy dữ liệu gốc không có giá trị thiếu.
- Để đánh giá hiệu quả của các phương pháp xử lý dữ liệu thiếu, nhóm tiến hành giả lập Missing Values với tỷ lệ 5% trên bản sao của chuỗi dữ liệu gốc, tương ứng với 7 quan sát.

| Giai đoạn | Số lượng giá trị thiếu |
|---|---:|
| Dữ liệu gốc | 0 |
| Sau khi giả lập Missing Values | 7 |
| Sau khi xử lý bằng Forward-fill | 0 |
| Sau khi xử lý bằng Interpolation | 0 |
*Bảng 5.1. Thống kê số lượng giá trị thiếu trước và sau xử lý.*

- Kết quả cho thấy cả hai phương pháp Forward-fill và Interpolation đều có khả năng xử lý toàn bộ giá trị thiếu, giúp chuỗi dữ liệu trở nên đầy đủ hơn.

### 5.2. So sánh các phương pháp xử lý giá trị thiếu
Nhóm sử dụng hai phương pháp xử lý Missing Values:
- **Forward-fill:** Thay thế giá trị thiếu bằng giá trị hợp lệ gần nhất ở thời điểm trước đó.
- **Interpolation:** Ước lượng giá trị thiếu dựa trên các quan sát lân cận theo thời gian.
- Để đánh giá hiệu quả của hai phương pháp, nhóm sử dụng chỉ số MAE (Mean Absolute Error) tại các vị trí bị giả lập thiếu.
- Giá trị MAE càng nhỏ thì kết quả khôi phục dữ liệu càng gần với dữ liệu gốc.

| Phương pháp | MAE | Đánh giá |
|---|---:|---|
| Forward-fill | 35,71 | Sai số cao hơn |
| Interpolation | 22,48 | Sai số thấp hơn |
*Bảng 5.2. So sánh hiệu quả các phương pháp xử lý Missing Values.*

- Kết quả cho thấy phương pháp Interpolation có sai số thấp hơn Forward-fill. Do chuỗi AirPassengers có xu hướng tăng trưởng và tính mùa vụ rõ rệt, Interpolation có khả năng tái hiện sự thay đổi giữa các quan sát lân cận tốt hơn trong thử nghiệm này.
![Before After](../results/figures/05_before_after.png)
*Hình 5.1. So sánh dữ liệu trước và sau khi xử lý Missing Values.*
- Qua biểu đồ, có thể nhận thấy các vị trí bị thiếu đã được bổ sung sau khi áp dụng phương pháp Interpolation. Chuỗi dữ liệu trở nên liên tục hơn và vẫn duy trì được xu hướng biến động chung.

### 5.3. Phát hiện điểm ngoại lai (Outliers)
- Để phát hiện các giá trị có dấu hiệu bất thường trong chuỗi thời gian, nhóm sử dụng ba phương pháp:
- **Z-score:** Đánh giá mức độ lệch của từng quan sát so với giá trị trung bình của toàn bộ chuỗi.
- **IQR (Interquartile Range):** Phát hiện điểm ngoại lai dựa trên khoảng tứ phân vị của dữ liệu.
- **Rolling Mean/Std:** Phát hiện các biến động bất thường dựa trên trung bình và độ lệch chuẩn trượt theo thời gian.

| Phương pháp | Số điểm được đánh dấu |
|---|---:|
| Z-score | 0 |
| IQR | 0 |
| Rolling Mean/Std | 23 |
*Bảng 5.3. Kết quả phát hiện điểm ngoại lai.*
- Kết quả cho thấy Z-score và IQR không phát hiện điểm ngoại lai nào, trong khi Rolling Mean/Std đánh dấu 23 quan sát có dấu hiệu bất thường.

![Outlier Detection](../results/figures/05_outliers.png)
*Hình 5.2. Kết quả phát hiện điểm ngoại lai bằng phương pháp Z-score, IQR và Rolling Mean/Std.*
- Các điểm được đánh dấu tập trung nhiều vào tháng 7 và tháng 8, trùng với thời điểm cao điểm mùa vụ của chuỗi AirPassengers.
- Do đó, những giá trị này không nhất thiết là dữ liệu sai lệch mà có thể xuất phát từ đặc điểm mùa vụ và xu hướng tăng trưởng.
- Cần xem xét bối cảnh của chuỗi trước khi quyết định loại bỏ hoặc điều chỉnh các quan sát được đánh dấu.

### 5.4. Đánh giá chất lượng dữ liệu
Nhìn chung, dữ liệu AirPassengers có chất lượng tốt, đầy đủ 144 quan sát và không có giá trị thiếu trong chuỗi gốc.
- Việc giả lập Missing Values giúp đánh giá hiệu quả của các phương pháp xử lý dữ liệu thiếu. Trong thử nghiệm này, Interpolation cho kết quả tốt hơn Forward-fill dựa trên MAE.
- Bên cạnh đó, việc kết hợp các phương pháp phát hiện Outliers giúp nhận diện những biến động cần được xem xét mà không làm mất đi các đặc điểm xu hướng và mùa vụ quan trọng.
- Nhóm giữ nguyên dữ liệu gốc và lưu kết quả xử lý trong thư mục data/processed/airpassengers_quality.csv để phục vụ các bước phân tích tiếp theo.

## 6. Ý nghĩa trực quan hóa
### 6.1. Biểu đồ đường (Line Chart)
- Biểu đồ đường được sử dụng để quan sát sự thay đổi của số lượng hành khách hàng không theo thời gian trong giai đoạn 1949–1960.
![Line Chart](../results/figures/05_line_chart.png)
*Hình 6.1. Biểu đồ đường của chuỗi thời gian AirPassengers.*
- Thông qua biểu đồ, có thể nhận thấy số lượng hành khách có xu hướng tăng rõ rệt theo thời gian, từ 112 nghìn hành khách vào tháng 01/1949 đến 432 nghìn hành khách vào tháng 12/1960.
- Các đỉnh và đáy xuất hiện lặp lại qua từng năm, thể hiện đặc điểm mùa vụ của chuỗi. Đồng thời, biên độ dao động ngày càng lớn ở những năm cuối.
- Biểu đồ đường giúp nhận diện trực quan xu hướng tăng trưởng, tính mùa vụ và sự thay đổi mức độ biến động của dữ liệu.

### 6.2. Trung bình trượt và độ lệch chuẩn trượt
- Nhóm sử dụng cửa sổ trượt 12 tháng để tính Rolling Mean và Rolling Standard Deviation.
- Rolling Mean giúp làm mượt các biến động ngắn hạn và thể hiện xu hướng chung của chuỗi. Rolling Standard Deviation giúp đánh giá sự thay đổi mức độ phân tán của dữ liệu theo thời gian.
![Rolling Statistics](../results/figures/05_rolling_statistics.png)
*Hình 6.2. Trung bình trượt và độ lệch chuẩn trượt với cửa sổ 12 tháng.*
- Kết quả cho thấy đường Rolling Mean tăng dần theo thời gian, phản ánh xu hướng tăng trưởng dài hạn của số lượng hành khách.
- Đường Rolling Standard Deviation cũng có xu hướng tăng, cho thấy mức độ biến động của chuỗi thay đổi giữa các giai đoạn.
- Đây là dấu hiệu trực quan cho thấy chuỗi chưa có tính dừng về trung bình và có khả năng thay đổi phương sai theo thời gian.

### 6.3. Biểu đồ mùa vụ (Seasonal Plot)
Biểu đồ mùa vụ được xây dựng bằng cách biểu diễn số lượng hành khách theo 12 tháng trong năm, trong đó mỗi đường
đại diện cho một năm từ 1949 đến 1960.
![Seasonal Plot](../results/figures/05_seasonal_plot.png)
*Hình 6.3. Biểu đồ mùa vụ của AirPassengers theo từng năm.*
- Kết quả cho thấy lượng hành khách thường tăng cao vào tháng 7 và tháng 8, sau đó giảm dần và đạt mức thấp vào tháng 11.
- Quy luật tăng giảm này lặp lại qua nhiều năm, thể hiện tính mùa vụ rõ rệt với chu kỳ 12 tháng.
- Ngoài ra, các đường biểu diễn của những năm sau thường nằm cao hơn các năm trước, phản ánh xu hướng tăng trưởng dài hạn của lượng hành khách.
- Biểu đồ mùa vụ giúp xác định các tháng cao điểm, thấp điểm và mức độ lặp lại của quy luật mùa vụ.

### 6.4. Bản đồ nhiệt mùa vụ (Heatmap)
Heatmap biểu diễn số lượng hành khách bằng mức độ đậm nhạt của màu sắc. Trong đó, các hàng đại diện cho tháng, các cột đại diện cho năm và mỗi ô thể hiện số lượng hành khách tại thời điểm tương ứng.
![Heatmap](../results/figures/05_heatmap.png)
*Hình 6.4. Bản đồ nhiệt số lượng hành khách theo tháng và năm.*
- Kết quả cho thấy màu sắc chuyển dần từ nhạt sang đậm qua các năm, phản ánh xu hướng tăng trưởng của chuỗi thời gian.
- Các vùng màu đậm tập trung chủ yếu vào tháng 7 và tháng 8, đặc biệt trong những năm cuối của chuỗi.
- Giá trị cao nhất được ghi nhận vào tháng 07/1960 với 622 nghìn hành khách. Giá trị thấp nhất được ghi nhận vào tháng 11/1949 với 104 nghìn hành khách.
- Heatmap giúp nhận diện trực quan các giai đoạn có lượng hành khách cao hoặc thấp, đồng thời làm rõ đặc điểm mùa vụ và xu hướng tăng trưởng của dữ liệu.

### 6.5. Tổng hợp kết quả trực quan hóa
| Biểu đồ | Kết quả quan sát |
|---|---|
| Line Chart | Xu hướng tăng và mùa vụ rõ rệt |
| Rolling Mean | Trung bình tăng theo thời gian |
| Rolling Std | Mức độ biến động ngày càng lớn |
| Seasonal Plot | Mùa vụ với chu kỳ 12 tháng |
| Heatmap | Cao điểm thường vào tháng 7 và tháng 8 |
*Bảng 6.1. Tổng hợp kết quả trực quan hóa dữ liệu.*

Thông qua các biểu đồ, nhóm xác định được những đặc điểm chính của chuỗi AirPassengers:
- **Xu hướng:** Số lượng hành khách tăng trưởng rõ rệt trong giai đoạn 1949–1960.
- **Mùa vụ:** Quy luật tăng giảm lặp lại với chu kỳ 12 tháng.
- **Biến động:** Biên độ dao động có xu hướng tăng theo mức độ phát triển của chuỗi.
- **Điểm bất thường:** Các giá trị cao cần được đánh giá trong bối cảnh xu hướng và mùa vụ trước khi kết luận là điểm ngoại lai.
Nhìn chung, kết quả trực quan hóa giúp hiểu rõ cấu trúc của chuỗi thời gian, hỗ trợ quá trình tiền xử lý và lựa chọn mô hình dự báo phù hợp với đặc điểm xu hướng, mùa vụ và mức độ biến động của dữ liệu.

## 7. Kết luận

### 7.1. Tổng hợp đặc trưng chính của chuỗi AirPassengers
| Khía cạnh | Kết quả cốt lõi | Hàm ý cho mô hình dự báo |
|---|---|---|
| Dữ liệu & chất lượng | 144 tháng đầy đủ (`01/1949–12/1960`), `0` missing gốc; giả lập 5% (`7` điểm) thì Interpolation (`MAE = 22,48`) tốt hơn Forward-fill (`MAE = 35,71`) | Chuỗi sạch, không cần loại bỏ điểm nào; khi khuyết dữ liệu đơn lẻ có thể ưu tiên nội suy |
| Outlier | Z-score và IQR toàn cục: `0` điểm; Rolling mean/std (`window=12, k=2`): `23` điểm (phân bố ở tháng 3: 2, tháng 6: 3, tháng 7: 12, tháng 8: 5, tháng 11: 1) | Các điểm bị đánh dấu chủ yếu trùng cao điểm mùa vụ hè, không nên xóa máy móc |
| Tự tương quan & White Noise | `ACF(1) = PACF(1) = 0,948`, `ACF(12) = 0,760`; `40/40` lag (`100%`) vượt ngưỡng 95%; Ljung-Box `lb_stat = 1.912,38`, `p < 0,001` | Bác bỏ hoàn toàn giả thuyết white noise — quá khứ chứa thông tin mạnh để dự báo |
| Phân rã & cấu trúc | Dạng nhân phù hợp hơn dạng cộng; `trend_strength = 0,996`, `seasonal_strength = 0,959` (STL); biên độ tăng theo mức của chuỗi | Chuỗi **không dừng** cả về trung bình lẫn phương sai (phương sai/biên độ tăng dần) |
| Phần dư sau phân rã | `std = 0,0265` (thang log), Ljung-Box STL lag 12: `p = 3,73e-05`, ACF còn vượt ngưỡng ở lag 1 và lag 2 | Vẫn còn cấu trúc tự tương quan ngắn hạn chưa giải thích hết bởi `T` và `S` |

*Bảng 7.1. Tổng hợp kết quả phân tích từ Bài 1 đến Bài 5.*

### 7.2. Dữ liệu có phù hợp để dự báo không?
**Kết luận: CÓ — chuỗi AirPassengers rất phù hợp để xây dựng mô hình dự báo chuỗi thời gian**, với các điều kiện tiền xử lý và lựa chọn mô hình phù hợp.

- **Vì sao phù hợp?**
  1. Dữ liệu gốc sạch, đầy đủ `144` quan sát liên tiếp, tần suất tháng đều đặn (`MS`), không có giá trị thiếu và không có ngoại lai sai lệch rõ rệt.
  2. Tín hiệu cấu trúc cực kỳ mạnh: khác hoàn toàn white noise (`p < 0,001`), có xu hướng tăng bền vững (`trend_strength = 0,996`), mùa vụ chu kỳ 12 tháng ổn định và lặp lại rõ (`seasonal_strength = 0,959`), cộng thêm tự tương quan ngắn hạn rất cao (`ACF(1) = 0,948`).

- **Lưu ý trước khi đưa vào mô hình dự báo:**
  1. **Ổn định hóa phương sai:** Do biên độ mùa vụ và độ lệch chuẩn trượt tăng theo thời gian (dạng nhân phù hợp hơn dạng cộng), nên áp dụng **biến đổi log** (hoặc Box-Cox) trước khi mô hình hóa.
  2. **Khử xu hướng và mùa vụ để đạt tính dừng:** Chuỗi gốc chưa dừng (ACF giảm chậm, `Rolling Mean` tăng đều), nên cần lấy **sai phân bậc thường** và **sai phân mùa vụ chu kỳ 12**.
  3. **Mô hình đề xuất:**
     - **SARIMA trên `log(value)`** (xử lý đồng thời thành phần xu hướng, mùa vụ chu kỳ 12 và phần tự tương quan ngắn hạn còn sót lại trong residual ở lag 1–2).
     - **Holt-Winters (ETS) dạng nhân**, hoặc kết hợp **phân rã STL + mô hình AR/MA trên phần dư**.
  4. **Đánh giá mô hình:** Chia tập train/test theo **thứ tự thời gian** (không xáo trộn ngẫu nhiên) và dùng các chỉ số sai số như MAE, RMSE, MAPE; kiểm tra lại **phần dư của mô hình dự báo** bằng ACF và Ljung-Box để đảm bảo phần dư thực sự tiến gần white noise.
