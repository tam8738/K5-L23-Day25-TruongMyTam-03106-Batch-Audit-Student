# TK-4 · lo2 thiếu thuộc tính pp_id và pp_score trên toàn bộ hộp

- **Mã:** TK-4
- **Batch:** lo2
- **Mức:** nhe (lỗi metadata quy trình, không phải lỗi hình học cả lô)
- **Trạng thái:** mở (kiến nghị chuẩn hóa schema xuất pre-label cho pipeline)
- **Kiểu:** L-NONE (về hình học) / truy vết metadata
- **Hiện tượng:** `data/lo2/prelabel.json` gốc thiếu hoàn toàn thuộc tính `pp_id` (`0/145`) và `pp_score` (`0/145`), dù chứa đủ 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`) và hình học đạt chuẩn sạch (`L-NONE`). Khi xuất từ CVAT bằng `quality_3d.py fetch-job`, 48/48 hộp trong `ket-qua/lo2_fixed.json` mang ID dự phòng `CVAT-<shape id>`, không tra được trực tiếp bằng ô tìm kiếm `pp_id` trong giao diện CVAT.
- **Bằng chứng:** `ket-qua/batch_report.json` và `ket-qua/batch_report_sau_sua.json` (`batch_rule_metadata`: `missing_pp_id = 48/48`, `synthetic_pp_id = 48`), kết quả đẩy Task 40 CVAT (`Đã đẩy 145 cuboid (0 có thuộc tính pp_id/pp_score/warn)`).
- **Ví dụ:** `lo2` frame `s01f05` box `p1` (`CVAT-5746`), `s01f44` box `p12` (`CVAT-5790`, lỗi `E1` lẻ trong QC phải tra bằng `frame + tọa độ x,y` thay vì `pp_id`).
- **Tác động:** Làm chậm thao tác đối chiếu box giữa `qc.csv` và CVAT UI trong chặng T4/T6, dễ gây nhầm lẫn nếu tự động gắn nhãn `L-OTHER` mà không kiểm tra hình học (đã xác nhận `lo2` sạch với `7/8` box QC `OK`).
- **Đề nghị:** Chuẩn hóa pipeline xuất `prelabel.json` của mọi nguồn model/nhãn phải luôn gắn `pp_id` duy nhất (ổn định giữa JSON và thuộc tính CVAT) trước khi tạo task.
- **Đã làm:** Đã cập nhật `batch_rule_metadata` chỉ ghi nhận metadata (không gắn cờ oan `L-OTHER`), và thực hiện đối chiếu `lo2` theo cặp `(frame, box_id, tọa độ x,y)` cho đủ 5 box T4 và 8 box QC.
