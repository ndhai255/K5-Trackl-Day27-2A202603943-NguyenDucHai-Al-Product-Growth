# Trạm 1 · Chốt mô hình và lấy bộ chỉ số

0:10–0:20 (10 phút) · File [`ngay-27/1-model.md`](../ngay-27/1-model.md)

**Hiểu.** Mỗi mô hình có một đèn bật trước. Chọn sai mô hình thì cả dashboard canh nhầm chỗ.

## Làm

1. Trả lời ba câu theo **thực tế hôm nay**, không theo kế hoạch năm sau: ai trả tiền? ai dùng? nếu có bên trung gian, bạn có chạm được người dùng cuối không?
2. Viết một câu chốt loại kèm lý do. Mẫu: "Chúng tôi là B2B2C vì tiền đến từ [X], người dùng thật là khách của [X], và chúng tôi chạm được họ qua [bề mặt cụ thể]."
3. Mở bộ chỉ số của mô hình mình (slide "Bộ chỉ số B2C / B2B / B2B2C" trong deck Day 27). Với từng chỉ số, đánh dấu một trong ba:

| Trạng thái | Cột 3 ghi gì |
|---|---|
| `Đo được hôm nay` | Số nằm ở đâu: bảng nào, báo cáo nào, Khối 1 hay Khối 2 của đề |
| `Chưa đo được, làm được trong 2 tuần` | Cần gì: gắn sự kiện, xuất báo cáo, chờ một chu kỳ … |
| `Chưa biết cách đo` | Vì sao chưa biết. Ghi thật, không giấu |

Làm bài A, B, C: đóng vai người vận hành công ty trong đề và hỏi "số này nằm ở hệ thống nào": Khối 1, bảng sự kiện của app, cổng thanh toán, CRM, hoá đơn nhà cung cấp mô hình, log tổng đài … **Chưa mở Khối 2** ở trạm này. Làm bài D: theo dữ liệu thật bạn đang có.

## Tránh

Chọn B2B2C vì nghe có đòn bẩy. Không chạm được người dùng cuối, không có dữ liệu và thương hiệu trước mặt họ thì bạn đang là nhà cung cấp cho một doanh nghiệp: dùng bộ B2B. Đó là chẩn đoán đúng, không phải hạ cấp.

Tự hỏi: "Ai ký séc? Ai mở app mỗi ngày? Hai người đó có phải một không?"

**Xong khi:** `1-model.md` có câu chốt loại và bảng đánh dấu đủ mọi chỉ số. Ô "chưa biết cách đo" được ghi thật, không giấu.

**Bị kẹt.** Không chắc B2B hay B2B2C: hỏi "khách hàng cuối là khách của ai? Bạn có dữ liệu của họ không? Họ có thấy tên sản phẩm của bạn không?". Chưa thấy slide bộ chỉ số: hỏi TA, trong lúc chờ thì làm câu 1–2.

**Tự kiểm:** `python3 scripts/kiem_nop_bai.py` (Windows: `py scripts/kiem_nop_bai.py`), mục "Trạm 1" hết `✗`.
