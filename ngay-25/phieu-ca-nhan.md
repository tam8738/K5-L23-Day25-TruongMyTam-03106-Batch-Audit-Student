# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label trên `s01f04` (Day 24 `L2`) tiết kiệm **52,8%** công (`8,5` so với `18,0`) | Giữ 8, sửa 9, xóa 10, thêm 1; `checks.py` bắt tốt `E2`/`E3`/`E6` (15 cờ) nhưng bỏ sót xe `2142` ngược đầu 180° (`E1`) và xe `2541` bị sót (`E5`) | Luôn kết hợp xem camera cho lỗi hướng `E1` và quét vật sót `E5` |
| Lô của tôi ở vòng 1 | `lo3` nghi `L-YAW` Cyclist (`9/13 = 69,2%` cặp song song ngược >135°); `lo4` rõ `L-SIZE` Car (`0%` Bảng 4.3, co ~0,85×) | `lo4` Car median `3,54×1,49×1,27 m`; `lo3` Cyclist quay ngược làn Car trên cả `y>0` và `y≤0` | Mở 3 box/lô ở Vòng 2, bắt buộc xem camera cho Cyclist `lo3` |
| Lô của tôi ở vòng 2 | `lo1` xác nhận `L-XY` (`dx=-0,35, dy=+0,35 m`); `lo2` xác nhận sạch `L-NONE` (chỉ thiếu `pp_id` và có 1 `E1` lẻ ở `s01f44:p29`) | 3/3 box `lo1` (`s01f29:p2`, `s01f59:p26`, `s03f21:p7`) đều lệch `+x, -y` khỏi xe trên BEV & `cam01/06` (và nhiều box ma bụi cây/xe ego ở bản gốc); `lo2` khớp sạch về vị trí, đáy và kích thước | Chạy `fix_lot.py --dx -0.35 --dy 0.35` cho `lo1`; giữ nguyên `lo2` và lập phiếu `TK-4` về thiếu `pp_id` |
| Lô của tôi ở vòng 3 | Phép sửa `lo6` (`--dz -0.45`) và các lô sửa (`lo1`, `lo3`, `lo4`) đều đạt chuẩn | `lo6` xác minh độc lập `s05f41:p6` (`base-gz=+0,14 m`) và `s04f47:p2` (`base-gz=+0,04 m`) chạm sát mặt đường trên side-view và `cam01`; cờ `E2` giảm từ `35/41` xuống `5/41` | Rút mẫu QC 60 box (`seed="N03"`), chấm đủ 60/60 rồi chốt `Release` |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-XY` của bản script cũ trên `lo2/lo3/lo6` và `L-OTHER` trên `lo2` | Trọng tâm điểm trong box bị lệch do LiDAR chỉ thấy mặt gần xe ego (`x>2` kéo về `-x`, `x<-2` kéo về `+x`), khi 29/40 xe `lo6` nằm ở `x>2` gây lệch giả `-1,00 m`; `lo2` chỉ thiếu `pp_id` chứ không lỗi hình học | Đã nâng cấp `batch_rule_xy` sang grid-search kiểm cả 2 phía `x>2`/`x<-2` và bỏ cờ nhầm `L-OTHER` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4 s04f07:p12` (gán nhãn `Car`, kích thước gọn sau sửa) và `lo2 s01f44:p12` (hình học BEV khớp) | Khi đối chiếu ảnh `cam06`/`cam01`: `lo4 s04f07:p12` thực chất là cabin xe tải thùng xanh bị gán nhầm `Car` + xoay 90° (`E4`), còn `lo2 s01f44:p12` bị ngược đầu 180° (`E1`) | Ghi rõ lỗi vào `qc.csv` và lập phiếu `TK-2`, `TK-3` gửi đội model |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Nhóm ban đầu tạm để `Hold` cả 6 lô và gán `lo2` là `L-OTHER`, `lo3` là `L-XY` dựa trên bản script cũ; sau khi kiểm tra LiDAR hai phía và đối chiếu trực tiếp ảnh camera, đã đổi sang chẩn đoán đúng 4 lỗi cả lô (`lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`), 2 lô sạch (`lo2`, `lo5`), áp `fix_lot.py` sửa triệt để và chốt `Release` cả 6 lô sau QC 60/60.

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
