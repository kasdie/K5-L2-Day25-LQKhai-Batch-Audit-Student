# Báo cáo lỗi model · Nhóm LQK

## 1. Tóm tắt

Trong 6 lô pre-label (`6` frame/lô, đánh giá trên box `≤ 50 m`), có **3 lô mắc lỗi cả lô** là `lo1` (`L-XY` dịch mặt bằng cả lô), `lo4` (`L-SIZE` co kích thước riêng class Car) và `lo6` (`L-Z` nâng độ cao cả lô); 3 lô còn lại (`lo2`, `lo3`, `lo5`) là `L-NONE`. Nhóm đã áp dụng 3 phép sửa hàng loạt bằng `scripts/fix_lot.py`: dịch `lo1` `(−0,35; +0,35) m` (`220` box), phóng `lo4` Car `×1,16` giữ đáy (`135` box), và hạ `lo6` `dz = −0,45 m` (`192` box). Sau sửa, tổng số cờ cấp box (`E2`/`E3`/`E6`) giảm từ `516` xuống `394`, `batch_report_sau_sua.json` không còn cờ ở cả 6 lô. Kiểm tra xác minh (`30/40` lượt soi) và QC ngẫu nhiên `60` box (seed `LQK`) cho thấy không còn lỗi cả lô hay lỗi `nang`, chỉ còn lỗi lẻ của model (chủ yếu `E7` lệch tâm khác chiều và `1` ca `E6` box `0` điểm), nên cả 6 lô đều được quyết định `Release`.

## 2. Lỗi theo class × khoảng cách × batch

Bảng tỉ lệ box có `≥ 1` cờ lỗi cấp box (`E2`/`E3`/`E6`) theo dạng `n=…, gốc% → sau sửa%`:

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | n=29, 34% → 38% | n=55, 40% → 38% | n=57, 42% → 39% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo1 | Cyclist | n=9, 78% → 78% | n=35, 66% → 66% | n=25, 32% → 32% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo1 | Pedestrian | n=1, 0% → 0% | n=3, 67% → 67% | n=5, 80% → 60% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo2 | Car | n=17, 6% → 6% | n=17, 18% → 18% | n=27, 15% → 15% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo2 | Cyclist | n=3, 0% → 0% | n=16, 31% → 31% | n=11, 36% → 36% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo2 | Pedestrian | n=3, 33% → 33% | n=5, 0% → 0% | n=5, 20% → 20% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo2 | Truck | n=3, 0% → 0% | n=3, 33% → 33% | n=2, 0% → 0% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo2 | Bus | n=0 | n=0 | n=2, 50% → 50% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo3 | Car | n=31, 13% → 13% | n=43, 14% → 14% | n=64, 36% → 36% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo3 | Cyclist | n=9, 44% → 44% | n=15, 33% → 33% | n=14, 43% → 43% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo3 | Pedestrian | n=0 | n=3, 33% → 33% | n=4, 50% → 50% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo4 | Car | n=28, 61% → 39% | n=51, 47% → 29% | n=56, 43% → 23% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo4 | Cyclist | n=4, 75% → 75% | n=16, 62% → 62% | n=10, 10% → 10% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo4 | Pedestrian | n=0 | n=2, 0% → 0% | n=3, 67% → 67% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo5 | Car | n=29, 28% → 28% | n=36, 47% → 47% | n=58, 28% → 28% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo5 | Cyclist | n=4, 75% → 75% | n=24, 38% → 38% | n=21, 29% → 29% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo5 | Pedestrian | n=2, 100% → 100% | n=6, 50% → 50% | n=2, 100% → 100% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo6 | Car | n=32, 91% → 25% | n=51, 63% → 33% | n=45, 71% → 31% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo6 | Cyclist | n=9, 100% → 56% | n=31, 81% → 68% | n=19, 32% → 42% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |
| lo6 | Pedestrian | n=0 | n=3, 67% → 67% | n=2, 100% → 100% | `flags.csv` / `flags_sau_sua` (E2/E3/E6) |

*Lưu ý:* Các quy tắc cấp box chỉ đo `E2`/`E3`/`E6` nên lỗi dịch mặt bằng `L-XY` ở `lo1` không làm giảm mạnh tỉ lệ cờ trong bảng trên (thể hiện rõ hơn ở chỉ số cấp lô bên dưới).

**Tổng hợp lỗi cả lô theo từng batch (trước → sau sửa):**

