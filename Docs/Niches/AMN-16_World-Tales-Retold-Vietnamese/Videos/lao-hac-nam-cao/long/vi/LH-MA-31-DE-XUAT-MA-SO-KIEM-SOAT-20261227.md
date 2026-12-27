# LH-MA-31 — Đề xuất hệ mã số kiểm soát tài liệu / hình / video (owner chọn, rồi ghi vào rule)

> **CẬP NHẬT 27/12/2026 22:42 — Owner chọn PA2 + khuyến nghị mục 4:** chuẩn mở rộng `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ>`, file mới thêm `-VI-`/`-JA-`/`-EN-`; file cũ giữ mã legacy, sổ ghi ánh xạ `code_pa2`, không đổi tên hàng loạt. Rule chính thức: `LH-VI-RULE-32`.

> Mã file này: **LH-MA-31**. Tiếp sau LH-MA-25 (định nghĩa mã) và LH-MA-30 (sổ đăng ký mã toàn tập).
> Owner chốt 27/12/2026: **toàn bộ tài liệu, hình ảnh, video đều phải có mã số để dễ kiểm soát.**
> Owner yêu cầu: nhiều đề xuất để viết vào rule. File này đưa **5 phương án chính + các đề xuất phụ có lợi**, mỗi phương án có ví dụ thật, ưu/nhược, và **bản rule soạn sẵn** ở cuối — owner chọn phương án nào thì chép nguyên văn vào rule, không phải viết lại.
> Chưa đổi tên file cũ nào khi owner chưa chọn.

---

## 1. Vấn đề cần giải quyết (vì sao phải có mã)

1. **Gọi tên cho chuẩn trong chat:** nói "LH-MP3-26" là biết đúng file, không lẫn "bản mới nhất / bản hôm qua".
2. **Biết file thuộc đợt nào, còn dùng hay đã bị thay:** số càng lớn càng mới; file cũ ngoài kịch bản phải nhận ra để xóa (bài học 27/12: 304 hình lẫn hình cũ, chỉ 188 hình cảnh + inset/badge nằm trong kịch bản).
3. **Kiểm kê đủ/thiếu:** 94 cảnh × ngang + dọc = 188 hình chính; đếm theo mã là biết thiếu cảnh nào, không phải mở từng file.
4. **Truy vết lỗi:** nghe lỗi ở VO nào, hình cảnh nào → gen lại đúng file đó, không làm lại toàn bộ.
5. **Mở rộng sau này:** nhiều tác phẩm (Lão Hạc, Làm Đĩ, Ali Baba, Sinbad...), 3 ngôn ngữ Việt > Nhật > Anh, nhiều kênh (YouTube/TikTok/Rumble/Facebook) — mã phải không trùng giữa các tác phẩm/ngôn ngữ.
6. **Lưu 2 nơi:** GitHub giữ chữ/kịch bản/rule, Drive giữ media — cùng một mã ở cả hai nơi để đối chiếu.

---

## 2. Năm phương án chính

### Phương án 1 — GỌN: giữ nguyên hệ hiện tại, chỉ bổ sung chi tiết cảnh/hướng (ít xáo trộn nhất)

Khuôn: `LH-<LOẠI>-<SỐ ĐỢT>[-SC<cảnh>][-N/D][-TEST][-mô tả ngắn][-ngày]`

- `LH-SCRIPT-26` kịch bản đợt 26
- `LH-MP3-26` tiếng mẫu cùng đợt
- `LH-HINH-28-SC08-N` hình cảnh 08 ngang, `LH-HINH-28-SC08-D` dọc
- `LH-INSET-28-SC08` hình chèn cảnh 08, `LH-BADGE-28-SC01` huy hiệu chữ cảnh 01
- `LH-VIDEO-28-N-TEST` video test ngang, `LH-VIDEO-28-D-FINAL` video dọc bản cuối
- `LH-THUMB-28-N` thumbnail ngang, `LH-SUB-28` phụ đề/karaoke

