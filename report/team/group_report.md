# Báo cáo nhóm · Day 25

## 1. Mã nhóm và level

- **Mã nhóm:** `LQK` · **Lớp / Level:** `K5 · L2`
- **Ngân sách mở box đã dùng:** `30/40` lượt (`opened=Y` trong [audit_log.csv](../../ket-qua/audit_log.csv)) — theo lô: `lo1` 6, `lo2` 4, `lo3` 4, `lo4` 6, `lo5` 4, `lo6` 6; theo thành viên: `P1` 5, `P2` 9, `P3` 10, `P4` 6. Mọi thay đổi phân bổ so với kế hoạch gốc (lô có cảnh báo dùng 4 lượt ở vòng 2 lấy từ quỹ dự phòng; lô không sửa dùng 1 lượt ở vòng 3) đều đã ghi trong mục 5 của `ket-qua/audit_plan.md`.
- **Mốc đối chiếu T1 (`s01f02`, 19 box Day 24):** `pre → bản sửa` giữ 17, sửa 1, xóa 1, thêm 1 (công `1,8`); `pre → v1` 16/2/1/1 (công `2,3`); `sửa → v1` 18/1/0/0 (công `0,5`). So với vẽ mới 19 box, dùng pre-label tiết kiệm `87,9%` công. Các lỗi ghi nhận: `p16` Car→Cyclist (E4), `p15` lệch tâm `0,66 m` (E7), `p12` dài `+0,42 m`, `p14` đáy `−0,26 m`.
- **Ghi chú sử dụng AI:** Nhóm sử dụng Antigravity (Gemini) và Claude để hỗ trợ viết mã nguồn và soạn thảo văn bản. Toàn bộ quy tắc, phép sửa và số liệu trong báo cáo được nhóm tự xác minh bằng cách chạy trực tiếp script trên máy (`src/batch_checks.py`, `src/soi_box.py`, `scripts/fix_lot.py`, `scripts/qc_sample.py`). AI chỉ nhận số liệu nhãn và tài liệu hướng dẫn, tuyệt đối không nhận ảnh camera hay dữ liệu cảm biến.

## 2. Phân công trong [TEAM.md](../../TEAM.md)

Chi tiết kế hoạch phân công, phân máy và mốc giờ nằm tại [TEAM.md](../../TEAM.md) và [PHAN_CONG.md](../../ket-qua/PHAN_CONG.md).

| Mã vai | Họ và tên | MSSV | Phần việc chính | Vòng 1 (đọc script) | Vòng 2 (mở box & sửa) | Vòng 3 (xác minh) | QC (máy giữ task) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `P1` | Lê Quang Khải | `03237` | Script (`batch_checks.py`, `fix_lot.py`, `soi_box.py`), máy chung 6 lô, điều phối, slide | `lo1`, `lo2` | `lo6` | `lo5` | `lo1`, `lo2` (22 box) |
| `P2` | Nguyễn Đức Anh | `04049` | Kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc (`audit_plan.md`, `diagnosis.json`) | `lo3`, `lo4` | `lo1`, `lo2` | `lo6` | `lo3`, `lo4` (19 box) |
| `P3` | Dương Quốc Huy | `03311` | Nhật ký (`audit_log.csv`, `fix_log.csv`), ngân sách 40, `model_defect_report.md`, `tickets/` | `lo5` | `lo3`, `lo4` | `lo1`, `lo2` | `lo5` (10 box) |
| `P4` | Đặng Trung Hiếu | `03248` | QC ≥ 60 box (`qc.csv`), `decision.md`, nhắc giờ, đổi vòng, soát tên tệp | `lo6` | `lo5` | `lo3`, `lo4` | `lo6` (9 box) |

## 3. Bảng 6 batch: chẩn đoán ban đầu, phép sửa giữ lại, kết quả QC, quyết định

Script [batch_checks.py](../../src/batch_checks.py) chạy trong `1,2 s` cho 6 lô (tổng 6 lô × 6 frame; `lo2` không có `pp_score`). Sau khi sửa 3 lô (`lo1`, `lo4`, `lo6`), chạy lại [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) không còn lô nào bị cờ; tổng cờ box rules giảm từ `516` xuống `394`. QC rút mẫu ngẫu nhiên seed `LQK` gồm `60` box trong bán kính `50 m` trên tệp cuối ([qc.csv](../../ket-qua/qc.csv)), không có lỗi `nang`.

