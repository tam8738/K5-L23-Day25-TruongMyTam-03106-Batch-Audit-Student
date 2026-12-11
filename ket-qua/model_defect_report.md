# Báo cáo lỗi model · Nhóm N03

## 1. Tóm tắt

Trên 6 lô pre-label (1.092 box gốc; 1.060 box trong bán kính 50 m), nhóm phát hiện và xác minh trực quan **4 lô có lỗi cả lô** (`lo1`: `L-XY` dịch `+0,35/−0,35 m`; `lo3`: `L-YAW` Cyclist ngược 180°; `lo4`: `L-SIZE` Car co ~0,85×; `lo6`: `L-Z` bay cao `+0,45 m`) và **2 lô sạch hình học** (`lo2`, `lo5`). Nhóm đã kết hợp bước lọc xóa 751 box ma điểm thấp trong CVAT (giữ lại 311 box thật) với 4 phép sửa hệ thống bằng `scripts/fix_lot.py`, kéo tổng cờ box từ **516 → 101 → 56** và xóa sạch **4/4 cờ batch**. Kiểm tra QC 60/60 box trên tệp cuối cho thấy không còn lỗi cả lô nào lặp > 30% (đề xuất **Release** cả 6 lô), nhưng model PointPillars vẫn tồn tại các lỗi lẻ mang tính hệ thống: box ma trên bụi cây/hàng rào/xe ego (`E6`), ngược hướng 180° lẻ ở cự ly gần (`E1`), gán nhầm xe tải thành `Car` (`E4`) và bỏ sót xe gần (`E5`).

## 2. Lỗi theo class × khoảng cách × batch

### 2a. Cờ tự động theo khoảng cách sau khi sửa (`local/flags_after.csv`, số là `cờ / tổng box cùng class trong dải`)

| Batch | Class / mã | < 15 m | 15–30 m | 30–50 m | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| lo1 | Car / E2 | 2/16 | 10/32 | 5/20 | `local/flags_after.csv` |
| lo1 | Car / E6 | 0/16 | 3/32 | 0/20 | `local/flags_after.csv` |
| lo2 | Car / E2 | 0/15 | 2/16 | 0/10 | `local/flags_after.csv` |
| lo3 | Car / E2 | 3/18 | 0/16 | 3/13 | `local/flags_after.csv` |
| lo4 | Car / E2 | 5/18 | 4/26 | 3/20 | `local/flags_after.csv` |
| lo5 | Car / E2 | 3/17 | 0/9 | 0/12 | `local/flags_after.csv` |
| lo6 | Car / E2 *(giảm từ 35/41)* | 3/19 | 1/13 | 1/9 | `local/flags_after.csv` |

*(Ghi chú: sau khi sửa `--scale 1.18` ở `lo4`, cờ `E3` giảm từ `14/64` xuống còn `0–1` box; sau `--dz -0.45` ở `lo6`, cờ `E2` giảm mạnh từ `35/41` (`17/19`, `12/13`, `6/9`) xuống `5/41`.)*

### 2b. Lỗi xác nhận bằng mắt trong mẫu QC 60 box theo khoảng cách (`ket-qua/qc.csv`)

| Khoảng cách | Tổng box QC | `OK` | `E1` (ngược hướng) | `E2` (đáy) | `E4` (sai class) | `E6` (box ma) | `E7` (lệch tâm) | Nguồn số |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `< 15 m` | 21 | 13 | 4 | 2 | 1 | 1 | 0 | `ket-qua/qc.csv` |
| `15–30 m` | 24 | 19 | 0 | 2 | 0 | 2 | 1 | `ket-qua/qc.csv` |
| `30–50 m` | 15 | 12 | 0 | 1 | 0 | 2 | 0 | `ket-qua/qc.csv` |
| **Tổng** | **60** | **44** | **4** | **5** | **1** | **5** | **1** | `ket-qua/qc.csv` |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (`nhãn` / `model` / `cảm biến` / `quy trình`) | Bằng chứng |
| --- | --- | --- |
| `lo1` | `cảm biến` | Toàn bộ box Car & Cyclist bị dịch đồng nhất theo hệ tọa độ thế giới (`fix_dx=-0,35 m, fix_dy=+0,35 m`, đúng trên cả 2 phía `x>2` và `x<-2`), đặc trưng của sai lệch hiệu chuẩn/ngoại tham số ngang; sau dịch ngang điểm trong box tăng `0,387 → 0,647`. |
| `lo2` | `quy trình` *(chỉ về metadata; hình học `L-NONE`)* | Hình học khớp sạch (`XY_fit≈0`, `base−gz=+0,08 m`, `7/8` QC `OK`), nhưng xuất từ nguồn không có `pp_id`/`pp_score` và có `Bus`/`Truck` → gây gián đoạn quy trình tra cứu theo `pp_id` trong CVAT (`TK-4`). |
| `lo3` | `model` | Chỉ riêng lớp `Cyclist` bị ngược hướng 180° (`9/13 = 69,2%` cặp song song ngược trên lô gốc; 3/3 Cyclist kiểm tra cam06/cam08 đều ngược), trong khi `Car` hoàn toàn đúng hướng → lỗi đặc thù đầu ra hướng của model cho lớp Cyclist. |
| `lo4` | `model` | Chỉ riêng lớp `Car` bị co kích thước ~0,85× (`3,54×1,49×1,27 m`, 0% trong Bảng 4.3), còn `Cyclist` vẫn đạt 97% trong Bảng 4.3 → lỗi hồi quy kích thước theo lớp của model/anchor Car. |
| `lo5` | `L-NONE` *(lỗi lẻ từ `model`)* | Không có lỗi cả lô (`80%` điểm trong box); 2 lỗi QC (`s01f40:p1` `E1` ngược hướng và `s05f19:p7` `E6` bụi cây) là lỗi lẻ vốn có của PointPillars. |
| `lo6` | `cảm biến` | Cả 3 lớp `Car`, `Cyclist`, `Pedestrian` cùng bị nâng cao `+0,45..+0,55 m` trên `ground_z` (đặc trưng sai lệch cao độ lắp đặt LiDAR/mặt đất); sau `--dz -0,45`, đáy Car về đúng `-1,74 m` và cờ `E2` giảm `35 → 5`. |

