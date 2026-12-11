# TK-2 · Car lo4 vẫn ngoài khoảng kích thước

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh (tín hiệu script; chờ QC)
- **Trạng thái:** cần xác minh trong QC
- **Kiểu:** L-SIZE / E3
- **Hiện tượng:** Median Car 3,662 × 1,535 × 1,283 m (n=64); cả 3 median dưới khoảng Bảng 4.3. E3 xuất hiện ở 14/64 Car.
- **Bằng chứng:** `ket-qua/batch_report_sau_sua.json`, `local/flags_after.csv`; E3: 6/18 dưới 15 m, 5/26 ở 15–30 m, 3/20 ở 30–50 m.
- **Ví dụ:** frame `s02f06`, box `p5`, Car E3 trong snapshot hiện tại.
- **Tác động:** Cảnh báo kích thước còn sau snapshot CVAT; nguyên nhân và phép sửa phù hợp chưa xác định.
- **Đề nghị:** Xem kích thước ở CVAT/point cloud trước khi áp dụng hệ số sửa; duyệt lại nhiều box ở từng cự ly.
- **Đã làm:** Snapshot CVAT đã xuất; chưa có xác nhận QC hay log lý do per-box.
