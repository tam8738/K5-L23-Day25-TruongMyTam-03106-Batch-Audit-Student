# Báo cáo lỗi model · Nhóm N03

## 1. Tóm tắt

Đã chạy các phép đo trên sáu lô trong phạm vi 50 m. Dấu hiệu batch mạnh nhất là độ cao ở lo6, với đáy Car cao hơn mốc 0,510 m (n=128) và Cyclist cao hơn 0,670 m (n=59). lo4 có median kích thước Car 3,54 × 1,49 × 1,27 m và 48/135 cảnh báo E3. lo1 cũng có lệch đáy ở Cyclist/Pedestrian; lo2 có centroid Car lệch 0,465 m và thiếu `pp_id` ở 145/145 box. Đây là chẩn đoán bằng số liệu script, chưa được xác nhận bằng CVAT/camera; chưa sửa và chưa ra quyết định cuối.

## 2. Tín hiệu theo class × khoảng cách × batch

Số dưới đây là box warnings từ `ket-qua/flags.csv`, không phải lỗi đã được người gán xác nhận. Băng khoảng cách tính theo `sqrt(x²+y²)` của box. Bảng ghi các tín hiệu chính, với số cảnh báo và số box class trong cùng băng.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn |
|---|---|---:|---:|---:|---|
| lo1 | Car · E2 | 9 / 29 | 18 / 55 | 23 / 57 | flags.csv; mẫu số box theo khoảng cách |
| lo1 | Cyclist · E2 | 7 / 9 | 21 / 35 | 7 / 25 | flags.csv; box counts |
| lo4 | Car · E3 | 15 / 28 | 18 / 51 | 15 / 56 | flags.csv; batch median size |
| lo5 | Pedestrian · E3 | 1 / 3 | 1 / 5 | 1 / 2 | flags.csv; median dài 0,982 m |
| lo6 | Car · E2 | 29 / 32 | 32 / 51 | 30 / 45 | flags.csv; batch median đáy |
| lo6 | Cyclist · E2 | 9 / 9 | 25 / 31 | 6 / 19 | flags.csv; batch median đáy |

Mẫu số khoảng cách được tính từ file gốc; box ngoài 50 m bị loại khỏi phép đo. Kiểm tra box cụ thể trước khi dùng số này trong quyết định. Các mã E2/E3 là cảnh báo rule, không phải QC độc lập.

Tín hiệu batch-level riêng: lo1 có L-Z với đáy Cyclist −1,183 m (n=69) và Pedestrian −1,140 m (n=9); lo2 có L-XY Car offset (−0,461, −0,060) m (n=61) và L-OTHER do thiếu pp_id 145/145; lo3 có L-Z Pedestrian với n=7; lo4 có L-SIZE Car, median 3,54 × 1,49 × 1,27 m; lo5 có L-SIZE Pedestrian, median dài 0,982 m (n=10); lo6 có L-Z Car/Cyclist/Pedestrian. Các dấu hiệu hình học cần người xem xác nhận. Thiếu pp_id lo2 được xác minh trực tiếp từ JSON và annotations task 36.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân hiện tại | Bằng chứng / giới hạn |
|---|---|---|
| lo1 | Chưa xác định; nghi lệch z | median base lệch ở Cyclist/Pedestrian; cần xem mặt đất và box |
| lo2 | Chưa xác định; nghi lệch XY | centroid Car lệch −0,461 m; centroid điểm không phải ground truth |
| lo3 | Chưa xác định | cảnh báo base phụ thuộc mẫu Pedestrian nhỏ; chưa có phát hiện yaw qua heuristic |
| lo4 | Chưa xác định; nghi sai kích thước Car | median 3 trục dưới khoảng danh định; cần mở box xác nhận |
| lo5 | Chưa xác định | Pedestrian median dài 0,982 m nhưng chỉ 10 box; có thể là phân bố vật thể |
| lo6 | Chưa xác định; nghi lệch z | nhiều class lệch base cùng hướng; E2 rates cao; chưa xem CVAT |

## 4. So với Day 24

Chưa có frame/CSV Day 24 của nhóm trong repo, nên chưa thể phân biệt lỗi người gán Day 24 với lỗi pre-label của các lô này.

## 5. Chưa xem

Chưa có lượt mở CVAT hoặc QC sau sửa. Chưa kiểm tra camera, yaw bằng ảnh, occlusion, lỗi class, box thiếu/ma hoặc phép sửa nào. CVAT tại `localhost:8080` hiện không kết nối được. Không ra Release/Hold/Rework cho đến khi hoàn tất các bước đó.
