# Kế hoạch phân chia công việc · Nhóm LQK

- Mã nhóm: `LQK` · Lớp: `K5 · L2`
- Tên fork: `K5-L2-Day25-LQKhai-Batch-Audit`
- Repo nhóm: `https://github.com/kasdie/K5-L2-Day25-LQKhai-Batch-Audit-Student`

## 1. Thành viên và vai trò

| MSSV | Họ và tên | Mã vai | Phần việc chính |
| --- | --- | --- | --- |
| 03237 | Lê Quang Khải | P1 | Phụ trách script (`batch_checks.py`, `fix_lot.py`, `soi_box.py`), giữ máy chung (đủ 6 lô), điều phối, slide (`present.pdf`) |
| 04049 | Nguyễn Đức Anh | P2 | Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc; `audit_plan.md`, `diagnosis.json` |
| 03311 | Dương Quốc Huy | P3 | Phụ trách nhật ký: `audit_log.csv`, `fix_log.csv`, kiểm soát ngân sách 40, `model_defect_report.md`, phiếu lỗi `tickets/` |
| 03248 | Đặng Trung Hiếu | P4 | Phụ trách QC: rút mẫu ≥ 60 box, `qc.csv`, `decision.md`; nhắc giờ, đổi vòng, soát tên tệp |

## 2. Phân máy và task CVAT

Mỗi lô có đúng một task CVAT gốc trên một máy; khi đổi vòng ở T4, thành viên sang ngồi máy giữ task của lô đó, không tạo lại task.

| Máy | Thành viên phụ trách | Task CVAT trên máy | Dữ liệu lưu trên máy |
| --- | --- | --- | --- |
| Máy P1 (máy chung) | P1 · Lê Quang Khải | `D25-LQK-lo1`, `D25-LQK-lo2` | Đủ 6 lô (`lo1` … `lo6`) để chạy script, QC và tổng hợp `*_fixed.json` |
| Máy P2 | P2 · Nguyễn Đức Anh | `D25-LQK-lo3`, `D25-LQK-lo4` | `lo3`, `lo4` |
| Máy P3 | P3 · Dương Quốc Huy | `D25-LQK-lo5` | `lo5` |
| Máy P4 | P4 · Đặng Trung Hiếu | `D25-LQK-lo6` | `lo6` |

## 3. Timeline 14:00–18:00 theo chặng (T1–T8)

| Giờ | Chặng | Chủ trì & phối hợp | Tệp đầu ra cần có |
| --- | --- | --- | --- |
| 14:00–14:10 | Nhận lô, chia vai | **P1** (mở gói trên máy chung, điều phối); **P2–P4** (tạo task CVAT theo máy) | 6 task CVAT có pre-label (`D25-LQK-lo1`..`lo6`), `TEAM.md`, `ket-qua/PHAN_CONG.md` |
| 14:10–14:40 | T1 · Đo mốc đối chiếu | **P2, P3** (đối chiếu frame `s01f02` Day 24); **P1** (chạy `prelabel.py cost`, `checks.py`) | `ket-qua/prelabel_report.md` |
| 14:40–15:00 | T2 · Kế hoạch và ngân sách | **P2** (chủ trì viết kế hoạch); **P1** (chạy `--counts`, push trước 15:00); **P3, P4** (duyệt ngân sách 40) | `ket-qua/audit_plan.md` (đã push trước 15:00) |
| 15:00–15:50 | T3 · Viết script đo cả lô | **P1** (chủ trì `batch_checks.py`, `fix_lot.py`, `soi_box.py`); **P2** (rà soát ngưỡng & quy tắc) | `src/batch_checks.py`, `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md` |
| 15:50–16:45 | T4 · Mở box, sửa, xác minh | **P1–P4** (xoay 3 vòng); **P3** (ghi `audit_log.csv`, `fix_log.csv`, giữ ngân sách ≤ 40); **P4** (nhắc giờ, đổi vòng); **P1** (chạy `batch_report_sau_sua.json`) | `ket-qua/audit_log.csv`, `ket-qua/fix_log.csv`, `ket-qua/lo<n>_fixed.json`, `ket-qua/batch_report_sau_sua.json` |
| 16:45–17:10 | T5 · Báo cáo lỗi model | **P3** (chủ trì báo cáo & phiếu lỗi); **P2** (nguyên nhân gốc); **P1** (số liệu thống kê) | `ket-qua/model_defect_report.md`, ≥ 3 phiếu `ket-qua/tickets/TK-*.md` |
| 17:10–17:25 | T6 · QC và quyết định | **P4** (chủ trì rút mẫu ≥ 60 box seed `LQK`, `qc.csv`, `decision.md`, soát tên tệp); **P2** (chủ trì `diagnosis.json`); **P1–P3** (chấm box QC trên máy giữ task) | `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json`, tag `lock-d25` |
| 17:25–18:00 | T7–T8 · Công bố, phản biện, nộp bài | **P1** (`present.pdf`, điều phối phản biện); **P2–P4** ("điều tôi bỏ sót", dẫn số liệu, `verdict_revised.json` nếu đổi); cả nhóm viết báo cáo | `ket-qua/present.pdf`, `ket-qua/verdict_revised.json` (nếu đổi), `report/team/group_report.md`, 4 báo cáo cá nhân, tag `submit-d25` |

