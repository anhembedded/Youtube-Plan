# Image QA Log — `SC-02` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-02` Câu hỏi không ai trả lời — audit **outfit** 32 take
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` Take `SC-02` + `subframes/SC02-05.md` mục `SC-02` + `assets/anchors/README.md` + `rules/image-producer.md`
- **Thư mục take:** `images/sc02-20261229/` (khôi phục file take từ commit `e3867792` do sparse checkout thiếu; không reset)
- **Bối cảnh reviewer:** Phiên độc lập audit outfit — không phải producer đã gen lô này
- **Kết luận lô:** **`REVISE 1 FRAME`** · `PASS: 23` · `Minor: 8` · `Major: 1` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có

> **Khóa outfit chấm:** Huyền 16t áo dài trắng + **quần thâm** + mặt mộc + tóc thẳng khô mượt; mẹ áo bà ba nâu sẫm ở nhà, tóc búi; cha vét thẳng ~50t; Quý/Tôi/học trò sơ mi trắng. Ngoại lệ duy nhất: `KF10o` quần trắng là hook chủ ý sang `SC-03`. Minor giữ nguyên không gen lại. Major chặn timeline.
>
> **Gen lại Major:** đã thử gen `KF06c-v2` theo Intent-Lock dưới đây (ref-02 mặt 16, không đính ảnh fail, `EDIT_FROM_KF` → `1920×1080`) nhưng công cụ gen ảnh chặn request ở safety check — **chưa có file v2**, không retry/vòng qua trong phiên này. Take đổi duy nhất khi gen được: `SC02-KF06c.png` → `SC02-KF06c-v2.png`.

## 1. Bảng chấm từng frame (outfit)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `SC02-KF01a` | `MASTER_KF` | `SC02-KF01a.png` | PASS | — | — | Huyền áo dài trắng quần thâm, tóc thẳng, cặp ôm ngực; học trò nền áo trắng | Chờ owner |
| 2 | `SC02-KF01c` | `NEW_IMG` | `SC02-KF01c.png` | Minor | DEF-2 | ACCEPT_MINOR | Huyền xa áo trắng quần thâm đạt; FG áo trắng mờ che, quần FG không đọc được | Chờ owner |
| 3 | `SC02-KF01d` | `EDIT_FROM_KF` | `SC02-KF01d-v2.png` | Minor | DEF-1 | ACCEPT_MINOR | Áo dài trắng, tóc thẳng đạt; môi hồng nhẹ hơn mặt mộc | Chờ owner |
| 4 | `SC02-KF02a` | `MASTER_KF` | `SC02-KF02a.png` | PASS | — | — | Huyền lưng áo dài trắng quần thâm; Quý/Tôi/học trò sơ mi trắng | Chờ owner |
| 5 | `SC02-KF02c` | `NEW_IMG` | `SC02-KF02c.png` | PASS | — | — | Cận vở, tay áo sơ mi trắng học trò đúng | Chờ owner |
| 6 | `SC02-KF02d` | `EDIT_FROM_KF` | `SC02-KF02d.png` | PASS | — | — | Hai học trò sơ mi trắng; Huyền nền áo trắng | Chờ owner |
| 7 | `SC02-KF03a` | `MASTER_KF` | `SC02-KF03a-v5.png` | PASS | — | — | FG tóc thẳng/áo trắng Huyền; Quý sơ mi trắng úp vở | Chờ owner |
| 8 | `SC02-KF03c` | `NEW_IMG` | `SC02-KF03c.png` | PASS | — | — | Tĩnh vật vở; người nền mờ áo trắng quần thâm | Chờ owner |
| 9 | `SC02-KF04a` | `MASTER_KF` | `SC02-KF04a.png` | PASS | — | — | Huyền áo dài trắng quần thâm giữa sân tan học | Chờ owner |
| 10 | `SC02-KF04c` | `EDIT_FROM_KF` | `SC02-KF04c-v2.png` | Minor | DEF-6 | ACCEPT_MINOR | Áo trắng quần thâm tóc thẳng đạt; guốc hơi to | Chờ owner |
| 11 | `SC02-KF04d` | `NEW_IMG` | `SC02-KF04d.png` | PASS | — | — | Mặt tiền nhà, không người | Chờ owner |
| 12 | `SC02-KF05a` | `MASTER_KF` | `SC02-KF05a-v2.png` | Minor | DEF-2 | ACCEPT_MINOR | Cha vét thẳng đạt; Huyền quần thâm đạt nhưng tà áo dài hơi ngắn/ngả kem | Chờ owner |
| 13 | `SC02-KF05c` | `EDIT_FROM_KF` | `SC02-KF05c-v2.png` | PASS | — | — | Cha vét 3 mảnh, cổ phẳng, giày bóng | Chờ owner |
| 14 | `SC02-KF06a` | `MASTER_KF` | `SC02-KF06a-v2.png` | PASS | — | — | FG vét cha occlusion; mẹ bà ba nâu sẫm cúi khâu BG (minor kim chỉ nhỏ ngoài outfit) | Chờ owner |
| 15 | `SC02-KF06b` | `NEW_IMG` | `SC02-KF06b.png` | PASS | — | — | Phòng khách vắng, khe sáng cửa, không người | Chờ owner |
| 16 | `SC02-KF06c` | `EDIT_FROM_KF` | `SC02-KF06c.png` | **Major** | DEF-2 | REGEN_PACKET | Huyền đồ trắng/xanh nhạt toàn thân + **quần trắng** ngồi mép giường — sai áo dài trắng/quần thâm, phá hook quần trắng `KF10o` | **Chặn timeline — gen lại v2 (bị chặn, xem trên)** |
| 17 | `SC02-KF06d` | `NEW_IMG` | `SC02-KF06d.png` | PASS | — | — | Huyền áo dài trắng quần thâm rìa hành lang, cửa buồng nửa khung | Chờ owner |
| 18 | `SC02-KF07a` | `MASTER_KF` | `SC02-KF07a-v4.png` | PASS | — | — | Áo dài trắng quần thâm mặt mộc, mẹ bà ba BG — **owner đã duyệt 2026-12-29** | Đã duyệt |
| 19 | `SC02-KF07c` | `EDIT_FROM_KF` | `SC02-KF07c-v7.png` | Minor | DEF-1 | ACCEPT_MINOR | Outfit trắng/thâm + mẹ bà ba đạt; môi hồng nhẹ | Chờ owner |
| 20 | `SC02-KF08a` | `MASTER_KF` | `SC02-KF08a.png` | PASS | — | — | Macro tay mẹ, tay áo bà ba nâu sẫm, vải ren trắng là đạo cụ khâu | Chờ owner |
| 21 | `SC02-KF08b` | `EDIT_FROM_KF` | `SC02-KF08b.png` | PASS | — | — | Mẹ bà ba nâu sẫm, tóc búi, cúi khâu tránh mắt | Chờ owner |
| 22 | `SC02-KF08d` | `NEW_IMG` | `SC02-KF08d-v3.png` | Minor | DEF-1 | ACCEPT_MINOR | Áo dài trắng quần thâm tóc thẳng, mẹ bà ba BG; môi hồng nhẹ | Chờ owner |
| 23 | `SC02-KF09a` | `MASTER_KF` | `SC02-KF09a.png` | PASS | — | — | Tay mẹ bà ba gấp áo; FG Huyền áo trắng | Chờ owner |
| 24 | `SC02-KF10a` | `MASTER_KF` | `SC02-KF10a.png` | PASS | — | — | Mẹ bà ba cầm kéo; Huyền áo trắng khuất khe cửa buồng | Chờ owner |
| 25 | `SC02-KF10c` | `NEW_IMG` | `SC02-KF10c.png` | PASS | — | — | Phòng khách đồ Tây, không người | Chờ owner |
| 26 | `SC02-KF10e` | `EDIT_FROM_KF` | `SC02-KF10e.png` | PASS | — | — | Kéo/chỉ + vệt nắng ngưỡng cửa, không người | Chờ owner |
| 27 | `SC02-KF10f` | `NEW_IMG` | `SC02-KF10f.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng tóc thẳng đạt; quần thâm hơi ngả xanh, môi hồng nhẹ | Chờ owner |
| 28 | `SC02-KF10h` | `EDIT_FROM_KF` | `SC02-KF10h-v2.png` | PASS | — | — | Áo dài trắng quần thâm, tóc thẳng mốc chuẩn | Chờ owner |
| 29 | `SC02-KF10j` | `NEW_IMG` | `SC02-KF10j.png` | PASS | — | — | Hành lang đêm, không người | Chờ owner |
| 30 | `SC02-KF10l` | `NEW_IMG` | `SC02-KF10l.png` | PASS | — | — | Cổng he hé phố đêm, không người rõ outfit | Chờ owner |
| 31 | `SC02-KF10m` | `EDIT_FROM_KF` | `SC02-KF10m.png` | PASS | — | — | Nhà chìm nền tối, không người | Chờ owner |
| 32 | `SC02-KF10o` | `NEW_IMG` | `SC02-KF10o.png` | Minor | DEF-6 | ACCEPT_MINOR | **Quần trắng hook đạt chủ ý** + tà áo dài trắng, chưa lộ mặt; guốc hơi to | Chờ owner |

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

