# TK-1 · Lô lo1 bị dịch mặt bằng (L-XY) trên toàn bộ lô

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ box ở `lo1` bị lệch mặt bằng `(dx, dy) ≈ (+0,35; −0,35) m` so với đám mây điểm LiDAR, khiến phép dịch chung `(−0,35; +0,35) m` (độ dài `0,495 m`) làm tổng điểm LiDAR trong box tăng từ `29023` lên `43681` (`×1,505`).
- **Bằng chứng:** `batch_report.json` (`batch_rule_shift`, `n_boxes_used = 204`): Car `(−0,35; +0,35) m` tăng `24061 → 34894` (`×1,45`), Cyclist `(−0,40; +0,35) m` tăng `4819 → 8297` (`×1,722`), Pedestrian `(−0,50; +0,40) m` tăng `143 → 511` (`×3,573`), trong khi 5 lô khác đều `(0; 0) ×1,00`. `audit_log.csv` dòng 2, 3, 4, 5: `4/4` box soi vòng 2 đều lệch cùng chiều (`3` `E7` chính, `1` `E7` nhẹ). Không xem ảnh camera (chỉ soi số liệu LiDAR qua `src/soi_box.py`).
- **Ví dụ:** `s05f39:p32` (Car, dịch `(−0,35; +0,55) m` tăng điểm `×8,8`), `s04f15:p23` (Car, dịch `(−0,35; +0,35) m` tăng điểm `×3,4`), `s05f39:p19` (Car, dịch `(−0,55; +0,30) m` tăng điểm `×1,53`).
- **Tác động:** Ảnh hưởng toàn bộ `220` box của `lo1` (`141` Car, `69` Cyclist, `9` Pedestrian trong `≤ 50 m`); nếu Release nguyên bản sẽ làm sai lệch vị trí `~0,5 m` trên mọi vật thể.
- **Đề nghị:** Kiểm tra lại hiệu chuẩn ngoại trục `xy` của cảm biến LiDAR/hệ tọa độ đầu vào cho chuỗi thu thập của `lo1` trước khi chạy pre-label.
- **Đã làm:** Đã dịch toàn bộ `220` box trong `lo1_fixed.json` bằng `dx = −0,35 m`, `dy = +0,35 m` (`fix_log.csv` dòng 2). Sau sửa: tổng điểm LiDAR đạt `43732`, phép dịch tối ưu về `(0,00; 0,00) ×1,000`, `batch_report_sau_sua.json` hết cờ; xác minh vòng 3 (`audit_log.csv` dòng 6–7) xác nhận hết lệch hệ thống. Còn lại `3/13` box `E7` lẻ khác chiều trong QC (xem `TK-4`).
