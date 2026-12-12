# TK-2 · Lô lo4 bị co kích thước Car (L-SIZE)

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ `135` box Car của `lo4` bị co nhỏ đều `~0,86` lần theo cả 3 chiều (`3,54×1,49×1,27 m`), khiến `0,0%` Car nằm trong Bảng 4.3 (so với `57,4%` ở 5 lô khác).
- **Bằng chứng:** `batch_report.json` (`batch_rule_size`): Car `n = 135`, tỉ lệ `l/w/h` so với trung vị 5 lô khác là `0,877 / 0,856 / 0,852`, gợi ý `scale = ×1,16`; trong khi Cyclist (`n = 30`) bình thường (`1,007 / 0,981 / 1,011`, `96,7%` trong Bảng 4.3). Đáy−đất Car `+0,09 m` (bình thường) nhưng điểm LiDAR cao hơn đỉnh box `+0,11 m` (lô khác `−0,10 m`). `audit_log.csv` dòng 16, 17, 18, 19: `4/4` box soi vòng 2 là `E3` chính. Không xem ảnh camera (chỉ soi số liệu LiDAR).
- **Ví dụ:** `s05f09:p1` (Car dài `2,43 m` so với Bảng 4.3 `3,8–5,3 m`, điểm vượt đỉnh `0,10 m`), `s03f52:p15` (Car `3,55×1,55×1,28 m`, `score = 0,93`, cả 3 cạnh dưới Bảng 4.3, điểm vượt đỉnh `0,14 m`), `s02f27:p19` (Car `3,04×1,42×1,21 m`).
- **Tác động:** Ảnh hưởng toàn bộ `135` box Car (`≤ 50 m`) của `lo4`; nếu Release nguyên bản sẽ làm mọi box Car hụt kích thước và cắt mất phần nóc/thân xe (tạo `49` cờ `E3`).
- **Đề nghị:** Kiểm tra lại anchor/head hồi quy kích thước hoặc hậu xử lý cho riêng class Car của model pre-label sinh `lo4`.
- **Đã làm:** Đã phóng `135` box Car trong `lo4_fixed.json` với `scale_l = scale_w = scale_h = 1,16` và `--keep-base` (`fix_log.csv` dòng 3). Sau sửa: tỉ lệ `l/w/h` đạt `1,015 / 0,993 / 0,988`, Car trong Bảng 4.3 tăng `0,0% → 52,6%` (lô khác `57,7%`), cờ `E3` giảm `49 → 2`, `batch_report_sau_sua.json` hết cờ; vòng 3 (`audit_log.csv` dòng 20–21) xác nhận kích thước đạt. Còn lại `3/9` box `E7` lẻ khác chiều trong QC (xem `TK-4`).
