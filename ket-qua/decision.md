# Quyết định cho 6 batch · Nhóm LQK

Seed QC: `random.seed("LQK")` · lệnh: `python scripts/qc_sample.py draw data --group LQK --fixed ket-qua --out ket-qua/qc.csv` · số box: 60

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | `L-XY` (đã sửa) | 3/13 (0,231) | 0 | cảm biến | Dịch `(−0,35; +0,35) m` (`220` box); điểm `29023 → 43732`; sau sửa dịch `(0; 0) ×1,000`, hết cờ |
| lo2 | Release | `L-NONE` | 1/9 (0,111) | 0 | — | Không vượt ngưỡng: Car `l/w/h` `1,091/1,057/1,043`, dịch `(0; 0)`, Cyc ngược `0/3` |
| lo3 | Release | `L-NONE` | 1/10 (0,100) | 0 | — | Cyc ngược `7/17 = 0,412` (`< 0,6`), PCA Car `10,3°` (`≤ 30°`), dịch `(0; 0)` |
| lo4 | Release | `L-SIZE` Car (đã sửa) | 3/9 (0,333) | 0 | model | Phóng Car `×1,16` giữ đáy (`135` box); Bảng 4.3 `0% → 52,6%`; cờ `E3` `49 → 2`; sau sửa dịch `(0; 0)`, hết cờ |
| lo5 | Release | `L-NONE` | 2/10 (0,200) | 0 | — | Ped đáy−đất `+0,494 m` nhưng `top_gap −0,193 m` (mặt đất bậc); Car/Cyc trong ngưỡng |
| lo6 | Release | `L-Z` (đã sửa) | 2/9 (0,222) | 0 | cảm biến | Hạ `dz = −0,45 m` (`192` box); đáy−đất Car `+0,518 → +0,068 m`; cờ `E2` `135 → 73`; sau sửa hết cờ |

Luật quyết định nhóm dùng: giữ nguyên luật trong `README.md`, đánh giá trên tệp cuối sau sửa (`final_file`): chỉ chọn **Rework** khi vẫn còn lỗi cả lô (script sau sửa vẫn báo cờ trên class đủ box hoặc QC thấy cùng một lỗi lặp theo cùng hướng trên nhiều box), chọn **Hold** khi bằng chứng mơ hồ/mẫu quá nhỏ, còn lại chọn **Release** (các lỗi lẻ còn sót ghi vào phiếu lỗi).

- **Giải thích `lo4` chọn Release dù `qc_sample` gợi ý Rework (`3/9 = 0,333` lỗi `chinh` `E7`):** cả `3` box `E7` trong mẫu QC (`s02f06:p27`, `s02f27:p11`, `s04f07:p22`) lệch theo `3` hướng hoàn toàn khác nhau — `(0,00; +0,45) m`, `(−0,10; −0,60) m`, `(+0,40; −0,35) m` — không tạo thành sai lệch hệ thống. Trên toàn lô sau sửa, `batch_report_sau_sua.json` không còn cờ nào và phép dịch chung tối ưu là `(0; 0) ×1,00`. Do đó đây là lỗi lẻ của model (đã ghi vào `TK-4`), không phải lỗi cả lô, nên giữ quyết định **Release**.
- **Tương tự với `lo1` (`3/13 = 0,231` lỗi `chinh` `E7`):** `3` box `E7` trong QC (`s01f59:p20`, `s05f39:p6`, `s05f39:p24`) cũng lệch khác chiều — `(−0,60; +0,05) m`, `(+0,55; −0,10) m`, `(−0,05; +0,45) m` — trong khi phép dịch chung sau sửa là `(0; 0) ×1,00` và không còn cờ → **Release**, ghi lỗi lẻ vào `TK-4`.
- **`lo2`, `lo3`, `lo5` chọn Release:** không có chỉ số cấp lô nào vượt ngưỡng (`L-NONE`), không có lỗi `nang`, và tỉ lệ lỗi `chinh` trong QC đều thấp (`1/9`, `1/10`, `2/10`).
- **`lo6` chọn Release:** đã sửa `dz = −0,45 m`, `batch_report_sau_sua.json` hết cờ, QC chỉ còn `2/9` lỗi `chinh` lẻ (`s01f43:p9` `E6` ghi `TK-5` và `s01f56:p23` `E7` ghi `TK-4`), không có lỗi `nang`.
