# Ghi chú script · Nhóm N03

Đã chạy `python -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` trên 6 lô, 1.060 box trong phạm vi 50 m. Script ghi 516 dòng cờ trên 456 box; metadata rule bổ sung L-OTHER cho lo2. `batch_report.json` giữ các chỉ số lô và `flags.csv` giữ cờ từng box. Các cảnh báo là tín hiệu để phân bổ lượt CVAT; chưa phải lỗi đã xác nhận.

1. **Quy tắc và ngưỡng:** L-Z so trung vị đáy với mốc lớp (lệch >0,25 m, tối thiểu 5 box); L-SIZE so trung vị kích thước với Bảng 4.3; L-XY so độ lớn độ lệch tâm điểm LiDAR trong box với 0,30 m (tối thiểu 5 box có ≥5 điểm); L-YAW yêu cầu ≥5 cặp Cyclist–Car gần nhất trong 8 m và ≥50% lệch hướng >135°. Báo cáo thêm tỷ lệ E2/E3/E6 theo class để chọn mẫu.

2. **Các tín hiệu ưu tiên soi, chưa kết luận:**

   - `lo6`: đáy Car −1,230 m (mốc −1,74; n=128), Cyclist −0,890 m (mốc −1,56; n=59); box warnings E2 là 91/128 Car và 40/59 Cyclist. Tín hiệu L-Z mạnh, cần mở box nhiều class và kiểm tra mặt đường.
   - `lo4`: median Car 3,54 × 1,49 × 1,27 m (n=135), cả ba trung vị dưới khoảng Bảng 4.3; E3 trên 48/135 box Car. Tín hiệu L-SIZE.
   - `lo1`: median đáy Cyclist −1,183 m (mốc −1,56; n=69), Pedestrian −1,140 m (mốc −1,46; n=9); E2 ở 35/69 Cyclist và 50/142 Car. Tín hiệu độ cao cần xác nhận.
   - `lo2`: offset tâm điểm Car (−0,461, −0,060) m, độ lớn 0,465 m (n=61). Tín hiệu L-XY có thể nhiễu do hình dạng điểm LiDAR/che khuất.
   - `lo3`: L-Z chỉ hiện ở Pedestrian (n=7), mẫu nhỏ; không kết luận lô hỏng nếu soi không xác nhận.
   - `lo5`: median dài Pedestrian 0,982 m (n=10), trên khoảng danh định 0,9 m nhưng chỉ 3/10 box chạm ngưỡng E3 ±15%; cần xem phân bố và từng box trước khi sửa.
   - `lo2`: thiếu `pp_id` ở 145/145 box, đồng thời không có `score`; task 36 được tạo thành công nhưng annotations không mang thuộc tính để truy vết box theo `pp_id`. L-OTHER đã được thêm vào báo cáo. QC cho lô này cần xử lý cách định danh trước khi review.

3. **Cảnh báo nhầm / giới hạn:** chưa đối chiếu box bằng người xem nên chưa thể gọi cảnh báo nào là nhầm. L-XY dùng centroid điểm nằm trong box, có thể lệch về mặt LiDAR nhìn thấy. Ground_z lấy percentile vòng quanh box. L-YAW so hướng với Car gần nhất chỉ là heuristic; script không phát hiện lô nào qua ngưỡng nhưng có thể bỏ sót lỗi yaw. Chưa có phép sửa nào được áp dụng. Docker đang chạy CVAT 2.74.1; SDK 2.74.1 đã tạo và tải đúng sáu task, 1.092 cuboid, mỗi task có 6 frame. Script kiểm setup đã được hạ ngưỡng tương thích sau khi kiểm chứng luồng đó.
