# Báo cáo lỗi model · Nhóm N03

## 1. Tóm tắt

CVAT snapshot hiện tại có 311 box trong bán kính 50 m, so với 1.060 pre-label ban đầu. So sánh hình học ghi nhận 751 box bị xóa, 4 sửa và 2 thêm; nhóm báo đã review trong CVAT nhưng nhật ký từng box/lý do xóa chưa có trong repo. Batch check sau snapshot vẫn báo L-SIZE Car ở lo4, L-Z Car ở lo6, L-XY Car ở lo1/lo3, và metadata L-OTHER ở lo2. Chưa kết luận các tín hiệu hình học là lỗi model hay xác nhận mọi box bị xóa là false positive.

## 2. Cảnh báo box theo class × khoảng cách × lô sau snapshot

Số là `cảnh báo / box cùng class trong khoảng cách`, không phải lỗi QC đã xác nhận. Khoảng cách `sqrt(x²+y²)`; ngoài 50 m bị loại.

| Batch | Class / mã | <15 m | 15–30 m | 30–50 m | Nguồn |
|---|---|---:|---:|---:|---|
| lo1 | Car / E2 | 2/15 | 9/33 | 5/20 | `local/flags_after.csv` |
| lo3 | Car / E2 | 3/18 | 0/16 | 3/13 | `local/flags_after.csv` |
| lo4 | Car / E3 | 6/18 | 5/26 | 3/20 | `local/flags_after.csv` |
| lo6 | Car / E2 | 17/19 | 12/13 | 6/9 | `local/flags_after.csv` |

Tín hiệu batch-level từ `ket-qua/batch_report_sau_sua.json`:

| Batch | Kiểu | Chỉ số sau snapshot | Ghi chú |
|---|---|---|---|
| lo1 | L-XY | Car centroid lệch (−0,600; 0,090) m, độ lớn 0,607 m, n=61 | Cần xem điểm LiDAR và box còn lại |
| lo2 | L-OTHER | 48/48 pp_id là ID dự phòng `CVAT-<shape id>`, không phải thuộc tính pp_id có trong CVAT | Tra box bằng frame + box order; QC chưa thể tìm theo pp_id |
| lo3 | L-XY | Car centroid lệch (0,444; −0,019) m, độ lớn 0,444 m, n=47 | Cần xem thủ công |
| lo4 | L-SIZE | median Car 3,662 × 1,535 × 1,283 m, n=64; 0% median trong Bảng 4.3 | Cảnh báo còn sau chỉnh sửa |
| lo6 | L-Z | median base Car −1,286 m so với mốc −1,74 m, n=41; lệch +0,454 m | Cảnh báo còn sau chỉnh sửa |
| lo6 | L-XY | Car centroid lệch (−0,999; −0,093) m, độ lớn 1,003 m, n=40 | Có thể do điểm nhìn thấy/box còn lại; cần xác nhận |

## 3. Công sửa từ snapshot CVAT

| Lô | Box gốc ≤50 m | Box hiện tại | Xóa | Sửa | Thêm | Công sửa | Vẽ lại số box cuối |
|---|---:|---:|---:|---:|---:|---:|---:|
| lo1 | 219 | 69 | 151 | 1 | 1 | 46,8 | 69 |
| lo2 | 114 | 48 | 66 | 1 | 0 | 20,3 | 48 |
| lo3 | 183 | 49 | 134 | 0 | 0 | 40,2 | 49 |
| lo4 | 170 | 66 | 104 | 0 | 0 | 31,2 | 66 |
| lo5 | 182 | 38 | 144 | 1 | 0 | 43,7 | 38 |
| lo6 | 192 | 41 | 152 | 1 | 1 | 47,1 | 41 |
| **Tổng** | **1.060** | **311** | **751** | **4** | **2** | **229,3** | **311** |

Tổng công theo công thức repo là 229,3 so với 311 nếu vẽ lại 311 box cuối. Riêng lo5 và lo6, công sửa lớn hơn vẽ lại. Đây chỉ là so sánh số lượng/geometry; không xác nhận chất lượng annotation.

## 4. Nguyên nhân gốc

Chưa thể gán `nhãn`, `model`, `cảm biến` hoặc `quy trình` nếu chưa xem bằng chứng cụ thể. Lo2 có lỗi thiếu metadata pp_id xác nhận từ dữ liệu/CVAT; nguyên nhân nguồn chưa rõ. Các cảnh báo L-XY/L-SIZE/L-Z cần đối chiếu box, point cloud/ground và ảnh trong CVAT.

## 5. So với Day 24 và phần chưa kiểm

Thiếu CSV/frame Day 24 nên chưa so được điểm yếu gán nhãn người với model. QC sample 60 box đã được rút vào `ket-qua/qc.csv` nhưng chưa có reviewer/code/level. Không có dòng mở box trong `audit_log.csv`; số lượt thực tế nhóm đã mở chưa được ghi, nên chưa xác nhận ngân sách 40. Sáu CVAT job vẫn báo `in progress` khi snapshot được xuất.
