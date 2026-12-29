# Image QA Log — `SC-03` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-03` Cái quần trắng — audit **outfit** theo từng bối cảnh
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` Take `SC-03` (34 take, owner đã duyệt sau rà tuổi v2 `KF01d`/`KF02a`/`KF04a`/`KF04c`/`KF05a`) + `subframes/SC02-05.md` mục `SC-03` + `assets/anchors/README.md` + `rules/image-producer.md`
- **Thư mục take:** `images/sc03-20261229/` (34 take khôi phục từ `e3867792` — sparse checkout thiếu file trên đĩa)
- **Bối cảnh reviewer:** Phiên độc lập audit outfit — không phải producer đã gen lô gốc; chỉ chấm trục trang phục/đạo cụ đeo-mặc theo `Inline State` từng frame, các trục khác giữ nguyên trạng owner đã duyệt
- **Kết luận lô:** **`REVISE 1 FRAME` → đã gen lại, chờ owner duyệt v2** · Trước sửa: `PASS: 15` · `Minor: 18` · `Major: 1` · `Critical: 0` · Sau sửa (`KF05h-v2`): `PASS: 15` · `Minor: 19` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có (chỉ `KF05h-v2`; 33 take còn lại owner đã duyệt)

> **Quy tắc chốt:** Mọi `Critical` / `Major` đều **chặn** chưa cho vào `timeline.json`. Lỗi `Minor` ghi nhận trung thực, giữ nguyên không gen lại. Khóa bối cảnh SC-03: Huyền 16t tóc đen dài thẳng, mặt mộc, **áo dài trắng + quần trắng lần đầu** + guốc mộc + cặp sách; cha ~50t vét thẳng tối, sơ mi trắng, cà vạt; mẹ áo tối nâu sẫm khăn vấn; phố tân thời quần trắng + giày cao gót (riêng `KF05h` áo dài lụa **xanh ngọc nhạt**); phố cũ quần thâm áo nâu sẫm nón lá guốc mộc; hiện đại quần trắng + áo sơ mi trắng.

## 1. Bảng chấm từng frame

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `SC03-KF01a` | `MASTER_KF` | `SC03-KF01a.png` | PASS | — | — | Huyền áo dài trắng + quần trắng rõ dưới nắng, guốc mộc, ôm cặp, tóc thẳng; cha vét tối đọc báo | Owner đã duyệt |
| 2 | `SC03-KF01c` | `EDIT_FROM_KF` | `SC03-KF01c.png` | Minor | DEF-2 | ACCEPT_MINOR | Cha vét thẳng + sơ mi trắng đạt; tà trắng FG mờ che nửa khung, quần không đọc được | Owner đã duyệt |
| 3 | `SC03-KF01d` | `NEW_IMG` | `SC03-KF01d-v2.png` | Minor | — | ACCEPT_MINOR | Outfit Huyền trắng/trắng + cha vét đạt; lệch ngoài outfit: brief tĩnh vật không người nhưng có Huyền + cha, lặp bố cục `KF01a` | Owner đã duyệt |
| 4 | `SC03-KF01f` | `EDIT_FROM_KF` | `SC03-KF01f.png` | PASS | — | — | Cận tà áo dài trắng + quần trắng mới + guốc mộc đúng điểm châm ngòi | Owner đã duyệt |
| 5 | `SC03-KF01g` | `NEW_IMG` | `SC03-KF01g.png` | PASS | — | — | Cha vét thẳng 3 mảnh tối, cổ áo trắng cứng, cà vạt, báo giấy | Owner đã duyệt |
| 6 | `SC03-KF02a` | `MASTER_KF` | `SC03-KF02a-v2.png` | PASS | — | — | Huyền áo dài trắng + quần trắng, guốc mộc, siết cặp, tóc thẳng; vai cha vét FG | Owner đã duyệt |
| 7 | `SC03-KF02c` | `EDIT_FROM_KF` | `SC03-KF02c.png` | PASS | — | — | Lưng Huyền áo trắng tóc thẳng; cha vét thẳng đứng sau bàn | Owner đã duyệt |
| 8 | `SC03-KF03a` | `MASTER_KF` | `SC03-KF03a.png` | PASS | — | — | Macro tà áo dài trắng trên quần trắng sạch kín, guốc mộc, cặp da | Owner đã duyệt |
| 9 | `SC03-KF03b` | `NEW_IMG` | `SC03-KF03b.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng lưng FG + cha vét đạt; quần khuất ngoài crop, cặp đeo vai | Owner đã duyệt |
| 10 | `SC03-KF03c` | `NEW_IMG` | `SC03-KF03c.png` | Minor | DEF-2 | ACCEPT_MINOR | Mẹ áo nâu sẫm tối đạt tông; khăn vấn đen thay búi thấp trong brief, tà áo hơi dài | Owner đã duyệt |
| 11 | `SC03-KF03d` | `EDIT_FROM_KF` | `SC03-KF03d.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng, mặt mộc, ôm cặp đạt; quần trắng không thấy trong khung | Owner đã duyệt |
| 12 | `SC03-KF04a` | `MASTER_KF` | `SC03-KF04a-v2.png` | PASS | — | — | Ba góc: Huyền trắng/trắng guốc mộc, cha vét thẳng, mẹ áo tối khăn vấn | Owner đã duyệt |
| 13 | `SC03-KF04c` | `EDIT_FROM_KF` | `SC03-KF04c-v2.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng + quần trắng đạt; giày đen bệt thay guốc mộc; mẹ áo dài tối hậu cảnh | Owner đã duyệt |
| 14 | `SC03-KF05a` | `MASTER_KF` | `SC03-KF05a-v2.png` | Minor | DEF-2 | ACCEPT_MINOR | Vế cũ quần thâm + áo dài nâu sẫm + nón lá đạt; vế tân thời quần trắng + gót đạt; răng đen/son nhẹ không đọc được ở xa | Owner đã duyệt |
| 15 | `SC03-KF05b` | `EDIT_FROM_KF` | `SC03-KF05b.png` | Minor | DEF-2 | ACCEPT_MINOR | Đàn ông âu phục/áo tối + mũ/nón đạt; thiếu nữ tân thời trắng + gót, quần trắng lẫn vào tà áo | Owner đã duyệt |
| 16 | `SC03-KF05c` | `NEW_IMG` | `SC03-KF05c.png` | PASS | — | — | Hai cặp chân: quần thâm guốc mộc cạnh quần trắng giày cao gót đen | Owner đã duyệt |
| 17 | `SC03-KF05g` | `NEW_IMG` | `SC03-KF05g.png` | PASS | — | — | Nửa phố cũ: áo dài tối kín, quần thâm, nón lá, sát tường rêu | Owner đã duyệt |
| 18 | `SC03-KF05h` | `EDIT_FROM_KF` | `SC03-KF05h.png` → `SC03-KF05h-v2.png` | **Major** → Minor | DEF-2 | REGEN_PACKET | Bản gốc: áo dài **trắng** + quần trắng — sai khóa áo dài lụa **xanh ngọc nhạt**, đọc thành Huyền học trò trắng, mất phân biệt tân thời. v2: xanh ngọc rõ, quần trắng, dù giấy, gót đen (xanh hơi tươi hơn "nhạt") | **Đã gen lại v2 — chờ owner duyệt** |
| 19 | `SC03-KF05j` | `NEW_IMG` | `SC03-KF05j.png` | Minor | DEF-2 | ACCEPT_MINOR | Hàng xóm khăn mỏ quạ/vấn + nón lá FG đạt; áo đen-xanh sẫm trong bóng hiên, sẫm hơn nâu khóa | Owner đã duyệt |
| 20 | `SC03-KF05l` | `EDIT_FROM_KF` | `SC03-KF05l.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo tối + nón lá sau song cổng đạt; nhiều hàng xóm hơn brief 1 người | Owner đã duyệt |
| 21 | `SC03-KF06a` | `MASTER_KF` | `SC03-KF06a.png` | PASS | — | — | Huyền áo dài trắng + quần trắng + guốc qua song cổng; hàng xóm áo nâu tối + nón lá | Owner đã duyệt |
| 22 | `SC03-KF06c` | `NEW_IMG` | `SC03-KF06c.png` | Minor | DEF-2 | ACCEPT_MINOR | Hiện đại quần trắng đạt ý; áo lẫn phông trắng/sơ mi hồng/sơ mi xanh nhạt, không thuần sơ mi trắng khóa | Owner đã duyệt |
| 23 | `SC03-KF06e` | `EDIT_FROM_KF` | `SC03-KF06e.png` | Minor | DEF-2 | ACCEPT_MINOR | Dòng người hiện đại quần trắng mờ xa đạt; áo trên đa dạng như `KF06c` | Owner đã duyệt |
| 24 | `SC03-KF06f` | `NEW_IMG` | `SC03-KF06f.png` | PASS | — | — | Điện thoại hiện đại, 0 chữ; chân dung trong máy áo trắng, không outfit ngoài | Owner đã duyệt |
| 25 | `SC03-KF06g` | `EDIT_FROM_KF` | `SC03-KF06g.png` | PASS | — | — | Như `KF06f`, bong bóng trừu tượng không chữ | Owner đã duyệt |
| 26 | `SC03-KF07a` | `MASTER_KF` | `SC03-KF07a.png` | PASS | — | — | Điện thoại sáng xanh, 0 chữ/logo, không outfit ngoài | Owner đã duyệt |
| 27 | `SC03-KF07c` | `NEW_IMG` | `SC03-KF07c.png` | Minor | — | ACCEPT_MINOR | Hiên gạch 1930 đạt; lệch ngoài outfit: brief không người nhưng còn tay + điện thoại mép trái | Owner đã duyệt |
| 28 | `SC03-KF07d` | `EDIT_FROM_KF` | `SC03-KF07d.png` | PASS | — | — | Huyền trắng/trắng guốc mộc qua phòng khách; cha vét cầm báo quay đi | Owner đã duyệt |
| 29 | `SC03-KF07f` | `NEW_IMG` | `SC03-KF07f.png` | Minor | DEF-2 | ACCEPT_MINOR | Huyền trắng/trắng đạt; họ hàng áo tối nâu-đen quay lưng xa, sẫm hơn nâu sẫm khóa; cặp đeo vai + sách | Owner đã duyệt |
| 30 | `SC03-KF07h` | `EDIT_FROM_KF` | `SC03-KF07h.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng cổ cao, tóc thẳng đạt; môi hơi có son so với mặt mộc, quần ngoài khung | Owner đã duyệt |
| 31 | `SC03-KF07i` | `NEW_IMG` | `SC03-KF07i.png` | Minor | — | ACCEPT_MINOR | Outfit Huyền trắng/trắng đạt; lệch ngoài outfit: brief không người nhưng có Huyền đi sân | Owner đã duyệt |
| 32 | `SC03-KF07k` | `NEW_IMG` | `SC03-KF07k.png` | PASS | — | — | Áo dài trắng gấp phẳng + đôi giày cao gót đen đồng màu; thừa đôi guốc mờ hậu cảnh (không tính lỗi outfit) | Owner đã duyệt |
| 33 | `SC03-KF07l` | `EDIT_FROM_KF` | `SC03-KF07l.png` | Minor | DEF-6 | ACCEPT_MINOR | Đôi gót đen đồng màu đạt; thiếu áo trắng gấp, thừa 1 guốc, tà trắng mép khung | Owner đã duyệt |
| 34 | `SC03-KF08a` | `MASTER_KF` | `SC03-KF08a.png` | PASS | — | — | Lưng Huyền áo dài trắng + quần trắng + guốc mộc bước qua cổng ra nắng | Owner đã duyệt |

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

