# Trạm 3 · Ngưỡng

Cách làm: [docs/05](../docs/05-tram-3-nguong.md). **Commit và push file này TRƯỚC khi mở Khối 2** ([docs/08](../docs/08-khoi-2-so-thang-dau.md)). Coach mở lịch sử commit để kiểm.

Mỗi chỉ số trong `2-metrics.csv` một dòng, cùng `id`. Cột "Nguồn" mở đầu bằng một trong ba nhãn: NGÀNH / TỰ TÍNH / TỰ ĐO.

## Số kinh tế đơn vị (Khối 1 · từ bài Day 24 · SổSạch)

Các số này là nguồn truy được của mọi ngưỡng TỰ TÍNH dưới đây. Repo Day 24: `K5-Track1-Day24-2A202603943-NguyenDucHai-AI-Product-Economics`.

| Mục | Số | Ở đâu |
|---|---|---|
| Giá gói cơ bản | 1.990.000đ/tháng, gồm 1.000 hoá đơn | Day 24 sheet 2 (B9, B10) |
| Phí vượt hạn mức | 2.200đ/hoá đơn | Day 24 sheet 2 (B11) |
| Khách thường / khách lớn | 70% × 800 hoá đơn · 30% × 4.000 hoá đơn | Day 24 sheet 2 (B15, C15, B16, C16) |
| Chi phí mỗi việc | 704đ/hoá đơn | Day 24 sheet 1 (B24) |
| Biên lợi nhuận gộp cơ sở | 68,8% | Day 24 sheet 4 (C7) |
| CAC (chi phí có một khách) | 9.000.000đ | Day 24 sheet 3 (C10) |
| Hoàn vốn CAC | 3,3 tháng | Day 24 sheet 4 (C12) |
| Tỷ lệ rời bỏ cơ sở | 3%/tháng | Day 24 sheet 3 (C9) |
| Lương nhân viên nhập liệu được thay | 8.000.000đ/tháng | Day 24 sheet 2 (B26) |
| Mốc hoà vốn NPV = 0: doanh thu bình quân / khách | 3,71 triệu đồng/tháng | Day 24 sheet 5 (watch) |
| Mốc hoà vốn NPV = 0: biên gộp tối thiểu | 62,3% | Day 24 sheet 5 (watch) |
| Mục tiêu công ty (đặt cho Day 27) | LTV/CAC ≥ 3 · hoàn vốn CAC ≤ 6 tháng | suy từ Khối 1 |

| id | Chỉ số | Xanh | Vàng | Đỏ | Nguồn | Lý do (một câu) |
|---|---|---|---|---|---|---|
| L1_ttfv | Thời gian tới giá trị đầu (TTFV) | ≤ 14 ngày | 15–30 ngày | > 30 ngày | TỰ TÍNH: xem phép tính L1_ttfv | Quá 30 ngày (một kỳ lương) mà chưa chạy hoá đơn thật thì văn phòng chưa thay được nhân viên nhập liệu, sẽ huỷ trước mốc hoàn vốn 3,3 tháng. |
| L2_seat | Tỷ lệ nhân viên nhập liệu hoạt động tuần | chưa có mốc | chưa có mốc | chưa có mốc | TỰ ĐO: chưa có mốc, đo 2 chu kỳ từ 15/12/2026, dự kiến có mốc 12/01/2027 | Chưa có log theo từng tài khoản nhân viên nên chưa biết mức bình thường; đo 2 tuần rồi mới đặt ngưỡng. |
| O1_review | Tỷ lệ hoá đơn cần người kiểm tra | ≤ 20% | 21–31% | > 31% | TỰ TÍNH: xem phép tính O1_review | Trên 31% thì chi phí người kiểm đẩy chi phí mỗi việc vượt trần 850đ, biên gộp thủng mốc hoà vốn 62,3%. |
| O2_arpa | Doanh thu bình quân mỗi khách/tháng | ≥ 3,97 triệu | 3,71–3,97 triệu | < 3,71 triệu | TỰ TÍNH: xem phép tính O2_arpa | Dưới 3,71 triệu/khách thì NPV 24 tháng âm theo mô hình Day 24; 3,97 triệu là mức mix cơ sở. |
| O3_aicost | Chi phí AI mỗi hoá đơn | ≤ 254đ | 255–400đ | > 400đ | TỰ TÍNH: xem phép tính O3_aicost | Trên 400đ thì tổng chi phí mỗi việc vượt 850đ ngay cả khi chi phí khác đứng yên; bắt được trước khi biên gộp tháng hiện ra. |
| K1_gm | Biên lợi nhuận gộp | ≥ 68% | 62,3–68% | < 62,3% | TỰ TÍNH: xem phép tính K1_gm | 68,8% là kế hoạch cơ sở; dưới 62,3% thì NPV 24 tháng âm (Day 24 sheet 5). |
| K2_churn | Tỷ lệ rời bỏ văn phòng (logo churn) | ≤ 3% | 4–6% | > 6% | TỰ TÍNH: xem phép tính K2_churn | 3% là cơ sở Day 24; ở 6% tuổi thọ tụt còn ~17 tháng và LTV/CAC từ 10 về ~5, nửa đường tới mức xấu 2,6. |

## Phép tính TỰ TÍNH

