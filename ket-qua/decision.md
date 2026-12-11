# Quyết định cho 6 batch · Nhóm N03

Seed QC: `random.seed("N03")` · lệnh: `python scripts/qc_sample.py draw data --group N03 --fixed ket-qua --out ket-qua/qc.csv` · số box: **60** (đã chấm trực quan 60/60 box trên BEV, Side-view và ảnh Camera, tối thiểu 8 box/lô; đối chiếu `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`).

| Batch | Quyết định | Lỗi hàng loạt (trước sửa) | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu (sau sửa & QC) |
| --- | --- | --- | ---: | ---: | --- | --- |
| lo1 | **Release** | `L-XY` (đã sửa `dx=-0,35, dy=+0,35`) | 1 | 2 | cảm biến (lệch dịch ngang, đã gỡ) | `batch_report_sau_sua`: `L-NONE`, điểm trong box `0,387→0,647`; QC `n=8`, lặp nhiều nhất `E6 2/8 (25%)` |
| lo2 | **Release** | `L-NONE` (lô sạch; nguồn không `pp_id`) | 0 | 1 | — | `batch_report_sau_sua`: `L-NONE`, Car `4,31×1,84×1,53 m`; QC `n=8`, `7 OK`, `1 E1` lẻ (`12,5%`) |
| lo3 | **Release** | `L-YAW` Cyclist (đã sửa `dyaw=+π`) | 0 | 1 | model (ngược đầu Cyclist, đã gỡ) | `batch_report_sau_sua`: `L-NONE`, 2/2 Cyclist khớp chiều cam06; QC `n=9`, `8 OK`, `1 E2` lẻ (`11,1%`) |
| lo4 | **Release** | `L-SIZE` Car (đã sửa `scale=1,18 --keep-base`) | 0 | 3 | model (co kích thước Car, đã gỡ) | `batch_report_sau_sua`: `L-NONE`, Car `4,32×1,81×1,51 m` (`78%` B4.3); QC `n=14`, `0` lỗi `E3`, lặp nhiều nhất `E6 1/14 (7,1%)` |
| lo5 | **Release** | `L-NONE` (lô sạch) | 0 | 2 | — | `batch_report_sau_sua`: `L-NONE`, 80% điểm trong box; QC `n=11`, `9 OK`, `1 E1` + `1 E6` lẻ (`9,1%`) |
| lo6 | **Release** | `L-Z` (đã sửa `dz=-0,45`) | 2 | 2 | cảm biến (lệch độ cao Z, đã gỡ) | `batch_report_sau_sua`: `L-NONE`, đáy Car `-1,29→-1,74 m`, `E2` giảm `35→5`; QC `n=10`, lặp nhiều nhất `E1 1/10 (10%)` |

Luật quyết định nhóm dùng: giữ đúng luật trong `README.md` và `scripts/qc_sample.py` — xét từng lô **sau khi sửa** (`ket-qua/lo<n>_fixed.json`). Cả 6 lô đều đã hết cờ batch trong `batch_report_sau_sua.json`, xác minh độc lập Vòng 3 đạt (tổng ngân sách T4 dùng `31/40` lượt mở), đủ mẫu QC `≥ 8` mỗi lô (`60/60`), và không có mã lỗi chính/nặng nào lặp vượt ngưỡng `30%` trong mẫu QC (`max = 25%` ở `lo1` do 2 box ma `E6` lẻ ở hàng rào). Các lỗi lẻ còn lại (`E6`, `E1`, `E4`, thiếu `pp_id` ở `lo2`) đã được lập 4 phiếu lỗi `TK-1`…`TK-4` gửi đội model/pipeline.