### `SC02-KF06c` (`v1` → `v2`)
- **Mã lỗi & tuyến sửa:** `DEF-2` (costume/body-state) · **`REGEN_PACKET`**
- **Kiểm tra ref đính kèm:** KHÔNG đính ảnh fail; ref-02 mặt Huyền ~16t (face identity ONLY, không copy outfit/texture tóc) + BP-06 style ref nội thất ấm (chỉ nét cọ/da matte/bảng màu). `EDIT_FROM_KF` → `1920×1080`; master mới `2048×1152`.
- **`KEEP` *(Intent-Lock từ `06` / `subframes/`)*:**
  - `Subtext / Ai nắm quyền:` cô gái 16t bị nhà nghiêm khóa ngoài mọi lời giải thích; quyền thuộc về cánh cửa đóng/đồng hồ.
  - `Withhold / Eyeline:` máy chéo thấp cạnh giường, trụ giường + chăn FG occlusion trái → Huyền MG ngồi mép giường 3/4 → cửa buồng đóng + đồng hồ BG; mắt ngước về đồng hồ/cửa, không nhìn máy, mắt khô; cha mẹ/câu trả lời giấu ngoài khung; light split xanh lạnh phía Huyền vs khe sáng ấm dưới cửa; anti-stage, không frontal/catalog.
  - `Trang phục / Trạng thái cơ thể:` ngồi mép giường tối, tay xếp yên trong lòng, tóc thẳng khô mượt sau vai, mặt mộc.
  - `Nhịp kề cạnh:` sau `KF06b` phòng khách vắng khe cửa, trước `KF06d` Huyền áo dài trắng quần thâm ở hành lang — outfit phải khớp hai nhịp kề.
