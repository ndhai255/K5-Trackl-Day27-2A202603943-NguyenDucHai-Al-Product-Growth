# Lab Ngày 27 · Operating Dashboard: đèn nào bật trước cho sản phẩm của bạn

120 phút · Làm cá nhân · Nộp link repo GitHub trước 23:59 cùng ngày học

Không cần code. Cần Google Sheets hoặc Excel, và một công cụ chat AI (ChatGPT, Claude hoặc Gemini, bản miễn phí là đủ) để **phản biện** bài của bạn. Dùng AI thoải mái, miễn là khai trong AI log. Không dán dữ liệu khách hàng thật hay thông tin mật vào công cụ AI công cộng.

## Đề bài

Sáng nay bạn thấy một bảng năm ô xanh và một công ty vẫn có thể chết. Chiều nay, sếp hỏi bạn:

> "Tuần nào mình cũng nhìn doanh thu. Em nói xem: mình nên nhìn con số nào để biết trước khi quá muộn, và nếu nó xấu thì làm gì?"

Trong 120 phút, bạn dựng một **Operating Dashboard một trang** cho một sản phẩm AI: chọn đúng đèn bật trước của mô hình, 6–8 chỉ số xếp ba tầng, ngưỡng có nguồn, 5 luật xử lý có vế cấm, và 3 cổng 90 ngày. Cuối bài, bạn tô màu dashboard bằng số tháng đầu và chỉ ra luật nào sẽ chạy đầu tiên.

Bạn đi qua 5 trạm. Mỗi trạm tạo ra một artifact mà trạm sau dùng tiếp:

```
1 Mô hình  →  2 Chỉ số + thẻ đèn  →  3 Ngưỡng  →  4 Luật xử lý  →  5 Cổng 90 ngày + tô màu
                                       │
                                       └─ commit ngưỡng TRƯỚC khi mở số tháng đầu (giống Day 21)
```

| Phần | Bạn làm gì | File | Điểm |
|---|---|---|---|
| §1 Mô hình | Một câu chốt loại có lý do, bảng chỉ số đánh dấu đo được / chưa đo được | `ngay-27/1-model.md` | 5 |
| §2 Chỉ số và thẻ đèn | 6–8 chỉ số, xếp đúng tầng, có đèn bật trước, ít nhất 2 chỉ số báo sớm, 1 chỉ số chi phí AI, mỗi chỉ số đủ thẻ đèn | `ngay-27/2-metrics.csv` | 20 |
| §3 Ngưỡng | Mỗi chỉ số có xanh / vàng / đỏ, nguồn và một câu lý do; ít nhất 2 ngưỡng TỰ TÍNH kèm phép tính | `ngay-27/3-thresholds.md` | 25 |
| §4 Luật xử lý | 5 luật đủ NẾU / TRONG / THÌ / KHÔNG THÌ, ít nhất 2 luật ngừng | `ngay-27/4-rules.md` | 25 |
| §5 Cổng và dashboard | 3 cổng mỗi cổng một chỉ số, có số, có bằng chứng; kill criteria; dashboard đã tô màu bằng số tháng đầu | `ngay-27/5-dashboard.md` | 15 |
| §6 Trung thực và AI log | Mục "chưa đo được" viết thật; AI làm gì, bạn làm gì, bạn kiểm lại thế nào | `5-dashboard.md`, `AI_SUPPORT_LOG.md` | 10 |

Bài chấm **lý do**, không chấm con số. Một ngưỡng nào cũng có thể đủ điểm nếu lập luận đứng được. Một ngưỡng không có lý do thì không có điểm, kể cả khi nó đúng. Thang điểm chi tiết: [RUBRIC.md](../RUBRIC.md).

> Một mức cảnh báo không có lý do thì không phải mức cảnh báo. Đó là một điều ước.

## Thuật ngữ cần nhớ (từ video và buổi present)

