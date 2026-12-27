# LH-MA-32 — Thiết kế hệ thống kiểm soát dữ liệu toàn dự án

> **CẬP NHẬT 27/12/2026 22:42 — Owner chọn PA2 + khuyến nghị mục 4:** chuẩn mở rộng `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ>`, file mới thêm `-VI-`/`-JA-`/`-EN-`; file cũ giữ mã legacy, sổ ghi ánh xạ `code_pa2`, không đổi tên hàng loạt. Rule chính thức: `LH-VI-RULE-32`.

> Mã: **LH-MA-32**. Bản trước: LH-MA-31 (đề xuất, chọn **PA2 chuẩn mở rộng**), LH-MA-30 (sổ đăng ký 403 file), LH-MA-25 (định nghĩa mã), LH-XOA-29 (xóa hình cũ ngoài kịch bản).
> Owner chốt 27/12/2026: toàn bộ tài liệu/hình/video phải có mã số; tiện thì thiết kế hệ thống kiểm soát dữ liệu luôn.
> Trạng thái: **thiết kế + công cụ sẵn sàng áp**, chưa đổi tên file cũ, owner đã chọn PA2 27/12/2026 22:42, áp dụng file mới.

## 1. Nguyên tắc 5 dòng

1. **Không mã = không giao, không đăng, không lưu kho.** Mọi file tài liệu/hình/giọng/video/phụ đề/thumbnail/gói đều mang mã PA2 trong tên file; file trung gian (segment/build) đăng ký mã trong sổ, xuất bản giao thì đổi tên mang mã.
2. **Một sổ đăng ký cho mỗi tác phẩm + một sổ tổng tiền tố.** Sổ là nguồn sự thật về trạng thái; tên file không đổi theo trạng thái (trừ `-TEST`/`-FINAL` trên MP3/video giao duyệt).
3. **Số đợt cấp từ sổ trước khi tạo**, một dãy dùng chung mọi loại, không bao giờ tái dùng kể cả đã xóa (tombstone).
4. **Quét tự động trước mỗi đợt giao** — có lỗi thì sửa xong mới giao (chặn lặp vụ 304 hình lẫn cũ, chỉ 188 nằm trong kịch bản).
5. **Xóa phải có mã XOA + danh sách chính xác + owner duyệt**; sổ giữ dòng đã xóa.

## 2. Khuôn mã PA2

```
<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ ĐỢT>[-<mã con 01>][-SC<cảnh>][-N/D][-TEST/FINAL][-P<phần>-<tổng>][-mô tả không dấu][-YYYYMMDD].<đuôi>
```

| Cụm | Giá trị | Ví dụ |
|---|---|---|
| Tác phẩm | 2–4 chữ, đăng ký ở sổ tổng, không trùng | `LH` Lão Hạc, `LD` Làm Đĩ, `AB` Ali Baba, `SN` Sinbad, `AL` Aladdin, `SH` Shahrazad, `NF` ngư phủ/thần đèn, `LL` Link Link VietSub, `CN` Chợ Nail Việt |
| Ngôn ngữ | `VI` / `JA` / `EN` | chống đăng nhầm bản Nhật lên kênh Việt |
| Loại | danh sách đóng kín mục 3 | `SCRIPT`, `HINH`, `VIDEO`… |
| Mã con | `01`, `02`… khi cùng loại cùng đợt có nhiều file (vd DOC-32-01 script quét, DOC-32-02 schema) |
| Số đợt | 2–3 chữ số, tăng dần, dùng chung mọi loại cùng đợt | SCRIPT-32 đi với MP3-32/QC-32/DIFF-32 |
| Cảnh | `SC01`…`SC94` khi file thuộc một cảnh | `LH-VI-HINH-32-SC08-N` |
| Hướng | `N` ngang / `D` dọc | thumbnail/inset/badge có 2 bản cũng ghi |
| Trạng thái giao | `TEST` / `FINAL` chỉ trên MP3/video giao duyệt | `LH-VI-VIDEO-32-D-FINAL` |
| Chia phần | `P01-12`…`P12-12` + file ghép cùng mã gốc | file lớn gửi Drive, không nén |
| Mô tả + ngày | không dấu, ngắn, ngày cuối | `-dau-ca-hai-mieng-an-20261227` |