| Lô | Chẩn đoán ban đầu (script) | Phép sửa giữ lại (`fix_log.csv`) | Kết quả QC (`n / chinh / nang`) | Quyết định & nguyên nhân gốc |
| --- | --- | --- | --- | --- |
| `lo1` | **L-XY** (cả lô): dịch tối ưu `(−0,35; +0,35)` m (`0,495 m`), điểm LiDAR `29023 → 43681` (`×1,505`); Car `(−0,35; +0,35)` `×1,45`, Cyclist `(−0,40; +0,35)` `×1,72`. | `--dx -0.35 --dy 0.35` (`220` box). Sau sửa: điểm `43732`, dịch tối ưu `(0,00; 0,00)` `×1,000`. | `13 / 3 / 0` (E7 chính 3, E3 nhẹ 3, OK 7; tỉ lệ chính `0,231`, gợi ý Release) | **Release** (`lo1_fixed.json`) · Nguyên nhân gốc: **cảm biến** (lệch hiệu chuẩn ngoại xy đều cả lô). |
| `lo2` | **L-NONE**: tỉ lệ Car `1,091 / 1,057 / 1,043` (không cả 3 `> 1,08`), đáy−đất Car `−0,01 m` so với peer, dịch `(0; 0)`, Cyclist ngược `0/3`. | Không sửa (giữ pre-label gốc). | `9 / 1 / 0` (E7 chính 1, E3 nhẹ 4, E7 nhẹ 2, OK 2; tỉ lệ chính `0,111`, gợi ý Release) | **Release** (bản gốc). |
| `lo3` | **L-NONE**: Cyclist ngược `7/17 = 0,41` (peer `0,23`, dưới ngưỡng `0,6`), PCA Car lệch `10,3°` (`≤ 30°`); đáy, kích thước, dịch `(0; 0)` bình thường. | Không sửa (giữ pre-label gốc). | `10 / 1 / 0` (E7 chính 1, E3 nhẹ 3, E7 nhẹ 1, OK 5; tỉ lệ chính `0,100`, gợi ý Release) | **Release** (bản gốc). |
| `lo4` | **L-SIZE** (Car): median `3,54 × 1,49 × 1,27 m`, tỉ lệ so với peer `0,877 / 0,856 / 0,852`; `0%` Car trong Bảng 4.3 (peer `57,4%`); đáy−đất `+0,09 m` bình thường. | `--class Car --scale-l/w/h 1.16 --keep-base` (`135` Car). Sau sửa: tỉ lệ `1,015 / 0,993 / 0,988`, Bảng 4.3 `52,6%` (peer `57,7%`), cờ E3 `49 → 2`. | `9 / 3 / 0` (E7 chính 3, E3 nhẹ 1, OK 5; tỉ lệ chính `0,333`, script gợi ý **Rework**) | **Release** (`lo4_fixed.json`) · Nguyên nhân gốc: **model** (Car bị co `~0,86`, riêng class Car). |
| `lo5` | **L-NONE**: Pedestrian đáy−đất `+0,49 m` (`n=10`) nhưng `top_gap −0,19 m` bình thường (bậc vỉa hè); Car và Cyclist trong ngưỡng. | Không sửa (giữ pre-label gốc). | `10 / 2 / 0` (E2 chính 2, E3 nhẹ 2, E7 nhẹ 1, OK 5; tỉ lệ chính `0,200`, gợi ý Release) | **Release** (bản gốc). |
| `lo6` | **L-Z** (cả lô): đáy−đất Car `+0,518 m` (`d_rel +0,439`, `d_top −0,401`), Cyclist `+0,555 m` (`d_rel +0,439`, `d_top −0,329`); đáy tuyệt đối Car `−1,23 m`. | `--dz -0.45` (`192` box, cả lô). Sau sửa: đáy−đất Car `+0,068 m`, Cyclist `+0,105 m`, `top_gap` Car `−0,061 m`, đáy tuyệt đối `−1,68 m`, cờ E2 `135 → 73`. | `9 / 2 / 0` (E6 chính 1, E7 chính 1, OK 7; tỉ lệ chính `0,222`, gợi ý Release) | **Release** (`lo6_fixed.json`) · Nguyên nhân gốc: **cảm biến** (độ cao lắp/hiệu chuẩn trục z). |

**Giải thích giữ quyết định `Release` cho `lo4` dù `qc_sample` gợi ý `Rework` (`3/9 = 0,333` lỗi chính):**
- Ba lỗi `E7` chính trong mẫu QC của `lo4` có vector dịch lệch nhau về hướng: `(0; +0,45)` (`s02f06:p27`), `(−0,10; −0,60)` (`s02f27:p11`), và `(+0,40; −0,35)` (`s04f07:p22`) — tương tự 3 lỗi `E7` lẻ khác chiều ở `lo1` sau sửa: `(−0,60; +0,05)`, `(+0,55; −0,10)`, `(−0,05; +0,45)`.
- Trên toàn lô sau sửa ([batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)), phép dịch chung tối ưu của `lo4` là `(0; 0)` (`×1,00`) và không còn bất kỳ cờ cả lô nào.
- Do đó, 3 box `E7` là lỗi lẻ tự nhiên của model, không phải lỗi hệ thống cần `Rework`; nhóm giữ `Release` cho `lo4` và ghi nhận lỗi lẻ vào phiếu lỗi.

