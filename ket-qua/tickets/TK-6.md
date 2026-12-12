# TK-6 · Nghi ngờ Cyclist ngược hướng (E1) ở lo3 chưa xác nhận camera

- **Mã:** TK-6
- **Batch:** lo3
- **Mức:** nhe
- **Trạng thái:** mở
- **Kiểu:** E1
- **Hiện tượng:** Lô `lo3` có `7/17` (`41,2%`) Cyclist ngược hướng `> 135°` so với Car gần nhất trong bán kính `8 m` (cao hơn mức `22,9%` của các lô khác), gồm box `s03f14:p17` lệch `177°` so với Car cách `5,7 m`.
- **Bằng chứng:** `batch_report.json` (`batch_rule_yaw` của `lo3`): `cyclist_rev_count = 7`, `cyclist_rev_n = 17`, `cyclist_rev_frac = 0,412` (so với `peer_cyclist_rev_frac = 0,229`), dưới ngưỡng bật cờ `0,6`; `car_pca_median_deg = 10,303°` (`≤ 30°`). `audit_log.csv` dòng 14: `s03f14:p17` lệch `177°` so với Car cách `5,7 m`, ghi `E1, nhe` dạng nghi ngờ vì chưa xem ảnh camera.
- **Ví dụ:** `lo3` `s03f14:p17` (Cyclist).
- **Tác động:** Tiềm ẩn sai hướng `180°` trên một nhóm nhỏ Cyclist (`7/17` box có Car lân cận `≤ 8 m`, trong tổng `38` Cyclist của `lo3`), tuy nhiên chưa đủ bằng chứng kết luận lỗi cả lô `L-YAW`.
- **Đề nghị:** Đội gán nhãn/model kiểm tra lại ảnh camera của `7` Cyclist bị nghi ở `lo3` (bắt đầu từ `s03f14:p17`) để xác nhận xem đó là xe đi ngược chiều thật hay lỗi dự đoán yaw `180°` của model trên class Cyclist.
- **Đã làm:** Không áp dụng phép xoay cả lô cho `lo3` (giữ nguyên bản gốc, quyết định `Release` với `L-NONE`); ghi phiếu theo dõi vì thiếu xác nhận camera.