| Ưu | Nhược |
|---|---|
| Đang dùng sẵn, không đổi tên file cũ, owner đã quen gọi | Chưa có chỗ ghi ngôn ngữ/kênh — làm bản Nhật/Anh dễ lẫn bản Việt |
| Mã ngắn, đọc thành tiếng dễ | Tác phẩm khác phải tự đặt tiền tố riêng (LD, AB...), chưa có chuẩn chung |

Hợp khi: chỉ làm Lão Hạc tiếng Việt trong thời gian gần.

### Phương án 2 — CHUẨN MỞ RỘNG đa tác phẩm + đa ngôn ngữ (KHUYẾN NGHỊ)

Khuôn: `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ ĐỢT>[-SC<cảnh>][-N/D][-TEST/FINAL]`

- Tác phẩm: `LH` Lão Hạc, `LD` Làm Đĩ, `AB` Ali Baba, `SN` Sinbad, `AL` Aladdin, `SH` Shahrazad, `NF` ngư phủ/thần đèn (tập 05)... mỗi tác phẩm đăng ký 2 chữ cái trong sổ mã, không trùng.
- Ngôn ngữ: `VI` Việt, `JA` Nhật, `EN` Anh.
- Ví dụ: `LH-VI-SCRIPT-26`, `LH-VI-HINH-28-SC08-N`, `LH-JA-SCRIPT-01` (bản Nhật sau này), `LD-VI-VIDEO-01-N-FINAL`, `AB-EN-VIDEO-01-N`.
- File cũ Lão Hạc **không đổi tên** (giữ LH-SCRIPT-26...), chỉ file mới từ ngày chốt rule mới thêm `-VI-`; sổ đăng ký ghi chú "LH-... = LH-VI-..." để tra chéo. Hoặc nếu owner muốn đồng bộ tuyệt đối thì đổi tên một đợt có danh sách + cập nhật sổ/Drive/GitHub cùng lúc.

| Ưu | Nhược |
|---|---|
| Nhân rộng được cho mọi tác phẩm/ngôn ngữ/kênh sau này, không bao giờ trùng mã | Mã dài hơn 3 ký tự |
| Nhìn mã biết ngay tác phẩm + ngôn ngữ, chống đăng nhầm bản Nhật lên kênh Việt | Cần một bảng đăng ký tiền tố tác phẩm, ai tạo tác phẩm mới phải đăng ký trước |

Hợp khi: đúng kế hoạch dài hạn nhiều kênh/ngôn ngữ/tác phẩm của owner. **Đây là phương án tôi khuyến nghị.**

### Phương án 3 — SIÊU CHI TIẾT: mọi file con đều có mã riêng trong tên file

Khuôn như phương án 2, cộng mã con cho từng segment giọng / từng shot:

- `LH-VI-GIONG-28-SC08-VO-030` từng dòng thoại một file
- `LH-VI-HINH-28-SC08-N-SHOT1`, `...-SHOT2` hai góc máy cảnh dài
- `LH-VI-VIDEO-28-N-FINAL-P01-12` phần 1/12 khi chia file lớn gửi Drive

| Ưu | Nhược |
|---|---|
| Kiểm soát tuyệt đối, gen lại đúng 1 dòng/1 shot, đếm đủ 406 VO | Tên file dài, nhiều file trung gian; đổi tên hàng loạt segment dễ gãy script đang chạy |
| Sổ đăng ký LH-MA-30 đã làm sẵn kiểu này (403 file) | Owner gọi tên trong chat dài hơn |

Khuyến nghị kèm: áp siêu chi tiết **trong sổ đăng ký** (như LH-MA-30 đang làm), còn tên file giao cho owner giữ gọn như phương án 2. File trung gian khi xuất ra giao mới đổi tên mang mã đầy đủ.

### Phương án 4 — THEO NGÀY: mã = ngày + số thứ tự trong ngày

Khuôn: `LH-20261227-01`, `LH-20261227-02`... kèm loại ở mô tả: `LH-20261227-03-HINH-SC08-N`

