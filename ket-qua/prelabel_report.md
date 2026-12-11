# Pre-label có tiết kiệm công không · Nhóm N03

Frame Day 24 đã đo: `s01f04` (phần việc `L2` của Tâm ở Day 24) · bản CSV pre-label: `local/t1_pre.csv` (từ `r0_L2.csv`) · bản CSV sau khi sửa: `local/t1_final.csv` (từ `r1_L2_T.csv`) · bản đối chiếu Day 24 v1: `local/day24_v1.csv` (từ `r2_L2_K2.csv`).
Lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f04` (và 2 cặp so sánh còn lại).

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 8 | 9 | 10 | 1 | 8,5 |
| pre-label → Day 24 v1 | 8 | 9 | 10 | 1 | 8,5 |
| bản bạn sửa → Day 24 v1 | 18 | 0 | 0 | 0 | 0,0 |

Vẽ mới toàn bộ 18 box cuối tốn `1 × 18 = 18,0` công. Sửa từ pre-label tốn `8,5` công → **tiết kiệm được 9,5 công (52,8%)** trên frame `s01f04` (phù hợp với mức tiết kiệm trung bình 50,9% trên toàn bộ 18 frame của nhóm ở Day 24).

- **Một lỗi `checks.py` Day 24 bắt được:** Chạy `checks.py` trên `local/t1_pre.csv` (với `--data-vf` trỏ `data` Day 24) gắn 15 cờ trên `s01f04`, bắt trúng lỗi đáy `E2` (`R_DAY`) trên các xe `2140` (dịch z `0,31 m`), `2147` (`0,48 m`), `2162` (`0,52 m`), lỗi kích thước `E3` (`R_SIZE`) trên xe `2160` (dài chỉ `2,40 m`, phải sửa thêm `0,83 m`), và box ma xa `E6` (`R_FAR_PTS`) trên `2161` ở `39,4 m`.
- **Một lỗi `checks.py` bỏ sót:** Bỏ sót lỗi ngược đầu 180° (`E1`) ở `Car` `2142` (`6,6 m`, yaw lệch `4,70 → 1,56 rad`, không bị `R_HEAD` bắt do thiếu ≥ 2 xe cùng hướng trong 8 m), 4 box ma không cờ (`2156`, `2163`, `2165`, `2166`) và 1 `Car` thật bị bỏ sót (`E5`, thêm mới `2541` ở `27,3 m`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s01f04` | `2141` | Car | N/A (CSV Day 24 không lưu score) | Khoảng cách gần `11,8 m`, kích thước chuẩn `4,51 × 1,77 × 1,46 m`, không cờ `checks.py`, giữ nguyên 100% tới Day 24 v1 |
| `s01f04` | `2143` | Car | N/A | Khoảng cách gần `9,6 m`, kích thước `4,54 × 1,78 × 1,42 m`, đáy và hướng khớp làn, giữ nguyên 100% |
| `s01f04` | `2144` | Car | N/A | Khoảng cách `15,9 m`, kích thước `4,41 × 1,87 × 1,43 m`, không cờ `checks.py`, giữ nguyên 100% |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s01f04` | `2142` | Car | N/A | Ở gần `6,6 m` nhưng **ngược đầu 180°** (`E1`), `checks.py` bỏ sót, phải xoay lại trong bản sửa |
| `s01f04` | `2155` | Car | N/A | Tâm ngay tại `(−0,43; −0,07) m` (cách ego `0,4 m` — box ma trùm xe tự lái), bị cờ `E2 (R_DAY)`, phải xóa |
| `s01f04` | `2160` | Car | N/A | Ở `19,0 m`, dài chỉ `2,40 m` (ngoài Bảng 4.3, cờ `E3 / R_SIZE`), phải chỉnh lại chiều dài `3,23 m` |

Tôi tin model ở **lớp `Car` trong khoảng cách gần/trung bình (< 25 m) không bị che khuất** vì đa số các xe rõ điểm như `2141`, `2143`, `2144`, `2145`, `2151` giữ nguyên được hoàn toàn hoặc chỉ chỉnh nhẹ độ cao đáy; ngược lại không tin model ở **`Cyclist` (4/5 box trên `s01f04` bị xóa)**, các box sát xe ego (`2155`), vật xa > 30 m (nhiều `E2`/`E6`), và hướng đầu xe khi đứng lẻ (`2142`).
