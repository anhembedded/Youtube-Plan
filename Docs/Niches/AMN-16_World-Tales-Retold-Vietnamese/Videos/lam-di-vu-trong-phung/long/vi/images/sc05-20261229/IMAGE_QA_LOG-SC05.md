# Image QA Log — `SC-05` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-05` Lá thư trong hộp lược
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` mục `SC-05` + `subframes/SC02-05.md` mục `SC-05` + `assets/anchors/README.md` + `rules/image-producer.md`
- **Thư mục take:** `images/sc05-20261229/`
- **Bối cảnh reviewer:** Lượt QA rà soát riêng sau khi gen xong toàn bộ lô, mở xem từng hình (contact sheet 3 tấm + master riêng) đối chiếu brief; không tự chấm PASS cho lô khi chưa rà.
- **Kết luận lô:** **`APPROVE BATCH`** · `PASS: 18` · `Minor: 19` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có (đã gồm QA độc lập 3 frame gen lại mắt Lưu, §6; `KF03a-v4` QA độc lập Minor, hết chặn timeline, §8)

> Lỗi Minor giữ nguyên không gen lại trừ khi chủ kênh chỉ đạo. Major/Critical chặn timeline — đợt này 0 sau gen lại.

## 1. Quy mô và bối cảnh trang phục

- `65` nhịp = `7` `MASTER_KF` + `15` `NEW_IMG` + `15` `EDIT_FROM_KF` = `37` hình gen; `23` `VIDKIT_REFRAME` + `5` `HOLD` không gen.
- `KF01–KF06` (trưa tỏ tình, nối liền `SC04-KF06d`): Huyền áo cánh lụa **vàng ngà kín cổ tay dài** + quần lụa **đen**, tóc kẹp nửa, son rất nhẹ — đạt xuyên suốt, không copy áo dài anchor.
- `KF07a/b` (montage nhiều ngày sau): Huyền áo cánh lụa **xám tro nhạt kín cổ** + quần lụa đen — đạt, giảm sắc đúng brief; `KF07c` tĩnh vật 0 người.
- Lưu xuyên suốt áo dài **the đen sờn** plain (quần trắng khi lộ dáng), ôm sách/toán pháp; Minor hệ thống cận mặt bảnh hơn plain một nấc.
- Mặt Huyền cận (`KF02c/03a-v2/03d/04a-v2/04d/05c/05i/07b`) đúng ref-08 render 18–19t, oval dài hàm thuôn mắt hạnh đuôi sắc, không gồng thái độ; mắt khô tới `KF03d`, ướt tiết chế `KF04–05` đúng ngoại lệ script, giọt lệ mảnh `KF05i` (T080).
- Thư/sách/vở trắng trơn hoặc hình học trừu tượng, 0 chữ/số đọc được. Anti-Stage đạt: OTS/occlusion/cửa/hành lang chia khung; ngoại lệ đối xứng tĩnh vật `KF06m-v2` đúng brief.

## 2. Bảng chấm từng frame (bản take mới nhất)

| Frame | File | Mức | Ghi chú |
|---|---|---|---|
| SC05-KF01a | SC05-KF01a.png | PASS | Bàn tra khảo trưa, thư giữa bàn, vàng ngà+đen / the đen |
| SC05-KF01b | SC05-KF01b.png | Minor | Hành lang đọc như hiên sân ngoài trời; giữ |
| SC05-KF01d | SC05-KF01d.png | PASS | Macro tay đặt thư trắng trơn cạnh toán pháp |
| SC05-KF01f | SC05-KF01f.png | Minor | Lưu bảnh hơn plain một nấc; giữ |
| SC05-KF02a | SC05-KF02a.png | Minor | Thư cầm trên tay thay vì nằm FG trên bàn; giữ |
| SC05-KF02b | SC05-KF02b.png | Minor | Lưu bảnh nhẹ cận mặt; giữ |
| SC05-KF02c | SC05-KF02c.png | Minor | Huyền mềm/buồn hơn kiêu kỳ, dáng như đứng; giữ |
| SC05-KF02e | SC05-KF02e.png | PASS | Nghiêng người dồn hỏi, Lưu lùi bóng |
| SC05-KF03a | SC05-KF03a-v4.png | Minor | QA độc lập §8: mắt Lưu tự nhiên hết đỏ gớm, ngẩng nghẹn nhìn thẳng Huyền qua bàn, Huyền khựng tắt mỉa mắt khô — đảo chiều khôi phục, hết chặn timeline; còn Lưu FG mặt lớn/nét hơn vai mờ brief + bảnh hơn plain, tà áo Huyền xẻ lộ eo nhẹ; giữ |
| SC05-KF03c | SC05-KF03c-v2.png | Minor | QA độc lập: mắt đỏ gớm hết, lòng trắng tự nhiên, OTS vai Huyền, Lưu thẳng lưng nhìn Huyền, the đen sờn; còn Lưu bảnh/trẻ hơn plain một nấc (hệ thống) và cảm xúc lạnh hơn đau chân thành, gần như không còn viền mi hồng/lệ; giữ |
| SC05-KF03d | SC05-KF03d.png | PASS | Ngỡ ngàng mắt khô đúng tuổi ref-08 |
| SC05-KF03f | SC05-KF03f.png | PASS | Tĩnh vật thư trắng trơn + toán pháp, 0 chữ |
| SC05-KF03h | SC05-KF03h-v2.png | Minor | QA độc lập: mắt đỏ gớm hết, lệ kìm nén long lanh nhẹ không rơi, nhìn chếch qua vai đối diện, the đen; còn Lưu bảnh hơn plain và biểu cảm dịu/mơ hơn đỉnh nén vai run của brief; giữ |
| SC05-KF04a | SC05-KF04a-v2.png | Minor | Gen lại đúng tay dài/siết mép bàn; còn vật nhỏ trong tay, giữ |
| SC05-KF04c | SC05-KF04c.png | Minor | Thư FG rất to, hai người rõ hơn mờ brief; giữ |
| SC05-KF04d | SC05-KF04d.png | PASS | Mắt ướt tiết chế không trào |
| SC05-KF05a | SC05-KF05a.png | PASS | Lưu gục giấu mặt, Huyền bất động, nắng vô tâm |
| SC05-KF05c | SC05-KF05c.png | PASS | Cúi nhìn tay mình, Lưu mờ gục nền |
| SC05-KF05e | SC05-KF05e.png | PASS | Cửa sổ tán cây nắng gắt counterpoint, 0 người |
| SC05-KF05g | SC05-KF05g.png | PASS | Lùi rộng phòng học, hai bóng nhỏ nửa tối |
| SC05-KF05i | SC05-KF05i.png | PASS | Giọt lệ mảnh kín đáo T080, nét thanh tú |
| SC05-KF05j | SC05-KF05j.png | Minor | Tay Lưu gân/già hơn tuổi; hai tay không chạm đúng brief, giữ |
| SC05-KF05l | SC05-KF05l.png | Minor | Thiếu niên ngoài cổng rõ hơn bóng mờ ký ức; giữ |
| SC05-KF06a | SC05-KF06a.png | Minor | Hành lang đọc như hiên/ngõ ngoài; thế đứng/dừng không quay đúng, giữ |
| SC05-KF06b | SC05-KF06b.png | Minor | Cùng hệ hành lang hiên ngoài; giữ |
| SC05-KF06d | SC05-KF06d.png | Minor | Cùng hệ hành lang hiên ngoài, dáng xa đúng; giữ |
| SC05-KF06e | SC05-KF06e.png | Minor | Cùng hệ hành lang hiên ngoài, lưng chờ đúng; giữ |
| SC05-KF06g | SC05-KF06g.png | Minor | Hướng lên/xuống cầu thang mơ hồ; giữ |
| SC05-KF06i | SC05-KF06i.png | PASS | Toán pháp mở hình học trừu tượng, 0 chữ/số |
| SC05-KF06l | SC05-KF06l.png | PASS | Tông hổ phách trầm, ghế trống |
| SC05-KF06m | SC05-KF06m-v2.png | Minor | Gen lại bỏ tượng người bản gốc Major; ghế lệch trục nhẹ, giữ |
| SC05-KF06o | SC05-KF06o.png | PASS | Vở xếp thẳng, bút ngay ngắn |
| SC05-KF06q | SC05-KF06q.png | PASS | Hình học lệch cạnh thư trắng, 0 chữ/số |
| SC05-KF06s | SC05-KF06s.png | PASS | Bóng song cửa trên ghế trống |
| SC05-KF07a | SC05-KF07a.png | PASS | Montage tránh mặt, Huyền xám tro nhạt+đen, Lưu the đen ôm sách |
| SC05-KF07b | SC05-KF07b.png | Minor | Bạn ngoài cổng rất nhỏ, Huyền chống má thay lắc đầu rõ; xám tro đúng, giữ |
| SC05-KF07c | SC05-KF07c.png | PASS | Hành lang trống chiều phai lạnh, 0 người |

## 3. Intent-Lock Diff (3 frame gen lại)

- `KF03a-v2` — KEEP: trưa phòng học, vàng ngà+đen/the đen, thư trên bàn, Lưu mắt đỏ nhìn thẳng · CHANGE (DEF-7 biểu cảm): bỏ nụ cười/ánh mắt lệch của bản gốc → Huyền sững, mỉa mai tắt, mắt khô.
- `KF04a-v2` — KEEP: cận mắt ướt tiết chế, thư FG, nắng cửa sổ · CHANGE (DEF-2 trang phục + hành động): tay áo ngắn → tay dài tới cổ tay, tay siết rõ mép bàn.
- `KF06m-v2` — KEEP: đối xứng tĩnh vật có chủ ý, bàn dài + 2 ghế trống + toán pháp mở, ngược sáng cửa sổ · CHANGE (DEF-6 thừa vật): bỏ tượng người giữa cửa sổ bản gốc (Major) → cửa sổ chỉ tán cây/nắng, 0 người.
- Cả 3 lượt gen lại rebuild từ brief + anchor/style ref, không đính ảnh lỗi làm ref bố cục (REGEN_PACKET).

## 4. Minor hệ thống (ghi nhận, không gen lại)

- Hành lang `KF01b/06a/06b/06d/06e` đọc như hiên/ngõ ngoài trời nhiều cây nắng hơn hành lang trong nhà.
- Cận mặt Lưu bảnh hơn `plain` một nấc (`KF01f/02b/03c/03h`); tay Lưu `KF05j` gân/già hơn tuổi.
- Áo cánh vàng ngà vài frame đọc gần áo dài ngắn do tà/xẻ (`KF01a/02e/05a`) nhưng vẫn áo cánh + quần đen, không phải áo dài trắng anchor.

## 5. Audit mắt đỏ Lưu (`2026-12-29`, owner chỉ) — gen lại 3 Major

- **Kết quả audit:** Major `3` (`KF03a` take v2 · `KF03c` · `KF03h`) · Minor `8` (giữ nguyên, không gen lại theo quy tắc owner). Ba Major trên là các frame mắt đỏ quá/gớm; các chấm PASS/Minor cũ ở §2 cho 3 frame này bị thay bởi trạng thái chờ QA độc lập của bản mới.
- **Intent-Lock (cả 3):** KEEP ý đồ/outfit/bố cục từng mã trong `subframes/SC02-05.md` mục `SC-05` (vàng ngà kín cổ + quần đen, the đen sờn, trưa phòng học, thư trắng trơn), mặt Huyền ref-08 (~18–19t) + Lưu anchor `board-luu.png` plain · CHANGE mắt Lưu tự nhiên: lòng trắng trắng sạch, chỉ viền mi dưới hồng rất nhẹ, lệ kìm nén long lanh không rơi, tròng thẳng, biểu cảm nhẹ không gào/méo/gớm; Huyền mắt khô giữ nguyên.
- **Cách gen:** rebuild fresh từ brief + style ref daylight + anchor (REGEN_PACKET) — không đính ảnh fail làm refer, không vá/inpaint. `KF03a-v3` master `2048×1152`; `KF03c-v2`/`KF03h-v2` phụ `1920×1080`. Lượt thử đầu của `KF03a` bị loại nội bộ (gáy sách có chữ đọc được + mắt Lưu bị profile che) và đã gen lại trong cùng đợt; file loại không giữ trên đĩa.
- **Trạng thái:** **chưa QA độc lập, chưa owner duyệt** — producer tự xem chỉ để loại lỗi thô, không tự chấm PASS. Chưa commit/push/canonical hoá.

## 6. QA độc lập 3 frame gen lại mắt Lưu (`2026-12-29`)

- **Cách rà:** đối chiếu cặp cũ/mới từng frame + crop mặt, brief `subframes/SC02-05.md` mục `SC-05`, Intent-Lock §5, mặt Huyền ref-08 + Lưu plain. **Fix Check: 3/3 hết mắt đỏ quá/gớm** — lòng trắng trắng sạch, tròng thẳng, không gào/méo mặt; `KF03h-v2` còn lệ kìm nén long lanh nhẹ đúng ý.
- **Regression:** Minor `2` (`KF03c-v2`, `KF03h-v2` — giữ nguyên) · **Major `1`: `KF03a-v3`** — trôi ý đồ gốc: brief là cận Huyền khựng tắt mỉa, FG vai Lưu mờ, Lưu ngẩng mắt đỏ nghẹn nhìn thẳng Huyền (cú đảo chiều quyền lực); bản mới thành hai người ngồi cạnh cùng hướng camera, Lưu bảnh trẻ mỉm cười bình thản, Huyền kẻ mắt đậm — không còn nghẹn ngào/đảo chiều. Theo `rules/image-qa.md` trôi ý đồ = Major, chặn timeline. **Chưa gen lại** (chờ chỉ đạo); bản `-v2` cũ cũng Major mắt đỏ nên mã này hiện chưa có take dùng được.
- **Trạng thái:** QA độc lập xong, **chờ chủ kênh duyệt cuối + quyết gen lại `KF03a`** — chưa phải owner duyệt, chưa commit/push/canonical hoá.

## 7. Gen lại `KF03a-v4` sau QA Major trôi ý đồ (`2026-12-29`) — chờ QA độc lập

- **Lý do:** `KF03a-v3` QA độc lập Major (§6): mắt hết đỏ nhưng trôi ý đồ — chân dung đôi cùng hướng camera, Lưu mỉm cười bình thản mất nghẹn ngào/đảo chiều, Huyền kẻ mắt đậm.
- **Intent-Lock:** KEEP đúng brief `subframes/SC02-05.md` `SC05-KF03a`: cận Huyền khựng tắt mỉa (mắt khô), FG vai Lưu + gáy sách toán pháp mờ, Lưu ngẩng mắt nghẹn nhìn thẳng Huyền qua bàn — cú đảo chiều quyền lực; Huyền áo cánh lụa vàng ngà kín cổ + quần lụa đen, tóc kẹp nửa, mặt ref-08 render 18–19t; Lưu áo the đen sờn plain (`board-luu.png`); thư trắng trơn trên bàn; trưa phòng học nắng ấm. CHANGE: mắt Lưu tự nhiên lòng trắng trắng sạch, chỉ viền mi dưới hồng rất nhẹ, lệ kìm nén không rơi, không mỉm cười bình thản/bảnh; Huyền không kẻ mắt đậm (mắt mộc, son rất nhẹ); không chân dung đôi cùng hướng camera — hai người đối diện qua bàn, ánh mắt gặp nhau, không ai nhìn camera.
- **Cách gen:** rebuild fresh từ brief + ref-08 + `board-luu.png` + style ref daylight (BP-06) — không đính ảnh fail (`-v3`) làm refer, không vá/inpaint. Master `SC05-KF03a-v4.png` `2048×1152`. Lượt thử đầu trong đợt bị producer loại nội bộ (Huyền kẻ mắt wing đậm + Lưu profile nghiêm/bảnh, mắt nghẹn không đọc được) và gen lại fresh; file loại không giữ trên đĩa.
- **Trạng thái:** **chưa QA độc lập, chưa owner duyệt** — producer tự xem chỉ để loại lỗi thô, không tự chấm PASS. Mã `KF03a` vẫn chặn timeline cho tới khi QA độc lập đạt. Chưa commit/push/canonical hoá. Hàng take `06_COMIC_PAGE_DIRECTION.md` mục SC-05 đã trỏ sang `-v4`.

## 8. QA độc lập `KF03a-v4` (`2026-12-29`) — Minor, hết chặn timeline

- **Cách rà:** xem ảnh thật `2048×1152` + crop cận mặt hai người, đối chiếu brief `subframes/SC02-05.md` `SC05-KF03a` (CU cận Huyền khựng tắt mỉa, FG gáy sách + vai Lưu mờ, Lưu ngẩng nghẹn nhìn thẳng — đảo chiều quyền lực), Intent-Lock §7, mặt Huyền ref-08, outfit vàng ngà kín cổ + quần đen / the đen.
- **Fix Check mắt Lưu: ĐẠT.** Lòng trắng trắng sạch, chỉ viền mi dưới hồng rất nhẹ, lệ kìm nén long lanh không rơi, tròng hướng thẳng sang Huyền, mày cau miệng khẽ hé nghẹn — không đỏ gớm, không gào/méo, không mỉm cười bình thản như `-v3`.
- **Ý đồ/đảo chiều: ĐẠT.** Hai người đối diện qua bàn, ánh mắt gặp nhau không ai nhìn camera (hết chân dung đôi `-v3`); Lưu ngẩng mặt nghẹn ngào, Huyền khựng sững môi khẽ hé, nụ mỉa tắt, mắt khô, không kẻ mắt đậm, son rất nhẹ — quyền lực đảo chiều đọc được. Thư trắng trơn + sách toán pháp trên bàn, 0 chữ đọc được; trưa phòng học nắng ấm.
- **Outfit/mặt: ĐẠT.** Huyền áo cánh lụa vàng ngà kín cổ tay dài + quần lụa đen (lộ mép dưới phải), tóc kẹp nửa, mặt đúng họ ref-08 render ~18–19t oval dài mắt hạnh, không gồng thái độ; Lưu áo the đen sờn.
- **Minor còn lại (giữ, không gen lại trừ owner chỉ):** (1) trọng lượng khung lệch brief — Lưu FG không chỉ vai mờ mà cả mặt profile lớn, nét, chiếm ~40% khung và lớn hơn mặt Huyền, nên cận Huyền bị chia sẻ thành cận đôi đối diện (vẫn đúng đảo chiều, không trôi ý đồ); gáy sách nằm MG trên bàn thay vì FG mờ. (2) Lưu bảnh/trẻ hơn plain một nấc (hệ thống SC-05). (3) Tà áo Huyền xẻ lộ một vệt eo nhỏ ở mép phải, đọc gần áo dài ngắn (hệ thống đã ghi §4).
- **Kết luận: Minor** — không Major/Critical, mã `KF03a` hết chặn timeline. Lô SC-05: PASS `18` · Minor `19` · Major `0`. **Chờ owner duyệt cuối, chưa phải owner duyệt.** Chưa commit/push/canonical hoá.

## 9. Audit mặt Huyền SC05+SC06 so ref-08 (`2026-12-29`, owner chỉ `KF01a`+`KF02e`)

- **SC05 (37 take, xem ảnh thật + crop):** PASS `3` · Minor giữ `6` · Major `6` · N/A `22`. Major: `KF01a` (owner chỉ, mặt nhỏ mềm/generic), `KF02c` (cận tròn/mềm), `KF02e` (owner chỉ, bắt buộc), `KF04d` (má đầy hàm mềm), `KF05a` (master generic), `KF05c` (cận cúi mềm, môi mỏng).
- **Gen lại Intent-Lock 6/6:** KEEP ý đồ subframe/outfit vàng ngà+đen/má tự nhiên/mắt tự nhiên/anti-stage; CHANGE mặt đúng ref-08 (oval dài, hàm thon sắc, mắt hạnh góc ngoài sắc, mày rõ, môi đầy; mềm yếu thách thức là nét mặt). Refer ref-08 + master tương ứng, không dùng ảnh fail làm refer mặt. File: `KF01a-v2`/`KF05a-v3` master `2048×1152`, còn lại `1920×1080`; `KF05a-v2` mặt đạt nhưng có vệt thư pháp tranh tường nên ngoài timeline.
- **QA độc lập:** PASS `1` (`KF05c-v2`) · Minor `5` · Major `0` · Critical `0`. Minor hệ thống: son/wing `KF01a-v2/KF02c-v2/KF02e-v2` rõ hơn một nấc, tà áo đọc gần áo dài ngắn, `KF02c-v2` dịu hơn kiêu kỳ, `KF02e-v2` chưa nghiêng dồn, `KF04d-v2` lệ mảnh. Giữ Minor. **Chờ owner duyệt, chưa phải owner duyệt.** Không commit/push.
