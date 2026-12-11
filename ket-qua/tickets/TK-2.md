# TK-2 · Lỗi ngược đầu 180° (E1) ở Cyclist lo3 (lỗi cả lô) và rải rác ở Car/Cyclist gần (< 15 m)

- **Mã:** TK-2
- **Batch:** lo3 (lỗi cả lô Cyclist `L-YAW`) và lỗi lẻ ở lo2, lo4, lo5, lo6
- **Mức:** nang
- **Trạng thái:** đã sửa lỗi cả lô `lo3` (`--class Cyclist --dyaw 3.1416`); lỗi `E1` lẻ ở các lô khác còn mở cho đội model
- **Kiểu:** L-YAW / E1
- **Hiện tượng:** (1) Trên `lo3`, toàn bộ lớp `Cyclist` bị quay ngược 180° (`9/13 = 69,2%` cặp song song ngược Car trên lô gốc; 3/3 Cyclist kiểm tra camera đều ngược chiều người lái). (2) Trên các lô còn lại (gồm cả `lo2` và `lo5` sạch), mẫu QC 60 box phát hiện **4/21 box ở cự ly gần `< 15 m` (19,0%)** bị ngược đầu 180° dù kích thước và vị trí hoàn toàn khớp.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo3 batch_rule_yaw`), `ket-qua/audit_log.csv` (`lo3 s04f59:p9, p14; s03f45:p2` và `lo2 s01f44:p29`), `ket-qua/qc.csv` (4 dòng `E1 nang`), `ket-qua/prelabel_report.md` (T1 `s01f04 #2142` ngược 180° ở `6,6 m`).
- **Ví dụ:** Lỗi cả lô `lo3`: `s04f59` `p4` (`pp_id=49`, `cam06`), `s04f59` `p7` (`pp_id=817`, `cam06`), `s03f45` `p2` (`pp_id=277`, `cam08`). Lỗi lẻ QC: `lo2` `s01f44` `p12` (`Car` trắng `10,7 m`, `cam01`); `lo4` `s02f06` `p9` (`Cyclist` `14,0 m`, `cam07`); `lo5` `s01f40` `p1` (`Mercedes` trắng `3,3 m`, `cam06`); `lo6` `s01f56` `p9` (`Car` xám `12,9 m`, `cam01`).
- **Tác động:** Sai hướng đầu–đuôi gây lỗi nghiêm trọng cho bài toán dự đoán quỹ đạo và bám mục tiêu, đặc biệt nguy hiểm khi xảy ra ngay trong bán kính `< 15 m`.
- **Đề nghị:** Kiểm tra nhánh phân loại hướng (`dir_cls`) của PointPillars cho lớp `Cyclist` và bổ sung ràng buộc nhất quán hướng theo làn đường/chuyển động liên khung (tracking).
- **Đã làm:** Đã chạy `scripts/fix_lot.py --class Cyclist --dyaw 3.1416` cho `lo3` và xác minh 2/2 Cyclist sau sửa khớp hướng trên `cam06`.
