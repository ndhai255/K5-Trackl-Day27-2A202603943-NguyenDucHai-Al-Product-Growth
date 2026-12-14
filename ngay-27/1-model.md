# Trạm 1 · Chốt mô hình và lấy bộ chỉ số

Cách làm: [docs/03](../docs/03-tram-1-mo-hinh.md). Trả lời theo **thực tế hôm nay**, không theo kế hoạch năm sau. Giữ nguyên chữ trước dấu `:` để script đọc được.

Bài D · **SổSạch** — trợ lý AI đọc hoá đơn đầu vào cho văn phòng kế toán dịch vụ (số kinh tế đơn vị lấy từ bài Day 24).

## Ba câu hỏi

- Ai trả tiền: Chủ / quản lý **văn phòng kế toán dịch vụ** (doanh nghiệp) ký hợp đồng và trả gói tháng 1.990.000đ + phí vượt hạn mức. Một doanh nghiệp trả, không phải cá nhân, không có đối tác chia doanh thu (Day 24: tỷ lệ chia đối tác 0%, bán trực tiếp).
- Ai dùng: **Nhân viên nhập liệu và kế toán viên** của chính văn phòng đó, dùng hằng ngày để đẩy ảnh/file hoá đơn qua SổSạch và duyệt kết quả. Người dùng và người trả tiền ở cùng một tổ chức nhưng **không cùng một người**: nhân viên dùng, chủ văn phòng trả.
- Chạm người dùng cuối: Không có bên trung gian — SổSạch bán thẳng cho văn phòng. Người dùng cuối (nhân viên nhập liệu) ta chạm trực tiếp qua **giao diện SổSạch và log sử dụng theo từng tài khoản**, nên đo được hành vi dùng của họ.

## Câu chốt loại

- Loại: B2B
- Câu chốt: Chúng tôi là B2B **vì** tiền đến từ văn phòng kế toán (một doanh nghiệp) theo hợp đồng gói tháng, người dùng thật là nhân viên nhập liệu của chính văn phòng đó, và không có trung gian nào đứng giữa — ta bán và phục vụ trực tiếp, chạm người dùng qua giao diện và log của sản phẩm. Không chọn B2B2C vì không có nền tảng/đối tác giới thiệu và chia doanh thu.

## Bộ chỉ số của mô hình: đo được hay chưa

Bộ chỉ số vận hành B2B (TTFV, kích hoạt ghế, giữ chân, biên gộp, hoàn vốn CAC, chu kỳ bán, chi phí AI). Cột "Trạng thái" chỉ dùng một trong ba cụm.

| Chỉ số | Trạng thái | Số nằm ở đâu / cần gì để đo |
|---|---|---|
| Thời gian tới giá trị đầu (TTFV) | Đo được hôm nay | Log triển khai: ngày ký → ngày đẩy lô hoá đơn thật đầu tiên (Khối 2 giả định tháng đầu) |
| Tỷ lệ nhân viên nhập liệu hoạt động tuần | Chưa đo được, làm được trong 2 tuần | Cần gắn sự kiện đăng nhập / đẩy hoá đơn theo từng tài khoản user trong văn phòng |
| Tỷ lệ hoá đơn cần người kiểm tra | Đo được hôm nay | Log hệ thống đếm hoá đơn tự động nhập thẳng vs chuyển kế toán viên (Day 24 sheet 1: B14 = 20%) |
| Doanh thu bình quân mỗi khách/tháng | Đo được hôm nay | Cổng thanh toán + bảng hoá đơn gói; suy từ Day 24 sheet 2 (giá, mix khách) |
| Chi phí AI mỗi hoá đơn | Đo được hôm nay | Hoá đơn nhà cung cấp mô hình + số hoá đơn xử lý; Day 24 sheet 1 (token, tỷ giá) |
| Biên lợi nhuận gộp | Đo được hôm nay | Day 24 sheet 4 (C7 = 68,8%) |
| Hoàn vốn CAC (tháng) | Đo được hôm nay | Day 24 sheet 4 (C12 = 3,3 tháng) |
| Tỷ lệ rời bỏ văn phòng (logo churn) | Chưa đo được, làm được trong 2 tuần | Cần ≥ 1 chu kỳ gia hạn hợp đồng; tháng đầu chưa có văn phòng tới hạn huỷ |
| Chu kỳ bán (lead → ký) | Chưa đo được, làm được trong 2 tuần | Cần log CRM theo từng cơ hội từ lúc tạo lead đến lúc ký |
| Net revenue retention (NRR) | Chưa biết cách đo | Chưa đủ khách gia hạn / mở rộng ghế để tính một cách có nghĩa; cần ≥ 2 quý dữ liệu gia hạn |