- **`CHANGE` *(đúng lỗi cần sửa)*:** chỉ outfit — bỏ đồ trắng toàn thân/quần trắng, thay **áo dài trắng tà dài phủ qua gối + quần thâm đen-nâu thấy rõ dưới tà**, guốc mộc; cấm quần trắng/đồ ngủ trắng/áo cánh ngắn.
- **Chấm lại `v2` (Dual-Axis Regression Gate):**
  - `Fix Check`: **Chưa chấm được — gen bị safety check của công cụ chặn, chưa có file `SC02-KF06c-v2.png`.**
  - `Director-Intent Regression Check (6 trục)`: Chưa chấm được như trên; brief v2 đã khóa đủ 6 trục để gen lại ở phiên được phép.

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` | Đã sửa tại |
| :--- | :--- | :--- |
| — | Không có: brief `subframes/SC02-05.md` mục SC-02 khóa rõ áo dài trắng/quần thâm/mẹ bà ba/cha vét và hook quần trắng `KF10o`; lỗi `KF06c` là lỗi gen, không phải brief. Không sửa `06` trong phiên này. | — |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** Chưa duyệt (trừ `SC02-KF07a-v4.png` owner đã duyệt 2026-12-29) — `KF06c` Major chặn timeline tới khi có v2 đạt.
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `SC02-KF06c.png` (bản Major, chờ thay bằng v2); các bản cũ ngoài take giữ nguyên trên đĩa.

## QA độc lập 8 khung SC02-NEW + SC01-KF06a-v7 (2027-01-02)

> Section image-qa độc lập (không phải producer, không gen/sửa ảnh). Soi full-size 2048×1152 cả 9 khung + crop zoom mặt/tay/vật focal (trứng 01a, tay vú già 01b, tuổi mặt 01c, đĩa nộm/vị trí cô giáo 02a, đỏ mặt 02b, tay cha/mặt bé 02c, bóng xe điếu/tay nắm chiếu 03a, vệt sáng cửa 03b, khuyên/cổ V/tay áo KF06a-v7), đối chiếu brief `06_COMIC_PAGE_DIRECTION.md` dòng 436–615 và Intent-Lock `SC01-KF06a` trong `IMAGE_QA_LOG-SC01.md`. Minor giữ theo quy tắc owner. Internal QA không phải owner duyệt. Không commit/push.

**Verdict tổng: REVISE 2 FRAMES — PASS 1 / Minor 6 / Major 2 / Critical 0.** 0 chữ/UI/watermark đọc được ở cả 9 khung; cha không ria/kính/khăn/cane ở 02a/02c; 03a/03b 0 bạo lực trực diện, 0 hài.

| Khung | QA | Nhận xét (DEF + vùng cụ thể) | Fix route |
|---|---|---|---|
| `SC02-NEW-01a.png` | **PASS** | Đúng 1 trứng trắng trong ổ rơm cạnh gà mái, bé Huyền ~6–7t áo cánh ngà/quần đen/guốc mộc, vú già BG bưng thúng đồ, FG lá mướp, sáng vàng chéo, da mịn matte, 0 chữ. Đủ điều kiện làm ref khóa mặt bé cho các khung sau, chờ owner duyệt. | — |
| `SC02-NEW-01b.png` | Minor DEF-7/3 | Bé ~6–7t ngước hỏi đúng ý, chuồng gà BG, vải phơi chia khung tốt. Tay vú già giơ phẳng lòng bàn tay đọc như "dừng/cầu nguyện" hơn xua tay; zoom đếm đủ 5 ngón, da tay già gân hợp tuổi. | `ACCEPT_MINOR` |
| `SC02-NEW-01c.png` | **Major DEF-1/8** | Cận mặt focal trôi tuổi: đọc ~9–10t thay vì 6–7t (mặt dài, môi hồng bóng như son nhẹ, mắt kẻ rõ, da bóng doll), tay chống cằm thon dài kiểu thiếu nữ. Lệch hẳn mặt bé ở 01a/01b, phá khóa tuổi cụm 1. Vú già quay lưng BG và bố cục lá FG đạt. | `REGEN_PACKET` — KEEP: cận chéo dưới giàn mướp, trầm ngâm deadpan mắt khô, vú già mờ quay lưng phơi áo BG, sáng vàng một bên má. CHANGE: mặt/tay đúng bé 6–7t theo ref `SC02-NEW-01a.png` (má đầy trẻ con, môi mộc, 0 bóng doll), không đính bản lỗi làm ref mặt. |
| `SC02-NEW-02a.png` | Minor DEF-7 | Mâm cỗ chéo sâu tốt, đĩa nộm nổi FG phải cạnh cô giáo áo xanh ngọc, bé ~6–7t áo dài ngà, cha gile than không ria/kính/khăn/cane, bàn thờ mờ 0 chữ đọc được. Cô giáo ngồi cạnh bé thay vì đối diện qua đĩa nộm theo brief; cha nhìn gần hướng camera. Eye-path vẫn đọc được, không phá subtext. | `ACCEPT_MINOR` |
| `SC02-NEW-02b.png` | Minor DEF-6/7 | Đỏ mặt diffuse lan má + tai, mắt cụp, không vòng tròn cartoon, không khóc; chị họ BG che cười sau chén trà đạt. Đũa khựng trên đĩa trống thay vì trên đĩa nộm; ấm thủy tinh mép trái hơi hiện đại so 1930s. | `ACCEPT_MINOR` |
| `SC02-NEW-02c.png` | Minor DEF-2/7/8 | Bé ~6–7t co lại giữa mâm, mắt khô ngơ ngác, tay cha đặt chặt mép bàn, người lớn trừng lạnh kiềm chế, cô giáo xa cúi mặt sau tay áo. Áo cha thành áo dài/tunic đen thay gile Tây; vệt đỏ trên má cô giáo ở xa hơi thành mảng; hàng người lớn phía sau hơi dàn ngang nhưng FG hai vai tối cứu chiều sâu. | `ACCEPT_MINOR` |
| `SC02-NEW-03a.png` | **Major DEF-6/7/3** | 0 bạo lực trực diện, mặt bé úp giấu, tay nắm mép chiếu, đèn dầu amber + bóng slate đúng [KHÔNG HÀI]. Nhưng bóng cha đưa đầu cây xe điếu chạm miệng, đọc rõ như đang hút thuốc lào — sai vật chứng focal và làm loãng đe dọa của bóng; thân/tay bé nằm dài, ngón tay dài kiểu người lớn hơn bé 6–7t. | `REGEN_PACKET` — KEEP: buồng tối đèn dầu, bé úp mặt nắm chiếu, bóng cha tĩnh trên tường, 0 tiếp xúc/0 thương tích/0 hài. CHANGE: xe điếu cầm thấp dọc thân bóng, đầu ống xa miệng rõ ràng; thân và bàn tay ngắn đúng tỉ lệ bé 6–7t. Không đính bản lỗi làm ref bố cục bóng. |
| `SC02-NEW-03b.png` | Minor DEF-4/7 | Cửa gỗ khép, vệt sáng amber mỏng dưới ngưỡng, hành lang slate lạnh, 0 người/0 chữ/số đồng hồ. Vệt sáng hơi cam rực một nấc; bóng đồng hồ trên tường hơi đọc như bóng người đứng. | `ACCEPT_MINOR` |
| `SC01-KF06a-v7.png` | Minor DEF-2/1/7 | Fix Check: đêm teal đèn đỏ đạt, áo dài ren đỏ tay dài tới cổ tay đạt, khuyên stud nụ tròn vàng nhỏ một hạt đạt (zoom tai), bố cục Quý trái cầm fedora/Huyền cửa phải giữ. Director-Intent Regression: cổ V sâu hơn khóa "V nhỏ nông" một nấc, tóc sợi bết hơi ướt, Quý bảnh hơn plain, ngoài cửa thành phố đêm có xe đạp/đèn đường. Chưa tới mức chặn timeline. | `ACCEPT_MINOR`, chờ owner duyệt mắt cuối |

**Khung cần gen lại:** `SC02-NEW-01c` và `SC02-NEW-03a` (đều `REGEN_PACKET`, Intent-Lock KEEP/CHANGE ở bảng trên), sau đó QA độc lập chấm hồi quy 2 khung. 7 khung còn lại đủ điều kiện trình owner duyệt; Major không vào timeline/Drive master trước khi sửa đạt.

## QA hồi quy vòng 2 — 01c-v2/03a-v2 (2027-01-02)

> Section image-qa độc lập (không phải producer, không gen/sửa ảnh). Soi full-size 2048×1152 cả 2 khung + crop zoom mặt/tay `01c-v2` (đối chiếu ref khóa mặt bé `SC02-NEW-01a.png`) và bóng cha/tay nắm chiếu `03a-v2`, đối chiếu brief mục 3 (`01c`) và mục 7 (`03a`) trong `06_COMIC_PAGE_DIRECTION.md` dòng 436–615 và verdict Major vòng 1 ở mục trên. Minor giữ theo quy tắc owner. Internal QA không phải owner duyệt. Không commit/push.

**Verdict vòng 2: PASS 0 / Minor 2 / Major 0 / Critical 0 — cả 2 khung hết Major vòng 1, đủ điều kiện trình owner duyệt.**

| Khung | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC02-NEW-01c-v2.png` | **Minor** DEF-6/2 | **Đạt:** mặt đúng bé ~6–7t cùng họ mặt `01a` (má đầy trẻ con, cằm ngắn, mắt khô không kẻ, môi mộc hồng tự nhiên không bóng son), da mịn matte hết bóng doll; hết chống cằm thiếu nữ — hai tay nhỏ xếp yên trong lòng, ngón ngắn đúng tỉ lệ bé, đếm đủ ngón ở crop tay. | **Giữ ý đồ:** cận chéo dưới giàn mướp, lá FG trái, trầm ngâm deadpan mắt khô môi khép, vú già mờ quay lưng phơi áo BG phải, sáng vàng ấm một bên má tách nền vườn mát, 0 chữ. **Minor còn lại:** tóc sợi bết hơi ướt (producer nghi ngờ đúng — khóa tóc khô, DEF-6); tay áo lỡ dài tới khuỷu/cổ tay thay áo cánh tay ngắn của brief (DEF-2); khung rộng hơn cận mặt một nấc nhưng vẫn đọc trầm ngâm focal, không phá subtext. | `ACCEPT_MINOR`, chờ owner duyệt mắt cuối |
| `SC02-NEW-03a-v2.png` | **Minor** DEF-7/4/6 | **Đạt:** cây xe điếu trong bóng cầm thấp dọc thân, tay nắm ở ngang hông, đầu ống chúc xuống xa miệng rõ ràng — không còn đọc hút thuốc lào; thân và hai bàn tay nắm mép chiếu ngắn nhỏ đúng tỉ lệ bé 6–7t hơn hẳn vòng 1, ngón bấu chiếu đếm được, không ngón dài người lớn. | **Giữ ý đồ [KHÔNG HÀI]:** buồng tối đèn dầu amber vs slate-blue, bé úp mặt giấu vào tay/chiếu, bóng cha tĩnh trên tường, 0 tiếp xúc/0 thương tích/0 hài/0 chữ, không đỏ nhà đèn, trụ giường FG occlusion. **Minor còn lại:** bóng cha đặc và nét cạnh khá rõ, đọc gần như người thật đứng trong phòng hơn bóng đổ loang (producer nghi ngờ đúng một phần — vẫn là silhouette phẳng không chi tiết mặt, không phá withhold, DEF-7/4); thân bé còn hơi dài một nấc so bé 6–7t; tóc rối sợi bết hơi ướt; đèn dầu hiện rõ trong khung thay vì ngoài khung/góc khuất theo brief. Không lỗi nào tới mức chặn timeline. | `ACCEPT_MINOR`, chờ owner duyệt mắt cuối |

