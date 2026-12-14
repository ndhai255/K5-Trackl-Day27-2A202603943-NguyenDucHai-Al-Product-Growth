# Trạm 4 · Viết luật xử lý · trạm nặng nhất

1:15–1:45 (30 phút) · File [`ngay-27/4-rules.md`](../ngay-27/4-rules.md)

**Hiểu.** Khuôn của một luật:

| Vế | Ghi gì |
|---|---|
| **NẾU** | Chỉ số vượt mức nào, bằng số (lấy từ `3-thresholds.md`) |
| **TRONG / TRÊN** | Bao lâu, hoặc trên bao nhiêu khách. Một tuần xấu không phải xu hướng |
| **VÀ** | Mẫu đủ lớn, khi số dễ nhiễu. Tuỳ chọn |
| **THÌ** | Hành động bắt đầu bằng động từ, làm được sáng thứ Hai tới |
| **KHÔNG THÌ** | Điều bị **cấm**: chặn phản xạ sai. Là vế khó viết nhất |

KHÔNG THÌ là việc cấm làm, không phải nhánh "ngược lại".

## Làm

1. Chọn 5 chỉ số quan trọng nhất, ưu tiên chỉ số báo sớm. Mỗi chỉ số một luật; ghi `id` ở tiêu đề `## Luật N · <id>`.
2. Viết đủ các vế. Vế THÌ dùng động từ: **đóng băng, cắt, dừng, giới hạn, tách gói, đàm phán lại, gọi cho khách**. Không dùng: **xem xét, cân nhắc, đánh giá lại, theo dõi thêm**.
3. Với mỗi luật, tự hỏi: khi đèn này đỏ, phản xạ đầu tiên của tôi là gì? Viết phản xạ đó thành vế KHÔNG THÌ. Ba phản xạ hay gặp:

| Mô hình | Phản xạ hay gặp |
|---|---|
| B2C | Đổ thêm quảng cáo |
| B2B | Giảm giá |
| B2B2C | Ký thêm đối tác |

4. Đếm lại: ít nhất 2 trong 5 luật phải bảo bạn **ngừng** một việc đang làm. Đánh dấu `⏹` cuối tiêu đề luật ngừng.
5. Thêm ít nhất 1 **guardrail** ở mục `## Guardrail`: một chỉ số không được xấu đi khi bạn đẩy chỉ số chính (ví dụ phút tăng nhưng tỷ lệ chuyển người không được tăng).
6. Điền cột `red_action` của tab `metrics` (đỏ thì làm gì, luật số mấy), xuất lại `2-metrics.csv`.

| Viết chưa tốt | Vì sao |
|---|---|
| "Nếu retention xấu thì xem xét lại chiến lược." | Không có số, không có khung thời gian, vế THÌ không ai làm được sáng thứ Hai |
| "… THÌ pivot toàn bộ sản phẩm." | Hành động quá to: luật không bao giờ được thi hành |
| "… KHÔNG THÌ tiếp tục như cũ." | Đây là nhánh "ngược lại", không phải điều cấm |

## Prompt với AI (red-team từng luật)

```text
You are red-teaming a startup's decision rules. Find the situation where following each rule produces a bad outcome.
MY MODEL TYPE: [...]
MY RULES (IF <metric> <op> <threshold> FOR <period> AND <sample> THEN <action> ELSE-NOT <forbidden>):
[paste 5 rules]

For each rule:
1. FALSE POSITIVE: a realistic case where the metric crosses the threshold but the business is fine. Is my window long enough?
2. FALSE NEGATIVE: a case where the business is breaking but this rule never fires.
3. EXECUTABILITY: would a 3-person team actually do THEN next Monday? If not, propose a smaller version.
4. GAMEABILITY: the easiest way for someone on my team to avoid triggering this rule without improving the business.
5. THE MISSING RULE: after all five, the one rule most conspicuously absent for my model type.
Answer in Vietnamese. Be concrete.
```

**Soát lại.** Với mỗi điểm AI chỉ ra, quyết định: sửa luật, hay giữ nguyên và ghi lý do. Không chép nguyên luật AI viết lại; viết lại bằng lời của bạn.

## Tránh

- Hành động quá to ("thì pivot toàn bộ sản phẩm" là luật không bao giờ được thi hành).
- Không có khung thời gian (một tuần xấu không phải xu hướng).
- Không có luật ngừng nào. Luật nào bảo bạn dừng chi tiền?

**Xong khi:** `4-rules.md` có 5 luật đủ vế, ít nhất 2 luật ⏹, ít nhất 1 guardrail, không luật nào kết thúc bằng "xem xét lại".

**Tự kiểm:** mục "Trạm 4" hết `✗`. Dòng `!` về KHÔNG THÌ hay luật ⏹: đọc lại luật đó rồi tự quyết.