| Ưu | Nhược |
|---|---|
| Biết ngay file làm ngày nào, không cần sổ cấp số | Không biết quan hệ cặp kịch bản–MP3 cùng đợt; một ngày làm nhiều đợt sửa thì số trong ngày không nói bản nào thay bản nào |
| Không bao giờ trùng nếu đếm đúng trong ngày | Đọc thành tiếng dài, khó nhớ, owner đã quen hệ số đợt |

Không khuyến nghị làm hệ chính; ngày chỉ nên là hậu tố `-20261227` như hiện tại.

### Phương án 5 — THEO GIAI ĐOẠN PIPELINE (tầng 0–8 / 7 cổng cứng)

Khuôn: `LH-<TẦNG>-<LOẠI>-<SỐ>`: `LH-01-SCRIPT-26` (tầng kịch bản), `LH-03-NEO-08`, `LH-05-MP3-26`, `LH-07-VIDEO-28-N`

| Ưu | Nhược |
|---|---|
| Nhìn mã biết file đang ở cổng nào của quy trình brief→script→neo→giọng→test→QC→final | Thêm một con số dễ nhầm với số đợt; owner gọi tên phải nhớ tầng |
| Kiểm tra thiếu cổng: chưa có mã tầng QC là chưa được giao | Phải học bảng tầng; file như DIFF/RA/MA không thuộc tầng nào rõ ràng |

Khuyến nghị kèm: ghi tầng/cổng trong sổ đăng ký + checklist, không nhét vào mã gọi tên.

---

## 3. Đề xuất phụ có lợi (chọn thêm, độc lập với phương án chính)

1. **Danh sách LOẠI chuẩn hóa, đóng kín** — chỉ dùng các loại này, muốn thêm loại mới phải ghi vào sổ mã trước:
   `SCRIPT` kịch bản, `MP3` tiếng mẫu, `GIONG` giọng toàn tập/segment, `NEO` bảng neo nhân vật, `NV` nhân vật, `HINH` hình cảnh, `INSET` hình chèn, `BADGE` huy hiệu chữ, `VIDEO` video dài, `SHORT` video ngắn, `THUMB` thumbnail/ảnh bìa, `SUB` phụ đề/karaoke, `QC` kiểm tra độc lập, `RA` rà soát, `DIFF` tóm tắt thay đổi, `LOG` nhật ký gen, `MA` bảng/sổ mã, `DOC` tài liệu khác, `RULE` rule, `SETUP` gói đăng bài, `GOI` gói zip đóng sẵn, `XOA` danh sách xóa.