## 4. Dẫn chứng trong [thư mục bài nộp](../../ket-qua/)

- **Phân công & quy trình:** [TEAM.md](../../TEAM.md), [PHAN_CONG.md](../../ket-qua/PHAN_CONG.md)
- **T1 · Đo mốc đối chiếu:** [prelabel_report.md](../../ket-qua/prelabel_report.md)
- **T2 · Kế hoạch & ngân sách:** [audit_plan.md](../../ket-qua/audit_plan.md)
- **T3 · Script đo cả lô:** [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv), [script_note.md](../../ket-qua/script_note.md)
- **T4 · Mở box, sửa & xác minh:** [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [lo1_fixed.json](../../ket-qua/lo1_fixed.json), [lo4_fixed.json](../../ket-qua/lo4_fixed.json), [lo6_fixed.json](../../ket-qua/lo6_fixed.json)
- **T5 · Báo cáo lỗi model & phiếu lỗi:** [model_defect_report.md](../../ket-qua/model_defect_report.md), thư mục [tickets/](../../ket-qua/tickets/)
- **T6 · QC & quyết định:** [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)
- **T7–T8 · Trình bày & báo cáo cá nhân:** [present.pdf](../../ket-qua/present.pdf), [03237_LeQuangKhai.md](./03237_LeQuangKhai.md), [04049_NguyenDucAnh.md](./04049_NguyenDucAnh.md), [03311_DuongQuocHuy.md](./03311_DuongQuocHuy.md), [03248_DangTrungHieu.md](./03248_DangTrungHieu.md)

## 5. Kết luận sau phản biện và điều nhóm bỏ sót

- **Kết luận hiện tại (trước khi công bố đáp án T7):** Cả 6 lô đạt trạng thái `Release` sau khi áp dụng 3 phép sửa hệ thống có đối chứng bằng số liệu (`lo1` dịch xy, `lo4` phóng Car ×1,16 giữ đáy, `lo6` hạ z −0,45 m). Toàn bộ ngân sách kiểm tra giữ ở mức `30/40` lượt, đảm bảo 3 vòng xoay người và 60 box QC độc lập. *(Phần đối chiếu sau phản biện T8 và kết luận cuối sẽ được cập nhật sau T7–T8.)*
- **Điều nhóm biết mình bỏ sót / chưa kiểm tra `(cập nhật sau T7)`:**
  1. **Chưa xem ảnh camera:** Nhóm soi box bằng số liệu LiDAR (`src/soi_box.py`) và không đưa ảnh vào AI nên các nghi ngờ `E1` (đặc biệt `lo3` có `7/17 = 0,41` Cyclist quay ngược so với Car gần nhất, như `s03f14:p17` lệch `177°`), `E4` (sai class, như `lo5 s01f18:p21` Pedestrian dài `1,17 m` score `0,22`), và `E8` (che khuất) đều ở mức "chưa xác nhận camera".
  2. **Nhóm lỗi script không bắt được:** `E4` (sai class), `E5` (thiếu box), `E8` (che khuất), lỗi quay ngược `180°` của Car (trục PCA chỉ đo góc mod `180°`), và `E6` box ma nhiều điểm (như bụi cây ở Day 24 hay `lo6 s01f43:p9` score `0,92` có `0` điểm trong box nhưng `826` điểm trong bán kính `4 m`).
  3. **Giới hạn cỡ mẫu nhỏ (`< 8` box/lô):** Các class `Pedestrian` ở `lo3` (`7`), `lo4` (`5`), `lo6` (`5`) và `Bus` ở `lo2` (`2`) không đủ mẫu để chạy quy tắc so sánh cả lô.
  4. **Suy luận nguyên nhân gốc:** Phân loại `cảm biến` (`lo1`, `lo6`) và `model` (`lo4`) dựa trên dấu hiệu hình học và phạm vi ảnh hưởng (cả lô vs riêng class Car), chưa có kiểm chứng trực tiếp trên tệp calib cảm biến hoặc trọng số huấn luyện model.
  5. **Đối chiếu đáp án Coach:** Chưa có đáp án lỗi thật của 6 lô từ Coach — mục này sẽ được đối chiếu và cập nhật ngay sau T7.
