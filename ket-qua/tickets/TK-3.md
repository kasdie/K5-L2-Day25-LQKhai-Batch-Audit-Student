# TK-3 · Lô lo6 bị nâng độ cao (L-Z) trên toàn bộ lô

- **Mã:** TK-3
- **Batch:** lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ `192` box ở `lo6` bị nâng cao hơn mặt đất `~0,44 m` so với các lô khác, làm đáy box nổi khỏi đường và đỉnh box cao hơn điểm LiDAR trên cùng `~0,45–0,50 m`.
- **Bằng chứng:** `batch_report.json` (`batch_rule_base`): Car (`n = 128`) có đáy−đất `+0,518 m` vs peer `+0,079 m` (`d_rel = +0,439 m`), `top_gap = −0,500 m` vs peer `−0,099 m` (`d_top = −0,401 m`), đáy tuyệt đối `−1,23 m` (tham chiếu `−1,74 m`); Cyclist (`n = 59`) có đáy−đất `+0,555 m` vs peer `+0,116 m` (`d_rel = +0,439 m`), `top_gap = −0,451 m` vs peer `−0,122 m` (`d_top = −0,329 m`); gợi ý `dz = −0,45 m`. `audit_log.csv` dòng 26, 27, 28, 29: `3` `E2` chính và `1` `E2` nhẹ ở vòng 2. Không xem ảnh camera (chỉ soi số liệu LiDAR).
- **Ví dụ:** `s05f41:p12` (Car `11 m`, đáy cao hơn đất `+0,77 m`, đỉnh box cao hơn điểm `0,51 m`), `s05f41:p24` (đỉnh box cao hơn điểm trên cùng `0,90 m`), `s02f34:p24` (Car `41 m`, đỉnh box cao hơn điểm `0,41 m`, `score = 0,32`).
- **Tác động:** Ảnh hưởng toàn bộ `192` box của `lo6` (`128` Car, `59` Cyclist, `5` Pedestrian trong `≤ 50 m`), gây ra `135` cờ `E2` gốc; nếu Release nguyên bản sẽ làm sai cao độ 3D toàn lô.
- **Đề nghị:** Kiểm tra lại độ cao lắp đặt và tham số hiệu chuẩn trục `z` của cảm biến LiDAR cho chuỗi thu thập của `lo6`.
- **Đã làm:** Đã hạ toàn bộ `192` box trong `lo6_fixed.json` với `dz = −0,45 m` (`fix_log.csv` dòng 4). Sau sửa: đáy−đất Car giảm `+0,518 → +0,068 m`, Cyclist `+0,555 → +0,105 m`, `top_gap` Car `−0,500 → −0,061 m`, đáy tuyệt đối Car `−1,23 → −1,68 m`, cờ `E2` giảm `135 → 73`, `batch_report_sau_sua.json` hết cờ; vòng 3 (`audit_log.csv` dòng 30) xác nhận `s01f56:p7` khớp độ cao. Còn lại lỗi lẻ `E7` (`TK-4`) và `E6` (`TK-5`).
