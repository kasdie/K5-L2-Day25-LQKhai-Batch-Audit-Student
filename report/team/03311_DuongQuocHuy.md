# Báo cáo cá nhân · Day 25

- **Họ và tên:** Dương Quốc Huy
- **MSSV:** `03311`
- **Mã vai:** `P3`
- **Vai trò:** Phụ trách nhật ký (`ket-qua/audit_log.csv`, `ket-qua/fix_log.csv`), kiểm soát ngân sách `40` lượt, báo cáo lỗi model (`ket-qua/model_defect_report.md`), phiếu lỗi (`ket-qua/tickets/`).

## Phần việc đã làm

- Giữ task CVAT `D25-LQK-lo5` trên máy `P3`; phối hợp đối chiếu frame Day 24 `s01f02` (`19` box) ở T1 và duyệt phân bổ ngân sách `40` lượt ở T2.
- Quản lý và ghi nhận toàn bộ nhật ký mở box [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv) (`30/40` lượt `opened=Y`: `lo1` 6, `lo2` 4, `lo3` 4, `lo4` 6, `lo5` 4, `lo6` 6) và nhật ký phép sửa [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv) (3 phép sửa giữ lại cho `lo1`, `lo4`, `lo6`).
- Thực hiện xoay vòng T4: vòng 1 đọc báo cáo script cho `lo5`; vòng 2 mở `7` box (`3` box `lo3`, `4` box `lo4`) và sửa `lo4` (`--class Car --scale-l/w/h 1.16 --keep-base`, `135` Car → [ket-qua/lo4_fixed.json](../../ket-qua/lo4_fixed.json)); vòng 3 xác minh `3` box (`2` box `lo1`, `1` box `lo2`), tổng `10` lượt `opened=Y`.
- Chủ trì viết `ket-qua/model_defect_report.md` (bảng lỗi `class × khoảng cách × lô`, đối chiếu điểm yếu Day 24, nguyên nhân gốc) và lập các phiếu lỗi trong `ket-qua/tickets/` (bao gồm lỗi hệ thống và lỗi lẻ như `lo6 s01f43:p9` `E6`, `lo6 s01f43:p30` `E7`).
- Chấm QC cho `lo5` (`10` box) trong [ket-qua/qc.csv](../../ket-qua/qc.csv).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label giúp giảm `87,9%` công so với vẽ mới trên `s01f02` (`19` box), nhưng lỗi lệch tâm (`E7`) và đáy (`E2`) vẫn tái diễn như Day 24. | `pre → bản sửa` tốn `1,8` công (giữ 17, sửa 1, xóa 1, thêm 1); `pre → v1` tốn `2,3`; `sửa → v1` còn `0,5`. Cụ thể: `p16` Car→Cyclist (E4), `p15` lệch tâm `0,66 m` (E7), `p12` dài `+0,42 m`, `p14` đáy `−0,26 m`. | Dùng danh sách lỗi này để đối chiếu giữa lỗi người Day 24 và lỗi model Day 25 ở T5. |
| Lô của tôi ở vòng 1 | `lo5`: **L-NONE**, không cần sửa cả lô. | `batch_report.json` cho thấy Pedestrian `lo5` có đáy−đất `+0,49 m` (`n=10`) nhưng `top_gap −0,19 m` bình thường (do bậc vỉa hè), còn Car (`123` box) và Cyclist (`49` box) đều nằm trong ngưỡng bình thường. | Chuyển `lo5` cho `P4` kiểm tra xác nhận ở vòng 2. |
| Lô của tôi ở vòng 2 | `lo3`: **L-NONE** (không gọi `L-YAW`); `lo4`: xác nhận **L-SIZE** riêng Car, sửa `×1,16 --keep-base` (`135` Car). | `lo3` (3 box): `s03f14:p8` OK (`42 m`, đáy `−0,02 m`, dịch `0`), `s03f45:p33` `E7` nhẹ lẻ ở `39 m`, `s03f14:p17` Cyclist ngược `177°` so với Car cách `5,7 m` (chưa xem camera, cả lô chỉ `7/17` ngược). `lo4` (4 box): cả 4 Car đều `E3` chính (`s05f09:p1` dài `2,43 m`; `s03f52:p15` `3,55 × 1,55 × 1,28 m`; `s04f07:p12` `3,86 × 1,61 × 1,32 m`; `s02f27:p19` `3,04 × 1,42 × 1,21 m`), điểm LiDAR vượt đỉnh box `0,05–0,14 m`. | Chạy `fix_lot.py` phóng Car `lo4` `×1,16 --keep-base` ra `lo4_fixed.json`, ghi `fix_log.csv`, giao `P4` xác minh vòng 3. |
| Lô của tôi ở vòng 3 | `lo1`: phép sửa `dx = −0,35, dy = +0,35` đã triệt tiêu lỗi lệch tâm cả lô; `lo2`: xác nhận **L-NONE**. | `lo1` (2 box sau sửa): `s01f59:p10` Car `851` điểm, dịch `(0; 0)`, đáy `+0,06 m` (`OK`); `s03f49:p12` Pedestrian dịch còn `(−0,10; +0,15) ×1,10` (hết lệch tâm, chỉ còn đáy thấp hơn vòng đất `0,46 m` — `E2` nhẹ lẻ). `lo2` (1 box): `s04f12:p22` Car rộng `2,12 m > 2,1 m`, dịch `(+0,20; +0,05) ×1,30` — lỗi lẻ (`E3` nhẹ). | Khóa `lo1_fixed.json` và bản gốc `lo2`, chốt tổng ngân sách `30/40`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `E2` cấp box (`rule_base`) trên các đối tượng đứng gần vỉa hè là cảnh báo nhầm phổ biến. | Ở `lo1` sau sửa, `s03f49:p12` Pedestrian có đáy thấp hơn vòng đất `0,46 m` do chênh cốt vỉa hè; trên toàn `lo1`, Cyclist ở `15–30 m` có tới `21/35` box bị cờ `E2` dù `top_gap` không nổi. Tương tự `R_DAY` ở Day 24 precision chỉ `8/78`. | Không dùng riêng cờ `E2` cấp box để kết luận lỗi độ cao cả lô; luôn đối chiếu thêm `top_gap` và quy tắc cả lô. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4 s04f07:p12` (Car) ban đầu tưởng giữ được vì chiều dài `3,86 m` đã vào Bảng 4.3 (`3,8–5,3 m`), nhưng xem kỹ vẫn phải sửa cùng class Car. | Dù dài `3,86 m` vừa qua ngưỡng dưới, chiều rộng `1,61 m` và chiều cao `1,32 m` vẫn nằm dưới Bảng 4.3, đồng thời điểm LiDAR vượt đỉnh box `+0,05 m`; cùng 3 box `lo4` khác (`s05f09:p1`, `s03f52:p15`, `s02f27:p19`) đều bị co đều ~`0,86`. | Đưa toàn bộ `135` Car của `lo4` (kể cả `s04f07:p12`) vào phép phóng `×1,16 --keep-base`. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Tôi đã quyết định không gọi `L-YAW` cho `lo3` dù có `7/17 = 0,41` Cyclist quay ngược so với Car gần nhất và `s03f14:p17` lệch `177°`. Điều tôi vẫn còn phân vân là `lo3` có thực sự ẩn lỗi hướng Cyclist hay không vì nhóm chưa mở ảnh camera để xác nhận hướng đi thực tế `(cập nhật sau T7)`.

**Quyết định đã đổi sau khi mở box:** `P3` không gọi `L-YAW` cho `lo3` dù Cyclist quay ngược `7/17` (dưới ngưỡng `0,6`, cỡ mẫu nhỏ và chưa có xác nhận camera).

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? (Mã `L-*` và số đo xác minh)**
   Lỗi một box chỉ xảy ra trên từng đối tượng đơn lẻ (như `lo2 s04f12:p22` Car rộng `2,12 m`, chỉ nhỉnh hơn `2,1 m` ở một xe), không làm lệch phân phối chung của cả class. Ngược lại, lỗi cả lô dịch chuyển toàn bộ phân phối thống kê của một class hoặc cả lô so với các lô khác. Ví dụ mã `L-SIZE` ở `lo4`: trên cả `135` box Car, tỉ lệ trung vị `l/w/h` so với 5 lô khác đồng loạt co xuống `0,877 / 0,856 / 0,852` (cả 3 cạnh `< 0,92`), khiến `0%` Car nằm trong Bảng 4.3 so với `57,4%` ở các lô khác. Ai cũng có thể chạy `src/batch_checks.py` để kiểm chứng đúng các con số này.

2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác? (Chỉ số trước/sau và cách xác minh trên box khác)**
   Giữ phép sửa khi cả chỉ số tổng hợp của lô lẫn kiểm tra trên các box mới chưa mở đều cải thiện rõ rệt và không tạo lỗi phụ; hoàn tác nếu chỉ số xấu đi hoặc gây lệch mới. Với `lo4` (`--class Car --scale-l/w/h 1.16 --keep-base`, `135` Car): trước sửa tỉ lệ `l/w/h` là `0,877 / 0,856 / 0,852`, tỉ lệ trong Bảng 4.3 là `0,0%` và có `49` cờ `E3`; sau sửa tỉ lệ trở về `1,015 / 0,993 / 0,988`, Bảng 4.3 đạt `52,6%` (gần peer `57,7%`) và cờ `E3` giảm mạnh từ `49` xuống `2`. Để xác minh, `P4` mở `2` box khác ở vòng 3 (`s05f09:p10` đạt `3,85 × 1,75 × 1,54 m` đúng Bảng 4.3; `s05f09:p12` đạt kích thước `4,26 × 1,71 × 1,44 m` đúng chuẩn).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   Nhóm chọn quyết định **Hold** và giữ nguyên **Hold** cho tới khi nộp bài (`submit-d25`), vì `7` box không đạt mức tối thiểu `8` box/lô trong bán kính `50 m`. Nhóm kiểm tra hết cả `7` box đó, để script rút mẫu bù thêm box từ các lô khác cho đủ `60` box QC. Lý do thiếu mẫu được ghi ở trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và ghi lại đầy đủ trong `ket-qua/decision.md`.
