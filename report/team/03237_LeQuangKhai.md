# Báo cáo cá nhân · Day 25

- **Họ và tên:** Lê Quang Khải
- **MSSV:** `03237`
- **Mã vai:** `P1`
- **Vai trò:** Phụ trách script (`src/batch_checks.py`, `scripts/fix_lot.py`, `src/soi_box.py`), giữ máy chung (đủ 6 lô), điều phối, slide (`ket-qua/present.pdf`).

## Phần việc đã làm

- Khởi tạo môi trường và dữ liệu đủ 6 lô trên máy chung (`P1`), giữ 2 task CVAT `D25-LQK-lo1`, `D25-LQK-lo2`; chạy kiểm tra số lượng box theo class (`check_setup.py --counts`) ở T2.
- Chạy đo công sửa mốc đối chiếu T1 (`prelabel.py cost`, `checks.py`) trên frame Day 24 `s01f02` (`19` box) để hỗ trợ `ket-qua/prelabel_report.md`.
- Viết và chạy [src/batch_checks.py](../../src/batch_checks.py) (`1,2 s` cho 6 lô), xuất [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/flags.csv](../../ket-qua/flags.csv), và viết [ket-qua/script_note.md](../../ket-qua/script_note.md); xây dựng `src/soi_box.py` để soi số liệu LiDAR cho cả nhóm.
- Thực hiện xoay vòng T4: vòng 1 đọc báo cáo script cho `lo1`, `lo2`; vòng 2 mở `4` box (`audit_log.csv`) và sửa `lo6` (`--dz -0.45`, `192` box → [ket-qua/lo6_fixed.json](../../ket-qua/lo6_fixed.json)); vòng 3 xác minh `1` box cho `lo5` (tổng `5` lượt `opened=Y`).
- Tổng hợp các tệp `*_fixed.json` trên máy chung, chạy lại [ket-qua/batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (0 cờ) và chấm QC cho `lo1` (`13` box) và `lo2` (`9` box) trong [ket-qua/qc.csv](../../ket-qua/qc.csv).
- Biên soạn slide trình bày 5 trang (`local/present.html` → `ket-qua/present.pdf`) và phối hợp hoàn thiện [report/team/group_report.md](./group_report.md).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Dùng pre-label trên frame Day 24 `s01f02` (`19` box) tiết kiệm `87,9%` công so với vẽ mới. | `pre → bản sửa`: giữ 17, sửa 1, xóa 1, thêm 1 (công `1,8`); `pre → v1`: 16/2/1/1 (công `2,3`); `sửa → v1`: 18/1/0/0 (công `0,5`). Lỗi thấy: `p16` Car→Cyclist (E4), `p15` lệch tâm `0,66 m` (E7), `p12` dài `+0,42 m`, `p14` đáy `−0,26 m`. | Rút bài học về `E2`/`E7` để thiết kế quy tắc đo cả lô ở T3. |
| Lô của tôi ở vòng 1 | `lo1`: nghi **L-XY** cả lô; `lo2`: **L-NONE** (không có lỗi hệ thống). | `lo1`: dịch chung tối ưu `(−0,35; +0,35)` m (`0,495 m`) tăng điểm LiDAR `29023 → 43681` (`×1,505`), Car `(−0,35; +0,35) ×1,45` và Cyclist `(−0,40; +0,35) ×1,72` cùng chiều. `lo2`: Car tỉ lệ `1,091/1,057/1,043` (không cả 3 `> 1,08`), đáy−đất `−0,01 m`, dịch `(0; 0)`, không có `pp_score`. | Chuyển `lo1`, `lo2` cho `P2` mở box kiểm chứng ở vòng 2. |
| Lô của tôi ở vòng 2 | `lo6`: xác nhận **L-Z** cả lô (box nổi), áp dụng sửa `--dz -0.45` cho `192` box. | Mở 4 box `lo6`: `s05f41:p12` Car (`11 m`) đáy cao hơn đất `+0,77 m`, đỉnh box cao hơn điểm `0,51 m`; `s05f41:p24` đỉnh cao hơn điểm `0,90 m`; `s02f34:p24` (`41 m`, `11` điểm, `score 0,32`) đỉnh hở `0,41 m`; `s02f34:p22` đáy `+0,29 m`. Cả 4 đều nổi so với vật. | Chạy `fix_lot.py --dz -0.45` ra `lo6_fixed.json`, giao `P2` xác minh trên 2 box mới ở vòng 3. |
| Lô của tôi ở vòng 3 | `lo5`: xác nhận **L-NONE**, không có lỗi cả lô. | Mở 1 box xác minh `lo5 s01f40:p10` Car ở `45 m` (`61` điểm): trục PCA lệch yaw `72°`, ghi `E1` nhẹ mức box (lẻ, chưa đủ chắc ở khoảng cách xa). Các chỉ số cả lô Car/Cyclist đều trong ngưỡng. | Ghi nhận lỗi lẻ vào nhật ký, giữ bản gốc `lo5` đưa vào QC. |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `L-Z` của starter (dùng đáy tuyệt đối so với `REF_BASE`, ngưỡng `0,25 m`) cho `lo1`, `lo3`, `lo4` là cảnh báo nhầm. | `lo1`/`lo4` Cyclist có đáy tuyệt đối `−1,18`/`−1,14 m` (tham chiếu `−1,56 m`) nhưng đáy−đất chỉ `+0,21 m` (trên vỉa hè/làn cao) và `top_gap` bình thường; `lo3` bị cờ do Pedestrian chỉ có `n=7` (`−1,73 m`). | Đổi `batch_rule_base` sang dùng đồng thời `d_rel` (đáy−đất so với peer), `d_top` ngược dấu và điều kiện `n ≥ 8` box. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo6 s02f34:p22` (Car) thoạt nhìn gần ngưỡng độ cao nên định bỏ qua, nhưng xem kỹ vẫn nằm trong lỗi nổi cả lô cần hạ chung. | Đáy `+0,29 m` (chỉ vượt nhẹ ngưỡng `0,25 m`), lại có điểm cao hơn đỉnh `0,78 m` và PCA `85°` gây nhiễu; nhưng khi đặt cạnh `s05f41:p12` (`+0,77 m`), `s05f41:p24` (hở đỉnh `0,90 m`) và trung vị cả lô Car `+0,518 m`, `lo6` bị nổi hệ thống. | Áp dụng `--dz -0.45` cho toàn bộ `192` box của `lo6` thay vì bỏ sót. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Tôi đã đổi thuật toán phát hiện `L-Z` từ đáy tuyệt đối sang cặp `d_rel` + `d_top` so với peer để loại cảnh báo giả ở `lo1`/`lo3`/`lo4`. Điều tôi còn phân vân là các trường hợp nghi `E1` ở khoảng cách xa (như `lo5 s01f40:p10` ở `45 m` PCA lệch `72°`) và `lo3` Cyclist ngược `7/17` vì chưa kiểm tra ảnh camera `(cập nhật sau T7)`.

**Quyết định đã đổi sau khi mở box:** `P1` bỏ cờ `L-Z` của starter cho `lo1`/`lo3`/`lo4` sau khi đối chiếu độ cao đáy với mặt đất (`rel_base`) và khoảng hở đỉnh (`top_gap`).

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? (Mã `L-*` và số đo xác minh)**
   Lỗi một box là sai lệch cục bộ, ngẫu nhiên ở từng đối tượng riêng lẻ (ví dụ một box bị lệch tâm hay nổi do địa hình), còn lỗi cả lô là sai lệch hệ thống lặp lại nhất quán theo cùng một hướng và biên độ trên toàn bộ một class hoặc cả lô khi so với các lô khác. Ví dụ mã `L-Z` ở `lo6`: trên `128` Car và `59` Cyclist, độ cao đáy so với mặt đất lệch hơn trung vị 5 lô khác `+0,439 m` ở cả Car (`+0,518` vs `+0,079 m`) lẫn Cyclist (`+0,555` vs `+0,116 m`), đồng thời `top_gap` hụt ngược dấu `d_top = −0,401 m` (Car) và `−0,329 m` (Cyclist). Bất kỳ ai chạy lại `src/batch_checks.py` trên `lo6` đều ra đúng các số đo này để xác minh.

2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác? (Chỉ số trước/sau và cách xác minh trên box khác)**
   Giữ phép sửa khi chỉ số cấp lô tiến sát trung vị các lô khác, cờ lỗi giảm mạnh và không phát sinh cờ mới; hoàn tác nếu chỉ số xấu đi, lệch ngược chiều hoặc làm hỏng các class khác. Với `lo6` (`--dz -0.45` cho `192` box): trước sửa đáy−đất Car `+0,518 m`, `top_gap −0,500 m`, `135` cờ `E2`; sau sửa đáy−đất Car còn `+0,068 m`, `top_gap −0,061 m`, cờ `E2` giảm còn `73`, và `batch_report_sau_sua.json` không còn cờ nào. Cách xác minh: người ở vòng 3 (`P2`) mở ít nhất `2` box khác chưa mở ở vòng 2 trên tệp đã sửa (`s01f56:p7` đạt đáy `+0,17 m`, đỉnh khớp `−0,04 m`; `s01f43:p30` độ cao ổn), đảm bảo phép sửa cải thiện thực tế trên dữ liệu mới.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   Vì lô có ít hơn `8` box đủ điều kiện QC trong bán kính `50 m`, nhóm phải chọn quyết định **Hold** và giữ nguyên **Hold** đến lúc nộp (`submit-d25`). Nhóm xem hết cả `7` box của lô đó, để lệnh rút mẫu bù thêm mẫu từ các lô khác cho đủ tổng `60` box (nếu tổng 6 lô vẫn dưới 60 thì xem hết và ghi số thực tế). Lý do thiếu mẫu được ghi vào trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và ghi rõ trong `ket-qua/decision.md`.