| Thuật ngữ | Nghĩa | Nguồn |
|---|---|---|
| Lagging indicator | Chỉ số kết quả: chỉ đổi sau khi chuyện đã xảy ra xong (doanh thu, LTV, gia hạn) | Video 01–02, present Part 01 |
| Leading indicator | Chỉ số báo sớm: đổi theo ngày, tuần, báo trước cho một chỉ số kết quả cụ thể | Video 02, present Part 02 |
| Operating metric | Chỉ số vận hành: thứ đội kéo được bằng việc làm hằng tuần | Present Part 02 |
| Thẻ đèn | 6 thông tin của một chỉ số dùng được: định nghĩa, công thức, nhịp đo, ngưỡng, báo trước cho, đỏ thì làm gì | Present Part 02 |
| NGÀNH / TỰ TÍNH / TỰ ĐO | Ba nguồn hợp lệ của ngưỡng: benchmark có nguồn / suy ra từ mô hình kinh tế / số lịch sử của chính bạn | Present Part 02 |
| Decision rule | Luật xử lý: NẾU … TRONG … (VÀ …) THÌ … KHÔNG THÌ … | Video 04, present Part 03 |
| Luật ngừng | Luật mà vế THÌ bảo bạn dừng một việc đang làm | Present Part 03 |
| Guardrail | Chỉ số không được xấu đi khi bạn đẩy chỉ số khác | Day 20, present Part 03 |
| Natural frequency | Nhịp dùng tự nhiên: không ai nhắc thì bao lâu khách tự cần tới sản phẩm một lần | Video 03, Day 20 |
| Time-to-first-value | Từ lúc ký tới lúc khách thấy kết quả đo được | Present Part 04 |
| Partner activation | % đối tác đã ký thật sự đưa người dùng tới | Present Part 04 |
| Gate · Go / Fix / Pivot / Kill | Ngày hẹn trước để quyết, và bốn lựa chọn duy nhất ở mỗi cổng | Video 05, present Part 05 |

## Deck Day 27

Bài dùng hai thứ trong **deck Day 27** (lấy ở chỗ lớp phát tài liệu Ngày 27 trên LMS; chưa thấy thì hỏi TA):

- slide **"Bộ chỉ số B2C / B2B / B2B2C"**: thực đơn chỉ số của từng mô hình, dùng ở Trạm 1 và Trạm 2;
- các **benchmark ngành** (RevenueCat, ICONIQ) và mức đèn trong bộ chỉ số: nguồn NGÀNH ở Trạm 3, ghi kèm ngày bạn kiểm tra.

Repo này không chép lại số của deck. Không có số ngành cho chỉ số của bạn thì đừng bịa: dùng TỰ TÍNH hoặc TỰ ĐO.

## Chuẩn bị (trước giờ lab, 5 phút)

- Mở một Google Sheet mới. Tạo sẵn các tab: `metrics`, `thresholds`, `rules`, `dashboard`. Sheet là chỗ nháp của bạn; bài nộp là các file trong `ngay-27/`.
- Mở một cửa sổ chat AI, đặt tên **Chat Phản biện**. Chat này không viết bài thay bạn. Bạn viết trước, rồi dán vào cho nó soi. Các prompt ở từng trạm giữ nguyên tiếng Anh để không lệch nghĩa.
- Nếu làm sản phẩm của chính bạn: mở lại file Day 24 (giá, chi phí mỗi việc, CAC, runway) và M1 của Day 17–20.
- Tạo repo theo [SUBMISSION](../SUBMISSION.md) ngay từ đầu. Trạm 3 cần commit trước khi mở số tháng đầu.

## Cách dùng file