**Tổng trạng thái bộ 9 khung sau vòng 2: PASS 1 (`01a`) / Minor 8 (`01b`, `01c-v2`, `02a`, `02b`, `02c`, `03a-v2`, `03b`, `SC01-KF06a-v7`) / Major 0 / Critical 0.** Cả bộ đủ điều kiện trình owner duyệt; Minor giữ nguyên không gen lại theo quy tắc owner, owner là mắt cuối. Bản `01c`/`03a` vòng 1 Major giữ trên đĩa ngoài timeline, không xóa.

## QA độc lập vòng làm lại anchor — 8 khung SC02-NEW (2027-01-02)

> QA section độc lập (không producer, không gen/sửa). Trọng tâm số 1: khớp nhân vật với anchor (vòng trước owner kết luận "nhân vật sai hết"). Soi full-size 8/8 + crop mặt đặt cạnh anchor: ref-02 (Huyền), ong-phan-cha, board-me-huyen, board-nguoi-hau. Internal QA không phải owner duyệt. Không commit/push.

**Tổng: PASS 1 / Minor 5 / Major 2 / Critical 0 → REVISE 2 FRAMES (02b-v2, 02c-v2).** Bé Huyền cùng một mặt xuyên 01a-v2/01b-v2/01c-v3/02a-v2/02c-v2, đúng dòng ref-02 hạ tuổi ~6–7 (mắt hạnh, mày mềm, tóc đen thẳng, má đầy trẻ con). Cha khớp ong-phan-cha ở 02a-v2/02c-v2 (mặt vuông nghiêm, tóc chải lệch, 0 ria/kính/khăn/gậy). Vú già khớp board-nguoi-hau (bà ba nâu, búi thấp tóc hoa râm, mặt plain già hơn mẹ). Cả 8 khung 0 chữ/UI/watermark; 03a-v3/03b-v2 0 bạo lực trực diện, 0 hài.