Suy ngược từ Khối 1 (bài Day 24). Mỗi bước có số, có phép toán, có dấu `=` hoặc `≈`. Các phép tính đã tự bấm máy lại.

### L1_ttfv

- Hoàn vốn CAC (Day 24) = 3,3 tháng ≈ 3,3 × 30 = 99 ngày: trong ~99 ngày đầu khách chưa trả hết CAC, nên không được phép rời bỏ trong giai đoạn này.
- Văn phòng trả gói 1.990.000đ/tháng nhưng vẫn phải trả đủ lương nhân viên nhập liệu 8.000.000đ/tháng cho tới khi SổSạch thật sự thay được việc.
- Một kỳ lương = 30 ngày. Quá 30 ngày chưa chạy hoá đơn thật ⇒ văn phòng trả cả hai khoản mà chưa thấy giá trị ⇒ huỷ trước mốc 99 ngày hoàn vốn.
- Nửa kỳ lương = 30 ÷ 2 = 15 ngày ⇒ Xanh ≤ 14 ngày, Vàng 15–30 ngày, Đỏ > 30 ngày.

### O1_review

- Doanh thu bình quân/khách = 0,7 × 1.990.000 + 0,3 × 8.590.000 = 1.393.000 + 2.577.000 = 3.970.000đ.
  - Khách lớn: 1.990.000 + (4.000 − 1.000) × 2.200 = 1.990.000 + 6.600.000 = 8.590.000đ.
- Hoá đơn bình quân/khách = 0,7 × 800 + 0,3 × 4.000 = 560 + 1.200 = 1.760 hoá đơn.
- Doanh thu bình quân mỗi hoá đơn = 3.970.000 ÷ 1.760 ≈ 2.256đ.
- Trần chi phí mỗi việc để biên gộp ≥ 62,3% = 2.256 × (1 − 0,623) = 2.256 × 0,377 ≈ 850đ.
- Chi phí không phải người kiểm (token AI 254 + hạ tầng 120 + đánh giá 50 + khác 30) = 454đ ⇒ chi phí người kiểm được phép ≤ 850 − 454 = 396đ.
- Chi phí người kiểm mỗi hoá đơn = tỷ lệ kiểm × 1,5 phút × (50.000 ÷ 60) = tỷ lệ kiểm × 1.250đ.
- tỷ lệ kiểm ≤ 396 ÷ 1.250 = 0,317 = 31,7% ⇒ Đỏ > 31%; cơ sở 20% ⇒ Xanh ≤ 20%.

### O2_arpa

- Doanh thu bình quân/khách cơ sở = 0,7 × 1.990.000 + 0,3 × 8.590.000 = 3.970.000đ ≈ 3,97 triệu ⇒ Xanh ≥ 3,97 triệu.
- Mốc hoà vốn NPV = 0 (Day 24 sheet 5) = 3,71 triệu ⇒ Đỏ < 3,71 triệu; vùng giữa 3,71–3,97 triệu là Vàng.

### O3_aicost

- Chi phí token mỗi hoá đơn cơ sở: 2 lần gọi × (2.500 token vào + 400 token ra).
  - Vào: 2 × 2.500 = 5.000 token × 1 USD/1.000.000 = 0,005 USD.
  - Ra: 2 × 400 = 800 token × 5 USD/1.000.000 = 0,004 USD.
  - Cộng = 0,009 USD × 1,08 (8% gọi lại) = 0,00972 USD × 26.170 ≈ 254đ ⇒ Xanh ≤ 254đ.
- Trần tổng chi phí mỗi việc = 850đ (xem O1_review). Giữ các chi phí khác đứng yên = 450đ (người kiểm 250 + hạ tầng 120 + đánh giá 50 + khác 30) ⇒ token được phép ≤ 850 − 450 = 400đ ⇒ Đỏ > 400đ.

### K1_gm

- Biên gộp cơ sở = 1 − 704 ÷ 2.256 = 1 − 0,312 = 0,688 = 68,8% ⇒ Xanh ≥ 68%.
- Mốc hoà vốn NPV = 0 (Day 24 sheet 5) = 62,3% ⇒ Đỏ < 62,3%; vùng 62,3–68% là Vàng (còn lãi nhưng mỏng hơn kế hoạch).

### K2_churn

- Lãi gộp mỗi khách mỗi tháng = 3.970.000 × 0,688 ≈ 2.731.000đ.
- Tuổi thọ trung bình = 1 ÷ tỷ lệ rời bỏ. Ở 3%: 1 ÷ 0,03 ≈ 33 tháng ⇒ LTV = 2.731.000 × 33 ≈ 90 triệu ⇒ LTV/CAC = 90 ÷ 9 ≈ 10 (khớp Day 24 = 10,1) ⇒ Xanh ≤ 3%.
- Ở 6%: 1 ÷ 0,06 ≈ 16,7 tháng ⇒ LTV ≈ 2.731.000 × 16,7 ≈ 45,6 triệu ⇒ LTV/CAC ≈ 45,6 ÷ 9 ≈ 5,1 ⇒ Vàng 4–6%.
- LTV/CAC chạm mục tiêu tối thiểu = 3 khi tuổi thọ ≈ 9,9 tháng ⇒ rời bỏ ≈ 10,1%; đặt Đỏ > 6% để cảnh báo sớm trước khi chạm điểm gãy đó.