- Tên file chỉ `A-Z 0-9 -` và đuôi file; không dấu tiếng Việt, không khoảng trắng.
- Mã chính gọi trong chat ≤ 4 cụm đầu (tác phẩm–ngôn ngữ–loại–số); chi tiết cảnh/hướng thêm khi chỉ đúng file.
- **File cũ giữ nguyên mã legacy** (`LH-SCRIPT-26` = `LH-VI-SCRIPT-26`); sổ ghi ánh xạ `code` + `code_pa2`. Chỉ đổi tên khi file được sửa/giao lại. Không đổi tên hàng loạt (gãy link Drive/GitHub/chat).
- Kênh đích (YouTube/TikTok/Rumble/Facebook) ghi trong SETUP/sổ, không nhét vào mã — một file đăng nhiều kênh.
- Kích thước (2560×1440, 1080×1920…) ghi trong sổ/mô tả, không nhét vào mã chính.

## 3. Danh sách LOẠI đóng kín

`SCRIPT` kịch bản · `MP3` tiếng mẫu · `GIONG` giọng toàn tập/segment · `NEO` bảng neo · `NV` nhân vật · `HINH` hình cảnh · `INSET` hình chèn · `BADGE` huy hiệu chữ · `VIDEO` video dài · `SHORT` video ngắn · `THUMB` thumbnail/bìa · `SUB` phụ đề/karaoke · `QC` kiểm tra độc lập · `RA` rà soát · `DIFF` tóm tắt thay đổi · `LOG` nhật ký gen · `MA` bảng/sổ mã · `DOC` tài liệu/công cụ khác · `RULE` rule · `SETUP` gói đăng bài · `GOI` gói zip · `XOA` danh sách xóa.

Muốn thêm loại mới: ghi vào sổ tổng + tài liệu này trước, rồi mới dùng. Không tự chế loại trong tên file (script quét báo E03).

## 4. Sổ đăng ký (registry)

### 4.1 Sổ tổng tiền tố — một file cho toàn dự án

`MA-TONG` (mã của chính nó khi tạo: đợt tiếp theo của tác phẩm chủ trì, hoặc tiền tố `HT` hệ thống nếu owner muốn tách): bảng tiền tố tác phẩm, loại được phép, số đợt lớn nhất đã cấp cho từng tác phẩm, link sổ từng tác phẩm. Ai tạo tác phẩm mới đăng ký tiền tố ở đây trước.

### 4.2 Sổ từng tác phẩm — mẫu LH-MA-30 nâng cấp

Mỗi tác phẩm một cặp file cùng mã: `<TP>-<NN>-MA-<số>-SO-DANG-KY.md` (người đọc) + `.json` (máy quét). JSON là bản chuẩn, MD sinh từ JSON.

Mỗi dòng đăng ký (schema đầy đủ ở `LH-VI-DOC-32-02-so-dang-ky-mau.json`):

| Trường | Bắt buộc | Nghĩa |
|---|---|---|
| `code` | ✓ | mã đầy đủ PA2 (hoặc legacy nếu file cũ) |
| `code_pa2` | file cũ | ánh xạ sang PA2 |
| `path` | ✓ trừ tombstone | đường dẫn tương đối trong kho tác phẩm |
| `bytes`, `sha256` | ✓ | đối chiếu toàn vẹn; MD5 chỉ khi Drive cần |
| `status` | ✓ | `test` / `cho-duyet` / `da-duyet` / `final` / `da-thay-the` / `da-xoa` |
| `batch` | ✓ | số đợt |
| `scene`, `orient`, `vo` | khi áp dụng | cảnh / N-D / dòng thoại |
| `source` | hình/giọng | neo/kịch bản nguồn, vd `LH-NEO-08`, `LH-VI-SCRIPT-26` |
| `storage` | ✓ | `drive:<folder/file id>` và/hoặc `github:<repo>@<path>` và/hoặc `local` |
| `supersedes` / `superseded_by` | khi thay bản | truy vết bản trước/sau |
| `xoa_code` | khi đã xóa | mã XOA đã duyệt việc xóa |
| `note` | — | ghi chú ngắn (giới tính nhân vật, cấm nhầm…) |