### `SC03-KF05h` (`v1` → `v2`)
- **Mã lỗi & tuyến sửa:** `DEF-2` (sai màu trang phục khóa) · **`REGEN_PACKET`**
- **Kiểm tra ref đính kèm:** Không đính ảnh lỗi `KF05h` v1. Đính 2 ref: style ref BP-06 ban ngày (`style-ref-golden-hanoi-courtyard-daylight.jpg`, chỉ lấy nét cọ/da matte/bảng màu) + master `SC03-KF05a-v2.png` (chỉ lấy bối cảnh phố/ray tàu điện, cấm copy mặt và áo trắng). Không đính `ref-02` Huyền vì nhân vật là thiếu nữ tân thời plain, không phải Huyền — chỉ khóa tuổi 16, tóc đen dài thẳng, mặt plain không lấn Huyền trong prompt.
- **`KEEP` *(Intent-Lock từ `06` / `subframes/`)*:**
  - `Subtext / Ai nắm quyền:` Tự tin bước ra nắng mới là cái "tội" chướng mắt nhất với người giữ nề cũ; thiếu nữ tân thời plain nắm khung, phố cũ lùi bóng.
  - `Withhold / Eyeline:` Nhìn thẳng phía trước, không liếc rìa phố, không nhìn máy; 0 biển hiệu đọc được.
  - `Trang phục / Trạng thái cơ thể:` Quần trắng, dù giấy/vải cổ, giày cao gót đen, tóc đen dài thẳng, son nhẹ, bước giữa nhịp có chuyển trọng lượng.
  - `Nhịp kề cạnh:` Sau `KF05g` nửa phố cũ quần thâm nón lá, trước `KF05j` hàng xóm phán xét — vế "nửa phố mới" phải tách màu khỏi Huyền học trò trắng.
  - `Anti-Stage 7 trụ:` Góc trung thấp chéo từ vỉa hè đối diện; FG mép hiên tối che trái; MG thiếu nữ che dù trong vệt nắng; BG phố cổ + ray + tàu điện xa; eye path viền dù → tà áo → gót đen → phố nắng; dù + vệt nắng thành chóp sáng; nắng vàng bao nhân vật, FG tối sâu.
