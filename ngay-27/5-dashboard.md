# Trạm 5 · Operating Dashboard

Cách làm: [docs/07](../docs/07-tram-5-cong-va-dashboard.md). **Chỉ tô màu sau khi đã commit `3-thresholds.md`**, bằng số tháng đầu ở [Khối 2](../docs/08-khoi-2-so-thang-dau.md) (bài D: số giả định, ghi rõ là giả định). Tô theo đúng ngưỡng đã commit, không sửa ngưỡng cho đèn xanh.

Màu viết HOA: `XANH`, `VÀNG`, `ĐỎ`, hoặc `XÁM` khi chưa tính được từ Khối 2 (chỉ số XÁM phải có trong mục "Chưa đo được"). Giữ nguyên chữ trước dấu `:` và tiêu đề cột để script đọc được. Cả trang phải vừa một trang.

- Sản phẩm: <!-- TODO: tên sản phẩm -->
- Loại: <!-- TODO: B2C / B2B / B2B2C, khớp 1-model.md -->
- Cập nhật: <!-- TODO: dd/mm/yyyy -->
- ĐÈN BẬT TRƯỚC: <!-- TODO: id · tên · hiện <số> · <MÀU> -->

## Chỉ số

| Tầng | id | Chỉ số | Hiện | Xanh / Vàng / Đỏ | Nguồn | Báo trước cho | Màu |
|---|---|---|---|---|---|---|---|
| BÁO SỚM | <!-- TODO --> | | <!-- TODO: số từ Khối 2, kèm phép tính ngắn --> | <!-- TODO: chép từ 3-thresholds.md --> | <!-- NGÀNH / TỰ TÍNH / TỰ ĐO --> | <!-- id --> | <!-- TODO --> |
| BÁO SỚM | | | | | | | |
| VẬN HÀNH | | | | | | | |
| VẬN HÀNH | | | | | | | |
| VẬN HÀNH | | | | | | | |
| KẾT QUẢ | | | | | | | |

## 5 luật (⏹ = luật ngừng)

<!-- Chép gọn mỗi luật của 4-rules.md thành MỘT dòng, đủ NẾU … TRONG … (VÀ …) THÌ … KHÔNG THÌ …, giữ ⏹. -->

1. <!-- TODO -->
2. <!-- TODO -->
3. <!-- TODO -->
4. <!-- TODO -->
5. <!-- TODO -->

- GUARDRAIL: <!-- TODO: chép từ 4-rules.md -->
- LUẬT CHẠY ĐẦU TIÊN: <!-- TODO: "Luật N", vì số nào trong Khối 2 vượt ngưỡng nào, trong khung thời gian của luật -->

## Cổng 90 ngày

Mỗi cổng đúng **một** chỉ số gác cổng, một ngưỡng có số, bằng chứng phải tồn tại (một file, một báo cáo, một log), và quyết định nếu trượt: FIX, PIVOT hay KILL. Ngày 30 là cổng **học**, không đặt mục tiêu doanh thu. FIX chỉ được dùng một lần cho cùng một vấn đề.

| Cổng | Chỉ số | Ngưỡng | Bằng chứng | Nếu trượt |
|---|---|---|---|---|
| Ngày 30 | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | <!-- TODO: FIX / PIVOT / KILL + việc gì --> |
| Ngày 60 | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |
| Ngày 90 | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

- KILL CRITERIA: <!-- TODO: một câu, có số, có ngày (dd/mm/yyyy) -->

## Chưa đo được

| Chỉ số | Cần gì để đo | Khi nào có số |
|---|---|---|
| <!-- TODO: id · tên --> | <!-- TODO --> | <!-- TODO: dd/mm/yyyy --> |
| | | |