### 4.3 Cấp số đợt

1. Trước khi tạo file đợt mới: đọc sổ, lấy `số lớn nhất đã cấp + 1`, ghi ngay dòng `status: dang-lam` với mã dự kiến — agent song song nhìn thấy, không trùng số.
2. Sửa nội dung/thoại/hình/giọng làm thay đổi bản giao → số mới. Sửa chính tả tài liệu không đổi bản giao → giữ số, ghi ngày sửa trong sổ.
3. Test chưa duyệt mang `-TEST`; duyệt thành bản chính: bỏ `-TEST`, số giữ nguyên nếu nội dung không đổi, tăng số nếu sửa tiếp.
4. Số đã cấp không tái dùng, kể cả đợt bị hủy/xóa — sổ giữ tombstone.

## 5. Manifest đợt giao

Mỗi đợt giao/gói (GOI) kèm một manifest JSON (mẫu trong file schema): mã gói, tác phẩm/ngôn ngữ, kịch bản nguồn, danh sách file (mã, path, byte, SHA-256), đếm kiểm kê (vd 94 ngang + 94 dọc + inset/badge), trạng thái QC, nơi lưu Drive/GitHub. Manifest tự đăng ký một dòng cho chính nó (mã GOI/MA của gói) để không bị báo E05. Manifest là thứ script quét đối chiếu với đĩa (E05/E06) và là biên bản giao — owner nhìn manifest biết đủ/thiếu, không mở từng file.

Kiểm kê chuẩn một tập dài: SCRIPT 1 · MP3/GIONG đủ VO · HINH = số cảnh × 2 (N+D) · INSET/BADGE theo kịch bản ghi rõ cảnh nào · SUB 1 cặp · THUMB N+D · VIDEO N+D · QC ≥ 1 · DIFF 1 · SETUP 1. Thiếu mục nào manifest ghi rõ "thiếu + lý do", không im lặng.

## 6. Quét tự động trước giao

Công cụ: `LH-VI-DOC-32-01-kiem-soat-ma.py` (thư viện chuẩn Python, chỉ đọc, không sửa/xóa).

```
python3 LH-VI-DOC-32-01-kiem-soat-ma.py <thư-mục-giao> --manifest <manifest.json> --scenes 94 --work LH
python3 LH-VI-DOC-32-01-kiem-soat-ma.py <thư-mục> --hash   # kiểm SHA-256, chậm với file lớn
```

| Mã lỗi | Kiểm | Chặn giao? |
|---|---|---|
| E01 | file không có mã trong tên | ✓ |
| E02 | mã trùng (trừ cặp N/D, phần P01-12) | ✓ |
| E03 | loại ngoài danh sách đóng kín | ✓ |
| E04 | thiếu cặp hình cảnh ngang/dọc | ✓ |
| E05 | file trên đĩa chưa vào manifest / manifest ghi file không tồn tại | ✓ |
| E06 | byte hoặc SHA-256 không khớp manifest | ✓ |
| E07 | mã đã xóa (tombstone) xuất hiện lại trên đĩa | ✓ |
| W01 | tên có dấu/khoảng trắng | cảnh báo |
| W02 | mã legacy chưa có ngôn ngữ | cảnh báo; `--strict` thành lỗi khi đã chuyển hẳn PA2 |

Đã test 27/12: thư mục mẫu 5 file → bắt đúng E01 (file không mã), E04 (SC02 thiếu dọc), W02 (mã legacy), thoát mã 1. Quét sạch thoát 0.

Ngoài script, checklist giao vẫn gồm QC nội dung độc lập theo rule sản xuất (hình đúng neo/giới tính, thoại giao tiếp thật, từ nối, nhạy cảm = 0) — script chỉ kiểm soát dữ liệu, không thay QC nội dung.

## 7. Xóa có mã XOA

