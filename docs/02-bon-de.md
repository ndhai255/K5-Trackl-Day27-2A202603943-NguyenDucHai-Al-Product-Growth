# Bước 0 · Chọn bài

0:00–0:10 (gộp vào 10 phút mở đầu) · Ghi lựa chọn ở README mục 1, dòng **Bài đã chọn**

Chọn một trong bốn. Mỗi bài A, B, C ứng với một mô hình và có hai khối số:

- **Khối 1, kinh tế đơn vị**: dùng từ đầu bài, ở trang này.
- **Khối 2, số tháng đầu**: chỉ mở ở Trạm 5, **sau khi đã commit ngưỡng**. Nằm ở trang riêng [docs/08](08-khoi-2-so-thang-dau.md). Đừng mở trước: ngưỡng đặt sau khi thấy số là đặt đích sau khi bắn.

| Lựa chọn | Mô hình | Khi nào chọn |
|---|---|---|
| A. Keeply · app AI ghi biên bản họp cho cá nhân | B2C | Muốn luyện đường giữ chân và nhóm dùng nặng |
| B. Harbor Docs · biên bản họp AI bán cho doanh nghiệp | B2B | Muốn luyện time-to-first-value và chu kỳ bán |
| C. Tổng đài AI đặt vé bán qua nền tảng phần mềm nhà xe | B2B2C | Muốn luyện partner activation và lãi gộp sau chia |
| D. Sản phẩm AI của chính bạn | tự chốt | Chỉ khi đã có giá, chi phí mỗi việc và CAC từ Day 24 |

Nếu chọn D: không dùng dữ liệu thật của khách. Repo để Public, số phải tự tạo hoặc đã ẩn danh. Không có Khối 2 thì ở Trạm 5 bạn tự đặt số giả định cho tháng đầu và ghi rõ là giả định. Bản 90 phút không chọn D.

Số trong bài A, B, C là **số của đề**. Ở cột nguồn, ghi rõ con số lấy từ Khối 1 (ví dụ "Khối 1: CAC 420.000đ"), không gắn nhãn TỰ ĐO cho số của đề.

---

## Bài A · Keeply (B2C)

Keeply là app AI nghe cuộc họp và viết biên bản. Khách cá nhân tự cài, tự trả. Gói miễn phí: 3 cuộc họp mỗi tháng.

**Khối 1 · kinh tế đơn vị**

| Mục | Số |
|---|---|
| Giá gói tháng | 99.000đ |
| Chi phí AI trung bình mỗi người trả tiền | 28.000đ/tháng |
| Chi phí AI của 10% người trả tiền dùng nặng nhất | 85.000đ/tháng mỗi người |
| Chi phí AI mỗi người dùng miễn phí | 2.500đ/tháng |
| CAC (quảng cáo) cho mỗi người trả tiền | 420.000đ |
| Mục tiêu của công ty | LTV/CAC ≥ 3 · hoàn vốn CAC ≤ 6 tháng |

---

## Bài B · Harbor Docs (B2B)

Harbor Docs bán cùng sản phẩm biên bản họp cho doanh nghiệp. Công ty ký hợp đồng năm theo số ghế rồi phát cho nhân viên.

**Khối 1 · kinh tế đơn vị**

| Mục | Số |
|---|---|
| Giá | 120.000đ/ghế/tháng, hợp đồng năm |
| Một khách trung bình | 40 ghế |
| Chi phí AI | 30.000đ/ghế đang dùng/tháng |
| Công triển khai mỗi khách | khoảng 12 triệu đồng (24 giờ kỹ sư) |
| CAC (người bán, demo, chạy thử) | 35 triệu đồng/khách |
| Chu kỳ bán trung bình | 14 tuần |
| Tiền còn đủ chạy | 9 tháng |
| Mục tiêu của công ty | hoàn vốn (CAC + triển khai) ≤ 12 tháng |

---

## Bài C · Tổng đài AI đặt vé qua nền tảng phần mềm nhà xe (B2B2C)

Một startup voice AI làm bot nghe hotline và đặt vé cho nhà xe. Họ hợp tác với một nền tảng phần mềm bán vé: nền tảng giới thiệu nhà xe đang dùng phần mềm của mình, hai bên chia đôi doanh thu. Người dùng cuối là hành khách gọi tới nhà xe. *Tình huống giả định, dựa trên mô hình của một startup voice AI Việt Nam; số đã đổi.*

**Khối 1 · kinh tế đơn vị**

| Mục | Số |
|---|---|
| Nhà xe trả | 1.200đ/phút đàm thoại |
| Chia cho nền tảng | 50% doanh thu từ nhà xe được giới thiệu |
| Chi phí AI (nhận giọng nói, mô hình ngôn ngữ, đọc giọng nói, tổng đài) | 380đ/phút |
| Chi phí tích hợp với phần mềm của nền tảng | một lần, đã làm xong |
| Mục tiêu của công ty | lãi gộp sau chia ≥ 40% |

---

## Bài D · Sản phẩm AI của chính bạn

**Khối 1** là file Day 24 của bạn: giá, chi phí mỗi việc, CAC, runway. Chép các số bạn dùng vào đầu `ngay-27/3-thresholds.md` (hoặc dẫn link tới file Day 24 trong repo Day 24 của bạn), để người chấm truy được nguồn của ngưỡng TỰ TÍNH.

**Khối 2** không có sẵn. Ở Trạm 5, bạn tự đặt số giả định cho tháng đầu và ghi rõ "Giả định" ngay ở ô "Hiện" của dashboard.
