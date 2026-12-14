# Nộp bài · Ngày 27

**Làm cá nhân.** Mỗi người một repo, tự điền các file trong `ngay-27/`, tự nộp link trên LMS **trước 23:59 cùng ngày học**.

1. Từ repo lớp [VinUni-AI20k/K5-Track1-Day27-AI-Product-Growth](https://github.com/VinUni-AI20k/K5-Track1-Day27-AI-Product-Growth), chọn **Use this template → Create a new repository**. Tạo repo **Public** tên `K5-Track1-Day27-MaHocVien-HoVaTen-AI-Product-Growth` (thêm tên lab vào cuối), viết không dấu, không cách; ví dụ `K5-Track1-Day27-2501234-NguyenVanAn-AI-Product-Growth`. Không có nút template thì tạo repo riêng rồi sao chép nội dung repo lớp. Clone về máy và chạy `python3 check_setup.py` (Windows: `py check_setup.py`). **Tạo repo ngay từ đầu buổi:** Trạm 3 cần commit trước khi mở số tháng đầu.
2. Làm trên nhánh `main` của repo bạn. Không mở pull request vào repo đề bài.
3. **Commit theo trạm**, tối thiểu là:

| Khi nào | Commit gì | Vì sao |
|---|---|---|
| Hết Trạm 3, **trước khi mở [Khối 2](docs/08-khoi-2-so-thang-dau.md)** | `ngay-27/3-thresholds.md` (và `2-metrics.csv`) | Coach mở lịch sử commit: ngưỡng phải có trước màu |
| Hết Trạm 5 | `ngay-27/5-dashboard.md`, `4-rules.md`, `README.md` | Dashboard tô màu ở commit **sau** commit ngưỡng |
| Trước hạn nộp | Phần còn lại, `AI_SUPPORT_LOG.md` | Coach chấm commit cuối trước hạn |

```bash
git add ngay-27/3-thresholds.md ngay-27/2-metrics.csv
git commit -m "Tram 3: nguong"
git push
```

4. **Tab `metrics` → `2-metrics.csv`.** Xuất CSV theo [bảng ở docs/04](docs/04-tram-2-chi-so.md#xuất-csv), giữ **đúng tên và chỗ** `ngay-27/2-metrics.csv`, mã hoá UTF-8. Không nộp link Google Sheets, file `.xlsx` hay ảnh chụp thay cho file `.csv`.
5. Trước khi đẩy lần cuối, chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

Windows (PowerShell):

```powershell
$env:PYTHONUTF8 = "1"
py scripts/tom_tat.py
py scripts/kiem_nop_bai.py
```

6. Dán link repo vào bài **Lab Submission** của ngày 27 trên LMS (ngay sau bài lab), trước 23:59 cùng ngày học. Link có dạng `https://github.com/ten-github-cua-ban/K5-Track1-Day27-2501234-NguyenVanAn-AI-Product-Growth`.

| Mốc | Phải có | Chấm |
|---|---|---|
| Hết Trạm 3 (khoảng 1:15) | Commit có `3-thresholds.md` đã điền ngưỡng, **trước** mọi commit có màu ở `5-dashboard.md` | Mã 3c, [RUBRIC](RUBRIC.md) |
| 23:59 cùng ngày học, repo của bạn | README mục 1–2; đủ 6 file trong `ngay-27/` | [100 điểm](RUBRIC.md#thang-100-điểm), chấm từng người |

## Lối chỉ dùng trình duyệt (không cài gì)

Dùng khi máy không có Git hay Python. Lối này không chạy được script: tự soát 9 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp).

1. Ở repo lớp, bấm **Use this template → Create a new repository**, đặt tên như bước 1, chọn **Public**.
2. Sửa các file `.md` ngay trên web: mở file, bấm biểu tượng **bút chì (Edit)**, sửa, rồi **Commit changes**. Mỗi lần bấm **Commit changes** là một commit.
3. `2-metrics.csv`: xuất từ Google Sheets như bước 4, rồi vào thư mục `ngay-27/` trên GitHub, bấm **Add file → Upload files**, kéo file vào, **Commit changes**. Tải lên ở thư mục gốc là sai chỗ: script và coach chỉ đọc file trong `ngay-27/`.
4. **Thứ tự:** commit `ngay-27/3-thresholds.md` xong, mở tab **Commits** của repo để thấy commit đó, rồi mới mở Khối 2 và sửa `5-dashboard.md`.
5. Nộp link repo trên LMS như bước 6.

Cấu trúc sau khi làm xong:

```
K5-Track1-Day27-2501234-NguyenVanAn-AI-Product-Growth/
├── README.md               ← mục 1: họ tên, mã HV, lớp, bài đã chọn (A/B/C/D) · mục 2: 3 dòng trả lời sếp
└── ngay-27/
    ├── 1-model.md          ← §1 câu chốt loại, bảng đo được / chưa đo được
    ├── 2-metrics.csv       ← §2 thẻ đèn (xuất từ tab metrics)
    ├── 3-thresholds.md     ← §3 ngưỡng, nguồn, phép tính · commit TRƯỚC khi có màu ở 5-dashboard.md
    ├── 4-rules.md          ← §4 5 luật, guardrail
    ├── 5-dashboard.md      ← §5 một trang, đã tô màu, cổng, kill criteria, chưa đo được
    └── AI_SUPPORT_LOG.md   ← §6
```

Mở link repo bằng cửa sổ ẩn danh trước khi nộp để chắc chắn coach đọc được. Repo Public: không đưa dữ liệu khách hàng thật, số điện thoại hay thông tin cá nhân của người khác. Làm bài D: số phải tự tạo hoặc đã ẩn danh. Mã học viên chỉ ghi của bạn.
