# Quyết định cho 6 batch · Nhóm N03

Seed dự kiến: `random.seed("N03")` · Lệnh sau khi hoàn tất sửa: `python scripts/qc_sample.py draw data --group N03 --fixed ket-qua --out ket-qua/qc.csv`. Chưa rút mẫu vì chưa có tệp lô cuối sau sửa và CVAT chưa chạy để review QC. Chưa ra quyết định cuối.

Trạng thái CVAT: task N03-lo1…lo6 đã tạo/nạp pre-label (ID 35–40), nhưng chưa review bằng mắt. Riêng lo2 thiếu `pp_id` trong toàn bộ 145 box; cần thống nhất cách truy vết frame/box trước khi lấy QC. Không chọn Release/Hold/Rework trước khi review đủ box và QC.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |
| lo2 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |
| lo3 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |
| lo4 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |
| lo5 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |
| lo6 | Chưa quyết định | Chưa kiểm | — | — | — | Thiếu dữ liệu |

Luật dự kiến: dùng tiêu chí Release/Hold/Rework trong README sau khi chạy QC tối thiểu 60 box, ít nhất 8 mỗi lô; lô dưới 8 box đủ điều kiện phải Hold và ghi `qc_shortfall` trong `diagnosis.json`.
