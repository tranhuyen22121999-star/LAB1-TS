# Báo cáo bài tập thực hành chương 2

## 1. Mô tả dataset

## 2. Kiểm tra ACF/PACF

## 3. Kiểm tra white noise

## 4. Phân rã chuỗi

## 5. Vấn đề chất lượng dữ liệu

## 6. Ý nghĩa trực quan hóa

## 7. Kết luận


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
- Các điểm được đánh dấu tập trung nhiều vào tháng 7 và tháng 8, trùng với thời điểm cao điểm mùa vụ của chuỗi AirPassengers.
- Do đó, những giá trị này không nhất thiết là dữ liệu sai lệch mà có thể xuất phát từ đặc điểm mùa vụ và xu hướng tăng trưởng.
- Cần xem xét bối cảnh của chuỗi trước khi quyết định loại bỏ hoặc điều chỉnh các quan sát được đánh dấu.

- ### 5.4. Đánh giá chất lượng dữ liệu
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