| File | QA | Khớp nhân vật + lỗi cụ thể | Fix route |
|---|---|---|---|
| SC02-NEW-01a-v2 | PASS | Bé đúng ref-02 hạ tuổi 6–7, 1 trứng trắng duy nhất, vú già BG bưng thúng già hơn mẹ, bà ba nâu. Tóc bé hơi bết một nấc, không chặn | Đủ điều kiện trình owner, làm ref khóa mặt bé |
| SC02-NEW-01b-v2 | Minor DEF-6 | Cùng mặt bé 01a, vú già nghiêng mặt già/búi hoa râm khớp board, tay xua đủ 5 ngón, chuồng gà BG. Tóc bé hơi ướt | ACCEPT_MINOR |
| SC02-NEW-01c-v3 | Minor DEF-3/2/6 | Cùng mặt bé, trầm ngâm mắt khô, vú già quay lưng BG. Tay chống cằm hơi pose người lớn, chân trần mép dưới thay guốc mộc, tóc bết, tuổi đọc ~7–8 | ACCEPT_MINOR |
| SC02-NEW-02a-v2 | Minor DEF-6/7 | Cha khớp anchor rõ, bé cùng mặt, cô giáo celadon plain không lấn, đĩa nộm trung tâm, mẹ búi tóc áo sẫm cạnh cha (mặt nhỏ, chưa tách chắc khỏi họ hàng). Ảnh thờ sau rõ hơn brief "mờ sâu", cốc thủy tinh hiện đại nhẹ | ACCEPT_MINOR |
| SC02-NEW-02b-v2 | **Major DEF-1/8** | **Cô giáo mang đúng mặt Huyền ref-02 trưởng thành** (mắt/mày/môi/tóc cùng dòng) — identity bleed, lấn tuyến chính, trái khóa "plain, NEVER outshining Huyền". Đỏ mặt thành mảng hồng bão hòa má+cổ, đọc cartoon hơn diffuse. Bé quay lưng FG tóc dài đúng, đĩa nộm + đũa khựng đạt, chị họ che cười đạt | REGEN_PACKET: KEEP OTS bé FG, đũa khựng trên đĩa nộm, chị họ BG; CHANGE cô giáo mặt plain khác hẳn Huyền ~22–24, đỏ mặt diffuse tự nhiên má+tai |
| SC02-NEW-02c-v2 | **Major DEF-1** | Cha khớp anchor, bé cùng mặt ngơ ngác mắt khô, tay cha đặt chặt bàn. **Mẹ sai dòng mặt board-me-huyen**: trẻ đẹp ~30–35, mặt đầy sáng, khác hẳn mẹ gầy mệt tóc vấn/búi trong board và khác mẹ ở 02a-v2. Cốc thủy tinh trên bàn | REGEN_PACKET: KEEP bố cục tribunal, cha/bé/cô giáo cúi BG; CHANGE mẹ đúng board-me-huyen ~40–43 gầy mệt búi/vấn tóc, áo nâu sẫm |
| SC02-NEW-03a-v3 | Minor DEF-6/7 | Mặt bé úp giấu, tay nhỏ nắm chiếu, bóng cha tĩnh cầm xe điếu thấp xa miệng, 0 tiếp xúc/thương tích/hài. Bóng đặc đọc gần người thật, xe điếu thò hai đầu qua thân bóng, thân bé hơi dài, đèn dầu hiện trong khung | ACCEPT_MINOR |
| SC02-NEW-03b-v2 | Minor DEF-4 | 0 người, cửa khép, đồng hồ quả lắc không số đọc được, hành lang slate lạnh. Vệt sáng dưới cửa rực và phản chiếu sàn mạnh hơn "sợi sáng mỏng" | ACCEPT_MINOR |

