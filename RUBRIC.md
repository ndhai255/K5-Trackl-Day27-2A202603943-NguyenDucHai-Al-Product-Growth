# Chấm điểm · Ngày 27

Bài chấm **lý do**, không chấm con số. Một ngưỡng nào cũng có thể đủ điểm nếu lập luận đứng được. Một ngưỡng không có lý do thì không có điểm, kể cả khi nó đúng. Màu trên dashboard xanh hay đỏ không ảnh hưởng điểm; dashboard toàn xanh là dấu hiệu ngưỡng quá lỏng.

Bài làm cá nhân, chấm **từng người**, trên repo của bạn, ở commit cuối trước hạn nộp (23:59 cùng ngày học). Thang 100 điểm, sáu phần giữ đúng số điểm của đề; tiêu chí con là cách repo chi tiết hoá để chấm nhất quán.

## Thang 100 điểm

Mỗi tiêu chí con chấm ba mức: **Đủ** (100%), **Một phần** (50%), **Không** (0). Giữ điểm lẻ 0,5. Mỗi tiêu chí có mã (1a, 1b, …); mọi quy tắc trên trang này chỉ áp vào mã được nêu.

### §1 · Mô hình · 5 điểm · `ngay-27/1-model.md`

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 1a | 3 | Câu chốt loại có lý do theo ba câu hỏi: ai trả tiền, ai dùng, có chạm người dùng cuối không, theo **thực tế hôm nay** | Có loại nhưng lý do thiếu một trong ba câu | Chọn loại theo kế hoạch tương lai; không có lý do |
| 1b | 2 | Bảng đo được / chưa đo được đủ mọi chỉ số của bộ chỉ số trong deck; ô "chưa biết cách đo" ghi thật | Thiếu vài chỉ số, hoặc cột "ở đâu / cần gì" bỏ trống | Không có bảng |

### §2 · Chỉ số và thẻ đèn · 20 điểm · `ngay-27/2-metrics.csv`

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 2a | 4 | Có đèn bật trước đúng mô hình, ghi trên dashboard | Có đèn bật trước nhưng không phải chỉ số báo sớm, hoặc không khớp mô hình đã chốt | Không chỉ ra đèn bật trước |
| 2b | 6 | Ít nhất 2 chỉ số báo sớm thật, mỗi cái có `predicts`: báo trước cho chỉ số nào, trễ bao lâu | Đủ 2 nhưng `predicts` mơ hồ (không có chỉ số đích hoặc độ trễ), hoặc chỉ 1 chỉ số báo sớm thật | Không có chỉ số báo sớm nào có `predicts` |
| 2c | 6 | Định nghĩa chặt, đọc được một cách duy nhất; có cột "không đếm" (`not_counted`) cho mọi chỉ số | 1–2 định nghĩa đọc được hai cách, hoặc thiếu `not_counted` ở 1–2 chỉ số | Định nghĩa lỏng ("người dùng hoạt động" không nói làm gì) ở ≥ 3 chỉ số |
| 2d | 4 | Có chỉ số chi phí AI bắt được chi phí trước khi nó hiện ra ở lãi gộp | Có chỉ số chi phí AI nhưng chỉ đọc được sau khi lãi gộp đã xấu | Không có |

**Giới hạn:** quá nửa là chỉ số kết quả: phần §2 tối đa 8/20. Chọn sai mô hình rõ ràng: phần §2 tối đa 10/20.

### §3 · Ngưỡng · 25 điểm · `ngay-27/3-thresholds.md`

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 3a | 10 | Mọi chỉ số có ba mức xanh / vàng / đỏ, nguồn và một câu lý do | Xem trừ điểm bên dưới | |
| 3b | 10 | Ít nhất 2 ngưỡng TỰ TÍNH kèm phép tính đúng, suy từ Khối 1 (hoặc file Day 24) | Đủ 2 nhưng một phép tính sai hoặc không truy được về Khối 1 | Xem trừ điểm bên dưới |
| 3c | 5 | Benchmark NGÀNH có ngày kiểm tra; `3-thresholds.md` commit **trước** khi tô màu `5-dashboard.md` | Một trong hai chưa đạt | Cả hai chưa đạt |

**Trừ điểm:** ngưỡng không lý do: trừ 3 điểm mỗi chỉ số (trừ trong 3a, tối đa hết 3a). Dưới 2 ngưỡng TỰ TÍNH: trừ 8. Số không truy được nguồn: phần §3 tối đa 10/25.

