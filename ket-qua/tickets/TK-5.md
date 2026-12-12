# TK-5 · Box Car score 0,92 nhưng 0 điểm LiDAR ở lo6

- **Mã:** TK-5
- **Batch:** lo6
- **Mức:** nhe
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Box Car `s01f43:p9` ở `lo6` có `pp_score = 0,92` nhưng chứa `0` điểm LiDAR bên trong, trong khi có `826` điểm LiDAR nằm trong bán kính `4 m` xung quanh (box ma hoặc lệch tâm `> 0,6 m`).
- **Bằng chứng:** `qc.csv` dòng 53 (mẫu QC trên `lo6_fixed.json`, ghi `E6, chinh` ở mức box đơn lẻ: `score 0,92`, `0` điểm trong box, `826` điểm trong bán kính `4 m`). Ở cấp lô, `batch_report_sau_sua.json` không có cờ bất thường và tỷ lệ `E6` trên `lo6` là lỗi lẻ nên mức phiếu đặt `nhe`. Không xem ảnh camera (chỉ soi số liệu LiDAR qua `src/soi_box.py`).
- **Ví dụ:** `lo6` `s01f43:p9` (Car).
- **Tác động:** `1` box Car lẻ trong mẫu QC `9` box của `lo6`; nếu Release sẽ tạo `1` box ma tự tin cao (`0,92`) dễ lọt qua bộ lọc ngưỡng `score`.
- **Đề nghị:** Thêm bước hậu kiểm loại bỏ hoặc hạ `score` các box pre-label có `0` điểm LiDAR (hoặc dưới ngưỡng tối thiểu) dù `pp_score` cao, đồng thời kiểm tra lại hiệu chỉnh ngưỡng confidence của model.
- **Đã làm:** Đã hạ độ cao cả lô `dz = −0,45 m` trong `lo6_fixed.json` (`fix_log.csv` dòng 4); chưa xóa thủ công box lẻ `s01f43:p9`, ghi nhận để đội model/gán nhãn xử lý.
