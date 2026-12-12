# Báo cáo cá nhân · Day 25

- **Họ và tên:** Nguyễn Đức Anh
- **MSSV:** `04049`
- **Mã vai:** `P2`
- **Vai trò:** Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc; chủ trì `TEAM.md`, `ket-qua/PHAN_CONG.md`, `ket-qua/audit_plan.md`, `ket-qua/diagnosis.json`.

## Phần việc đã làm

- Soạn [TEAM.md](../../TEAM.md) và [ket-qua/PHAN_CONG.md](../../ket-qua/PHAN_CONG.md); quản lý 2 task CVAT `D25-LQK-lo3`, `D25-LQK-lo4` trên máy `P2`.
- Phối hợp cùng `P1`, `P3` đối chiếu frame Day 24 `s01f02` ở T1 (`ket-qua/prelabel_report.md`) và chủ trì viết kế hoạch kiểm tra cùng ngân sách 40 lượt trong `ket-qua/audit_plan.md` (push trước 15:00), cập nhật mục 5 khi điều chỉnh phân bổ lượt.
- Rà soát ngưỡng và quy tắc trong `src/batch_checks.py` cùng `P1`, bổ sung điều kiện cùng chiều giữa các class `≥ 8` box cho `batch_rule_shift`.
- Thực hiện xoay vòng T4: vòng 1 đọc báo cáo script cho `lo3`, `lo4`; vòng 2 mở `7` box (`4` box `lo1`, `3` box `lo2`) và sửa `lo1` (`--dx -0.35 --dy 0.35`, `220` box → [ket-qua/lo1_fixed.json](../../ket-qua/lo1_fixed.json)); vòng 3 xác minh `2` box cho `lo6` (tổng `9` lượt `opened=Y` trong [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv)).
- Chấm QC cho `lo3` (`10` box) và `lo4` (`9` box) trong [ket-qua/qc.csv](../../ket-qua/qc.csv); phân tích nguyên nhân gốc và hoàn thiện [ket-qua/diagnosis.json](../../ket-qua/diagnosis.json) đủ 6 lô.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa từ pre-label trên `s01f02` (`19` box) giảm `87,9%` công so với vẽ mới, nhưng vẫn có lỗi sai class và lệch tâm. | Công `pre → bản sửa` là `1,8`, `pre → v1` là `2,3`, còn lệch `sửa → v1` là `0,5`. Ghi nhận `p16` Car→Cyclist (E4), `p15` lệch `0,66 m` (E7), `p12` dài `+0,42 m`, `p14` đáy `−0,26 m`. | Áp dụng bộ mã lỗi `E1–E8` và `L-*` thống nhất vào `audit_plan.md` ở T2. |
| Lô của tôi ở vòng 1 | `lo3`: **L-NONE** (chỉ có dấu hiệu Cyclist ngược dưới ngưỡng); `lo4`: **L-SIZE** riêng class Car (bỏ cờ `L-XY`). | `lo3`: Cyclist ngược `7/17 = 0,41` (peer `0,23`, dưới ngưỡng `0,6`), PCA Car lệch `10,3°`. `lo4`: Car median `3,54 × 1,49 × 1,27 m`, tỉ lệ `0,877/0,856/0,852`, `0%` trong Bảng 4.3 (peer `57,4%`); bản đầu `batch_rule_shift` cờ `lo4` `(−0,30; −0,10) ×1,16` nhưng Cyclist `lo4` chỉ dịch `0,05 m`. | Chuyển `lo3`, `lo4` cho `P3` mở box kiểm chứng ở vòng 2. |
| Lô của tôi ở vòng 2 | `lo1`: xác nhận **L-XY** cả lô, sửa `--dx -0.35 --dy 0.35` (`220` box). `lo2`: xác nhận **L-NONE** (chỉ có lỗi kích thước lẻ). | `lo1` (4 box): `s05f39:p32` dịch `(−0,35; +0,55)` tăng điểm `×8,8`; `s04f15:p23` dịch `(−0,35; +0,35)` `×3,4`; `s05f39:p19` dịch `(−0,55; +0,30)` `×1,53`; `s03f21:p11` dịch `(−0,10; +0,25)` cùng chiều. `lo2` (3 box): `s05f28:p19` OK (`77` điểm, đáy `+0,06 m`), `s05f28:p5` Car rộng `2,20 m` (`E3` nhẹ), `s01f44:p16` Cyclist dài `1,45 m` (`E3` nhẹ, dịch `0; 0`). | Xuất `lo1_fixed.json`, giữ nguyên bản gốc `lo2`, giao `P3` xác minh ở vòng 3. |
| Lô của tôi ở vòng 3 | `lo6`: phép sửa `--dz -0.45` đạt yêu cầu về độ cao, giải quyết xong **L-Z**; phát hiện thêm 1 lỗi `E7` lẻ. | Mở 2 box sau sửa `lo6`: `s01f56:p7` Car (`1433` điểm) đạt đáy `+0,17 m`, đỉnh khớp `−0,04 m` (`OK`); `s01f43:p30` Car độ cao đã ổn nhưng dịch `(+0,40; −0,60)` tăng điểm `×3,6` (`E7` chính, mức box). | Giữ `lo6_fixed.json`, chuyển lỗi lẻ `s01f43:p30` cho `P3` ghi phiếu lỗi. |
| Một cảnh báo của script mà tôi cho là nhầm | Bản đầu của `batch_rule_shift` báo cờ `L-XY` cho `lo4` là cảnh báo nhầm. | Car ở `lo4` bị co nhỏ (~`0,86`) nên khi dịch thử `(−0,30; −0,10)` về phía mặt nhìn thấy, box "ăn" thêm `16%` điểm (`×1,16`); trong khi đó Cyclist `lo4` chỉ dịch `0,05 m`, chứng tỏ không có lệch dịch chuyển ngang toàn lô. | Thêm điều kiện mọi class `≥ 8` box phải lệch cùng chiều (sai khác `≤ 0,2 m` so với dịch chung) → `lo4` hết cờ `L-XY`. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo1 s03f21:p11` (Car) lúc đầu định giữ nguyên vì box đã chứa `540` điểm và dịch chỉ tăng `4%` điểm, nhưng xem kỹ vẫn phải sửa cùng lô. | Dịch tối ưu `(−0,10; +0,25)` có hướng trùng khớp với phép dịch chung `(−0,35; +0,35)` của `lo1` và 3 box mở cùng vòng (`s05f39:p32`, `s04f15:p23`, `s05f39:p19`); mức tăng điểm thấp chỉ vì xe ở gần, mật độ điểm dày nên box vẫn ôm phần lớn thân xe. | Áp dụng phép dịch chung `dx = −0,35, dy = +0,35` cho toàn bộ `220` box của `lo1`, không loại trừ `s03f21:p11`. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Tôi đã đổi chẩn đoán `lo4` từ nghi ngờ `L-XY` + `L-SIZE` sang chỉ giữ `L-SIZE` (riêng Car) sau khi kiểm tra hướng dịch của Cyclist (`0,05 m`). Điều tôi còn phân vân là nguyên nhân gốc của `lo1` và `lo6` (nhóm quy về `cảm biến` do ảnh hưởng đều cả lô, còn `lo4` quy về `model` do chỉ co Car) vì chưa có tệp hiệu chuẩn cảm biến hay đáp án từ Coach để đối chiếu `(cập nhật sau T7)`.

**Quyết định đã đổi sau khi mở box:** `P2` bỏ cờ `L-XY` của `lo4` vì Cyclist `lo4` chỉ dịch `0,05 m` (lỗi thực chất do `L-SIZE` của Car).

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? (Mã `L-*` và số đo xác minh)**
   Lỗi một box xuất hiện rời rạc, hướng lệch không đồng nhất giữa các đối tượng trong cùng lô; ngược lại, lỗi cả lô thể hiện một phép biến đổi chung lặp lại trên hàng chục đến hàng trăm box và khác biệt rõ so với các lô còn lại. Ví dụ mã `L-XY` ở `lo1`: phép dịch chung `(−0,35; +0,35)` m (`0,495 m`) làm tổng điểm LiDAR trong box tăng từ `29023` lên `43681` (`×1,505`), đồng thuận trên cả Car `(−0,35; +0,35) ×1,45` và Cyclist `(−0,40; +0,35) ×1,72`, trong khi 5 lô khác đều có dịch tối ưu `(0; 0) ×1,00`. Người khác chỉ cần chạy lại `batch_rule_shift` trong `src/batch_checks.py` sẽ xác minh được ngay kết quả này.

2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác? (Chỉ số trước/sau và cách xác minh trên box khác)**
   Phép sửa được giữ khi chỉ số lỗi hệ thống của cả lô trở về gần mức bình thường của các lô khác và không xuất hiện cảnh báo mới; ngược lại, nếu chỉ số không cải thiện hoặc tăng lỗi ở class khác thì phải hoàn tác. Với `lo1` (`--dx -0.35 --dy 0.35`, `220` box): trước sửa tổng điểm LiDAR là `29023` và dịch tối ưu là `(−0,35; +0,35) ×1,505`; sau sửa tổng điểm tăng lên `43732` và dịch tối ưu về `(0,00; 0,00) ×1,000`. Xác minh trên 2 box khác ở vòng 3 (`P3` mở): `s01f59:p10` Car đạt `851` điểm với dịch `(0; 0)` và đáy `+0,06 m`, còn `s03f49:p12` Pedestrian dịch còn `0,18 m ×1,10` (hết lệch tâm hệ thống).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   Khi lô sau sửa chỉ còn `7` box trong bán kính `50 m` (dưới ngưỡng tối thiểu `8` box/lô), nhóm bắt buộc chọn quyết định **Hold** và giữ **Hold** cho tới lúc nộp bài. Nhóm phải xem hết toàn bộ `7` box đó, để script rút mẫu bù thêm mẫu từ các lô khác sao cho đủ tổng `60` box QC. Nhóm ghi rõ lý do vào trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và giải trình trong `ket-qua/decision.md`.
