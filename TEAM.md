# TEAM · Day 25

- Mã nhóm: `LQK`
- Lớp: `K5 · L2`

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Cột MSSV ghi 5 số cuối của mã số sinh viên, vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03237 | Lê Quang Khải | P1 | Phụ trách script (`batch_checks.py`, `fix_lot.py`, `soi_box.py`), giữ máy chung (đủ 6 lô), điều phối, slide |
| 04049 | Nguyễn Đức Anh | P2 | Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc; `audit_plan.md`, `diagnosis.json` |
| 03311 | Dương Quốc Huy | P3 | Phụ trách nhật ký: `audit_log.csv`, `fix_log.csv`, ngân sách 40, `model_defect_report.md`, phiếu lỗi `tickets/` |
| 03248 | Đặng Trung Hiếu | P4 | Phụ trách QC: rút mẫu ≥ 60 box, `qc.csv`, `decision.md`; nhắc giờ, đổi vòng, soát tên tệp |

## Chia vòng

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc (`audit_plan.md`, `diagnosis.json`) | P2 · Nguyễn Đức Anh (`04049`) |
| Phụ trách script (`batch_checks.py`, `fix_lot.py`, `soi_box.py`), giữ máy chung (đủ 6 lô), điều phối, slide | P1 · Lê Quang Khải (`03237`) |
| Phụ trách nhật ký: nhật ký mở box và sửa (`audit_log.csv`, `fix_log.csv`), ngân sách 40, báo cáo lỗi model, phiếu lỗi `tickets/` | P3 · Dương Quốc Huy (`03311`) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md`; nhắc giờ, đổi vòng, soát tên tệp | P4 · Đặng Trung Hiếu (`03248`) |

Phân máy và task CVAT: máy `P1` giữ task `D25-LQK-lo1`, `D25-LQK-lo2` và đồng thời là máy chung giữ đủ 6 lô; máy `P2` giữ `D25-LQK-lo3`, `D25-LQK-lo4`; máy `P3` giữ `D25-LQK-lo5`; máy `P4` giữ `D25-LQK-lo6`. Làm lô nào thì ngồi máy giữ task của lô đó (xem [RULES](RULES.md)).

Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4:

- `P1` (Lê Quang Khải): Quyết định đã đổi sau khi mở box: bỏ cờ `L-Z` của starter cho `lo1`/`lo3`/`lo4` sau khi đối chiếu độ cao đáy so với mặt đất (`rel_base`) và khoảng hở đỉnh (`top_gap`) với các lô bạn; chỉ giữ `L-Z` cho `lo6`.
- `P2` (Nguyễn Đức Anh): Quyết định đã đổi sau khi mở box: bỏ cờ `L-XY` của `lo4`: Cyclist `lo4` chỉ dịch `0,05 m`, các class không dịch cùng chiều; lỗi thật của `lo4` là `L-SIZE` của Car.
- `P3` (Dương Quốc Huy): Quyết định đã đổi sau khi mở box: không gọi `L-YAW` cho `lo3` dù Cyclist quay ngược `7/17`: dưới ngưỡng `0,6`, cỡ mẫu nhỏ và chưa xác nhận được bằng camera.
- `P4` (Đặng Trung Hiếu): Quyết định đã đổi sau khi mở box: giữ `Release` cho `lo4` dù `qc_sample` gợi ý `Rework` (3/9 `E7`): 3 box dịch theo các chiều khác nhau, dịch gộp bằng (0, 0), nên đây là lỗi lẻ của model, không phải lỗi cả lô.