1. Mọi đợt xóa tạo file `<TP>-<NN>-XOA-<số đợt>-<mô tả>-<ngày>.md` trước khi xóa: từng file + mã + dung lượng + lý do (`ngoai-kich-ban` / `da-thay-the` / `trung` / `hong`), nơi xóa (local/Drive/GitHub), khôi phục được không (thùng rác 30 ngày / vĩnh viễn).
2. Owner duyệt danh sách rồi mới xóa. Lệnh rõ của owner cho đúng phạm vi đó tính là duyệt (như LH-XOA-29: 218 hình cũ ngoài kịch bản).
3. Sau xóa: sổ đổi các mã đó thành `da-xoa` + `xoa_code`, giữ tombstone vĩnh viễn; script quét E07 chặn file đã xóa lọt lại vào gói giao.
4. Không xóa: file đang dùng trong kịch bản hiện hành, neo, manifest/sổ, file chưa đối chiếu Drive khi local là bản duy nhất — ghi rõ trong XOA phần giữ lại.

## 8. Lưu trữ 2 nơi + truy vết

- GitHub: chữ/kịch bản/rule/sổ/manifest/script quét. Drive: media (hình/giọng/video) + bản sao sổ/manifest. Cùng một mã ở cả hai nơi; sổ ghi `storage` cả hai.
- Đầu mỗi tài liệu ghi mã của chính nó + bản trước + trạng thái. Hình/video mang mã trong tên file, không ghi chữ lên khung hình (khai AI ở mô tả + credits).
- Chia phần file lớn: `...-P01-12` + file ghép một chạm Windows mang mã gốc; sổ ghi SHA-256 bản gốc, ghép xong đối chiếu.
- Báo cáo giao cho owner luôn gọi mã (không nói "bản mới nhất"), kèm manifest + kết quả quét + checklist QC tick có bằng chứng.

## 9. Áp dụng theo dự án

| Dự án | Tiền tố | Ghi chú |
|---|---|---|
| Lão Hạc | `LH-VI` (JA/EN sau) | sổ LH-MA-30 là mẫu đầu tiên; file cũ legacy ánh xạ PA2 trong sổ |
| Làm Đĩ | `LD-VI` | layer-5 script/voice cấp số đợt riêng của LD |
| Ali Baba / Sinbad / Aladdin / Shahrazad / tập 05 | `AB` / `SN` / `AL` / `SH` / `NF` + ngôn ngữ | video cũ giữ mã/tên cũ, sổ ánh xạ |
| Link Link VietSub | `LL-VI` | mỗi phim/mùa một đợt: SETUP/VIDEO/THUMB cùng số; rule upload hiện hành bổ sung mã vào tên gói setup |
| Chợ Nail Việt | `CN-VI` | tài liệu/release; mã không chứa secret/IP |
| Giọng mẫu VoiceStudio | `GM-<số>` giữ nguyên | GM-1230 Nguyễn Ngọc Ngạn; đăng ký trong sổ tổng như hệ mã riêng |

## 10. Lộ trình áp (không xáo trộn việc đang chạy)

1. **Đợt 32 (gói này):** thiết kế + rule + schema + script quét. Owner duyệt.
2. **Đợt tiếp theo của Lão Hạc:** file mới dùng PA2 (`LH-VI-...`); sổ LH-MA-30 bổ sung `code_pa2`/`status`/`storage` khi cập nhật đợt giao kế, không sửa ngược hàng loạt.
3. **Sổ tổng tiền tố:** tạo khi tác phẩm thứ hai (Làm Đĩ hoặc Link Link) cấp mã PA2 đầu tiên.
4. **Quét bắt buộc:** từ đợt giao kế tiếp, báo cáo giao kèm kết quả quét; `--strict` chỉ bật khi một tác phẩm đã hết file legacy trong gói giao.
5. Rule ghi vào: rule dự án Youtube-Plan (kho gốc anhembedded + VoTaTuan) và rule Link Link trong Tài liệu — push/merge sau khi owner duyệt gói này, báo check xanh/đỏ như thường lệ.

## 11. Gói file đợt 32

- `LH-MA-32-THIET-KE-HE-THONG-KIEM-SOAT-DU-LIEU-20261227.md` — file này.
- `LH-VI-RULE-32-MA-SO-KIEM-SOAT-20261227.md` — bản rule chép nguyên văn vào rule dự án.
- `LH-VI-DOC-32-02-so-dang-ky-mau.json` — schema + mẫu sổ/manifest/XOA.
- `LH-VI-DOC-32-01-kiem-soat-ma.py` — script quét tự động (đã test).
