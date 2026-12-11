# Báo cáo nhóm · Day 25

## Nhóm và phân công

Nhóm bốn người: Ánh (2A202603157, P1), Tâm (2A202603106, P2), Việt (2A202603127, P3), Thường (2A202603136, P4). Bảng phân công và vòng luân phiên nằm trong [TEAM.md](../../TEAM.md). Mã nhóm N03; có thể dùng làm seed QC.

## Trạng thái kết quả

Gói dữ liệu đã tải về, giải mã vào `data/` (Git bỏ qua). Batch gốc có 1.060 box trong bán kính 50 m, 516 cờ trên 456 box. Nhóm báo đã kiểm tra/gán lại trong CVAT; sáu snapshot mới còn 311 box trong phạm vi. Diff so với pre-label ghi 751 xóa, 4 sửa, 2 thêm. Kết quả và phần còn cảnh báo nằm trong [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [model_defect_report.md](../../ket-qua/model_defect_report.md) và [script_note.md](../../ket-qua/script_note.md).

Chưa có CSV Day 24. Job CVAT còn trạng thái in progress khi xuất snapshot. `fix_log.csv` có tổng số diff nhưng lý do từng box chưa được ghi; `audit_log.csv` chưa có sự kiện mở nên ngân sách 40 chưa đối chiếu được. QC sample 60 box đã rút vào `qc.csv` nhưng chưa chấm. Lo2 vẫn thiếu pp_id thật. Quyết định ban đầu là Hold cả sáu lô do QC chưa hoàn tất; đây chưa phải phán quyết cuối. Kế hoạch nằm tại [audit_plan.md](../../ket-qua/audit_plan.md).

## Bằng chứng hiện có

- [Ghi chú script](../../ket-qua/script_note.md): kết quả chạy batch, tín hiệu cần xác minh và giới hạn phép đo.
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md): số liệu script đã điền; xác nhận người xem và QC còn thiếu.
- Phiếu lỗi/triage: [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md), [TK-4](../../ket-qua/tickets/TK-4.md).
- [Quyết định](../../ket-qua/decision.md): seed N03, QC 60 box đã rút; Hold ban đầu được ghi ở [diagnosis.json](../../ket-qua/diagnosis.json), phán quyết cuối chờ QC.
- [Slide tổng hợp](../../ket-qua/present.pdf): 5 trang bảng/số liệu, không dùng ảnh camera, CVAT hay BEV.
- Báo cáo cá nhân: [Ánh](2A202603157_Anh.md), [Tâm](2A202603106_Tam.md), [Việt](2A202603127_Viet.md), [Thường](2A202603136_Thuong.md).
