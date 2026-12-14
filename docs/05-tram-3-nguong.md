# Trạm 3 · Đặt ngưỡng · trạm nặng nhất

0:45–1:15 (30 phút) · File [`ngay-27/3-thresholds.md`](../ngay-27/3-thresholds.md) · **Cuối trạm: commit và push, TRƯỚC khi mở Khối 2**

**Hiểu.** Ngưỡng chỉ hợp lệ khi đến từ một trong ba nguồn:

| Nguồn | Là gì | Ghi ở cột Nguồn |
|---|---|---|
| **NGÀNH** | Benchmark có nguồn, trong deck Day 27 (RevenueCat, ICONIQ, mức đèn của bộ chỉ số) | `NGÀNH: <tên benchmark> · kiểm tra <dd/mm/yyyy>` |
| **TỰ TÍNH** | Suy ra từ kinh tế đơn vị của bạn (Khối 1, hoặc file Day 24 nếu làm bài D) | `TỰ TÍNH: xem phép tính <id>` |
| **TỰ ĐO** | Đo 2 chu kỳ rồi lấy làm mốc | `TỰ ĐO: chưa có mốc, đo 2 chu kỳ từ <ngày>, dự kiến có mốc ngày <ngày>` |

"Chắc 20% là ổn" không phải nguồn. Một ngưỡng có thể ghép hai nguồn (ví dụ xanh TỰ TÍNH, đỏ NGÀNH): ghi cả hai nhãn.

## Làm

1. Với từng chỉ số trong `2-metrics.csv`, ghi một dòng: `id`, mức **xanh / vàng / đỏ** (có đơn vị), **nguồn**, **một câu lý do**.
2. **TỰ TÍNH, phần quan trọng nhất.** Suy ngược từ Khối 1 (hoặc file Day 24 nếu làm bài D). Ví dụ câu hỏi để suy:
   - Muốn LTV/CAC ≥ 3 thì khách phải ở lại trung bình bao nhiêu tháng? Vậy tỷ lệ rời bỏ mỗi tháng tối đa là bao nhiêu?
   - Muốn hoàn vốn ≤ 12 tháng thì mỗi khách phải có tối thiểu bao nhiêu ghế đang dùng?
   - Muốn lãi gộp sau chia ≥ 40% thì chi phí AI mỗi phút tối đa là bao nhiêu?

   Ghi phép tính ra, ngắn gọn, ở mục `### <id>` dưới `## Phép tính TỰ TÍNH`: mỗi bước một dòng, có số, phép toán, dấu `=` hoặc `≈`. **Bắt buộc ít nhất 2 ngưỡng TỰ TÍNH.**
3. Với NGÀNH: dùng số trong deck (RevenueCat, ICONIQ) kèm ngày kiểm tra. Không có số ngành cho chỉ số đó thì đừng bịa: chuyển sang TỰ ĐO.
4. Với TỰ ĐO: ghi "chưa có mốc, đo 2 chu kỳ từ [ngày], dự kiến có mốc ngày [ngày]", và ô xanh / vàng / đỏ ghi `chưa có mốc`. Đây là câu trả lời hợp lệ.
5. Chép gọn ngưỡng vào cột `threshold` của tab `metrics`, xuất lại `2-metrics.csv`.
6. **Commit `3-thresholds.md` trước khi mở Khối 2.** Coach sẽ xem lịch sử commit.

```bash
git add ngay-27/3-thresholds.md ngay-27/2-metrics.csv
git commit -m "Tram 3: nguong"
git push
```

Làm trên web: sửa file ngay trên GitHub rồi bấm **Commit changes**; mỗi lần bấm là một commit. Mở tab **Commits** của repo, thấy commit ngưỡng rồi mới mở [docs/08](08-khoi-2-so-thang-dau.md).

## Prompt với AI

```text
You are auditing the thresholds on a startup metrics dashboard.
For each metric I give: METRIC | GREEN | YELLOW | RED | SOURCE | WHY.
[paste]
My unit economics: [paste Block 1 or your Day 24 numbers]

For each metric:
a) Classify my justification as PUBLISHED BENCHMARK, DERIVED FROM MY MODEL, OWN BASELINE, or VIBES. "Industry standard" with no source is VIBES.
b) For anything VIBES, show how I could derive it from my unit economics. Show the arithmetic.
c) Flag thresholds that look suspiciously round (10%, 20%, 50%) and ask whether they were computed or guessed.
d) Flag thresholds so loose the light would almost never turn red.
End with the one threshold most likely to be wrong, and why. Answer in Vietnamese.
```

**Soát lại.** AI tính sai số học khá thường xuyên. Tự bấm máy tính lại mọi phép tính AI đưa ra trước khi chép vào bài. Lỗi hay gặp: tính LTV trên doanh thu thay vì lãi gộp, quên trừ chi phí AI.

## Tránh

- Lấy benchmark làm mục tiêu: 21,1% là trung vị của một ngành đang chật vật, không phải đích đến.
- Đặt ngưỡng lỏng để luôn xanh.
- Ngưỡng tròn 10%, 20%, 50% không lý do. Tính ra hay đoán?

**Xong khi:** mọi chỉ số có xanh / vàng / đỏ, nguồn, một câu lý do; ít nhất 2 ngưỡng TỰ TÍNH có phép tính; file đã commit.

**Bị kẹt.** Không biết bắt đầu TỰ TÍNH từ đâu: viết lãi gộp mỗi khách mỗi tháng (giá − chi phí AI) trước, rồi đặt câu hỏi "muốn đạt mục tiêu công ty trong Khối 1 thì con số này phải lớn / nhỏ hơn bao nhiêu?".

**Tự kiểm:** mục "Trạm 3" hết `✗`; mục "Thứ tự commit" in `✓ Ngưỡng đã commit … dashboard chưa tô màu`.
