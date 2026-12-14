# Trạm 5 · Operating Dashboard

Cách làm: [docs/07](../docs/07-tram-5-cong-va-dashboard.md). Tô màu bằng **số tháng đầu giả định** (bài D không có Khối 2 — mọi số ở cột "Hiện" là **Giả định**), theo đúng ngưỡng đã commit ở `3-thresholds.md`.

- Sản phẩm: SổSạch — trợ lý AI đọc hoá đơn đầu vào cho văn phòng kế toán
- Loại: B2B
- Cập nhật: 14/12/2026
- ĐÈN BẬT TRƯỚC: L1_ttfv · Thời gian tới giá trị đầu (TTFV) · hiện 34 ngày · ĐỎ

## Chỉ số

| Tầng | id | Chỉ số | Hiện | Xanh / Vàng / Đỏ | Nguồn | Báo trước cho | Màu |
|---|---|---|---|---|---|---|---|
| BÁO SỚM | L1_ttfv | Thời gian tới giá trị đầu (TTFV) | 34 ngày (trung vị 12 VP mới, giả định) | ≤ 14 / 15–30 / > 30 ngày | TỰ TÍNH | K2_churn · 6–8 tuần | ĐỎ |
| BÁO SỚM | L2_seat | Tỷ lệ nhân viên nhập liệu hoạt động tuần | Giả định: chưa gắn log theo từng user | chưa có mốc | TỰ ĐO | K2_churn · 4–8 tuần | XÁM |
| VẬN HÀNH | O1_review | Tỷ lệ hoá đơn cần người kiểm tra | 26% (giả định; tháng đầu nhiều hoá đơn mờ) | ≤ 20 / 21–31 / > 31% | TỰ TÍNH | K1_gm · 2–4 tuần | VÀNG |
| VẬN HÀNH | O2_arpa | Doanh thu bình quân mỗi khách | 3,31 tr (giả định; 0,8×1,99tr + 0,2×8,59tr) | ≥ 3,97 / 3,71–3,97 / < 3,71 tr | TỰ TÍNH | — | ĐỎ |
| VẬN HÀNH | O3_aicost | Chi phí AI mỗi hoá đơn | 288đ (giả định; ảnh hoá đơn nặng hơn kế hoạch) | ≤ 254 / 255–400 / > 400đ | TỰ TÍNH | K1_gm · ~1 tháng | VÀNG |
| KẾT QUẢ | K1_gm | Biên lợi nhuận gộp | ~64% (giả định; tỷ lệ kiểm 26% kéo chi phí lên) | ≥ 68 / 62,3–68 / < 62,3% | TỰ TÍNH | — | VÀNG |
| KẾT QUẢ | K2_churn | Tỷ lệ rời bỏ văn phòng (logo churn) | Giả định: chưa đủ 1 chu kỳ huỷ để tính | ≤ 3 / 4–6 / > 6% | TỰ TÍNH | — | XÁM |

## 5 luật (⏹ = luật ngừng)

1. ⏹ NẾU TTFV (L1_ttfv) > 30 ngày TRÊN ≥ 3 VP mới cùng đợt THÌ dừng nhận VP mới, dồn 1 kỹ sư onboarding đi cùng KHÔNG THÌ không ký thêm hợp đồng để chạy doanh số khi đội quá tải.
2. ⏹ NẾU tỷ lệ cần người kiểm (O1_review) > 31% TRONG 2 tuần VÀ ≥ 2.000 hoá đơn/tuần THÌ dừng luồng tự động cho hoá đơn mờ/viết tay, sửa bộ đọc KHÔNG THÌ không thuê thêm người kiểm để giữ sản lượng.
3. NẾU chi phí AI (O3_aicost) > 400đ TRONG 1 tháng THÌ cắt token, gộp lần gọi, bật gửi theo lô KHÔNG THÌ không đổi sang mô hình lớn hơn khi chưa chứng minh bù được chi phí.
4. ⏹ NẾU doanh thu/khách (O2_arpa) < 3,71 tr TRONG 2 tháng VÀ ≥ 10 VP THÌ thiết kế lại gói giá VP lớn, dừng mở rộng KHÔNG THÌ không giảm phí dưới giá sàn chi phí để kéo thêm khách.
5. NẾU rời bỏ (K2_churn) > 6% TRONG 2 tháng VÀ ≥ 10 VP THÌ gọi 100% VP huỷ trong 7 ngày, sửa gốc KHÔNG THÌ không tăng ngân sách bán hàng để bù số huỷ.

- GUARDRAIL: Khi đẩy O1_review xuống để giảm chi phí, tỷ lệ hoá đơn sai sót lọt qua không được tăng quá 1% so với tháng trước; vượt thì không tính là thắng.
- LUẬT CHẠY ĐẦU TIÊN: Luật 1 — TTFV giả định 34 ngày > 30 (đỏ) trên 12 VP mới cùng đợt ký (≥ 3), đủ điều kiện ngay tháng đầu; O2_arpa cũng đỏ (3,31 tr) nhưng cần 2 tháng liên tiếp nên Luật 4 chưa chạy.

## Cổng 90 ngày

| Cổng | Chỉ số | Ngưỡng | Bằng chứng | Nếu trượt |
|---|---|---|---|---|
| Ngày 30 | L1_ttfv · TTFV | trung vị ≤ 21 ngày trên 5 VP đầu | log triển khai: ngày ký → ngày đẩy lô hoá đơn thật đầu tiên của 5 VP | FIX: thiết kế lại onboarding (đi cùng tuần đầu, mẫu import sẵn) |
| Ngày 60 | O1_review | ≤ 31% trên ≥ 20.000 hoá đơn | log hệ thống đếm hoá đơn tự động vs chuyển người kiểm | PIVOT: thu hẹp phân khúc về VP có hoá đơn điện tử sạch, bỏ nhóm giấy/viết tay |
| Ngày 90 | K1_gm · biên gộp | ≥ 62,3% trên toàn tập khách trả tiền | báo cáo tài chính tháng (doanh thu − chi phí mỗi việc × số hoá đơn) | KILL: dừng mở rộng SổSạch, trả phần tiền mặt còn lại |

- KILL CRITERIA: Nếu đến 31/03/2027 (90 ngày từ 01/01/2027) biên gộp vẫn < 62,3% hoặc trung vị TTFV > 30 ngày trên ≥ 20 văn phòng, dừng SổSạch và trả lại phần tiền mặt còn lại.

## Chưa đo được

| Chỉ số | Cần gì để đo | Khi nào có số |
|---|---|---|
| L2_seat · Tỷ lệ nhân viên nhập liệu hoạt động tuần | Gắn sự kiện đăng nhập / đẩy hoá đơn theo từng tài khoản user trong văn phòng | 12/01/2027 (sau 2 chu kỳ đo) |
| K2_churn · Tỷ lệ rời bỏ văn phòng | Chờ ≥ 1 chu kỳ gia hạn hợp đồng; tháng đầu chưa VP nào tới hạn huỷ | 01/02/2027 |