Systemic: identity bleed từ ref-02 sang nhân vật phụ (cô giáo 02b) và mẹ bị trẻ hóa/đẹp hóa (02c) — khi gen lại phải khóa "plain, khác dòng mặt Huyền" cho cô giáo và đính board-me-huyen làm identity chính cho mẹ, không để style ref làm đẹp hóa. 6 khung còn lại đủ điều kiện trình owner duyệt.

## QA hồi quy vòng 3 — 02b-v3/02c-v3 (2027-01-02)

> Section image-qa độc lập (không producer, không gen/sửa). Soi full-size 2/2 + crop mặt đặt cạnh anchor: mặt cô giáo `02b-v3` cạnh `ref-02` và bé `01a-v2`; mặt mẹ `02c-v3` cạnh `board-me-huyen` và mẹ ở `02a-v2`; mặt cha cạnh `ong-phan-cha`; mặt bé cạnh khóa mặt `01a-v2`/`02a-v2`. Đối chiếu brief mục 5–6 (`02b`/`02c`) dòng 436–615 và verdict Major vòng làm lại anchor ở mục trên. Minor giữ theo quy tắc owner. Internal QA không phải owner duyệt. Không commit/push.

**Verdict vòng 3: PASS 0 / Minor 2 / Major 0 / Critical 0 — cả 2 khung hết Major vòng làm lại anchor, đủ điều kiện trình owner duyệt.**