### §4 · Luật xử lý · 25 điểm · `ngay-27/4-rules.md`

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 4a | 10 | 5 luật đủ vế; vế THÌ bắt đầu bằng động từ, làm được tuần sau (2 điểm mỗi luật) | Luật thiếu vế KHÔNG THÌ: tối đa nửa điểm luật đó | Luật kết thúc bằng "xem xét lại": luật đó 0 điểm |
| 4b | 8 | Vế KHÔNG THÌ chặn đúng phản xạ sai của sản phẩm đó (B2C đổ thêm quảng cáo, B2B giảm giá, B2B2C ký thêm đối tác …) | KHÔNG THÌ có nhưng chung chung, hoặc là nhánh "ngược lại" | Không có KHÔNG THÌ |
| 4c | 4 | Ít nhất 2 luật ngừng (⏹) | 1 luật ngừng | Không có luật ngừng: trừ 8 |
| 4d | 3 | Có guardrail: chỉ số nào không được xấu đi khi đẩy chỉ số nào, mức nào | Có nhưng không có mức | Không có |

### §5 · Cổng và dashboard · 15 điểm · `ngay-27/5-dashboard.md`

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 5a | 8 | Mỗi cổng 30 / 60 / 90 đúng một chỉ số, có số, có bằng chứng tồn tại, có quyết định nếu trượt (FIX / PIVOT / KILL) | Cổng thiếu bằng chứng hoặc thiếu quyết định | Cổng kiểu "traction tốt": cổng đó 0 |
| 5b | 3 | Kill criteria một câu, có số và ngày | Có số hoặc có ngày | Không có |
| 5c | 4 | Dashboard tô màu đúng theo ngưỡng đã commit; chỉ ra luật chạy đầu tiên (dashboard và README mục 2) | Tô màu lệch ngưỡng ở 1–2 chỉ số, hoặc không chỉ ra luật chạy đầu tiên | Chưa tô màu |

**Trừ điểm:** mục tiêu doanh thu ở ngày 30: trừ 5.

### §6 · Trung thực và AI log · 10 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 6a | 5 | Mục "chưa đo được" (`5-dashboard.md`) thật: mỗi dòng có cần gì để đo và khi nào có số; khớp các chỉ số XÁM | Có nhưng thiếu "cần gì" hoặc "khi nào" | Để trống trong khi rõ ràng có chỉ số chưa đo |
| 6b | 5 | `AI_SUPPORT_LOG.md` rõ ranh giới AI làm gì, bạn làm gì, có kiểm lại; có ghi gợi ý bị từ chối và vì sao | Có ranh giới nhưng không nói kiểm lại thế nào | AI log một dòng |

Không trừ điểm vì dùng AI nhiều. Chỉ trừ khi khai thiếu, hoặc không kiểm lại. Đưa số AI gợi ý vào bài mà không kiểm thì chấm như số không có nguồn.

## Mức điểm

| Mức | Điểm | Ý nghĩa |
|---|---|---|
| Xuất sắc | 90–100 | Dán lên tường họp tuần được ngay |
| Tốt | 75–89 | Dùng được, cần siết 1–2 ngưỡng hoặc 1 luật |
| Đạt | 60–74 | Hiểu hệ thống, ngưỡng còn cảm tính |
| Cần làm lại | 40–59 | Sai một khái niệm lõi: dashboard toàn chỉ số kết quả, hoặc luật không hành động được |
| Chưa đạt | dưới 40 | Chưa đủ mức tối thiểu |

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Câu chốt loại có trả lời đủ ba câu: ai trả tiền, ai dùng, có chạm người dùng cuối không? |
| 2 | Quá nửa chỉ số của tôi có phải chỉ số kết quả không? Nếu có, tôi đang nhìn gương chiếu hậu. |
| 3 | Mỗi chỉ số báo sớm có cột `predicts` không? |
| 4 | Có ít nhất 1 chỉ số chi phí AI? |
| 5 | Mỗi ngưỡng có nguồn và một câu lý do? Ít nhất 2 ngưỡng TỰ TÍNH có phép tính? Benchmark có ngày kiểm tra? |
| 6 | `3-thresholds.md` có commit trước khi tô màu không? |
| 7 | Mỗi luật có vế KHÔNG THÌ? Có ít nhất 2 luật ⏹? Có luật nào kết thúc bằng "xem xét lại" không? |
| 8 | Mỗi cổng có đúng một chỉ số, có số, có bằng chứng? Ngày 30 có phải cổng học? |
| 9 | Mục "chưa đo được" có nội dung thật? |

`python3 scripts/kiem_nop_bai.py` (Windows: `py scripts/kiem_nop_bai.py`) kiểm **hình thức**: đủ file, đủ cột, đủ tỷ lệ tầng, đủ nguồn và nhãn nguồn, có phép tính TỰ TÍNH, đủ vế luật theo thứ tự, có luật ⏹, đủ cổng, màu viết đúng, mục chưa đo được không trống, và **thứ tự commit** ngưỡng trước màu. Dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết lập luận của bạn có đứng được không: 9 câu trên bạn tự trả lời, và coach chấm.
