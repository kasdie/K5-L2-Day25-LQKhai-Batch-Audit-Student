# Pre-label có tiết kiệm công không · Nhóm LQK

Frame Day 24 đã đo: `s01f02` (phần việc L2) · pre-label: `local/t1_pre.csv` (PointPillars Day 24, 19 box trong frame) · bản CSV sau khi sửa: `local/t1_final.csv` (snapshot `r1_L2_K2` Day 24) · bản Day 24 v1: `local/day24_v1.csv` (snapshot `r2_L2_K2`, sau guideline v1) · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f02`, `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s01f02`, `python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame s01f02`.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa (`local/t1_final.csv`) | 17 | 1 | 1 | 1 | 1.8 |
| pre-label → Day 24 v1 (`local/day24_v1.csv`) | 16 | 2 | 1 | 1 | 2.3 |
| bản bạn sửa → Day 24 v1 | 18 | 1 | 0 | 0 | 0.5 |

Vẽ mới toàn bộ tốn `1 × 19 = 19` công. Sửa pre-label tiết kiệm được: `1 − 2.3/19 = 87.9%` so với Day 24 v1 (và `1 − 1.8/19 = 90.5%` ở bản sửa).

Chi tiết thay đổi trên frame `s01f02` (lấy `pp_score` từ pre-label):
- `p15` (Car, `pp_score` 0.661): tâm dịch từ `(9.656, −22.796)` → `(9.587, −22.138)`, lệch tâm `0.66 m` (`E7`) — đã sửa.
- `p16` (Car, `pp_score` 0.580) tại `(−11.61, 8.53)`, kích thước `3.83 × 1.74 × 1.44` → xóa và thêm `Cyclist` tại `(−10.09, 8.58)`, kích thước `1.8 × 0.7 × 1.7`: sai class (`E4`), công sửa tính là `1 xóa + 1 thêm`.
- Chênh lệch thêm ở bản Day 24 v1: `p12` (Car, `pp_score` 0.766) chiều dài `4.219 → 4.643` (`E3` nhẹ, `+0.42 m`); `p14` (Car, `pp_score` 0.670) độ cao `z` từ `−1.167 → −1.429` (đáy lệch `0.26 m`, `E2` nhẹ).
- Giữ nguyên không đổi ở cả 3 bản: `p1` (`0.971`), `p2` (`0.934`), `p3` (`0.919`) — đều là `Car` ở gần, `pp_score` cao.

Một lỗi `checks.py` bắt được: kiểu `E2` đáy box lệch mặt đất (như `p14`) · Một lỗi nó bỏ sót: sai class `Car → Cyclist` (`p16`) vì kích thước `3.83 × 1.74 × 1.44` vẫn nằm trong khoảng Bảng 4.3 của `Car`.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f02 | p1 | Car | 0.971 | Xe gần, `pp_score` cao (`0.971`), giữ nguyên không đổi ở cả 3 bản |
| s01f02 | p2 | Car | 0.934 | Xe gần, `pp_score` cao (`0.934`), giữ nguyên không đổi ở cả 3 bản |
| s01f02 | p3 | Car | 0.919 | Xe gần, `pp_score` cao (`0.919`), giữ nguyên không đổi ở cả 3 bản |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f02 | p16 | Car | 0.580 | `pp_score` thấp (`0.580`), sai class (`E4`): thực tế là Cyclist `(−10.09, 8.58)` `1.8×0.7×1.7` nhưng bị gán Car `3.83×1.74×1.44` |
| s01f02 | p15 | Car | 0.661 | `pp_score` thấp (`0.661`), lệch tâm `0.66 m` (`E7`): `(9.656, −22.796)` → `(9.587, −22.138)` |
| s01f02 | p14 | Car | 0.670 | `pp_score` thấp (`0.670`), đáy lệch `0.26 m` (`E2` nhẹ: `z` từ `−1.167` → `−1.429` ở Day 24 v1) |

Tôi tin model ở `Car` gần (`< 20 m`) có `pp_score ≥ 0.85` vì các box `p1` (`0.971`), `p2` (`0.934`), `p3` (`0.919`) đều giữ nguyên qua cả 3 bản; không tin box có `pp_score < 0.7`, vật nhỏ hoặc bị che khuất vì các lỗi `E4`, `E7`, `E2` trên frame `s01f02` đều rơi vào nhóm `pp_score` từ `0.580` đến `0.670`.
