# LH-VI-DOC-36 — Cấu trúc thư mục chuẩn Lão Hạc (PA2)

- Mã đợt: **36** · Ngày: 2026-12-27 · Trạng thái: đang áp Drive + local
- Lý do: folder ảnh trùng lung tung (mẫu SC01-08 trùng toàn tập, neo 2 nơi, inset 9 hình cũ trùng bộ 94, manifest nằm rải rác).
- Nguyên tắc PA2 (rule 14): mỗi file một mã, một nơi duy nhất; file cũ giữ mã legacy + ghi ánh xạ trong manifest; không đổi tên hàng loạt file đã duyệt.

## Cây chuẩn (Drive = local, giống hệt nhau)

```
Lao Hac/
├── 00-DOCUMENT/          kịch bản + manifest + tài liệu đợt (LH-VI-SCRIPT-35, LH-SCRIPT-26, manifest 34/35/36, XOA-36)
├── 01-NEO-NHAN-VAT/      12 neo nhân vật + LH-NEO-00 bảng tổng hợp (gốc khớp nhân vật, không nhân bản sang folder khác)
├── 02-HINH-CANH-94/      LH-VI-HINH-34, 94 cảnh đã duyệt bám neo
│   ├── ngang/            94 hình 2560×1440 (video ngang)
│   └── doc/              94 hình 1080×1920 full-frame riêng (video dọc)
├── 03-INSET-BADGE-94/    94 inset/badge theo LH-VI-SCRIPT-35 (86 đợt 35 + 8 giữ từ đợt 34)
├── 04-CONTACT-SHEET/     14 contact sheet QC (8 hình cảnh + 4 inset + 2 mẫu SC01-08)
└── 99-LUU-TRU-CU/        tài liệu bộ đã thay thế (manifest LH-VI-HINH-33 FAIL khớp neo) — giữ truy vết, không dùng dựng
```

## Quy tắc từ nay

1. Hình mới chỉ vào đúng 1 trong 01/02/03; contact sheet chỉ vào 04; document/manifest chỉ vào 00.
2. Không tạo folder mẫu riêng chứa bản sao hình toàn tập — mẫu duyệt xem qua contact sheet ở 04.
3. Neo chỉ ở 01, không copy vào folder hình/inset.
4. Inset/badge chỉ ở 03, không để folder inset-badge con trong folder hình.
5. Bộ bị thay thế: manifest chuyển 99-LUU-TRU-CU, hình trùng đưa thùng rác kèm mã XOA (khôi phục được), không xóa vĩnh viễn khi owner chưa duyệt riêng.
6. Mỗi đợt giao cập nhật manifest LH-VI-DOC-36 (MD+JSON): đếm từng folder, byte, SHA-256, MD5 Drive, trùng = 0.

## Ánh xạ tên cũ → mới

| Cũ | Mới |
|---|---|
| `neo-nhan-vat/` | `01-NEO-NHAN-VAT/` |
| `LH-VI-HINH-34-toan-tap-SC01-94/` | `02-HINH-CANH-94/` (ngang/ + doc/ giữ nguyên) |
| `LH-VI-INSET-35-inset-94-canh/` | `03-INSET-BADGE-94/` |
| `LH-VI-HINH-34-mau-bam-neo-SC01-08/` | xóa trùng (16 hình = SC01-08 trong 02), 2 contact → 04 |
| `02.../neo-nhan-vat/` | xóa trùng (12 neo = 01) |
| `02.../inset-badge/` | xóa trùng (8 = trong 03; SC69 bản 34 đã thay bằng LH-VI-INSET-35-SC69) |
| manifest 34/35 trong folder hình/inset | `00-DOCUMENT/` |
| manifest 33 ở gốc | `99-LUU-TRU-CU/` |

Local chuẩn: `workspace/your_files/Lao-Hac/LH-VI-36-CAU-TRUC-CHUAN-20261227/` (cây giống Drive).
Folder làm việc cũ local (LH-VI-HINH-34-20261227, LH-VI-INSET-35-20261227, kich-ban-...) là nguồn gen, không dùng trực tiếp khi dựng — dựng lấy từ cây chuẩn 36.
