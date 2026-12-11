# TK-1 · Dấu hiệu lệch độ cao ở lo6

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** chinh (sơ bộ; chờ xem CVAT)
- **Trạng thái:** cần thêm bằng chứng
- **Kiểu:** L-Z / E2
- **Hiện tượng:** Trung vị đáy Car là −1,230 m so với mốc −1,74 m (n=128); Cyclist −0,890 m so với −1,56 m (n=59). E2 xuất hiện ở 91/128 Car và 40/59 Cyclist.
- **Bằng chứng:** `batch_report.json`, `flags.csv`; các lớp cùng có sai lệch đáy theo một hướng. Chưa xác định ground_z bằng camera/CVAT.
- **Ví dụ:** frame `s01f43`, box `p3`, Car, E2 (theo `flags.csv`).
- **Tác động:** Tối thiểu hai class có dấu hiệu lặp; chưa xác nhận số box thực sự sai.
- **Đề nghị:** Kiểm tra đáy box so với mặt đường ở ít nhất 3 frame khác nhau; chỉ cân nhắc dịch z nếu xác nhận cùng độ lệch.
- **Đã làm:** Chưa sửa. CVAT local chưa chạy; không đưa ra kết luận model/root cause.