## 4. Bảng 3 vòng ở chặng T4

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| Vòng 1 · Đọc báo cáo script | `lo1`, `lo2` | `lo3`, `lo4` | `lo5` | `lo6` |
| Vòng 2 · Mở box và sửa | `lo6` | `lo1`, `lo2` | `lo3`, `lo4` | `lo5` |
| Vòng 3 · Xác minh sau sửa | `lo5` | `lo6` | `lo1`, `lo2` | `lo3`, `lo4` |

## 5. Checklist đầu ra theo từng thành viên

- **P1 · Lê Quang Khải (`03237`):**
  - [ ] Giải nén đủ 6 lô trên máy chung, chạy `check_setup.py --data data --counts`
  - [ ] `src/batch_checks.py`, `src/fix_lot.py` (nếu chỉnh sửa), `src/soi_box.py`
  - [ ] `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md`
  - [ ] `ket-qua/batch_report_sau_sua.json`, các tệp `ket-qua/lo<n>_fixed.json` được tổng hợp trên máy chung
  - [ ] `ket-qua/present.pdf` (5 slide) và `report/team/group_report.md` (phối hợp cả nhóm)
  - [ ] Báo cáo cá nhân: `report/team/03237_LeQuangKhai.md` (kèm 3 câu exit ticket)

- **P2 · Nguyễn Đức Anh (`04049`):**
  - [ ] `TEAM.md`, `ket-qua/PHAN_CONG.md`
  - [ ] `ket-qua/prelabel_report.md` (phối hợp P1, P3)
  - [ ] `ket-qua/audit_plan.md` (hoàn thiện trước 15:00)
  - [ ] `ket-qua/diagnosis.json` (đủ 6 lô, có `root_cause` cho Hold/Rework)
  - [ ] `ket-qua/verdict_revised.json` (nếu đổi quyết định sau phản biện)
  - [ ] Báo cáo cá nhân: `report/team/04049_NguyenDucAnh.md` (kèm 3 câu exit ticket)

- **P3 · Dương Quốc Huy (`03311`):**
  - [ ] `ket-qua/audit_log.csv` (ghi đủ mọi dòng `opened=Y`, tổng ≤ 40 lượt)
  - [ ] `ket-qua/fix_log.csv` (đủ tham số, lý do, phạm vi, số box, chỉ số trước/sau, box xác minh)
  - [ ] `ket-qua/model_defect_report.md` (bảng class × khoảng cách × lô, đối chiếu Day 24, nguyên nhân gốc)
  - [ ] Ít nhất 3 phiếu lỗi trong `ket-qua/tickets/` (`TK-1.md`, `TK-2.md`, `TK-3.md`…)
  - [ ] Báo cáo cá nhân: `report/team/03311_DuongQuocHuy.md` (kèm 3 câu exit ticket)

- **P4 · Đặng Trung Hiếu (`03248`):**
  - [ ] Nhắc giờ các chặng, điều phối đổi vòng T4 đúng giờ, soát tên tệp trước các mốc `labkit`
  - [ ] `ket-qua/qc.csv` (rút mẫu với seed `LQK`, ≥ 60 box hợp lệ, mỗi lô ≥ 8 box trong bán kính 50 m)
  - [ ] `ket-qua/decision.md` (ghi seed `LQK`, tổng hợp QC và lý do quyết định từng lô)
  - [ ] Báo cáo cá nhân: `report/team/03248_DangTrungHieu.md` (kèm 3 câu exit ticket)

## 6. Quy ước chung

- **Mã vai trong nhật ký:** Luôn dùng `P1`, `P2`, `P3`, `P4` trong `audit_log.csv`, `fix_log.csv`, `qc.csv` và khi mô tả lỗi; không ghi tên thật.
- **Bảo mật dữ liệu:** Tuyệt đối không commit `data/`, `local/`, file `*.enc`, ảnh camera, ảnh BEV, file BIN/PCD hay mật khẩu CVAT. Chỉ đưa số liệu nhãn (tọa độ, kích thước, mã lỗi) và văn bản lên GitHub.
- **Sử dụng AI:** Chỉ cung cấp số liệu nhãn và tài liệu hướng dẫn cho AI; tuyệt đối không đưa ảnh hay dữ liệu cảm biến trong `data/`. Nhóm đã dùng Antigravity/Claude để hỗ trợ viết code và văn bản; toàn bộ quy tắc, số liệu và đầu ra được nhóm tự kiểm tra lại bằng cách chạy script trực tiếp trên dữ liệu và tự soát qua `python -m labkit --checkpoint <mốc>`.

## 7. Các mốc Git bắt buộc

1. **Trước 15:00:** Push `ket-qua/audit_plan.md` lên GitHub (`python -m labkit --checkpoint plan`).
2. **17:25:** Khóa bài T1–T6, kiểm tra bằng `python -m labkit --checkpoint lock`, tạo và push tag `lock-d25`.
3. **Sau T8 (phản biện):** Hoàn tất slide, báo cáo nhóm và báo cáo cá nhân, kiểm tra bằng `python -m labkit --checkpoint submit`, tạo và push tag `submit-d25`. Sau đó mỗi thành viên tự nộp URL fork public lên LMS đúng hạn.
