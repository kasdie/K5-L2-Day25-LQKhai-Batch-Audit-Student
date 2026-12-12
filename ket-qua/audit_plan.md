# Kế hoạch kiểm định · Nhóm LQK

Kế hoạch được lập trước khi mở xem dữ liệu box, chỉ dựa trên thống kê số lượng từ `python check_setup.py --data data --counts` (mỗi lô 6 frame): `lo1` (Car 142, Cyclist 69, Pedestrian 9), `lo2` (Bus 4, Car 82, Cyclist 34, Pedestrian 14, Truck 11), `lo3` (Car 138, Cyclist 38, Pedestrian 7), `lo4` (Car 135, Cyclist 30, Pedestrian 5), `lo5` (Car 123, Cyclist 49, Pedestrian 10), `lo6` (Car 128, Cyclist 59, Pedestrian 5).

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — sai độ cao cả lô):** Có ít nhất một lô bị lệch độ cao đáy box trên toàn bộ một class (Car hoặc Cyclist) so với mặt đất. Đo `median(z − h/2 − ground_z)` theo từng class; bác bỏ nếu độ chênh so với trung vị các lô khác `≤ 0,25 m` **HOẶC** khoảng hở đỉnh điểm LiDAR–đỉnh box (`top_gap`) không lệch cùng chiều `> 0,2 m`.
- **H2 (`L-SIZE` — sai kích thước cả lô):** Có ít nhất một lô mà các box `Car` bị co hoặc giãn đều kích thước. Bác bỏ nếu cả 3 tỉ lệ trung vị `l`, `w`, `h` của lô đó chia cho trung vị các lô khác đều nằm trong đoạn `[0,92; 1,08]`.
- **H3 (`L-XY` — lệch vị trí mặt bằng cả lô):** Có ít nhất một lô mà các box bị lệch tâm đều theo phương ngang `(x, y)`. Bác bỏ nếu phép dịch chung tối ưu (quét trên lưới bước `0,05 m` trong phạm vi `±0,6 m` để tối đa hóa số điểm LiDAR nằm trong box) có độ dịch `< 0,2 m` **HOẶC** mức tăng số điểm LiDAR trong box `< 15%`.
- **H4 (`L-YAW` — ngược hướng cả lô):** Có ít nhất một lô mà `Cyclist` bị quay ngược hướng so với dòng xe cùng chiều. Bác bỏ nếu tỉ lệ `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong bán kính `8 m` là `≤ 0,6` hoặc không vượt các lô khác `> 0,3`; đồng thời với `Car`, trục chính PCA của cụm điểm LiDAR trong box lệch so với yaw trung vị `≤ 30°`.
- **H5 (mẫu nhỏ dễ cảnh báo nhầm):** Các class có ít box trong một lô (như `Pedestrian ≤ 10` ở `lo1` 9, `lo3` 7, `lo4` 5, `lo5` 10, `lo6` 5; hoặc `Bus` 4 ở `lo2`) dễ cho giá trị trung vị nhiễu và tạo cảnh báo giả. Không kết luận lỗi cả lô khi class có `< 8` box; bác bỏ nghi ngờ lỗi cả lô nếu độ lệch không lặp lại nhất quán khi soi mẫu hoặc biến mất khi so với mẫu đủ lớn.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box so với mặt đất (`z − h/2 − ground_z`) | Car, Cyclist, Truck, Bus, Pedestrian | Trung vị các lô khác và đáy tham chiếu trong README | Chênh so với trung vị các lô khác `> 0,25 m` |
| Khoảng hở đỉnh điểm LiDAR–đỉnh box (`top_gap`) | Car, Cyclist, Truck, Bus, Pedestrian | Trung vị các lô khác và chiều lệch của đáy box | Lệch cùng chiều với đáy box `> 0,2 m` |
| Tỉ lệ kích thước (`l`, `w`, `h`) | Car, Cyclist | Trung vị `l`, `w`, `h` của các lô khác | Cả 3 tỉ lệ cùng `< 0,92` hoặc cùng `> 1,08` (co/giãn đều), class `≥ 8` box |
| Tỉ lệ box nằm trong Bảng 4.3 | Car, Truck, Bus, Cyclist, Pedestrian | Khoảng kích thước Bảng 4.3 trong README | Chỉ làm bằng chứng kèm L-SIZE: so với tỉ lệ của các lô khác |
| Phép dịch chung tối ưu `(dx, dy)` trên lưới `0,05 m` (`±0,6 m`) | Car, Cyclist | Mật độ điểm LiDAR bên trong box (`points_in`) | Độ dịch tối ưu `≥ 0,2 m` và tăng số điểm `≥ 15%` |
| Tỉ lệ Cyclist quay ngược | Cyclist | Yaw của `Car` gần nhất trong bán kính `8 m` và các lô khác | Tỉ lệ lệch `> 135°` vượt `0,6` và cao hơn các lô khác `> 0,3` |
| Độ lệch trục PCA điểm LiDAR so với yaw box | Car | Yaw trung vị của box | Lệch trục PCA `> 30°` |
| Tỉ lệ box bị cảnh báo theo mã lỗi E | Car, Truck, Bus, Cyclist, Pedestrian | Trung vị tỉ lệ từng mã E ở các lô khác | Tỉ lệ một mã E tăng bất thường trên class có `≥ 8` box |

## 3. Ngân sách 40 lần mở box

Chặng T1 đo trên frame `s01f02` của Day 24 (không thuộc 6 lô hôm nay) nên cột `T1 đã mở` bằng `0` cho cả 6 lô.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box:
- **Lô bị cảnh báo:** mở `1` box lệch nặng nhất theo chỉ số của script + tối đa `3` box xác nhận (soi qua `src/soi_box.py` hoặc mở trong CVAT).
- **Lô không bị cảnh báo:** mở `2–3` box ngẫu nhiên theo seed `LQK` (+ `1` box có tín hiệu lỗi lẻ nếu có).
- **Sau khi sửa cả lô:** mở lại `≥ 2` box **KHÁC** (chưa mở ở vòng trước) để xác minh kết quả sửa.

## 4. Khi nào dừng, khi nào kết luận

- **Ghi nhận lượt mở box:** "mở box" nghĩa là xem trong CVAT hoặc soi bằng số liệu LiDAR qua `src/soi_box.py`; mỗi lần mở ghi đúng `1` dòng `opened=Y` trong `audit_log.csv` kèm mã vai (`P1`–`P4`), giữ tổng toàn nhóm `≤ 40`.
- **Script cảnh báo một batch:** mở `1` box lệch nặng nhất và tối đa `3` box xác nhận (xem góc nhìn bên, ảnh camera hoặc số liệu LiDAR qua `src/soi_box.py`) trước khi kết luận và sửa cả lô; dừng mở thêm cho lô đó ngay khi đã đủ bằng chứng xác nhận hoặc bác bỏ.
- **Coi batch không có lỗi hàng loạt khi:** mọi chỉ số đều nằm trong ngưỡng bác bỏ (đáy lệch `≤ 0,25 m` hoặc `top_gap ≤ 0,2 m`, cả 3 tỉ lệ kích thước trong `[0,92; 1,08]`, dịch tối ưu `< 0,2 m` hoặc tăng điểm `< 15%`, Cyclist ngược `≤ 0,6` hoặc không vượt lô khác `> 0,3`, PCA Car `≤ 30°`); vẫn mở ngẫu nhiên `2–3` box (seed `LQK`) để tránh bỏ sót.
- **Kết luận là lỗi hàng loạt khi:** một class có `≥ 8` box vượt ngưỡng cảnh báo ở Bảng 2 và các box mở xác nhận cho thấy cùng một kiểu/hướng lệch lặp lại nhất quán trên cả class; sau sửa mở lại `≥ 2` box khác và xác nhận chỉ số sau sửa đã về trong ngưỡng bình thường.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 16:05: lo1, lo4, lo6 (bị script cảnh báo) dùng 4 lượt ở vòng 2 (1 box lệch nặng nhất + 3 box xác nhận) thay vì 3, lấy 1 lượt dự phòng của mỗi lô, vì mục 4 cho phép tối đa 3 box xác nhận.
- thay đổi 16:30: lo2, lo3, lo5 (không bị cảnh báo, không sửa) chỉ dùng 1 lượt ở vòng 3 thay vì 2 vì không có tệp `_fixed` để xác minh; trả 3 lượt về dự phòng. Tổng đã dùng 30/40.
- thay đổi 16:30: "mở box" thực hiện bằng soi số liệu LiDAR (`src/soi_box.py`), không xem ảnh camera; các nghi ngờ E1 (lo3 s03f14:p17, lo5 s01f40:p10) ghi là chưa xác nhận.
