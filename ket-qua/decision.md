# Quyết định cho 6 batch · Nhóm N03

Seed QC: `random.seed("N03")` · Đã rút 60 box sau snapshot CVAT vào `qc.csv`, tối thiểu 8 box/lô. Các cột `reviewer`, `code`, `level`, `note` đang để trống chờ người xem. Chưa có phán quyết cuối.

Sáu snapshot hiện tại nằm ở `lo<n>_fixed.json`. lo2 vẫn không có pp_id thật; snapshot dùng `CVAT-<shape id>`, nên reviewer cần tìm theo frame + thứ tự box. `audit_log.csv` chưa ghi lượt mở. Các job CVAT còn `in progress` khi xuất. Mẫu QC chưa có đánh giá người xem (0/60 hợp lệ), nên quyết định ban đầu cho cả sáu lô là **Hold** vì chưa đủ bằng chứng phát hành. Đây là quyết định thận trọng ban đầu, không phải kết luận lô có lỗi; phải xem QC và đối chiếu audit log trước khi đổi quyết định.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Hold (ban đầu) | L-XY còn tín hiệu | Chưa chấm | Chưa chấm | Quy trình · QC chưa chấm | centroid Car lệch 0,607 m (n=61); QC 0/8 |
| lo2 | Hold (ban đầu) | L-OTHER · thiếu pp_id thật | Chưa chấm | Chưa chấm | Quy trình · thiếu khả năng truy vết và QC | 48/48 ID tổng hợp; QC 0/8 |
| lo3 | Hold (ban đầu) | L-XY còn tín hiệu | Chưa chấm | Chưa chấm | Quy trình · QC chưa chấm | centroid Car lệch 0,444 m (n=47); QC 0/8 |
| lo4 | Hold (ban đầu) | L-SIZE còn tín hiệu | Chưa chấm | Chưa chấm | Quy trình · QC chưa chấm | median Car 3,662×1,535×1,283 m (n=64); QC 0/14 |
| lo5 | Hold (ban đầu) | Chưa có cờ batch sau snapshot | Chưa chấm | Chưa chấm | Quy trình · QC chưa chấm | QC 0/11; không đồng nghĩa đã xác nhận không lỗi |
| lo6 | Hold (ban đầu) | L-Z và L-XY còn tín hiệu | Chưa chấm | Chưa chấm | Quy trình · QC chưa chấm | base Car lệch 0,454 m (n=41), centroid lệch 1,003 m (n=40); QC 0/10 |

Nguyên nhân gốc trong `diagnosis.json` ghi `quy trình` để mô tả lý do Hold hiện tại là thiếu bước bằng chứng/QC hoàn tất; không gán đây là nguyên nhân lỗi nhãn của lô. Sau khi chấm đủ 60 box (ít nhất 8 mỗi lô), đối chiếu giới hạn 40 lượt mở và xem các cảnh báo batch còn lại, nhóm mới có thể đưa ra phán quyết cuối.
