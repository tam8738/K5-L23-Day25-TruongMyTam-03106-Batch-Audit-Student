# Ghi chú script · Nhóm N03

## Trước khi nhóm chỉnh CVAT

Đã chạy `src/batch_checks.py` trên 1.060 box trong bán kính 50 m; có 516 cờ box-level trên 456 box. Batch-level cảnh báo L-Z ở lo1/lo3/lo4/lo6, L-SIZE ở lo4/lo5/lo6, L-XY ở lo1/lo2/lo6 và lo2 thiếu pp_id ở 145/145 box. Báo cáo gốc: `batch_report.json`, `flags.csv`.

## Sau snapshot CVAT nhóm gửi

Đã xuất 6 job, đủ 6 frame mỗi job, thành `lo1_fixed.json`…`lo6_fixed.json`; chạy `batch_checks.py --fixed ket-qua` tạo `batch_report_sau_sua.json`. Hiện 311 box trong bán kính 50 m; còn 101 cờ trên 90 box.

- L-SIZE còn ở lo4: Car median 3,662 × 1,535 × 1,283 m, n=64.
- L-Z còn ở lo6: Car median base −1,286 m so với −1,74 m, n=41.
- L-XY còn ở lo1 (0,607 m), lo3 (0,444 m), lo6 (1,003 m) theo centroid điểm trong box.
- L-OTHER còn ở lo2: snapshot dùng ID tổng hợp `CVAT-<shape id>` vì pp_id của 48 box vẫn rỗng trong CVAT.

Các con số sau snapshot không chứng minh các box đã xóa là false positive. Batch warnings là tín hiệu sàng lọc, không thay thế QC bằng người xem.

## Giới hạn

Heuristic L-XY nhạy với phần bề mặt LiDAR nhìn thấy. Ground_z lấy percentile vòng quanh box. L-YAW so hướng Cyclist với Car gần nhất chỉ là heuristic. `audit_log.csv` chưa có lượt mở, `fix_log.csv` chỉ có tổng số từ diff snapshot vì không có lý do từng box; nhóm cần bổ sung bằng chứng/log trước khi khóa.
