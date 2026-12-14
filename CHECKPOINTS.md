# Các chặng và điểm tự kiểm · Ngày 27

Mỗi chặng có một điểm kiểm tra. Chưa qua thì ghi lại chỗ vướng và làm tiếp. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chuẩn bị | Repo đã tạo và clone; Google Sheet 4 tab; Chat Phản biện; deck Day 27 mở sẵn | `python3 check_setup.py` in `Sẵn sàng` |
| 0:00–0:10 | [Chọn bài](docs/02-bon-de.md) | README mục 1 | Dòng "Bài đã chọn" mở đầu bằng A, B, C hoặc D |
| 0:10–0:20 | [Trạm 1 · Mô hình](docs/03-tram-1-mo-hinh.md) | `ngay-27/1-model.md` | Script: mục "Trạm 1" hết `✗`. Câu chốt trả lời đủ: ai trả tiền, ai dùng, có chạm người dùng cuối không |
| 0:20–0:45 | [Trạm 2 · Chỉ số và thẻ đèn](docs/04-tram-2-chi-so.md) | Tab `metrics` → `ngay-27/2-metrics.csv` | Script: "Trạm 2" chỉ còn `✗` về cột `threshold`, `red_action`. 6–8 chỉ số, ≥ 2 báo sớm có `predicts`, ≤ 3 kết quả, có chỉ số chi phí AI |
| 0:45–1:15 | [Trạm 3 · Ngưỡng](docs/05-tram-3-nguong.md) | `ngay-27/3-thresholds.md` | Script: "Trạm 3" hết `✗`; **commit và push**; "Thứ tự commit" in `✓ Ngưỡng đã commit` |
| 1:15–1:45 | [Trạm 4 · Luật xử lý](docs/06-tram-4-luat.md) | `ngay-27/4-rules.md`; cột `red_action` | Script: "Trạm 4" hết `✗`. 5 luật đủ vế, ≥ 2 luật ⏹, có guardrail, không luật nào "xem xét lại" |
| 1:45–2:00 | [Trạm 5 · Cổng, tô màu](docs/07-tram-5-cong-va-dashboard.md) | `ngay-27/5-dashboard.md`; README mục 2 | Mở [Khối 2](docs/08-khoi-2-so-thang-dau.md) **sau** commit ngưỡng. Script: "Trạm 5" hết `✗`; "Thứ tự commit" in `✓ … dashboard tô màu ở commit sau` |
| Trước 23:59 cùng ngày | Hoàn thiện, nộp | `AI_SUPPORT_LOG.md`; link repo trên LMS | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` (không dùng Python: tự soát 9 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp)) |

`tom_tat.py` in cả dashboard của bạn theo tầng: chỉ số, giá trị hiện tại, màu, nguồn ngưỡng, `predicts`, 5 luật, đèn bật trước, kill criteria. Dùng nó khi dán bài vào Chat Phản biện, và sau khoá học khi họp tuần 30 phút. Script chỉ đọc, không sửa file.

`kiem_nop_bai.py` chỉ kiểm **hình thức**: đủ file, đủ cột, tỷ lệ tầng, nhãn nguồn và ngày, phép tính TỰ TÍNH có mặt, đủ vế luật theo thứ tự, luật ⏹, cổng, màu, mục chưa đo được, và thứ tự commit ngưỡng trước màu (đọc lịch sử git). Dòng `✗` là lỗi phải sửa; dòng `!` là dấu hiệu dễ mất điểm, đọc lại rồi tự quyết; dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết lập luận có đứng được, phép tính có đúng, hay vế KHÔNG THÌ có chặn đúng phản xạ. Phần đó bạn tự soi với Chat Phản biện, và coach chấm.

Coach kiểm repo của học viên bằng bản script của repo đề: `python3 scripts/kiem_nop_bai.py duong/dan/repo-hoc-vien`.
