# TK-2 · Dấu hiệu Car sai kích thước ở lo4

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh (sơ bộ; chờ xem CVAT)
- **Trạng thái:** cần thêm bằng chứng
- **Kiểu:** L-SIZE / E3
- **Hiện tượng:** Median Car 3,54 × 1,49 × 1,27 m (n=135); cả ba trung vị thấp hơn khoảng Bảng 4.3. Rule E3 đánh dấu 48/135 Car.
- **Bằng chứng:** `batch_report.json` và `flags.csv`; E3 xuất hiện ở cả ba khoảng cách: 15/28 dưới 15 m, 18/51 ở 15–30 m, 15/56 ở 30–50 m.
- **Ví dụ:** frame `s02f06`, box `p1`, Car, E3 (theo `flags.csv`).
- **Tác động:** Kích thước có thể ảnh hưởng phần lớn 135 Car trong phạm vi; chưa xác nhận bằng xem box.
- **Đề nghị:** Đối chiếu kích thước box với footprint/ảnh ở nhiều frame. Ước lượng hệ số sửa riêng từng trục từ box đã kiểm tra; không áp dụng khi chưa xác nhận.
- **Đã làm:** Chưa sửa. Nguyên nhân gốc chưa xác định.
