# Trạm 2 · Chọn chỉ số, viết thẻ đèn

0:20–0:45 (25 phút) · Tab `metrics` trong Google Sheet → [`ngay-27/2-metrics.csv`](../ngay-27/2-metrics.csv)

**Hiểu.** Bảng lái được có 2–3 chỉ số báo sớm, 3–4 chỉ số vận hành, tối đa 3 chỉ số kết quả, và 1 chỉ số chi phí AI. Quá 8 là bảng không ai mở.

## Tự hỏi trước khi chọn

- Nếu mỗi tuần chỉ được nhìn một con số, đó là con số nào? (Gần như luôn là **đèn bật trước** của mô hình.)
- Với mỗi chỉ số báo sớm: nó báo trước cho chỉ số nào ở tầng dưới, trễ bao lâu?
- Nhịp dùng tự nhiên của sản phẩm là ngày, tuần hay tháng? Chỉ số "hoạt động" của bạn có khớp nhịp đó không?
- Nếu 10% người dùng tăng gấp ba lượng dùng, con số nào trên bảng của bạn đổi màu đầu tiên?

## Làm

1. Chọn **6–8 chỉ số**. Bắt buộc: có đèn bật trước của mô hình, **ít nhất 2 chỉ số báo sớm**, **ít nhất 1 chỉ số bắt được chi phí AI** trước khi nó hiện ra ở lãi gộp, **tối đa 3 chỉ số kết quả**.
2. Điền thẻ đèn vào tab `metrics`, mỗi chỉ số một dòng. Dòng 1 của tab là đúng 11 tên cột dưới đây (chép nguyên, tiếng Anh, chữ thường):

```
id,tier,name,definition,not_counted,formula,cadence,owner,predicts,threshold,red_action
```

| Cột | Ghi gì | Ví dụ dạng (không phải đáp án) |
|---|---|---|
| `id` | Mã ngắn, không dấu, không cách; dùng lại ở cả 5 file | `L1` |
| `tier` | `leading` / `operating` / `lagging` | `leading` |
| `name` | Tên chỉ số | Kích hoạt tuần đầu |
| `definition` | Đếm cái gì, khi nào: phải đọc được **một cách duy nhất** | % tài khoản mới làm xong 1 việc thật trong 7 ngày |
| `not_counted` | Không đếm cái gì | Mở app, dữ liệu mẫu, tài khoản nội bộ |
| `formula` | Tử số ÷ mẫu số | Tài khoản làm xong việc ÷ tài khoản mới trong tuần |
| `cadence` | Nhịp đo | Hằng tuần |
| `owner` | Ai đi lấy số | PM |
| `predicts` | Báo trước cho id nào ở tầng dưới, trễ bao lâu | `G1 · trễ 4–6 tuần` |
| `threshold` | **Điền ở Trạm 3**: chép gọn xanh / vàng / đỏ | `Xanh ≥ … · Vàng … · Đỏ < …` |
| `red_action` | **Điền ở Trạm 4**: đỏ thì làm gì (luật số mấy) | `Luật 1 ⏹: dừng …` |

3. Chỉ số nào không viết được cột `predicts` thì bỏ ra, hoặc chuyển xuống tầng kết quả (`lagging` được để trống `predicts`).
4. Cắt xuống đúng số bạn thật sự sẽ mở mỗi tuần.

## Prompt với AI (dán sau khi đã tự điền)

```text
You are a skeptical operating partner at a VC fund, reviewing a founder's metrics dashboard.

MY BUSINESS MODEL TYPE: [B2C / B2B / B2B2C]
MY PRODUCT IN ONE SENTENCE: [...]
MY METRICS (one per line: tier | name | definition | not counted | formula | predicts):
[paste]

Audit on five points. Be blunt.
1. TIER: classify each metric as LEADING, OPERATING or LAGGING. If more than half are lagging, say I am steering with a rear-view mirror.
2. PREDICTIVE CHAIN: for each metric I call leading, name the downstream metric it predicts and the realistic lag in weeks. If you cannot, call it decoration.
3. DEFINITION: find every definition that could be read two ways ("active", "resolved", "live"). Show both readings.
4. MISSING FOR MY TYPE: name up to 3 metrics operators of this exact model type watch that are absent here, and the blindness each creates.
5. AI COST: do I have a metric that catches inference cost getting out of control before gross margin shows it? If not, propose one.
Answer in Vietnamese. Do not compliment the dashboard.
```

**Soát lại.** AI hay đề xuất thêm chỉ số. Mỗi chỉ số AI gợi ý, bạn chỉ nhận khi viết được cột `predicts` và có người đi lấy số. Ghi vào AI log những gợi ý bạn từ chối và vì sao.

## Xuất CSV

| Làm bằng | Xuất |
|---|---|
| Google Sheets | Đứng ở tab `metrics` → **Tệp → Tải xuống → Giá trị được phân tách bằng dấu phẩy (.csv)**. Đổi tên file thành `2-metrics.csv`, chép đè vào `ngay-27/` |
| Excel | **File → Save As → CSV UTF-8 (Comma delimited) (*.csv)**, tên `2-metrics.csv`. Đừng chọn "CSV (Comma delimited)" thường: tiếng Việt sẽ hỏng |
| LibreOffice | **Save As → Text CSV**, Character set **Unicode (UTF-8)**, dấu phân cách `,` |

Ô có dấu phẩy (ví dụ `5,6%`) được phần mềm tự bọc trong ngoặc kép, không cần sửa tay. Mở lại file bằng trình soạn thảo (VS Code, Notepad) để chắc dòng đầu đúng 11 tên cột.

## Tránh

- Định nghĩa lỏng: "người dùng hoạt động" mà không nói làm gì. Mở app có tính không?
- Chép nguyên bộ chỉ số trong deck. Bộ trong deck là thực đơn, không phải suất ăn.
- Dashboard toàn chỉ số kết quả: doanh thu, LTV, lãi gộp, số khách. Hỏi "tuần này mình làm gì để con số này đổi?".

**Xong khi:** tab `metrics` có 6–8 dòng, đủ các cột trên, đúng tỷ lệ tầng, có 1 chỉ số chi phí AI.

**Tự kiểm:** mục "Trạm 2" chỉ còn `✗` về hai cột `threshold`, `red_action` (điền ở Trạm 3, 4).
