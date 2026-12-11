# TK-3 · Gán nhầm lớp xe tải thành Car (E4) và bỏ sót xe gần (E5)

- **Mã:** TK-3
- **Batch:** lo4 (`E4`), lo1 (`E5`), đối chiếu Day 24 (`E5`)
- **Mức:** nang
- **Trạng thái:** mở (chuyển đội model bổ sung dữ liệu huấn luyện Truck/Bus và cải thiện recall gần)
- **Kiểu:** E4 (sai class) và E5 (thiếu box vật thật)
- **Hiện tượng:** Các lô PointPillars (`lo1, lo3, lo4, lo5, lo6`) chỉ dự đoán 3 lớp `Car`, `Cyclist`, `Pedestrian` và không có `Truck`/`Bus`, dẫn tới tình huống xe tải thùng bị cắt một phần cabin và gán nhầm thành `Car` kèm xoay lệch 90°. Đồng thời, khi mở trực tiếp Task 39 (`lo1`) trên CVAT vẫn thấy thiếu box cho một số xe thật ở gần (lặp lại điểm yếu `E5` lớn nhất của nhóm ở Day 24).
- **Bằng chứng:** `ket-qua/qc.csv` (`lo4 s04f07:p12`), `ket-qua/model_defect_report.md` (mục 4 so sánh Day 24), `ket-qua/prelabel_report.md` (`s01f04` phải thêm mới `Car #2541` ở `27,3 m`).
- **Ví dụ:** `lo4` frame `s04f07` box `p12` (`14,4 m`, `cam06`): xe tải thùng xanh–trắng lớn nhưng chỉ được gắn 1 box `Car` kích thước `3,37 × 1,68 × 1,55 m` trùm đầu cabin với `yaw=89°` (lệch 90° so với thân xe tải) và đáy cao `+0,51 m`. Ở Day 24 đối chiếu: xe buýt `24 m` tại `s01f13` và `28 m` tại `s01f00` đều bị bỏ sót (`E5`).
- **Tác động:** Thiếu lớp `Truck`/`Bus` tạo ra cả hai lỗi `E4` và `E3`/`E1` trên xe cỡ lớn; lỗi `E5` bỏ sót xe gần gây rủi ro an toàn trực tiếp.
- **Đề nghị:** Bật đầy đủ đầu ra 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`) như nguồn `lo2` và bổ sung huấn luyện/augmentation cho xe cỡ lớn và xe bị che một phần ở cự ly `< 30 m`.
- **Đã làm:** Đã ghi nhận trong `qc.csv`, `model_defect_report.md` và đối chiếu với báo cáo Day 24.
