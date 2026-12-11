# Báo cáo nhóm · Day 25

## Nhóm và phân công

Nhóm bốn người: Ánh (2A202603157, P1), Tâm (2A202603106, P2), Việt (2A202603127, P3), Thường (2A202603136, P4). Bảng phân công và vòng luân phiên nằm trong [TEAM.md](../../TEAM.md). Mã nhóm N03; có thể dùng làm seed QC.

## Trạng thái kết quả

Gói dữ liệu đã tải về, giải mã vào `data/` (Git bỏ qua) bằng mật khẩu coach cung cấp. Chạy batch script trên 1.060 box trong bán kính 50 m: 516 dòng cờ trên 456 box; các tín hiệu chính được ghi trong [batch_report.json](../../ket-qua/batch_report.json) và phân tích tại [script_note.md](../../ket-qua/script_note.md). CVAT 2.74.1 cùng SDK 2.74.1 đã tạo sáu task N03 và nạp đủ 1.092 cuboid; mỗi task có 6 frame (IDs 35–40). Lo6 có lệch đáy Car/Cyclist; lo4 có kích thước Car ngoài khoảng danh định; lo1 có tỷ lệ E2 cao; lo2 thiếu pp_id ở 145/145 box. Dấu hiệu hình học chưa được xác nhận bởi người xem.

Chưa có CSV Day 24. Sáu task đã nạp pre-label nhưng nhóm chưa mở box để xác nhận, sửa hoặc lấy QC. Nhật ký mở và sửa hiện chỉ có hàng tiêu đề; không tính lượt soi nào. Ticket TK-4 ghi rõ giới hạn pp_id của lo2. Chưa thể ra Release/Hold/Rework cuối. Kế hoạch ngân sách và giả thuyết nằm tại [audit_plan.md](../../ket-qua/audit_plan.md). Không xem chẩn đoán script là kết quả QC cuối.

## Bằng chứng hiện có

- [Ghi chú script](../../ket-qua/script_note.md): kết quả chạy batch, tín hiệu cần xác minh và giới hạn phép đo.
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md): số liệu script đã điền; xác nhận người xem và QC còn thiếu.
- Phiếu lỗi/triage: [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md), [TK-4](../../ket-qua/tickets/TK-4.md).
- [Quyết định](../../ket-qua/decision.md): seed N03 đã sẵn sàng; mẫu và phán quyết chờ sửa/QC.
- Báo cáo cá nhân: [Ánh](2A202603157_Anh.md), [Tâm](2A202603106_Tam.md), [Việt](2A202603127_Viet.md), [Thường](2A202603136_Thuong.md).