- **`CHANGE` *(đúng lỗi cần sửa)*:** Áo dài trắng → **áo dài lụa xanh ngọc nhạt**, tint xanh đọc rõ dưới nắng, phân biệt tức thì với quần trắng. Không đổi bối cảnh/pose/đạo cụ.
- **Chấm lại `v2` (Dual-Axis Regression Gate):** `SC03-KF05h-v2.png` (`1920×1080`, tầng phụ `EDIT_FROM_KF`)
  - `Fix Check`: Đạt — áo xanh ngọc rõ, quần trắng, dù giấy, gót đen, tóc thẳng; Minor: xanh hơi tươi/mint hơn "nhạt", mặt nghiêng nhỏ plain.
  - `Director-Intent Regression Check (6 trục)`: Đạt — subtext/quyền, eyeline thẳng, withhold biển hiệu, trang phục, nhịp kề `KF05g→KF05j`, anti-stage FG/MG/BG đều giữ; không trôi thành Huyền (không cặp sách, không áo trắng học trò).

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` | Đã sửa tại |
| :--- | :--- | :--- |
| `SC03-KF05h` | Trụ Light split ghi "tà áo trắng" mâu thuẫn `Inline State` áo dài lụa xanh ngọc nhạt (khóa màu mới `891055fc`); audit lấy `Inline State` làm chuẩn, không sửa `06`/`subframes` trong đợt này | Chưa sửa — báo owner/visual-director |
| `SC03-KF01d`, `SC03-KF07c`, `SC03-KF07i` | Brief không nhân vật nhưng take có người/tay-điện thoại; outfit trong khung đều đúng khóa và owner đã duyệt nên không gen lại trong audit outfit | Ghi nhận Minor, giữ nguyên |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** 33 take giữ nguyên đã owner duyệt trước đó; `SC03-KF05h-v2.png` chưa duyệt — chờ owner duyệt mắt. Chưa sửa `06_COMIC_PAGE_DIRECTION.md`, chưa commit/push/upload.
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `SC03-KF05h.png` v1 (Major DEF-2) nếu owner duyệt v2; các bản cũ ngoài take (`KF01d.png`, `KF02a.png`, `KF04a.png`, `KF04c.png`, `KF05a.png`, `KF07l-v2.png`) giữ nguyên trên đĩa, không dùng.
