# TK-3 · Dấu hiệu lệch đáy Cyclist ở lo1

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** chinh (sơ bộ; chờ xem CVAT)
- **Trạng thái:** cần thêm bằng chứng
- **Kiểu:** L-Z / E2
- **Hiện tượng:** Median đáy Cyclist −1,183 m so với mốc −1,56 m (n=69); E2 được gán cho 35/69 box Cyclist. Car cũng có 50/141 E2, cần tách lỗi batch khỏi sai số ground cục bộ.
- **Bằng chứng:** `batch_report.json`, `flags.csv`; median Pedestrian −1,140 m (n=9), nhưng class nhỏ nên độ tin cậy thấp hơn.
- **Ví dụ:** frame `s01f29`, box `p7`, Cyclist, E2 (theo `flags.csv`).
- **Tác động:** Có thể ảnh hưởng lặp ở Cyclist; chưa xác nhận bằng mặt đường/side view.
- **Đề nghị:** Kiểm tra ít nhất 3 Cyclist ở nhiều frame và so với ground cục bộ trước khi chọn phép dịch z.
- **Đã làm:** Chưa sửa. Không kết luận cả lô hỏng chỉ từ heuristic.