2. **Một dãy số đợt dùng chung** cho mọi loại (như hiện tại): đợt sửa 26 thì SCRIPT-26, MP3-26, QC-26, DIFF-26 cùng số = một cặp/một đợt. Số không bao giờ tái dùng, kể cả file đã xóa (sổ giữ dòng "đã xóa" — tombstone).
3. **Khi nào tăng số đợt:** sửa nội dung/thoại/hình/giọng làm thay đổi bản giao → số mới. Sửa lỗi chính tả trong tài liệu không đổi nội dung giao → giữ số, ghi ngày sửa trong sổ. Test chưa duyệt → hậu tố `-TEST`, duyệt rồi mới bỏ TEST ở bản chính thức (số giữ nguyên hoặc tăng tùy owner chốt một lần).
4. **Trạng thái không đổi tên file:** TEST / chờ duyệt / đã duyệt / FINAL / đã thay thế / đã xóa ghi trong **sổ đăng ký**, không sửa tên file mỗi lần đổi trạng thái (tránh gãy link Drive/GitHub/chat cũ). Ngoại lệ: `-TEST` và `-FINAL` trong tên video/MP3 giao owner để nhìn là biết.
5. **Hướng và kích thước:** `-N` ngang, `-D` dọc; kích thước ghi trong mô tả/sổ (2560×1440, 1080×1920), không nhét vào mã chính cho ngắn. Thumbnail/inset/badge cũng ghi N/D nếu có hai bản.
6. **Ngôn ngữ/kênh:** ngôn ngữ trong mã (phương án 2); kênh đích (YouTube/TikTok/Rumble) ghi trong SETUP/sổ, không nhét vào mã file gốc vì một file có thể đăng nhiều kênh.
7. **Tên file:** chỉ `A-Z 0-9 -`, không dấu tiếng Việt, không khoảng trắng, mô tả ngắn không dấu sau mã, ngày cuối `-YYYYMMDD`. Ví dụ chuẩn: `LH-VI-HINH-28-SC08-N-dau-ca-hai-mieng-an-20261227.jpg`.
8. **Đầu mỗi tài liệu ghi mã của chính nó** + bản trước + trạng thái (như LH-MA-25/31 đang làm); hình/video ghi mã trong tên file + sổ, không ghi chữ lên khung hình.
9. **Sổ đăng ký một nơi duy nhất cho mỗi tác phẩm** (kiểu LH-MA-30: mã, tên file, byte, MD5/SHA-256, trạng thái, nơi lưu Drive/GitHub) + **một sổ tổng** liệt kê tiền tố mọi tác phẩm. Cập nhật sổ ở mỗi đợt giao, không để sổ cũ hơn file.
10. **Cấp số trước khi tạo:** agent/người làm việc phải lấy số đợt tiếp theo từ sổ trước khi gen, tránh hai agent song song trùng số. Việc tách biệt chạy song song được, nhưng cấp số thì một mối.
11. **Kiểm tra tự động trước giao:** quét thư mục giao — file không mã, mã trùng, thiếu cặp SCRIPT/MP3, thiếu cảnh ngang/dọc, hình không nằm trong kịch bản → báo danh sách, chưa giao. Đây là cách chặn lặp lại vụ 304 hình lẫn hình cũ.
12. **Xóa có mã:** mọi đợt xóa có file `LH-XOA-<số>` liệt kê chính xác file + dung lượng + lý do (ngoài kịch bản / đã thay thế / trùng), owner duyệt danh sách rồi mới xóa; sổ giữ tombstone để biết mã đó đã xóa, không cấp lại.
13. **Chia phần file lớn:** `...-P01-12` đến `...-P12-12` + file ghép một chạm mang cùng mã gốc, ghi SHA-256 bản gốc trong sổ.
14. **Mã đọc thành tiếng:** giữ mã chính ≤ khoảng 4 cụm (tác phẩm–ngôn ngữ–loại–số) để owner gọi trong chat không sai; chi tiết cảnh/hướng chỉ thêm khi cần chỉ đúng file.
15. **Không đổi tên file cũ hàng loạt khi chưa cần:** file cũ giữ mã cũ, sổ ghi ánh xạ sang hệ mới; chỉ đổi tên khi file đó được sửa/giao lại. Tránh gãy link đã gửi owner/James Davis/Drive.
16. **Rule áp cho mọi dự án, không riêng Lão Hạc:** Làm Đĩ, Ali Baba, Link Link VietSub (mỗi phim/mùa một mã), Chợ Nail Việt (tài liệu/release) đều theo cùng khuôn, khác tiền tố.

---

## 4. Khuyến nghị chốt (để owner chọn nhanh)

**Chọn Phương án 2 (chuẩn mở rộng) + đề xuất phụ 1, 2, 4, 5, 7, 8, 9, 10, 11, 12**, cụ thể:

- Khuôn chính: `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ ĐỢT>[-SC<cảnh>][-N/D][-TEST/FINAL][-mô tả][-ngày]`
- Lão Hạc file cũ giữ nguyên mã LH-...; file mới thêm `-VI-` (bản Nhật `-JA-`, Anh `-EN-`).
- Siêu chi tiết segment/shot nằm trong sổ đăng ký, không làm dài tên file giao.
- Trạng thái nằm trong sổ, trừ TEST/FINAL trên video/MP3 giao.
- Trước mỗi đợt giao: quét tự động file không mã/trùng mã/thiếu cảnh; xóa phải có mã XOA + owner duyệt danh sách.

