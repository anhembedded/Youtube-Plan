# Image QA Log — `SC-06` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-06` Càng tránh càng đuổi
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` mục `SC-06` + `subframes/SC06-09.md` mục `SC-06` + `assets/anchors/README.md` + `rules/image-producer.md` + skill `image_producer`
- **Thư mục take:** `images/sc06-20261229/`
- **Bối cảnh reviewer:** Lượt QA rà soát riêng sau khi gen xong toàn bộ lô, mở xem contact sheet 4 tấm + bản gen lại đối chiếu brief; không tự chấm PASS cho lô khi chưa rà.
- **Kết luận lô:** **`APPROVE BATCH`** · `PASS: 38` · `Minor: 21` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có (đã gồm QA độc lập 7 frame gen lại má hồng, §6)

> Lỗi Minor giữ nguyên không gen lại trừ khi chủ kênh chỉ đạo. Major/Critical chặn timeline — đợt này 0 sau gen lại.

## 1. Quy mô và bối cảnh trang phục

- `101` nhịp = `9` `MASTER_KF` + `24` `NEW_IMG` + `26` `EDIT_FROM_KF` = `59` hình gen; `38` `VIDKIT_REFRAME` + `4` `HOLD` không gen.
- Ở nhà `KF01/KF05i–p`: Huyền áo cánh lụa **kem** + quần lụa đen; tiệc `KF02–KF05e`: áo dài lụa **hồng phấn** ôm vừa + giày cao gót; gác chiều `KF06–KF07c`: áo cánh cotton **trắng ngà** + quần đen; ngủ/3h sáng `KF07a/KF08–KF09`: áo cánh ngủ cotton **trắng ngà rộng kín cổ** + quần ngủ đen + dép dừa (theo subframe xác nhận) — không copy áo dài anchor.
- Mặt Huyền ref-08 đúng ~19t, nét yếu đuối-thách thức là nét mặt, không gồng thái độ. Bạn tân thời lineup plain, không lấn Huyền (Ngân xanh nhạt, Huỳnh Liên vàng lòe). Lưu `KF09b/f/g` áo dài **the đen sờn** + quần trắng ôm sách.
- Withhold đạt: tranh tường mờ không khỏa thân rõ (`KF02a/e-v3`), tập ảnh chỉ lưng giấy trắng (`KF06a/d`), vách xanh đóng kín không lộ phòng cha (`KF08a/f`), giường/chăn kín đáo (`KF07a`).
- Master `2048×1152`, phụ `1920×1080` (đo trực tiếp từng file take).

## 2. Bảng chấm từng frame (bản take mới nhất)

| Frame | File | Mức | Ghi chú |
|---|---|---|---|
| SC06-KF01a | SC06-KF01a.png | Minor | Bà Hai hậu cảnh xa không rõ quạt; giữ |
| SC06-KF01c | SC06-KF01c.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF01d | SC06-KF01d.png | Minor | Chưa lắc đầu rõ, tay rèm đúng; giữ |
| SC06-KF01g | SC06-KF01g.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF01h | SC06-KF01h.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02a | SC06-KF02a.png | Minor | Vòng bạn hơi ngang một nhịp; Huyền hồng trung tâm, bạn plain; giữ |
| SC06-KF02c | SC06-KF02c.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02d | SC06-KF02d.png | Minor | Nhóm hơi lineup; plain, không lấn Huyền; giữ |
| SC06-KF02e | SC06-KF02e-v3.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02i | SC06-KF02i.png | Minor | Tóc Huyền bay mạnh; Ngân plain cười đúng; giữ |
| SC06-KF02j | SC06-KF02j.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02l | SC06-KF02l.png | Minor | Báo có cột chữ mờ không đọc được; giữ |
| SC06-KF02m | SC06-KF02m.png | Minor | Ông cụ nhìn về camera hơn ngoảnh đi; giữ |
| SC06-KF02n | SC06-KF02n.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02o | SC06-KF02o.png | Minor | Piano thừa góc phải; giữ |
| SC06-KF02q | SC06-KF02q.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF02r | SC06-KF02r.png | Minor | Người trong cổng nhỏ xa; giữ |
| SC06-KF03a | SC06-KF03a.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF03c | SC06-KF03c.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF03e | SC06-KF03e.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF03g | SC06-KF03g-v2.png | Minor | Gen lại ngồi ghế đúng, chân hơi lạ; giữ |
| SC06-KF03i | SC06-KF03i.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF03j | SC06-KF03j.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF04a | SC06-KF04a-v2.png | PASS | QA độc lập: vòng blush bão hòa hết, mặt giấu vào vai giáo sư (mắt nhìn trần, âu phục xám than plain), áo dài hồng phấn, FG loa kèn/Ngân occlusion đúng brief |
| SC06-KF04c | SC06-KF04c-v2.png | Minor | QA độc lập: blush giả hết (ửng diffuse rất nhẹ, son hồng nhạt matte); còn trôi nhẹ — Huyền nhìn về phía giáo sư thay vì liếc cầu cứu Ngân, Ngân áo trắng ngà thay xanh nhạt, sáng cửa sổ ban ngày hơn đèn chiều muộn; giữ |
| SC06-KF04d | SC06-KF04d.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF04f | SC06-KF04f-v2.png | PASS | QA độc lập: blush giả hết, da matte, trán tựa ve áo sẫm mắt khép hờ giấu mặt, bạn mờ hậu cảnh, kín đáo đúng brief |
| SC06-KF04h | SC06-KF04h.png | Minor | Chưa cứng đờ rõ; giữ |
| SC06-KF04i | SC06-KF04i.png | Minor | Huyền lùi rất xa; giáo sư thở mệt đúng; giữ |
| SC06-KF05a | SC06-KF05a-v2.png | Minor | QA độc lập: blush giả hết; còn trôi nhẹ — thêm bóng nữ FG trái, Huyền/Ngân ngồi hơi frontal một hàng, mặt Huyền chưa cứng/ửng rõ, đèn lồng đỏ hậu cảnh; sàn trống + giáo sư thở mệt + outfit đúng; giữ |
| SC06-KF05c | SC06-KF05c-v2.png | Minor | QA độc lập: má Huyền quay lưng FG nên hết blush giả, đúng withhold không ngoảnh; 2 cặp bạn ngồi hơi ngang một hàng cười ý nhị, cửa sổ xanh đêm sớm; giữ |
| SC06-KF05e | SC06-KF05e.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF05g | SC06-KF05g.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF05i | SC06-KF05i.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF05k | SC06-KF05k.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF05m | SC06-KF05m.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF05o2 | SC06-KF05o2.png | Minor | Mặt Huyền cắt khung; tay/sách đúng; giữ |
| SC06-KF05p | SC06-KF05p.png | Minor | Ngước mặt hơi diễn; giữ |
| SC06-KF06a | SC06-KF06a.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF06b | SC06-KF06b.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF06d | SC06-KF06d.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF06f | SC06-KF06f-v2.png | Minor | QA độc lập: mặt mộc tuyệt đối, blush giả hết, môi mộc, withhold tuyệt đối (0 mặt ảnh); còn cổ áo tròn thấp hơn khóa kín cổ và biểu cảm dịu hơn bàng hoàng mắt mở lớn; giữ |
| SC06-KF06h | SC06-KF06h.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF07a | SC06-KF07a.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF07b | SC06-KF07b.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF07c | SC06-KF07c.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08a | SC06-KF08a.png | Minor | Dép dừa rời chân ở bậc thang; vách xanh/rón rén đúng; giữ |
| SC06-KF08b | SC06-KF08b.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08d | SC06-KF08d-v2.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08f | SC06-KF08f.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08g | SC06-KF08g.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08h | SC06-KF08h.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08j | SC06-KF08j.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF08k | SC06-KF08k.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF09a | SC06-KF09a.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF09b | SC06-KF09b.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |
| SC06-KF09d | SC06-KF09d-v2.png | Minor | QA độc lập: mặt mộc đêm trăng, blush giả hết, tay bấu thành ghế mây, không ngoảnh, đồ ngủ trắng ngà kín cổ; khung rộng hơn MCU brief, mặt profile nhỏ; giữ |
| SC06-KF09f | SC06-KF09f.png | Minor | Lưu bảnh hơn plain một nấc, the đen ôm sách đúng; giữ |
| SC06-KF09g | SC06-KF09g.png | PASS | Đúng brief/outfit/anti-stage, withhold đạt |

## 3. Intent-Lock Diff (3 frame gen lại, 4 lượt)

- `KF03g-v2` — KEEP: phòng tiệc, áo dài hồng/Ngân plain/ghế mây · CHANGE (DEF-3 pose): Huyền như ngã ngồi sàn bản gốc (Major) → ngồi ghế mây đứng dậy, chân trên sàn.
- `KF02e-v3` — KEEP: góc tường tranh Tây mờ · CHANGE (withhold): bản gốc lộ giường, v2 thành nhóm người → v3 góc tường trống, 0 người, 0 giường, tranh mờ không khỏa thân rõ.
- `KF08d-v2` — KEEP: đồng hồ quả lắc đêm tối · CHANGE (DEF-6 đạo cụ): giờ sai/số La Mã rõ bản gốc (Major) → đúng 3:00, mặt số trống chỉ vạch.
- Cả các lượt gen lại rebuild từ brief + master/anchor, không đính ảnh lỗi làm ref bố cục (REGEN_PACKET). Bản gốc/v2 hỏng giữ trên đĩa, ngoài timeline.

## 4. Minor hệ thống (ghi nhận, không gen lại)

- Nhóm bạn `KF02a/d` hơi ngang/lineup một nhịp nhưng plain và Huyền vẫn tâm điểm hồng.
- Cận Lưu `KF09f` bảnh hơn plain một nấc; `KF04f` cận trán tựa thân mật hơn một nấc nhưng vẫn kín đáo đúng brief.


## 5. Audit má hồng SC05+SC06 và gen lại Major (`2026-12-29`)

- **Phạm vi audit:** SC05+SC06, `44` frame lộ mặt Huyền — **Major `7` · Minor `10` · Đạt `27`**. **SC05 không có Major**; cả `7` Major nằm ở SC06: `KF04a`, `KF04c`, `KF04f`, `KF05a`, `KF05c`, `KF06f`, `KF09d` (vòng/oval blush hồng bão hòa, má giả như trang điểm búp bê, trái trạng thái mặt/makeup của cảnh).
- **Intent-Lock Diff (cả 7):** KEEP toàn bộ ý đồ subframe `SC06-09.md`, outfit, bố cục điện ảnh BP-05, mặt Huyền ref-08 (`assets/anchors/refs-huyen-owner/ref-08-huyen-age20-challenging.png`, identity ONLY, không copy blush của ref) · CHANGE chỉ makeup — tiệc (`KF04a/c/f`, `KF05a/c`): son hồng nhạt matte, má cực nhẹ, ửng ngượng sinh lý lan mờ diffuse không viền, cấm vòng/oval blush bão hòa, da matte; `KF06f`: mặt mộc tuyệt đối, đỏ nóng lan rất mờ, môi mộc; `KF09d`: mặt mộc đêm trăng gần như không màu, ửng cực nhẹ, môi nhạt lạnh. Không dùng ảnh fail làm refer, không vá/inpaint (REGEN_PACKET từ brief + ref-08 + style ref).
- **Đã gen lại `7/7` (chờ QA độc lập — producer không tự chấm PASS):** `SC06-KF04a-v2.png` (`MASTER_KF`, `2048×1152`), `SC06-KF05a-v2.png` (`MASTER_KF`, `2048×1152`), `SC06-KF04c-v2.png` (`EDIT_FROM_KF`, `1920×1080`), `SC06-KF04f-v2.png` (`EDIT_FROM_KF`, `1920×1080`), `SC06-KF05c-v2.png` (`EDIT_FROM_KF`, `1920×1080`), `SC06-KF06f-v2.png` (`NEW_IMG`, `1920×1080`), `SC06-KF09d-v2.png` (`EDIT_FROM_KF`, `1920×1080`). Producer inspect: má không còn vòng/oval bão hòa, ửng diffuse rất nhẹ, da matte, outfit/bố cục giữ brief; `KF06f` mặt mộc tuyệt đối môi mộc, `KF09d` mặt mộc đêm trăng gần như không màu. Bản gốc Major giữ trên đĩa, ngoài timeline; `-v2` chỉ vào timeline sau QA độc lập + owner duyệt.
- Chưa commit/push/canonical hoá. QA độc lập 7 frame ở §6; kết luận lô ở đầu file đã cập nhật theo §6.

## 6. QA độc lập 7 frame gen lại má hồng (`2026-12-29`)

- **Cách rà:** đối chiếu cặp cũ/mới từng frame + crop mặt, brief `subframes/SC06-09.md`, Intent-Lock §5, mặt Huyền ref-08. **Fix Check: 7/7 hết vòng/oval blush hồng bão hòa** — má chỉ còn ửng diffuse rất nhẹ (tiệc) / mặt mộc (`KF06f`) / gần như không màu đêm trăng (`KF09d`), da matte, son/môi đúng trạng thái cảnh.
- **Regression:** PASS `2` (`KF04a`, `KF04f` — ý đồ/outfit/bố cục giữ nguyên) · Minor `5` (`KF04c` eyeline + màu áo Ngân + sáng ban ngày; `KF05a` thêm bóng FG/frontal/đèn lồng đỏ; `KF05c` bạn ngồi ngang hàng; `KF06f` cổ áo thấp + biểu cảm dịu; `KF09d` khung rộng hơn MCU) · **Major `0`**. Minor giữ nguyên không gen lại trừ khi chủ kênh chỉ đạo.
- **Trạng thái:** QA độc lập xong, **chờ chủ kênh duyệt cuối** — chưa phải owner duyệt, chưa commit/push/canonical hoá.

## 7. Audit mặt Huyền SC06 so ref-08 (`2026-12-29`, rà cùng SC05)

- **SC06 (59 take, xem ảnh thật):** PASS `13` · Minor giữ `11` · N/A không lộ mặt `35` · **Major `0`** — không frame nào tròn/mềm/generic mất nét ref-08 hay sai tuổi rõ; không gen lại.
- **QA độc lập spot-check 13 mặt cận** (`KF01d/01h/02i/03a/03g-v2/03j/04c-v2/04f-v2/04h/05a-v2/05m/06f-v2/09d-v2`): xác nhận Major `0/13` (`KF03a` đầy hơn ref một nấc = Minor). Ghi chú ngoài phạm vi mặt: viền beige quanh khung `KF01d/KF01h`, timeline/crop cần xử lý.
- **Chờ owner duyệt, chưa phải owner duyệt.** Không commit/push.
