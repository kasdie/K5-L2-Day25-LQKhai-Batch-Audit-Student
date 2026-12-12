# Báo cáo cá nhân · Day 25

- **Họ và tên:** Đặng Trung Hiếu
- **MSSV:** `03248`
- **Mã vai:** `P4`
- **Vai trò:** Phụ trách QC: rút mẫu `≥ 60` box (`ket-qua/qc.csv`), `ket-qua/decision.md`; nhắc giờ, điều phối đổi vòng T4, soát tên tệp trước các mốc `labkit`.

## Phần việc đã làm

- Giữ task CVAT `D25-LQK-lo6` trên máy `P4`; nhắc mốc giờ các chặng T1–T8, điều phối đổi vòng T4 và soát tên tệp trước các mốc `plan`, `lock`, `submit`.
- Thực hiện xoay vòng T4: vòng 1 đọc báo cáo script cho `lo6`; vòng 2 mở `3` box cho `lo5`; vòng 3 xác minh `3` box (`1` box `lo3`, `2` box `lo4`), tổng `6` lượt `opened=Y` trong [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv).
- Chủ trì rút mẫu QC ngẫu nhiên với seed `LQK` trên tệp cuối (`60` box trong bán kính `50 m`, mỗi lô `9–13` box) bằng `scripts/qc_sample.py draw`, phân phối danh sách cho `P1–P4` và trực tiếp chấm `9` box của `lo6` trong [ket-qua/qc.csv](../../ket-qua/qc.csv).
- Chạy `scripts/qc_sample.py summary` tổng hợp kết quả QC (0 lỗi `nang`, phát hiện gợi ý `Rework` cho `lo4` với `3/9 = 0,333` lỗi chính) và viết `ket-qua/decision.md` giải trình seed `LQK` cùng lý do giữ `Release` cho cả 6 lô.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label giúp tiết kiệm `87,9%` công trên frame Day 24 `s01f02` (`19` box), nhưng vẫn cần QC vì tồn tại lỗi sai class và lệch vị trí. | `pre → bản sửa` tốn `1,8` công (giữ 17, sửa 1, xóa 1, thêm 1), `pre → v1` tốn `2,3`, `sửa → v1` còn `0,5`. Các lỗi: `p16` Car→Cyclist (E4), `p15` lệch tâm `0,66 m` (E7), `p12` dài `+0,42 m`, `p14` đáy `−0,26 m`. | Áp dụng kinh nghiệm phân biệt lỗi nhẹ/chính vào quy trình chấm QC 60 box ở T6. |
| Lô của tôi ở vòng 1 | `lo6`: nghi **L-Z** cả lô (box nổi hệ thống). | `batch_report.json` chỉ ra đáy−đất Car `+0,518 m` (`d_rel +0,439`, `d_top −0,401`) và Cyclist `+0,555 m` (`d_rel +0,439`, `d_top −0,329`), đáy tuyệt đối Car `−1,23 m`, gợi ý `dz = −0,45 m`. | Chuyển `lo6` cho `P1` mở box xác nhận và sửa ở vòng 2. |
| Lô của tôi ở vòng 2 | `lo5`: xác nhận **L-NONE** (không có lỗi độ cao cả lô), chỉ có 1 lỗi lẻ `E3` nhẹ / nghi `E4`. | Mở 3 box `lo5`: `s01f40:p1` Cyclist đáy `+0,23 m`, đỉnh khớp `−0,16 m`, dịch `0` (`OK`); `s01f18:p7` Cyclist đáy `+0,96 m` nhưng đỉnh khớp `−0,14 m` (`OK`, mặt đất bậc); `s01f18:p21` Pedestrian dài `1,17 m > 0,9 m`, điểm vượt đỉnh `0,42 m`, `score 0,22` (`E3` nhẹ, nghi `E4`). | Giữ nguyên bản gốc `lo5`, giao `P1` xác minh 1 box ở vòng 3. |
| Lô của tôi ở vòng 3 | `lo3`: xác nhận **L-NONE**; `lo4`: xác nhận phép phóng Car `×1,16 --keep-base` đã khắc phục xong **L-SIZE**. | `lo3`: `s05f12:p2` Pedestrian `38` điểm, đáy `+0,00 m`, dịch `0` (`OK`). `lo4` (2 box sau sửa): `s05f09:p10` Car `3,85 × 1,75 × 1,54 m` nằm trong Bảng 4.3, dịch `(0; −0,10)` (`OK`); `s05f09:p12` Car kích thước `4,26 × 1,71 × 1,44 m` đúng chuẩn, chỉ còn đáy `+0,32 m` ở `37 m` (`29` điểm, `E2` nhẹ lỗi lẻ). | Chuyển toàn bộ 6 tệp cuối sang bước rút mẫu QC 60 box seed `LQK`. |
| Một cảnh báo của script mà tôi cho là nhầm | Dấu hiệu đáy−đất cao ở `lo5` (Pedestrian `+0,49 m`, `n=10` và box `s01f18:p7` Cyclist đáy `+0,96 m`) dễ bị nhầm là `L-Z` nếu chỉ nhìn chênh lệch đáy−đất. | Khi soi `lo5 s01f18:p7`, đáy cao `+0,96 m` so với vòng đất nhưng `top_gap` lại khớp (`−0,14 m`), tương tự trung vị `top_gap` Pedestrian `lo5` là `−0,19 m` (bình thường) — chứng tỏ vòng điểm mặt đất rơi xuống phần thấp hơn (bậc/vỉa hè), box không hề bị nổi. | Luôn kết hợp `d_rel` với `top_gap` ngược dấu trước khi kết luận lỗi độ cao `L-Z`. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo5 s01f18:p21` (Pedestrian) ban đầu tưởng giữ `OK` vì `lo5` là lô `L-NONE`, nhưng xem kỹ phải đánh dấu lỗi lẻ cần sửa ở mức box. | Chiều dài box lên tới `1,17 m` (vượt ngưỡng `0,9 m` của Pedestrian), điểm LiDAR vượt đỉnh `0,42 m` và `score` chỉ `0,22` — có khả năng là 2 người đứng sát hoặc xe đạp (nghi `E4`). Ngoài ra ở `lo4` vòng 3, `s05f09:p12` dù kích thước đã đúng nhưng vẫn còn đáy `+0,32 m` nên ghi `E2` nhẹ thay vì bỏ qua. | Ghi nhận `E3` nhẹ (nghi `E4`) cho `s01f18:p21` và `E2` nhẹ cho `s05f09:p12` trong `audit_log.csv`; giữ phạm vi `box` (không sửa cả lô). |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Khi chạy `qc_sample.py summary`, công cụ gợi ý `Rework` cho `lo4` (`3/9 = 0,333` lỗi chính `E7`), nhưng sau khi kiểm tra hướng lệch của từng box tôi đã quyết định giữ `Release`. Điều tôi còn phân vân là các trường hợp nghi `E4` (`lo5 s01f18:p21`) hay `E6` box ma (`lo6 s01f43:p9` `0` điểm trong box, `826` điểm trong `4 m`, `score 0,92`) chưa được kiểm chứng bằng ảnh camera `(cập nhật sau T7)`.

**Quyết định đã đổi sau khi mở box:** `P4` giữ `Release` cho `lo4` dù `qc_sample` gợi ý `Rework` vì 3 box `E7` chính có chiều dịch khác nhau (lỗi lẻ của model, không phải lỗi cả lô).

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? (Mã `L-*` và số đo xác minh)**
   Lỗi cả lô là sai số hệ thống khiến đa số box trong một class hoặc toàn lô lệch cùng một chiều và biên độ rõ rệt, trong khi lỗi một box xảy ra rời rạc theo các hướng ngẫu nhiên. So sánh trực tiếp bằng mã `L-XY`: ở `lo1`, dịch chung `(−0,35; +0,35)` m tăng điểm LiDAR toàn lô `×1,505` (`29023 → 43681`), cả Car và Cyclist cùng hướng; trái lại ở `lo4` sau sửa, dù QC gặp `3/9` box `E7` chính nhưng 3 vector dịch lệch hẳn hướng nhau — `(0; +0,45)`, `(−0,10; −0,60)`, `(+0,40; −0,35)` — nên phép dịch chung cả lô vẫn là `(0; 0)` (`×1,00`). Bất kỳ ai kiểm tra `qc.csv` cùng `batch_report_sau_sua.json` đều xác minh được sự khác biệt này.

2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác? (Chỉ số trước/sau và cách xác minh trên box khác)**
   Giữ phép sửa khi chỉ số lỗi của lô giảm rõ rệt trên script sau sửa, không tạo cảnh báo mới và được xác nhận trên các box chưa từng mở ở vòng sửa; hoàn tác nếu chỉ số xấu đi hoặc làm tăng lỗi ở lô/class khác. Ví dụ sau khi sửa 3 lô (`lo1`, `lo4`, `lo6`), tổng số cờ box rules trên 6 lô giảm từ `516` xuống `394` (riêng `lo4` cờ `E3` giảm `49 → 2`, tỉ lệ Car trong Bảng 4.3 tăng `0,0% → 52,6%`; `lo6` cờ `E2` giảm `135 → 73`) và `batch_report_sau_sua.json` hết sạch cờ cả lô. Nhóm xác minh trên các box khác ở vòng 3 (như `lo4 s05f09:p10` đạt `3,85 × 1,75 × 1,54 m` `OK`, `s05f09:p12` kích thước `4,26 × 1,71 × 1,44 m` đúng) rồi chốt bằng lượt QC độc lập `60` box (0 lỗi `nang`).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   Vì không đủ tối thiểu `8` box trong bán kính `50 m` để kết luận QC, nhóm chọn quyết định **Hold** và giữ nguyên **Hold** đến lúc nộp bài. Nhóm vẫn phải xem hết toàn bộ `7` box của lô đó, đồng thời để lệnh rút mẫu bù thêm mẫu từ các lô khác cho đủ `60` box (nếu cả 6 lô cộng lại chưa đủ 60 thì xem hết và ghi số thực tế). Nhóm ghi rõ lý do vào trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và ghi đầy đủ vào `ket-qua/decision.md`.