Nếu owner muốn đơn giản nhất: **Phương án 1** vẫn đủ cho Lão Hạc tiếng Việt, sau này thêm ngôn ngữ thì nâng lên phương án 2, không mất gì.

---

## 5. Bản rule soạn sẵn (owner chọn xong, chép nguyên văn vào rule)

> **Rule mã số kiểm soát (owner chốt 27/12/2026):** Toàn bộ tài liệu, hình ảnh, video, giọng, phụ đề, thumbnail, gói đăng bài đều phải có mã số kiểm soát; không file nào giao, đăng, hay lưu kho mà không có mã. Khuôn mã: `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ ĐỢT>[-SC<cảnh>][-N/D][-TEST/FINAL][-mô tả ngắn không dấu][-YYYYMMDD]`, ví dụ `LH-VI-SCRIPT-26`, `LH-VI-HINH-28-SC08-N`, `LH-VI-VIDEO-28-D-FINAL`. Tiền tố tác phẩm (LH Lão Hạc, LD Làm Đĩ, AB Ali Baba...) và loại file (SCRIPT, MP3, GIONG, NEO, NV, HINH, INSET, BADGE, VIDEO, SHORT, THUMB, SUB, QC, RA, DIFF, LOG, MA, DOC, RULE, SETUP, GOI, XOA) phải đăng ký trong sổ mã trước khi dùng; không tự chế loại mới. Số đợt dùng chung một dãy cho mọi loại trong cùng một đợt sửa (SCRIPT-26 đi với MP3-26/QC-26/DIFF-26), tăng dần, không bao giờ tái dùng kể cả file đã xóa. Số phải lấy từ sổ đăng ký trước khi tạo file để tránh trùng khi nhiều agent làm song song. Đầu mỗi tài liệu ghi mã của chính nó, bản trước và trạng thái; hình/video mang mã trong tên file, không ghi chữ lên khung hình. Trạng thái (test/chờ duyệt/đã duyệt/final/đã thay thế/đã xóa) ghi trong sổ đăng ký, không đổi tên file theo trạng thái, trừ hậu tố -TEST/-FINAL trên MP3/video giao duyệt. Tên file chỉ dùng A-Z, 0-9 và dấu gạch ngang, không dấu tiếng Việt, không khoảng trắng. Mỗi tác phẩm có một sổ đăng ký mã (mã, tên file, dung lượng, MD5/SHA-256, trạng thái, nơi lưu Drive/GitHub) cập nhật ở mỗi đợt giao. Trước khi giao phải quét kiểm: file không mã, mã trùng, thiếu cặp kịch bản–tiếng, thiếu hình cảnh ngang/dọc, hình không nằm trong kịch bản — có lỗi thì sửa xong mới giao. Xóa file phải có danh sách mang mã XOA liệt kê chính xác từng file, dung lượng và lý do, owner duyệt rồi mới xóa; sổ giữ lại dòng đã xóa. File cũ trước rule này giữ nguyên mã cũ, sổ ghi ánh xạ sang hệ mới, chỉ đổi tên khi file được sửa/giao lại.

---

## 6. Owner chọn

- **A.** Phương án 2 + khuyến nghị mục 4 (chuẩn mở rộng, file mới thêm -VI/-JA/-EN)
- **B.** Phương án 1 gọn (giữ LH-LOẠI-SỐ như hiện tại, bổ sung cảnh/hướng)
- **C.** Phương án 3 siêu chi tiết cả tên file segment/shot
- **D.** Phương án 4 theo ngày / Phương án 5 theo tầng pipeline
- **E.** Trộn khác — owner nói rõ giữ/bỏ mục nào trong 16 đề xuất phụ

**Owner đã chọn A (PA2 + khuyến nghị mục 4) ngày 27/12/2026 22:42.** Ghi rule vào đúng chỗ (rule dự án + sổ mã + tài liệu liên quan), cập nhật LH-MA-25/30, push Drive + GitHub, merge và báo check.
