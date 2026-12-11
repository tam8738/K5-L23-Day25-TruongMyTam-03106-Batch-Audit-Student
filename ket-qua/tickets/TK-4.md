# TK-4 · lo2 mất pp_id trên toàn lô

- **Mã:** TK-4
- **Batch:** lo2
- **Mức:** chinh
- **Trạng thái:** mở — cần nhóm chọn cách truy vết trước QC
- **Kiểu:** L-OTHER
- **Hiện tượng:** 145/145 box trong `data/lo2/prelabel.json` thiếu `pp_id`; task 36 đã nhận đủ 145 cuboid nhưng không box nào có thuộc tính `pp_id/pp_score/warn`.
- **Bằng chứng:** `batch_report.json` (`batch_rule_metadata`), kiểm đếm khóa metadata trong JSON, truy vấn CVAT task 36 (145 cuboid, size 6; 0 thuộc tính model được tải).
- **Ví dụ:** frame `s01f05`, box `p1`; box ID là vị trí theo frame, không có `pp_id` để đối chiếu.
- **Tác động:** Quy trình QC hướng dẫn tìm CVAT box qua `pp_id` không dùng được cho lô này; lỗi hình học chưa được đánh giá bởi phiếu này.
- **Đề nghị:** Chọn và ghi rõ cách ghép cặp ổn định theo frame + thứ tự box hoặc bổ sung ID duy nhất có thể truy nguyên; không tự gán ID mới khi chưa xác nhận quy tắc của Coach.
- **Đã làm:** Đã thêm cảnh báo L-OTHER vào batch report; chưa sửa annotation/task và chưa lấy mẫu QC.
