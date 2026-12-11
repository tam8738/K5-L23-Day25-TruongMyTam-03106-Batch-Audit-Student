# Kế hoạch kiểm định · Nhóm N03

> Bản dự thảo kỹ thuật. Dự thảo kế hoạch nhóm N03; MSSV đã được bổ sung trong TEAM.md. Số liệu `--counts` và giờ push phải ghi nhận khi thực hiện trên dữ liệu thật.

## 1. Giả thuyết có thể bác bỏ

- H1 · `L-Z`: một lớp có trung vị đáy box lệch khỏi mốc VF hơn 0,25 m và ít nhất 5 box. Bác bỏ nếu không lớp nào đạt cả hai điều kiện.
- H2 · `L-SIZE`: có lớp với trung vị một kích thước nằm ngoài khoảng Bảng 4.3. Bác bỏ nếu các trung vị đủ mẫu đều nằm trong khoảng.
- H3 · `L-XY`: trung vị độ lệch tâm box đến tâm điểm LiDAR bên trong vượt 0,30 m ở ít nhất 5 box cùng lớp. Bác bỏ nếu không lớp nào đạt ngưỡng; điểm trong box chỉ là xấp xỉ tâm vật.
- H4 · `L-YAW`: ít nhất 5 cặp Cyclist–Car gần nhất trong 8 m và từ 50% cặp lệch hướng trên 135°. Đây là tín hiệu cần xác nhận qua camera, không tự nó chứng minh lỗi.

### Quy mô dữ liệu đã nhận

| Lô | Frame | Box gốc | Theo class |
|---|---:|---:|---|
| lo1 | 6 | 220 | Car 142, Cyclist 69, Pedestrian 9 |
| lo2 | 6 | 145 | Car 82, Cyclist 34, Pedestrian 14, Truck 11, Bus 4 |
| lo3 | 6 | 183 | Car 138, Cyclist 38, Pedestrian 7 |
| lo4 | 6 | 170 | Car 135, Cyclist 30, Pedestrian 5 |
| lo5 | 6 | 182 | Car 123, Cyclist 49, Pedestrian 10 |
| lo6 | 6 | 192 | Car 128, Cyclist 59, Pedestrian 5 |

Tổng: 36 frame, 1.092 box gốc; script loại box ngoài bán kính 50 m và đo 1.060 box.

## 2. Chỉ số và ngưỡng

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy `z − h/2` | Tất cả class, n≥5 | REF_BASE trong README | Lệch >0,25 m |
| Trung vị dài/rộng/cao và tỷ lệ trong bảng | Tất cả class, n≥5 | Bảng 4.3 | Trung vị bất kỳ ngoài khoảng |
| Trung vị dx/dy tâm điểm trong box | Tất cả class, n≥5 box có ≥5 điểm | (0,0) | Độ lớn >0,30 m |
| Cyclist so hướng với Car gần nhất | Cặp cùng frame, ≤8 m | Góc quay vòng | ≥5 cặp, tỷ lệ >135° ≥0,50; xác nhận camera ≥2 lượt |
| Tỷ lệ cảnh báo E2/E3/E6 | Theo class, n≥5 | Số box class | Báo tỷ lệ để ưu tiên soi; không kết luận lô tự động |

Các ngưỡng là quy tắc sàng lọc theo bài lab. Chúng không thay thế xem box, điểm LiDAR và camera. Quy tắc cảnh báo phải ghi bằng chứng và số mẫu.

## 3. Ngân sách tối đa 40 lượt mở

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng trần |
|---|---:|---:|---:|---:|---:|
| lo1 | 0* | 3 | 2 | 2 | 7 |
| lo2 | 0* | 3 | 2 | 2 | 7 |
| lo3 | 0* | 3 | 2 | 2 | 7 |
| lo4 | 0* | 3 | 2 | 2 | 7 |
| lo5 | 0* | 3 | 2 | 1 | 6 |
| lo6 | 0* | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

*Chưa có nhật ký T1; nếu thực tế đã mở box thuộc sáu lô, trừ từng lượt khỏi hạn mức của lô tương ứng trước khi mở thêm. T1 Day 24 không tính nếu không thuộc sáu lô.

Vòng 2: tối đa 3 box/lô có cảnh báo, ưu tiên box đại diện cảnh báo theo class/frame; nếu không có cảnh báo, lấy box phân tầng theo khoảng cách. Vòng 3: 2 box khác với vòng 2 để xác minh phép sửa. Dự phòng chỉ dùng khi có câu hỏi chẩn đoán rõ; ghi lý do trước khi mở. Cập nhật mọi lượt `opened=Y` ngay vào nhật ký.

## 4. Dừng và kết luận

- Chỉ áp dụng phép sửa cả lô sau khi chỉ số batch cảnh báo và tối đa 3 lượt mở xác nhận cùng một hướng lỗi lặp lại; dùng ảnh bên/camera khi đánh giá độ cao, vật che khuất hoặc hướng Cyclist.
- Nếu cảnh báo chỉ đến từ mẫu nhỏ, điểm thưa, hoặc không xác nhận được bằng hình học/ảnh, không sửa cả lô; ghi giới hạn và cân nhắc Hold nếu bằng chứng quyết định còn thiếu.
- Sau sửa, chạy lại script, xác minh tối thiểu 2 box chưa dùng để chọn phép sửa. Đảo ngược phép sửa nếu chỉ số xấu đi hoặc xuất hiện lỗi lặp mới.
- Lỗi lẻ ghi phiếu. Chọn Release khi lỗi lô đã xử lý và QC đủ; Hold khi bằng chứng/QC thiếu; Rework khi còn lỗi lô sau sửa.

## 5. Thay đổi sau khóa

- thay đổi 19:43: tinh chỉnh `src/batch_checks.py` (nâng mẫu tối thiểu theo class lên `n≥12`, `batch_rule_base` kết hợp kiểm `base − ground_z > 0,30 m`, `batch_rule_xy` dùng grid-search tỷ lệ điểm LiDAR trong box kiểm hai phía `x>2` và `x<-2` để khử lệch nhìn một phía, `batch_rule_yaw` so cặp Cyclist–Car song song trong 15 m với ngưỡng 0,60, và bỏ gắn cờ `L-OTHER` khi thiếu `pp_id`) vì bản cũ báo nhầm `L-XY` ở `lo2/lo3/lo6`, `L-Z`/`L-SIZE` trên mẫu Pedestrian nhỏ, `L-OTHER` trên `lo2` sạch và bỏ sót `L-YAW` ở `lo3`.
- thay đổi 19:43: sau khi nhóm lọc xóa box ma trong CVAT (giữ nền `lo1_fixed.json`…`lo6_fixed.json`), áp dụng thêm phép sửa hệ thống `scripts/fix_lot.py` cho các lô xác nhận còn lỗi cả lô rồi rút lại mẫu QC 60 box theo seed `N03` trên bộ tệp cuối.
