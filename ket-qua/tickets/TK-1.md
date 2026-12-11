# TK-1 · Lệch đáy Car còn ở lo6 sau CVAT

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** chinh (tín hiệu script; chờ QC)
- **Trạng thái:** cần xác minh trong QC
- **Kiểu:** L-Z / E2
- **Hiện tượng:** Sau snapshot CVAT, median base Car −1,286 m so với mốc −1,74 m (n=41), lệch +0,454 m. E2 ở 35/41 Car.
- **Bằng chứng:** `ket-qua/batch_report_sau_sua.json`, `local/flags_after.csv`.
- **Ví dụ:** frame `s01f43`, box `p1`, Car E2 trong snapshot hiện tại.
- **Tác động:** Chỉ 41 Car còn trong bán kính; không ngoại suy cho các box đã xóa nếu chưa rõ lý do.
- **Đề nghị:** Đối chiếu đáy box với mặt đường ở nhiều frame; không dịch cả lô chỉ từ median.
- **Đã làm:** Snapshot CVAT đã xuất; chưa có `fix_log` per-box rationale, QC còn trắng.
