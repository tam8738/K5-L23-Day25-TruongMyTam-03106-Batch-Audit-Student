# Báo cáo nhóm · Day 25

## 1. Nhóm và phân công

Nhóm **N03** (lớp `K5-L23`) gồm bốn thành viên: **Ánh** (`2A202603157`, P1), **Tâm** (`2A202603106`, P2), **Việt** (`2A202603127`, P3), **Thường** (`2A202603136`, P4). Chi tiết vai trò và vòng luân phiên nằm trong [TEAM.md](../../TEAM.md). Mã nhóm `N03` được dùng làm seed rút mẫu QC (`random.seed("N03")`).

## 2. Tóm tắt kết quả theo chặng (T1–T6)

- **T1 · Đo mốc đối chiếu ([prelabel_report.md](../../ket-qua/prelabel_report.md)):** Đo trên frame Day 24 `s01f04` (`r0_L2.csv` → `r1_L2_T.csv` → `r2_L2_K2.csv`): giữ **8**, sửa **9**, xóa **10**, thêm **1** → công sửa **8,5** so với vẽ mới **18,0** (**tiết kiệm 52,8%**). `checks.py` Day 24 gắn 15 cờ (bắt tốt `E2`, `E3`, `E6`) nhưng bỏ sót xe ngược đầu 180° (`2142`) và 1 xe thiếu (`2541`).
- **T2–T3 · Kế hoạch và script đo lô ([audit_plan.md](../../ket-qua/audit_plan.md), [batch_checks.py](../../src/batch_checks.py), [script_note.md](../../ket-qua/script_note.md)):** Script nâng cấp chạy trên 1.060 box trong bán kính 50 m (516 cờ box), đạt 17/17 unit test và bắt chuẩn **4/4 lô lỗi** (`lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`), **0 báo động giả** trên 2 lô sạch (`lo2`, `lo5`).
- **T4 · Mở box, sửa lô và xác minh ([audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)):**
  - Dùng **31/40 lượt mở** (18 lượt Vòng 2 xác nhận lỗi + 13 lượt Vòng 3 xác minh độc lập, dư 9 lượt, không vượt trần).
  - Trên nền 6 snapshot CVAT đã lọc xóa 751 box ma điểm thấp (còn 311 box thật), nhóm áp 4 phép sửa `scripts/fix_lot.py`:
    - `lo1` (`L-XY`): `--dx -0.35 --dy 0.35` → điểm trong box Car tăng **`0,387 → 0,647`**, hết cờ `L-XY`.
    - `lo3` (`L-YAW` Cyclist): `--class Cyclist --dyaw 3.1416` → 2/2 Cyclist khớp chiều lái trên `cam06`.
    - `lo4` (`L-SIZE` Car): `--class Car --scale-l/w/h 1.18 --keep-base` → median Car `3,66×1,53×1,28 → 4,32×1,81×1,51 m` (`0% → 78%` trong Bảng 4.3), hết cờ `L-SIZE`.
    - `lo6` (`L-Z`): `--dz -0.45` → median đáy Car `-1,29 → -1,74 m` (`base−gz` từ `+0,53 → +0,08 m`), cờ `E2` giảm **`35 → 5`**, hết cờ `L-Z`.
  - Kết quả sau sửa: tổng cờ box giảm **`516 → 101 → 56`**, **0/6 lô còn cờ batch (`L-NONE`)**.
- **T5 · Báo cáo lỗi model & phiếu lỗi ([model_defect_report.md](../../ket-qua/model_defect_report.md)):** Tổng hợp lỗi theo class × khoảng cách (từ cờ script và mẫu QC 60 box), đối chiếu trực tiếp 3 điểm yếu của nhóm ở Day 24 (`E5` 15 vật thật bị sót trong 30 m, `E6` hộp ma & báo động giả `R_CENTER` nhìn một mặt bên, và QC thiếu camera), kèm 4 phiếu lỗi [TK-1](../../ket-qua/tickets/TK-1.md)–[TK-4](../../ket-qua/tickets/TK-4.md).
- **T6 · QC 60 box & quyết định ([qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)):** Chấm trực quan đủ **60/60 box** (≥ 8 box/lô, đối chiếu BEV + side-view + camera). Không có mã lỗi chính/nặng nào lặp > 30% (`lo1`: `E6 2/8=25%`, `lo2`: `E1 1/8=12,5%`, `lo3`: `E2 1/9=11,1%`, `lo4`: `E6 1/14=7,1%`, `lo5`: `E1 1/11=9,1%`, `lo6`: `E1 1/10=10%`) → quyết định **Release cả 6 lô**.

## 3. Liên kết bằng chứng và báo cáo cá nhân

- Kế hoạch & script: [audit_plan.md](../../ket-qua/audit_plan.md) · [batch_checks.py](../../src/batch_checks.py) · [batch_report.json](../../ket-qua/batch_report.json) · [script_note.md](../../ket-qua/script_note.md)
- Sửa lô & nhật ký: [audit_log.csv](../../ket-qua/audit_log.csv) · [fix_log.csv](../../ket-qua/fix_log.csv) · [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)
- Lỗi model & phiếu: [prelabel_report.md](../../ket-qua/prelabel_report.md) · [model_defect_report.md](../../ket-qua/model_defect_report.md) · [TK-1](../../ket-qua/tickets/TK-1.md) · [TK-2](../../ket-qua/tickets/TK-2.md) · [TK-3](../../ket-qua/tickets/TK-3.md) · [TK-4](../../ket-qua/tickets/TK-4.md)
- QC, quyết định & slide: [qc.csv](../../ket-qua/qc.csv) · [decision.md](../../ket-qua/decision.md) · [diagnosis.json](../../ket-qua/diagnosis.json) · [present.pdf](../../ket-qua/present.pdf)
- Báo cáo cá nhân: [Ánh (P1)](2A202603157_Anh.md) · [Tâm (P2)](2A202603106_Tam.md) · [Việt (P3)](2A202603127_Viet.md) · [Thường (P4)](2A202603136_Thuong.md)
