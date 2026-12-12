# TK-4 · Lỗi lẻ E7 lệch tâm khác chiều còn sót sau sửa trên lo1, lo4, lo6

- **Mã:** TK-4
- **Batch:** lo1, lo4, lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E7
- **Hiện tượng:** Sau khi đã sửa các lỗi cả lô và đưa phép dịch chung về `(0; 0) ×1,00`, mẫu QC và soi vòng 3 vẫn ghi nhận `8` box lệch tâm `> 0,4 m` theo các hướng ngẫu nhiên khác nhau (`3/13` ở `lo1`, `3/9` ở `lo4`, `1` ca vòng 3 và `1/9` QC ở `lo6`).
- **Bằng chứng:** `batch_report_sau_sua.json` không còn cờ và dịch chung `lo1`, `lo4` đều `(0; 0) ×1,00`. `qc.csv` dòng 5, 11, 13 (`lo1`: `3` `E7` chính khác chiều); dòng 36, 38, 40 (`lo4`: `3` `E7` chính khác chiều, khiến `qc_sample` gợi ý Rework `3/9 = 0,333`); dòng 55 (`lo6`: `s01f56:p23` `E7` chính). `audit_log.csv` dòng 31 (`lo6` vòng 3: `s01f43:p30` dịch `(+0,40; −0,60) m` tăng điểm `×3,6`). Không xem ảnh camera (chỉ soi số liệu LiDAR).
- **Ví dụ:** `lo1` `s01f59:p20` (Cyclist, `(−0,60; +0,05) m` `×1,35`), `s05f39:p6` (Car, `(+0,55; −0,10) m` `×1,418`), `s05f39:p24` (Cyclist, `(−0,05; +0,45) m` `×1,281`); `lo4` `s02f06:p27` (`(0,00; +0,45) m` `×1,253`), `s02f27:p11` (`(−0,10; −0,60) m` `×1,969`), `s04f07:p22` (`(+0,40; −0,35) m` `×1,994`); `lo6` `s01f43:p30` (`(+0,40; −0,60) m` `×3,6`) và `s01f56:p23` (`(+0,55; −0,05) m` `×1,325`).
- **Tác động:** Tỉ lệ lỗi `E7` chính lẻ đạt `23,1%` ở `lo1` (`3/13`), `33,3%` ở `lo4` (`3/9`) và `11,1%` ở `lo6` (`1/9` trong QC), xuất hiện ở cả Car và Cyclist; không sửa được bằng một phép dịch chung cho cả lô, làm tăng công chỉnh tâm thủ công khi hậu kiểm.
- **Đề nghị:** Cải thiện nhánh hồi quy tâm `(x, y)` của PointPillars cho các vật thể chỉ thấy một mặt hoặc thưa điểm, và thêm bước căn tâm theo mật độ điểm LiDAR trong hậu xử lý pre-label.
- **Đã làm:** Đã giữ quyết định `Release` cho `lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json` vì lỗi mang tính lẻ, khác chiều; chưa chỉnh tay từng box lẻ trong phiên sửa cả lô.