## 4. So với Day 24

Đối chiếu trực tiếp với kết quả nhóm ở Day 24 (`K5-L23-Day24-TruongMyTam-03106-Cuboid-Chain-Student/ket-qua/decision.md` và `script_report.md`):

1. **Điểm yếu Day 24 #1 — Bỏ sót vật thật (`E5` nặng):** Ở Day 24, quét 6 frame trong 30 m phát hiện **15 vật thật chưa có hộp** (xe buýt 24 m ở `L2 s01f13`, 28 m ở `L1 s01f00`, ô tô, xe máy) khiến lô Day 24 bị **Rework** dù mẫu 60 box chỉ có 1 lỗi `E7`. Sang Day 25, điểm yếu `E5` của PointPillars lặp lại rõ: ở T1 `s01f04` vẫn phải vẽ thêm `Car` `#2541` (`27,3 m`), và khi soi `lo1` trên CVAT vẫn thấy sót một số xe gần.
2. **Điểm yếu Day 24 #2 — Hộp ma điểm thưa (`E6`) và báo động giả do LiDAR nhìn một mặt bên (`R_CENTER` / `L-XY`):** Ở Day 24, nhóm phải xóa `330/609` hộp pre-label (54%, 9/9 dòng audit Vòng 1 là `E6`), và luật `R_CENTER` báo nhầm `E7` trên hộp `#2038` (`s01f27`) vì LiDAR chỉ phản xạ ở một mặt bên. Ở Day 25, tỷ lệ hộp ma trên pre-label còn nặng hơn (`751/1.060` hộp bị xóa, đa số điểm tin cậy `0,37–0,40` rơi vào bụi cây gán nhầm `Cyclist`, hàng rào, cột đèn và xe ego), còn `batch_rule_xy` bản đầu lặp lại đúng sai lầm `R_CENTER` của Day 24 (báo nhầm `L-XY` trên `lo2/lo3/lo6`) trước khi nhóm nâng cấp sang grid-search kiểm hai phía `x>2`/`x<-2`.
3. **Điểm yếu Day 24 #3 — QC chưa xem camera:** Ở Day 24, `decision.md` ghi nhận mẫu QC 60 box chưa đối chiếu camera nên khó kết luận `E1` ngược hướng (`R_HEAD` có precision 0/4). Ở Day 25, nhóm đã khắc phục triệt để bằng cách đối chiếu camera cho toàn bộ Vòng 2, Vòng 3 và 60 box QC, nhờ đó phát hiện chính xác lỗi `L-YAW` của `lo3` (`cam06/cam08`), 4 ca `E1` lẻ ở `<15 m` và 1 ca gán nhầm `Truck → Car` (`lo4 s04f07:p12`).

## 5. Chưa xem

- **Quét toàn bộ vật bị bỏ sót (`E5`) ngoài hộp trên 36 frame:** QC 60 box lấy mẫu trên các hộp đã có trong `lo<n>_fixed.json`, nên chưa định lượng đầy đủ tỷ lệ `E5` trên từng lô (chỉ ghi nhận định tính khi mở Task 39 `lo1` và đo định lượng trên `s01f04` ở T1).
- **Lớp thiểu số sau lọc CVAT:** Sau khi xóa 751 box ma, số hộp `Cyclist`, `Pedestrian`, `Truck`, `Bus` còn lại rất ít (tổng 12 box trên 6 lô; mẫu QC 60 box chỉ chứa 1 `Cyclist` là `lo4 s02f06:p9`), nên độ chính xác thống kê trên các lớp thiểu số ngoài `Car` còn hạn chế.
- **Vùng ngoài bán kính 50 m:** Bị loại theo quy ước bài lab (`MAX_RANGE = 50 m`).
