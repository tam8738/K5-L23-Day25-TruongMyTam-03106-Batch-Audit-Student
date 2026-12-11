# TK-3 · lo1 còn tín hiệu lệch centroid, nhưng mẫu đã giảm mạnh

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** chinh (tín hiệu script; cần xem)
- **Trạng thái:** cần thêm bằng chứng
- **Kiểu:** L-XY
- **Hiện tượng:** Snapshot hiện tại có 68 Car và 1 Cyclist trong phạm vi 50 m; centroid Car lệch (−0,600; 0,090) m, độ lớn 0,607 m (n=61). Median đáy không còn vượt ngưỡng L-Z, nhưng hầu hết cyclist/pedestrian ban đầu đã bị xóa.
- **Bằng chứng:** `batch_report_sau_sua.json`; chi phí diff cho thấy lo1 xóa 151, sửa 1, thêm 1 box.
- **Ví dụ:** frame `s01f29`, box `p4`, Car E2 là một box cần đối chiếu; E2 riêng lẻ không chứng minh L-XY.
- **Tác động:** Việc giảm mẫu có thể làm thay đổi median; chưa thể nói L-Z đã được sửa đúng khi không biết căn cứ xóa class.
- **Đề nghị:** Xác nhận box/class đã xóa là vật giả hay chỉnh nhãn; review ảnh/điểm và ghi lý do.
- **Đã làm:** Không tạo kết luận Release/Hold; QC mẫu đang chờ chấm.
