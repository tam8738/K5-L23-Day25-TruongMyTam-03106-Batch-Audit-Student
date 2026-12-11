# Pre-label có tiết kiệm công không · Nhóm N03

Chưa thể đo: thiếu frame Day 24, CSV v1 và snapshot pre-label/final từ CVAT. Không điền số giả định.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| pre-label → Day 24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| bản bạn sửa → Day 24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |

Chạy ba lệnh `python scripts/prelabel.py cost ...` theo T1 sau khi có các CSV; công sửa = 0,3 × xóa + 1 × thêm + 0,5 × sửa.

## Box tin / không tin

Chưa có box/frame để kiểm tra. Điền sau khi xem 10 box đầu trong CVAT và đối chiếu điểm LiDAR/ảnh.

## Kết luận

Chưa thể kết luận lợi ích pre-label hoặc lỗi `checks.py` khi thiếu dữ liệu gốc và nhãn tham chiếu.
