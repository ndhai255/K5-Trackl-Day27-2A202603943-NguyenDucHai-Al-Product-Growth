# Trạm 4 · Luật xử lý

Cách làm: [docs/06](../docs/06-tram-4-luat.md). Khuôn: **NẾU** chỉ số vượt mức · **TRONG / TRÊN** bao lâu hoặc bao nhiêu khách · **VÀ** mẫu đủ lớn · **THÌ** hành động bắt đầu bằng động từ · **KHÔNG THÌ** điều bị cấm.

5 luật cho 5 chỉ số quan trọng nhất, ưu tiên chỉ số báo sớm. Phản xạ sai cần chặn của B2B là **giảm giá / chạy doanh số để bù**.

## Luật 1 · L1_ttfv ⏹
- NẾU: TTFV (L1_ttfv) > 30 ngày (đỏ)
- TRÊN: ≥ 3 văn phòng mới trong cùng một đợt ký
- THÌ: dừng nhận văn phòng mới vào hàng chờ triển khai, dồn 1 kỹ sư làm "onboarding đi cùng" trong tuần đầu cho tới khi trung vị TTFV ≤ 14 ngày.
- KHÔNG THÌ: không ký thêm hợp đồng mới để chạy doanh số khi đội triển khai đang quá tải, vì làm vậy chỉ kéo dài hàng chờ và tăng số văn phòng sẽ huỷ.

## Luật 2 · O1_review ⏹
- NẾU: tỷ lệ hoá đơn cần người kiểm tra (O1_review) > 31% (đỏ)
- TRONG: 2 tuần liên tiếp
- VÀ: mỗi tuần xử lý ≥ 2.000 hoá đơn
- THÌ: dừng cho loại hoá đơn đang kéo tỷ lệ kiểm lên (ảnh mờ, viết tay) chạy luồng tự động, tách thành luồng người xử lý tính phí riêng, và sửa bộ đọc cho loại đó.
- KHÔNG THÌ: không bù bằng cách thuê thêm kế toán viên kiểm tra để giữ sản lượng, vì điều đó đẩy chi phí mỗi việc vượt trần 850đ và thủng biên gộp.

## Luật 3 · O3_aicost
- NẾU: chi phí AI mỗi hoá đơn (O3_aicost) > 400đ (đỏ)
- TRONG: 1 tháng, hoặc ngay khi tỷ giá / giá token đổi
- THÌ: cắt token đầu vào (nén và cắt ảnh, bỏ hướng dẫn thừa), gộp 2 lần gọi thành 1 ở nơi có thể, bật gửi theo lô giảm 50% cho hoá đơn không cần đọc ngay.
- KHÔNG THÌ: không chuyển sang mô hình lớn hơn để "đọc chắc hơn" khi chưa chứng minh được tỷ lệ kiểm giảm đủ bù phần token tăng thêm.

## Luật 4 · O2_arpa ⏹
- NẾU: doanh thu bình quân mỗi khách (O2_arpa) < 3,71 triệu/tháng (đỏ)
- TRONG: 2 tháng liên tiếp
- VÀ: trên ≥ 10 văn phòng trả tiền
- THÌ: thiết kế lại gói giá cho văn phòng lớn (bậc hoá đơn, cam kết tối thiểu), dừng mở rộng và hoãn tuyển thêm người cho tới khi doanh thu/khách về ≥ 3,97 triệu.
- KHÔNG THÌ: không giảm phí gói cơ bản xuống dưới giá sàn chi phí để kéo thêm khách, vì mỗi khách thêm dưới giá sàn làm NPV xấu nhanh hơn.

## Luật 5 · K2_churn
- NẾU: tỷ lệ rời bỏ văn phòng (K2_churn) > 6%/tháng (đỏ)
- TRONG: 2 tháng liên tiếp
- VÀ: mẫu ≥ 10 văn phòng trả tiền
- THÌ: gọi trực tiếp 100% văn phòng đã báo huỷ trong vòng 7 ngày, tìm lý do rời bỏ chung, sửa gốc đó trước khi ký khách mới.
- KHÔNG THÌ: không tăng ngân sách bán hàng để ký khách mới bù số rời bỏ, vì đó là đổ nước vào xô thủng và giấu mất nguyên nhân thật.

## Guardrail

- Khi đẩy O1_review (tỷ lệ cần người kiểm) xuống để giảm chi phí, tỷ lệ hoá đơn sai sót lọt qua (điểm đánh giá chất lượng) không được tăng quá 1% so với tháng trước; vượt mức đó thì việc giảm tỷ lệ kiểm không được tính là thắng và phải khôi phục bước kiểm.
- Khi đẩy O2_arpa lên bằng cách bán cho văn phòng lớn, tỷ lệ rời bỏ (K2_churn) của nhóm văn phòng nhỏ không được vượt 6%/tháng.