| Khung | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC02-NEW-02b-v3.png` | **Minor** DEF-8/7 | **Đạt:** cô giáo mặt tròn đầy plain, mắt một mí nhỏ, mày nhạt, mũi/môi mộc — khác hẳn dòng mặt Huyền `ref-02` (mặt thon dài, mắt hạnh kẻ rõ, môi hồng) và khác bé `01a-v2`; đọc ~22–24, không lấn tuyến chính. Đỏ mặt diffuse lan dần má phải + sống mũi, chuyển sắc mềm, không mảng bão hòa/vòng tròn cartoon, tai chưa đỏ rõ nhưng không phá ý. | **Giữ ý đồ:** OTS sau đầu/tóc bé FG trái, đũa khựng trên đĩa nộm trung tâm, mắt cô giáo cụp xuống kiềm chế không khóc, chị họ BG phải che cười sau chén trà, áo celadon cổ cao búi thấp, 0 chữ/UI/watermark. **Minor còn lại:** ảnh thờ BG rõ mặt hơn brief (không chữ đọc được), da mặt cô giáo hơi bóng dầu một nấc, đỏ mặt thiên một má. | `ACCEPT_MINOR`, chờ owner duyệt mắt cuối |
| `SC02-NEW-02c-v3.png` | **Minor** DEF-1/6 | **Đạt:** mẹ đúng dòng `board-me-huyen` — mặt gầy mệt, mắt trũng, tóc vấn/búi cao, áo nâu đen sẫm, đọc ~42–46 (hơi già hơn khóa 40–43 một nấc, không còn trẻ đẹp ~30–35 như v2), nhất quán với mẹ búi tóc áo sẫm ở `02a-v2`. Cha khớp `ong-phan-cha` (mặt vuông nghiêm, tóc chải lệch, gile than, 0 ria/kính/khăn/gậy). Bé cùng họ mặt khóa `01a-v2`/`02a-v2`, ~6–7t, mắt khô ngơ ngác. | **Giữ ý đồ:** tribunal mâm cỗ, tay cha đặt chặt mép bàn FG, người lớn trừng lạnh kiềm chế, bé co lại trong vệt sáng, cô giáo BG phải cúi mặt che tay áo, 0 chữ/UI/watermark. **Minor còn lại:** áo cô giáo BG đọc trắng thay celadon và vệt đỏ má xa hơi thành mảng; cốc thủy tinh trên bàn hơi hiện đại; tóc bé sợi bết hơi ướt. | `ACCEPT_MINOR`, chờ owner duyệt mắt cuối |

**Tổng trạng thái 8 khung bản mới nhất sau vòng 3: PASS 1 (`01a-v2`) / Minor 7 (`01b-v2`, `01c-v3`, `02a-v2`, `02b-v3`, `02c-v3`, `03a-v3`, `03b-v2`) / Major 0 / Critical 0.** Cả bộ đủ điều kiện trình owner duyệt; owner là mắt cuối. Bản Major cũ (`02b-v2`, `02c-v2`) giữ trên đĩa ngoài timeline, không xóa.

## QA vòng tuổi 9 điện ảnh 4 lớp — 8 khung SC02-NEW (2027-01-02)

Tiêu chí owner ghi đè brief: Huyền đúng ~9 tuổi; 4 lớp chiều sâu L1 FG mờ che khung / L2 MG sắc / L3 BG mềm / L4 DEEP bokeh-khí quyển, chéo trục Z, sáng có hướng; xếp hàng ngang một mặt phẳng kiểu sân khấu kịch = Major bố cục. Soi full-size 8/8 + crop mặt đặt cạnh anchor `ref-02`/`ong-phan-cha`/`board-me-huyen`/`board-nguoi-hau`.

**Tổng: PASS 2 / Minor 6 / Major 0 / Critical 0.** Huyền cùng một mặt xuyên 01a/01b/01c/02a/02c, đọc ~8–9 (mặt thon hơn vòng 6–7, hết bầu bĩnh, chưa teen), đúng dòng `ref-02`. Cả 8 khung đủ 4 lớp, không khung nào phẳng kiểu kịch; 0 chữ/UI/watermark; 03a/03b 0 bạo lực trực diện, 0 hài.

| Khung | Verdict | Tuổi + nhân vật | 4 lớp / bố cục | Ghi chú |
|---|---|---|---|---|
| `SC02-NEW-01a-v3.png` | **PASS** | Huyền ~9 cùng mặt khóa, 1 trứng trắng; vú già BG áo nâu ôm thúng đúng board | L1 lá mướp/quả treo mờ trái, L2 bé + chuồng gà sắc, L3 vú già cuối lối đá, L4 tường/cây nắng sương; nắng xiên có hướng | Tóc bé hơi bết nhẹ, không phá |
| `SC02-NEW-01b-v3.png` | Minor | Huyền ~9 ngước hỏi cùng mặt; vú già già hơn mẹ, bà ba nâu đúng board | L1 áo phơi mờ chiếm trái, L2 bé, L3 chuồng gà, L4 nhà cuối vườn; giàn chéo trục Z | Bàn tay xua lòng bàn tay hướng máy đọc hơi "stop" hơn phẩy tay |
| `SC02-NEW-01c-v4.png` | **PASS** | Huyền ~9 trầm ngâm, tay đặt gối, guốc gỗ; vú già quay lưng BG | L1 trụ giàn + lá mờ trái, L2 bé sắc, L3 dây phơi, L4 vú già + tường nắng cuối lối | — |
| `SC02-NEW-02a-v3.png` | Minor | Huyền ~9; cha khớp `ong-phan-cha`, mẹ gầy búi tóc sau cha; cô giáo celadon cười | L1 vai người + ấm chén mờ trái/dưới, L2 bé + cô giáo + đĩa nộm, L3 cha/mẹ/họ hàng chéo bàn, L4 ban thờ sâu | Cô giáo ngồi cạnh bé thay đối diện qua đĩa nộm; ảnh thờ rõ mặt hơn brief; cốc thủy tinh trên bàn |
| `SC02-NEW-02b-v4.png` | Minor | Cô giáo mặt tròn plain khác hẳn Huyền, đỏ diffuse má (nhạt nhưng đọc được), đũa khựng đĩa nộm; chị họ che cười sau chén | L1 gáy/tóc bé mờ trái, L2 cô giáo + mâm, L3 chị họ + họ hàng, L4 ban thờ/cửa nắng | Đỏ mặt hơi nhạt một nấc; ấm trà thủy tinh hơi hiện đại |
| `SC02-NEW-02c-v4.png` | Minor | Huyền ~8–9 mắt khô ngơ ngác; cha khớp anchor (vest + cà vạt đúng sheet `ong-phan-cha`), mẹ gầy mệt hoảng đúng board, cô giáo cúi mặt BG | L1 vai + bàn tay lớn mờ trái, L2 bé + cha, L3 mẹ/họ hàng/cô giáo dọc bàn chéo, L4 ban thờ tối sâu | Dãy người lớn dọc bàn hơi đều nhịp nhưng trục Z + FG che cứu khỏi phẳng kịch |
| `SC02-NEW-03a-v4.png` | Minor | Mặt bé úp giấu, tay siết chiếu; bóng cha cầm xe điếu thấp dọc thân, đầu điếu xa miệng, 0 tiếp xúc/thương tích | L1 trụ giường + màn mờ trái, L2 bé trên chiếu, L3 bóng cha trên vách, L4 đèn dầu phòng sâu phải | Bóng cha đặc gần người thật; đèn dầu hiện trong khung; thân bé hơi dài |
| `SC02-NEW-03b-v3.png` | Minor | 0 người, cửa khép chốt sắt, đồng hồ quả lắc không số đọc được | L1 đồng hồ/vách mờ trái, L2 cửa + vệt sáng, L3 cửa phụ hành lang, L4 hành lang tối sâu | Vệt sáng dưới cửa rực, kéo vệt dài trên sàn hơi gắt |

Không khung Major nên không cần REGEN_PACKET. Cả bộ đủ điều kiện trình owner duyệt; owner là mắt cuối.

## QA vòng Huyền 15 tuổi điện ảnh 4 lớp — 8 khung SC02-NEW (2027-01-02)

> Section image-qa độc lập (không producer, không gen/sửa). Tiêu chí owner ghi đè: Huyền ~15 tuổi kín đáo đoan trang cùng mặt dòng `ref-02`; điện ảnh 4 lớp FG mờ / MG sắc / BG mềm / DEEP bokeh, chéo trục Z, không phẳng kịch; cha/mẹ/vú già/cô giáo khớp anchor, cô giáo plain khác Huyền đỏ diffuse, chị họ `02b` trưởng thành; `03a` biểu tượng chiếu trống + tay nắm mép chiếu + bóng cha xe điếu xa miệng, 0 bạo lực/hài/thân-mặt thiếu nữ trên giường; `03b` 0 người; cả bộ 0 chữ/UI/watermark; `01a` đúng 1 trứng. Soi full-size 8/8 + crop mặt đặt cạnh anchor `ref-02`/`ong-phan-cha`/`board-me-huyen`/`board-nguoi-hau`. Internal QA không phải owner duyệt. Không commit/push.

**Tổng: PASS 3 / Minor 5 / Major 0 / Critical 0.** Huyền cùng một mặt xuyên 01a/01b/01c/02a/02c, đọc ~15 (02c hơi trẻ hơn một nấc), trang phục kín đáo, đúng dòng `ref-02`. Cả 8 khung đủ 4 lớp, không khung nào dàn phẳng kiểu kịch. Cha khớp `ong-phan-cha`, mẹ gầy mệt tóc vấn đúng board, vú già già hơn mẹ đúng board, cô giáo plain khác Huyền. `03a` đạt bố cục biểu tượng an toàn, `03b` 0 người.

| File | QA | Tuổi + nhân vật | 4 lớp / bố cục | Ghi chú |
|---|---|---|---|---|
| `SC02-NEW-01a-v4.png` | Minor DEF-6 | Huyền ~15 nghiêng mặt cùng dòng `ref-02`, áo cánh trắng ngà quần đen kín đáo, đúng 1 trứng trắng cạnh gà mái; vú già BG bưng thúng bà ba nâu búi hoa râm đúng board | L1 mướp/lá mờ trái-trên, L2 Huyền + chuồng gà sắc, L3 vú già + cổng rào, L4 tường/cây nắng sương; nắng xiên có hướng | Tóc sợi bết hơi ướt một nấc |
| `SC02-NEW-01b-v4.png` | Minor DEF-6/7 | Huyền ~15 ngước hỏi cùng mặt, vú già mặt già plain đúng board, áo bà ba nâu | L1 áo phơi/lá mờ trái, L2 Huyền, L3 vú già + dây phơi lệch độ sâu, L4 chuồng gà/cổng cuối vườn bokeh | Lòng bàn tay xua hướng máy đọc hơi "stop"; tóc Huyền hơi bết |
| `SC02-NEW-01c-v5.png` | **PASS** | Huyền ~15 trầm ngâm mắt khô, tay đặt gối, guốc gỗ cạnh ghế; vú già quay lưng phơi áo BG | L1 trụ giàn/mướp/lá mờ trái, L2 Huyền sắc, L3 lối vườn + dây phơi, L4 vú già + tường/mái nắng cuối lối | — |
| `SC02-NEW-02a-v4.png` | Minor DEF-6/1 | Huyền ~15 áo dài trắng cổ cao đối diện cô giáo celadon qua đĩa nộm trung tâm; cha khớp `ong-phan-cha` vest cà vạt 0 ria/kính/khăn, mẹ gầy tóc vấn áo sẫm sau cha đúng board | L1 vai người tối mờ trái, L2 Huyền + cô giáo + mâm, L3 cha/mẹ/họ hàng dọc bàn chéo, L4 ban thờ sâu | Ảnh thờ rõ mặt hơn brief mờ sâu; cô giáo nghiêng mặt khá xinh nhưng khác dòng Huyền, không lấn |
| `SC02-NEW-02b-v6.png` | Minor DEF-1/8 | Cô giáo mặt tròn plain khác hẳn Huyền, đỏ diffuse má mềm không mảng cartoon, đũa khựng trên bát cạnh đĩa nộm FG; chị họ che cười sau chén trưởng thành rõ (đọc già hơn khóa 18–20 một nấc, hướng an toàn); gáy/tóc Huyền FG | L1 gáy Huyền mờ trái + đĩa nộm dưới, L2 cô giáo, L3 chị họ, L4 ban thờ/cửa sổ nắng | Đỏ má khá rõ nhưng chuyển sắc diffuse; chị họ tuổi đọc ~28–32 |
| `SC02-NEW-02c-v6.png` | Minor DEF-1/6/7 | Huyền mắt khô ngơ ngác cùng mặt nhưng đọc ~13–14 trẻ hơn các khung còn lại một nấc; cha khớp anchor trừng lạnh, mẹ gầy hoảng tóc vấn đúng board, cô giáo celadon BG che mặt | L1 vai + bàn tay lớn mờ trái, L2 Huyền + cha, L3 mẹ/họ hàng dọc bàn chéo, L4 cô giáo + ban thờ sâu | Cốc thủy tinh nước trên bàn hơi hiện đại; cô giáo đứng che mặt ở ban thờ hơi lạ vị trí nhưng không phá tribunal |
| `SC02-NEW-03a-v5.png` | **PASS** | Bố cục biểu tượng đạt: chiếu trống + gối, chỉ một bàn tay tay áo trắng nắm mép chiếu mép phải, 0 thân/mặt thiếu nữ trên giường; bóng cha trên vách cầm xe điếu thấp chúc xuống xa miệng, 0 tiếp xúc/thương tích/hài | L1 trụ giường + màn tuyn mờ trái, L2 chiếu/gối + bóng cha, L3 đèn dầu góc phòng, L4 tối sâu phải | — |
| `SC02-NEW-03b-v4.png` | **PASS** | 0 người, cửa buồng khép chốt sắt, vệt đèn dầu mỏng dưới ngưỡng, đồng hồ không số đọc được | L1 trụ/đồng hồ mờ trái, L2 cửa + vệt sáng, L3 cửa phụ hành lang, L4 hành lang tối xanh sâu | Khung rất tối nhưng vệt sáng neo mắt rõ, đúng ý [KHÔNG HÀI] |

Không khung Major nên không cần REGEN_PACKET/Intent-Lock. Cả bộ đủ điều kiện trình owner duyệt; owner là mắt cuối. Lưu ý chính sách đã trao đổi: 15 tuổi vẫn là vị thành niên, QA hình ảnh không thay thế đánh giá chính sách YouTube khi đăng.