| Batch | Kiểu lỗi | Chỉ số cấp lô | Trước sửa | Sau sửa |
|---|---|---|---|---|
| lo1 | `L-XY` (cả lô, `220` box) | Phép dịch tối ưu & điểm LiDAR | `(−0,35; +0,35) m`, `29023 → 43681` (`×1,505`) | `(0,00; 0,00) m`, `43732` điểm (`×1,000`), không cờ |
| lo2 | `L-NONE` | Kích thước, độ cao, dịch, yaw | Car `l/w/h` `1,091/1,057/1,043`, dịch `(0; 0)`, Cyc ngược `0/3` | Không sửa |
| lo3 | `L-NONE` | Yaw, PCA Car, độ cao, dịch | Cyc ngược `7/17 = 0,412` (`< 0,6`), PCA Car `10,3°`, dịch `(0; 0)` | Không sửa |
| lo4 | `L-SIZE` (Car, `135` box) | Tỉ lệ `l/w/h`, % Bảng 4.3, cờ `E3` | `0,877 / 0,856 / 0,852`; `0,0%` Bảng 4.3; `49` cờ `E3` | `1,015 / 0,993 / 0,988`; `52,6%` (peer `57,7%`); `2` cờ `E3`, không cờ |
| lo5 | `L-NONE` | Độ cao, `top_gap`, dịch, yaw | Ped đáy−đất `+0,494 m` nhưng `top_gap −0,193 m`; Car/Cyc bình thường | Không sửa |
| lo6 | `L-Z` (cả lô, `192` box) | Đáy−đất, `top_gap`, cờ `E2` | Car `+0,518` / Cyc `+0,555 m`; `top_gap −0,500 m`; `135` cờ `E2` | Car `+0,068` / Cyc `+0,105 m`; `top_gap −0,061 m`; `73` cờ `E2`, không cờ |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | cảm biến | Lệch hiệu chuẩn ngoại trục `xy` đồng đều cả lô: `batch_rule_shift` cho phép dịch tối ưu `(−0,35; +0,35) m` làm tổng điểm LiDAR tăng `29023 → 43681` (`×1,505`), Car `(−0,35; +0,35) m` `×1,45` và Cyclist `(−0,40; +0,35) m` `×1,722` cùng chiều; 5 lô khác `(0; 0) ×1,00`; `3/4` box soi vòng 2 là `E7` cùng chiều. |
| lo2 | Không có lỗi cả lô (`L-NONE`) | Không quy tắc nào vượt ngưỡng; soi `4` box chỉ gặp `3` lỗi `E3` nhẹ lẻ (Car rộng `2,12–2,20 m`, Cyclist dài `1,45 m`); `lo2` không có `pp_score` là bình thường theo README. |
| lo3 | Không có lỗi cả lô (`L-NONE`) | Cyclist ngược `7/17 = 0,412` (peer `0,229`) dưới ngưỡng `0,6`; trục PCA Car lệch trung vị `10,3°` (`≤ 30°`); soi `4` box gặp `1` `E1` nghi (`s03f14:p17`, chưa xem camera) và `1` `E7` nhẹ lẻ. |
| lo4 | model | Kích thước Car bị co đều `~0,86` nhưng chỉ xảy ra ở Car (Cyclist/Pedestrian bình thường): trung vị Car `3,54×1,49×1,27 m`, tỉ lệ so với 5 lô khác `0,877 / 0,856 / 0,852`, `0%` Car trong Bảng 4.3 (peer `57,4%`); `4/4` box soi vòng 2 là `E3` chính; sau phóng `×1,16` giữ đáy còn `2` cờ `E3` (từ `49`). |
| lo5 | Không có lỗi cả lô (`L-NONE`) | Pedestrian đáy−đất `+0,494 m` (`n = 10`) nhưng `top_gap −0,193 m` bình thường (mặt đất bậc/vỉa hè); soi `s01f18:p7` đáy `+0,96 m` nhưng đỉnh khớp `−0,14 m` (OK); chỉ có lỗi lẻ `E3` nhẹ và `E1` nghi ở `45 m`. |
| lo6 | cảm biến | Lệch độ cao lắp/hiệu chuẩn trục `z` ảnh hưởng cả lô: đáy−đất Car `+0,518 m` (`n = 128`), Cyclist `+0,555 m` (`n = 59`) so với lô khác `+0,079 / +0,116 m` (`d_rel = +0,439 m`); `top_gap` Car `−0,500 m` (peer `−0,099 m`, `d_top = −0,401 m`) cùng chiều box nổi; đáy tuyệt đối Car `−1,23 m` vs tham chiếu `−1,74 m`; `3/4` box soi vòng 2 là `E2` chính. |

