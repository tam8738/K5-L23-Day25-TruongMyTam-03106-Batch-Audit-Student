# TK-4 · lo2 mất pp_id trên toàn lô

- **Mã:** TK-4
- **Batch:** lo2
- **Mức:** chinh
- **Trạng thái:** mở — cần nhóm chọn cách truy vết trước QC
- **Kiểu:** L-OTHER
- **Hiện tượng:** Pre-label gốc thiếu `pp_id` ở 145/145 box. Trong snapshot CVAT còn 48 box trong bán kính; giá trị thuộc tính `pp_id` vẫn rỗng và JSON dùng ID dự phòng `CVAT-<shape id>`.
- **Bằng chứng:** `batch_report_sau_sua.json` (`batch_rule_metadata`), kiểm đếm JSON và annotation task 36.
- **Ví dụ:** frame `s01f05`, box `p1`; dùng frame + vị trí box để tìm, không tìm bằng `pp_id`.
- **Tác động:** Quy trình QC hướng dẫn tìm CVAT box qua `pp_id` không dùng được cho lô này; lỗi hình học chưa được đánh giá bởi phiếu này.
- **Đề nghị:** Chọn và ghi rõ cách ghép cặp ổn định theo frame + thứ tự box hoặc bổ sung ID duy nhất có thể truy nguyên; không tự gán ID mới khi chưa xác nhận quy tắc của Coach.
- **Đã làm:** Đã thêm cảnh báo L-OTHER; QC sample đã rút nhưng chưa chấm. Chưa bổ sung pp_id thật vào CVAT.
