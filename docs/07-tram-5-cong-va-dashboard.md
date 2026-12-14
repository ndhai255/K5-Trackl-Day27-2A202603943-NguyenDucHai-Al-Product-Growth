# Trạm 5 · Cổng 90 ngày, tô màu và nộp

1:45–2:00 (15 phút) · File [`ngay-27/5-dashboard.md`](../ngay-27/5-dashboard.md), README mục 2 · Hoàn thiện và nộp trước 23:59 cùng ngày

## Làm

1. **3 cổng: ngày 30, 60, 90.** Mỗi cổng: đúng **một** chỉ số gác cổng, một ngưỡng có số, bằng chứng phải tồn tại (một file, một báo cáo, một log), và quyết định nếu trượt: **FIX, PIVOT hay KILL**. Ngày 30 là cổng **học**, không đặt mục tiêu doanh thu. FIX chỉ được dùng một lần cho cùng một vấn đề.
2. **Kill criteria:** một câu, có số, có ngày.
3. **Mở [Khối 2](08-khoi-2-so-thang-dau.md)** (sau khi đã commit ngưỡng). Tô màu từng chỉ số bằng số tháng đầu, theo **đúng ngưỡng đã commit**. Ghi phép tính ngắn ở cột "Hiện". Chỉ số nào chưa tính được từ Khối 2 thì để `XÁM` và ghi vào mục "Chưa đo được": cần gì để đo, khi nào có số. Bài D: tự đặt số giả định cho tháng đầu, ghi rõ "Giả định".
4. Chép gọn 5 luật (mỗi luật một dòng, giữ ⏹) và guardrail. Đối chiếu số Khối 2 với vế NẾU, TRONG, VÀ của từng luật: luật nào **đủ điều kiện** chạy trước? Ghi ở dòng `LUẬT CHẠY ĐẦU TIÊN`. Một chỉ số đỏ mà chưa đủ khung thời gian hay cỡ mẫu thì luật **chưa** chạy.
5. Viết **3 dòng trả lời sếp** ở README mục 2: đèn bật trước của sản phẩm là gì, đang màu gì; luật nào sẽ chạy đầu tiên; và bạn sẽ **không** làm gì.

Khung một trang của đề, `5-dashboard.md` đã chia sẵn thành các ô:

```
OPERATING DASHBOARD · [Tên sản phẩm] · Loại: [B2C/B2B/B2B2C] · Cập nhật: [ngày]
ĐÈN BẬT TRƯỚC: [tên] · hiện [số] · [màu]

BÁO SỚM      | chỉ số | hiện | xanh / vàng / đỏ | nguồn | báo trước cho | màu
VẬN HÀNH     | …
KẾT QUẢ      | …

5 LUẬT (⏹ = luật ngừng)
1. NẾU … TRONG … VÀ … THÌ … KHÔNG THÌ …
…
GUARDRAIL: …

CỔNG    | chỉ số | ngưỡng | bằng chứng | nếu trượt
Ngày 30 | …
Ngày 60 | …
Ngày 90 | …
KILL CRITERIA: …
CHƯA ĐO ĐƯỢC: [chỉ số] · cần gì để đo · khi nào có số
```

| Cổng chưa tốt | Vì sao |
|---|---|
| "Ngày 60: traction tốt" | Không có chỉ số, không có số: cổng này 0 điểm |
| "Ngày 30: doanh thu 50 triệu" | Ngày 30 là cổng học: bạn muốn biết điều gì mà hôm nay chưa biết? |
| "Ngày 90: activation và retention đạt" | Hai chỉ số: trượt một cái thì quyết thế nào? |

## Prompt với AI (tuỳ chọn, nếu còn giờ; bản 90 phút bỏ qua)

```text
Help me stress-test my 90-day gates.
MODEL TYPE: [...] · CURRENT STATE: [...] · NORTH STAR: [...] · RUNWAY: [...]
MY GATES: [paste]
For each gate: is it falsifiable? Is the evidence something that physically exists? Is day 30 about learning rather than revenue?
Then tell me which gate I am most likely to "FIX" twice, and what that would mean. Answer in Vietnamese.
```

**Xong khi:** dashboard vừa một trang, đã tô màu, có 3 cổng, kill criteria, mục "chưa đo được", và 3 dòng trả lời sếp.

## AI log

Ghi vào [`ngay-27/AI_SUPPORT_LOG.md`](../ngay-27/AI_SUPPORT_LOG.md) việc nào AI làm, việc nào bạn làm, và bạn kiểm lại thế nào. Ví dụ:

| Việc | AI hay bạn? | Kiểm lại thế nào |
|---|---|---|
| Phân tầng 8 chỉ số | AI soi, bạn quyết | AI đòi thêm "NPS"; từ chối vì không viết được cột `predicts` |
| Suy ngưỡng churn từ LTV/CAC | Bạn tính, AI kiểm | AI ra 8%, tự tính lại ra 5,6%; AI quên trừ chi phí AI |
| Red-team luật 3 | AI | Nhận điểm "false positive mùa Tết", nới cửa sổ từ 1 lên 2 tuần |

Không trừ điểm vì dùng AI nhiều. Chỉ trừ khi khai thiếu, hoặc không kiểm lại. Không dùng AI thì thay bảng bằng dòng `Không dùng AI trong bài này.`

## Nộp bài (trước 23:59 cùng ngày học)

1. Hoàn thiện phần còn dở, README mục 1–2, AI log.
2. Chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

   Windows: `$env:PYTHONUTF8 = "1"` rồi `py scripts/tom_tat.py` và `py scripts/kiem_nop_bai.py`.
3. Sửa hết dòng `✗`. Đọc từng dòng `!` và tự quyết sửa hay giữ.
4. Tự soi 9 câu cuối [RUBRIC](../RUBRIC.md#tự-soi-trước-khi-nộp).
5. Commit, push, mở repo bằng cửa sổ ẩn danh, rồi dán link repo vào LMS. Chi tiết: [SUBMISSION](../SUBMISSION.md).
