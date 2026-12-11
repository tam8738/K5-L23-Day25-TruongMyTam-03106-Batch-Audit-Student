# Ghi chú script · Nhóm N03

## 1. Kết quả trên 6 lô gốc (`ket-qua/batch_report.json`)

Chạy `src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` trên **1.060 box** trong bán kính 50 m (tổng 1.092 box gốc) cho **516 cờ box** và cảnh báo chính xác **4/4 lô bị lỗi cả lô**, **0 cảnh báo nhầm** trên 2 lô sạch (`lo2`, `lo5`):

| Lô | Cảnh báo gốc | Chỉ số bằng chứng chính |
| --- | --- | --- |
| `lo1` | **`L-XY`** | `batch_rule_xy`: grid-search Car (`n=134`) đạt `fix_dx=-0,35 m, fix_dy=+0,35 m` (độ lớn `0,495 m`), tỷ lệ điểm LiDAR trong box tăng `0,330 → 0,496` (`+0,166`), cải thiện đồng thời cả hai phía `x>2` và `x<-2`. |
| `lo2` | `L-NONE` | Không vượt ngưỡng hình học (`fix_dx=0,00, fix_dy=-0,05`; `base−gz=+0,079 m`; Car `4,39×1,83×1,56 m`). `batch_rule_metadata` ghi nhận 100% thiếu `pp_id` (`114/114`) để lưu ý truy vết, không gắn cờ lỗi hình học. |
| `lo3` | **`L-YAW`** | `batch_rule_yaw`: cặp Cyclist–Car song song trong 15 m có **9/13 (69,2%) ngược hướng > 135°** (ngưỡng `0,60`). |
| `lo4` | **`L-SIZE`** | `batch_rule_size`: median Car `3,540 × 1,486 × 1,274 m` (`n=135`), **0%** nằm trong Bảng 4.3 (co ~0,85×). |
| `lo5` | `L-NONE` | Không vượt ngưỡng (`XY_fit=(-0,05; 0,00)`; Car `4,12×1,74×1,50 m`; `base−gz=+0,143 m`; `L-YAW` chỉ `40%`). |
| `lo6` | **`L-Z`** | `batch_rule_base`: median đáy Car `-1,230 m` (so `-1,74 m`, lệch `+0,51 m`) và `median(base − ground_z) = +0,518 m` (`n=117`); Cyclist `base−gz = +0,555 m`. |

## 2. Chỗ bản script cũ cảnh báo nhầm và bỏ sót (và cách đã sửa)

1. **Cảnh báo nhầm `L-XY` trên `lo2`, `lo3`, `lo6` ở bản đầu:** Bản đầu lấy `median(mean(points_in) − box_center)`. Do LiDAR chỉ quét mặt gần xe ego, mọi xe ở phía `x>2` bị kéo tâm điểm về `-x` (`-0,7` đến `-1,3 m`) và phía `x<-2` kéo về `+x` (`+0,6` đến `+1,0 m`). Khi một lô có số xe phía `x>2` nhiều hơn (như `lo6`: 29/40 xe ở `x>2`), trung vị tổng bị lệch tới `-1,00 m` dù box hoàn toàn khớp xe. Đã thay bằng grid-search tỷ lệ điểm nằm trong box kèm điều kiện **cả hai phía `x>2` và `x<-2` cùng cải thiện ≥ 0,04**, loại bỏ hoàn toàn báo động giả ở `lo2`, `lo3`, `lo6` và `lo4` (khi box bị co) nhưng vẫn bắt rất sắc `lo1`.
2. **Bỏ sót `L-YAW` trên `lo3` ở bản đầu:** Bản đầu chỉ ghép Cyclist với Car trong 8 m (gồm cả xe vuông góc ở ngã tư và box ma điểm thấp) nên tỷ lệ ngược chỉ là `7/17 = 41,2% < 50%`. Khi chỉ xét các cặp song song (`<45°` hoặc `>135°`) với Car `score ≥ 0,5` trong 15 m, `lo3` nổi bật lên **`9/13 = 69,2%`**, được xác nhận 3/3 bằng mắt trên ảnh camera (`cam06`, `cam08`).
3. **Cảnh báo nhầm `L-Z` / `L-SIZE` trên mẫu nhỏ (`n=5..10`) và `L-OTHER` trên `lo2`:** Nâng ngưỡng mẫu tối thiểu theo class lên `n ≥ 12`, yêu cầu `batch_rule_base` vượt ngưỡng trên **cả** `REF_BASE` lẫn `base − ground_z`, và chỉ gắn `L-OTHER` khi trùng `pp_id` (không gắn cho lô thiếu `pp_id` như `lo2` — khớp `tests/test_tools.py`).

## 3. Kết quả sau lọc CVAT và sửa `fix_lot.py` (`ket-qua/batch_report_sau_sua.json`)

- **Trước `fix_lot.py` (trên 6 snapshot CVAT 311 box):** còn 101 cờ box và 3 cờ batch (`lo1:L-XY`, `lo4:L-SIZE`, `lo6:L-Z`; `lo3` còn 2 Cyclist ngược 180° nhưng dưới ngưỡng `n≥5`).
- **Sau `fix_lot.py` (`lo1` `dx=-0,35, dy=+0,35`; `lo3` Cyclist `dyaw=3,1416`; `lo4` Car `scale=1,18 --keep-base`; `lo6` `dz=-0,45`):**
  - Tổng cờ box giảm **`101 → 56`** (từ 516 cờ gốc); **0/6 lô còn cờ batch (`L-NONE`)**.
  - `lo1`: tỷ lệ điểm trong box Car tăng `0,387 → 0,647`.
  - `lo4`: median Car từ `3,66×1,53×1,28 m` (`0%` trong Bảng 4.3) lên **`4,32×1,81×1,51 m` (`78%` trong Bảng 4.3)**.
  - `lo6`: median đáy Car từ `-1,29 m` (`base−gz=+0,53 m`, `35/41` cờ `E2`) về **`-1,74 m` (`base−gz=+0,08 m`, còn `5/41` cờ `E2` lẻ)**.

## 4. Giới hạn còn lại của script

- `batch_rule_yaw` cần `n ≥ 5` cặp Cyclist–Car song song; sau khi lọc box ma ở `lo3` chỉ còn 2 Cyclist nên script không thể tự bắt ở bản sau lọc mà phải dựa vào kiểm tra camera (`cam06`).
- `rule_base` (`E2`) vẫn có thể báo nhẹ ở khu vực mặt đường dốc/gờ phân cách (như 2 box `E2 nhe` ở `lo4` QC).
- Script không tự phát hiện được vật bị bỏ sót (`E5`) hoặc xe tải bị gán nhầm `Car` kích thước gọn (`E4` như `lo4 s04f07:p12`) — cần đối chiếu camera trong QC.
