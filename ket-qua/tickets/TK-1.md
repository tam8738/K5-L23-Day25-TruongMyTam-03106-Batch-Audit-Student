# TK-1 · Box ma E6 lặp nhiều trên bụi cây, hàng rào, tán cây và xe ego

- **Mã:** TK-1
- **Batch:** lo1, lo3, lo4, lo5, lo6 (trên toàn bộ các lô PointPillars)
- **Mức:** nang
- **Trạng thái:** mở (cần đội model lọc ngưỡng score / hậu xử lý background)
- **Kiểu:** E6 (box ma)
- **Hiện tượng:** Model PointPillars sinh ra mật độ lớn box ma có `pp_score` thấp (trung vị `0,37–0,40`), tập trung vào bụi cây ven đường (gán nhầm `Cyclist`), hàng rào phân cách, tán cây, cột đèn giao thông và thậm chí trùm ngay xe ego thu dữ liệu. Sau bước lọc 751 box trong CVAT, mẫu QC 60 box vẫn ghi nhận **5/60 box `E6` nặng (8,3%)** phân bố ở cả 3 dải khoảng cách (`<15 m`: 1, `15–30 m`: 2, `30–50 m`: 2).
- **Bằng chứng:** `ket-qua/qc.csv` (5 dòng `E6`), `ket-qua/audit_log.csv` (`lo4 s02f06:p26`), `ket-qua/fix_log.csv` (751 box bị xóa khỏi 1.060 pre-label gốc), `ket-qua/prelabel_report.md` (`s01f04 #2155` tại `0,4 m` trùm xe ego).
- **Ví dụ:** `lo1` frame `s03f49` box `p9` (`Car` trên hàng rào/bụi cây ở `26,1 m`, `cam01`); `lo1` `s04f15` box `p4` (`Car` dọc hàng rào `37,5 m`, `cam09`); `lo4` `s02f06` box `p7` (`Car` lơ lửng trong tán cây, 3 điểm LiDAR, `dz=+1,46 m`, `cam06`); `lo4` `s02f06` box `p8` (`pp_id=255`, cột đèn giao thông trên `cam05`); `lo5` `s05f19` box `p7` (`Car` trong bụi cây ven đường, `cam05`); `lo6` `s05f41` box `p4` (`Car` trên mặt đường trống `36,8 m`, `cam09`).
- **Tác động:** Làm tăng công lọc xóa pre-label (`0,3 × 751 = 225,3` công), làm nhiễu thống kê mẫu nhỏ và còn sót 8,3% box ma ngay cả sau lọc tay.
- **Đề nghị:** Lọc bỏ mọi dự đoán trong vùng xe ego (`|x|<2,5 m, |y|<1,2 m`), nâng ngưỡng `score` tối thiểu cho `Cyclist`/`Car` (≥ 0,50) và thêm bộ lọc điểm trên mặt đất / chiều cao tán cây.
- **Đã làm:** Nhóm đã xóa 751 box ma trong CVAT, ghi log và lập danh sách bằng chứng cụ thể cho từng lô.