## 4. So với Day 24

- **Khác biệt bản chất lỗi:** Lỗi ở Day 24 chủ yếu là lỗi **người gán** mang tính lẻ, ngẫu nhiên, phải chỉnh từng box. Ở Day 25, lỗi nghiêm trọng nhất là lỗi **hệ thống cả lô** (do cảm biến ở `lo1`, `lo6` hoặc model ở `lo4`), lặp cùng một phép biến đổi trên toàn bộ lô hoặc class nên sửa được bằng `1` phép biến đổi đồng loạt (ở mốc T1 trên frame Day 24 `s01f02` gồm `19` box, sửa pre-label tốn công `1,8` so với vẽ mới `19`, tiết kiệm `87,9%`).
- **Điểm giống nhau và đối chiếu 3 điểm yếu Day 24:**
  1. **`E7` lệch tâm:** Ở Day 24, `E7` là lỗi người gán phổ biến nhất (`L2: 5/12`, `L3: 7/17`). Sang Day 25, sau khi sửa xong `L-XY` ở `lo1`, `E7` lệch tâm khác chiều vẫn là lỗi lẻ phổ biến nhất của model trong mẫu QC `60` box (`lo1`: `3/13`, `lo4`: `3/9`, `lo2`: `1/9` chính + `2/9` nhẹ, `lo3`: `1/10` chính + `1/10` nhẹ, `lo6`: `1/9` chính).
  2. **`E2` đáy box và độ nhiễu luật `R_DAY`:** Ở Day 24, luật `R_DAY` (`E2`) chỉ đạt precision `8/78` vì cách lấy `p5` trong vòng `4 m` kéo nền thấp `~0,1 m`. Ở Day 25, `rule_base` (`E2`) lặp lại đúng nhược điểm này trên địa hình vỉa hè/bậc (ví dụ `lo1` Cyclist `15–30 m` có `21/35` box bị cờ `E2`; `lo5` `s01f18:p7` đáy `+0,96 m` nhưng đỉnh khớp `−0,14 m`).
  3. **`E6` hộp ma (bụi cây) và `E3`:** Ở Day 24, `E6` hộp ma bụi cây chiếm `7/25` ở `L4`, luật `E6` chỉ đạt recall `2/12` (do hộp ma chứa `85–953` điểm) và `E3` recall `2/11`. Ở Day 25, script vẫn không tự bắt được hộp ma nhiều điểm (bụi cây), đồng thời QC vẫn phát hiện lỗi lẻ `E6`/`E7` nặng trên box tự tin cao (`lo6` `s01f43:p9` Car `score = 0,92`, `0` điểm trong box, `826` điểm trong bán kính `4 m`).

## 5. Chưa xem

- **Ảnh camera:** Nhóm không xem ảnh camera (theo quy định AI không nhận ảnh), chỉ soi số liệu LiDAR qua `src/soi_box.py`. Do đó các lỗi cần hình ảnh như `E1` ngược hướng (`lo3` Cyclist `7/17`, `s03f14:p17`; `lo5` Car `s01f40:p10`), `E4` sai class (`lo5` `s01f18:p21`), `E5` thiếu box và `E8` bị che khuất đều **chưa xác nhận được**.
- **Class ít mẫu (`< 8` box/lô):** `Pedestrian` ở `lo3` (`n = 7`), `lo4` (`n = 5`), `lo6` (`n = 5`) và `lo2` `Bus` (`n = 2`), `Truck` (`n = 8`, không có peer ở lô khác) không đủ điều kiện chạy quy tắc so sánh cả lô.
- **Box ngoài `50 m` và `pp_score` của `lo2`:** Các chỉ số cả lô chỉ tính cho box `≤ 50 m` (box `> 50 m` chưa đo). Lô `lo2` không có `pp_score` nên chưa đánh giá được tương quan độ tin cậy model trên lô này.
- **Đối chiếu đáp án T7:** Chưa có đáp án T7 của Coach nên phần "điều tôi bỏ sót" để trống chờ T7.