| File | Trạm | Cách điền |
|---|---|---|
| `ngay-27/1-model.md` | 1 | Điền sau dấu `:` của các dòng có sẵn; thêm dòng vào bảng bộ chỉ số |
| `ngay-27/2-metrics.csv` | 2 (2 cột cuối: 3, 4) | Điền tab `metrics` trong Google Sheet, rồi xuất CSV đè lên file này (cách xuất: [docs/04](04-tram-2-chi-so.md#xuất-csv)) |
| `ngay-27/3-thresholds.md` | 3 | Mỗi chỉ số một dòng bảng; mỗi ngưỡng TỰ TÍNH một mục phép tính. **Commit trước khi mở Khối 2** |
| `ngay-27/4-rules.md` | 4 | Mỗi luật một mục `## Luật N`; luật ngừng thêm `⏹` cuối tiêu đề |
| `ngay-27/5-dashboard.md` | 5 | Đúng khung một trang của đề, đã chia ô để script đọc được |
| `ngay-27/AI_SUPPORT_LOG.md` | cả bài | Mỗi lần dùng AI một dòng |
| `README.md` | 0, 5 | Mục 1: thông tin người nộp; mục 2: 3 dòng trả lời sếp |

- **Giữ nguyên chữ trước dấu `:`, tiêu đề mục và tiêu đề cột.** Script đọc theo các nhãn đó. Phần trong `<!-- … -->` là gợi ý: viết đè lên hoặc xoá đi, không cần giữ.
- **`id` chỉ số** đặt ngắn, không dấu, không cách (ví dụ `L1`, `L2`, `O1`, `G1`) và dùng **cùng một id** ở cả 5 file.
- **Màu** viết HOA: `XANH`, `VÀNG`, `ĐỎ`, `XÁM`. XÁM là chỉ số chưa tính được từ số tháng đầu.
- **Số** viết kiểu Việt (`5,6%`, `99.000đ`) hay kiểu Mỹ đều được; giữ một kiểu trong cả bài.

## Phản biện bằng AI

Mỗi trạm có một prompt mẫu cho Chat Phản biện. Quy tắc chung:

- Bạn **viết trước**, rồi dán bài của bạn vào. Chat này không viết bài thay bạn.
- AI hay tính sai số học: **tự bấm máy tính lại** mọi phép tính trước khi chép vào bài.
- AI hay đề xuất thêm chỉ số: chỉ nhận khi viết được cột `predicts` và có người đi lấy số.
- Với mỗi điểm AI chỉ ra, bạn quyết: sửa, hay giữ nguyên và ghi lý do. Không chép nguyên luật AI viết lại; viết lại bằng lời của bạn.
- Ghi vào [AI log](../ngay-27/AI_SUPPORT_LOG.md): việc nào AI làm, việc nào bạn làm, bạn kiểm lại thế nào, gợi ý nào bị từ chối.

## Bản 90 phút

Giảng viên có thể chạy bản rút gọn:

| Phút | Việc |
|---|---|
| 0–5 | Coach mở đầu, học viên chọn bài |
| 5–12 | Trạm 1 · Mô hình |
| 12–30 | Trạm 2 · Chỉ số và thẻ đèn |
| 30–52 | Trạm 3 · Ngưỡng, commit |
| 52–78 | Trạm 4 · Luật xử lý |
| 78–90 | Trạm 5 · Cổng, tô màu, nộp |

Bản 90 phút: bắt buộc chọn A, B hoặc C; đúng 6 chỉ số; 4 luật thay vì 5 (vẫn ít nhất 2 luật ngừng); bỏ prompt ở Trạm 5. **Không** bỏ phần ngưỡng TỰ TÍNH và **không** bỏ bước commit ngưỡng trước khi tô màu.

## Mang về sau khóa học

- Dashboard này là giả thuyết. Sau 2 chu kỳ, kiểm lại xem chỉ số báo sớm có thật sự đi trước chỉ số kết quả không. Không thì đổi chỉ số khác (video 02).
- Họp tuần chỉ cần 30 phút: chỉ số nào đổi màu, luật nào kích hoạt, ai làm gì (`python3 scripts/tom_tat.py` in nhanh cả bảng). Họp cổng mỗi 30 ngày, mời một người ngoài; người báo cáo con số không nên là người đặt ngưỡng cho con số đó.
- Day 28 sẽ thêm giá, kênh và bằng chứng bán hàng. Mỗi lựa chọn đó cần một đèn trên dashboard này.
