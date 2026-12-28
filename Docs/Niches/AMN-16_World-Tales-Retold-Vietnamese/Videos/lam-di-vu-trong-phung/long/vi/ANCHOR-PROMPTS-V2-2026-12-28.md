# Bộ Prompt Tạo Lại Anchor Nhân Vật v2 — *Làm Đĩ* (`AMN-16`, `2026-12-28`)

> **Trạng thái `2026-12-28` (bản khóa hiện tại tại [assets/anchors/README.md](../../assets/anchors/README.md)):**
> - **Đã hoàn tất & xóa `12` anchor cũ (`01..12*`):** đã có `huyen-5-stages-board.png` + `refs-huyen-owner/` (`7` ảnh gốc: `ref-01..ref-07`), `huyen-01-identity.png`, `ong-phan-cha.png` (`PASS`), `kim.png` (`ACCEPT_MINOR`), `tan.png` (ứng viên chính), và **`20` bảng `4K` `boards/`** (đã cắt solo `quy`, `luu`, `kim`, `tan`).
> - **Còn thiếu **`4` tấm** để phủ kín `100%` trang phục & nhân vật của `21` cảnh (`§1b`):**
>   1. **`huyen-outfits-missing.png`** *(mục `#0` bên dưới — `4` bộ đồ còn thiếu của Huyền: đồ ngủ, xanh ngọc Tam Thanh, măng tô đi tàu + va ly, áo cánh KS Sài Gòn)*
>   2. **`#14 ba-hoi-chaperone.png`** (`SC-11`, `22` lần nhắc)
>   3. **`#15 chu-khach-san-saigon.png`** (`SC-14`, `11` lần nhắc)
>   4. **`#17 sc06-ban-tan-thoi-lineup.png`** (`SC-06` — `Paul Sanh`, `Mai Thiên Tố`, `Huỳnh Liên`, `Bích Ngọc`, `giáo sư khiêu vũ`)
> - *(Biến thể nhỏ tùy chọn: Lưu sơ mi trắng thô `SC-07`, Mẹ Huyền áo dài tối mang tay nải `SC-03.01`, Người dẫn sơ mi học trò `SC-02`.)*
>
> **Mục đích gốc:** Thay thế hoàn toàn bộ `12` anchor cũ đang lệch tuổi, lệch tạo hình, sai chuẩn mỹ thuật (`VP-906`), và thiếu các nhân vật quan trọng trong bản khóa `05_SCRIPT.md` (`2026-12-27`, `21` cảnh / `790 T-ID`). Chủ dự án tự tạo ảnh bằng công cụ ngoài và chép file về đúng đường dẫn `assets/anchors/<filename>`.
>
> **Phong cách chung bắt buộc (`VP-906`, `15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md`):** Tranh sơn dầu văn học lãng mạn Hà Nội `1930s`. **Da mặt, cổ, bàn tay mịn, sáng, matte tự nhiên**; nét cọ impasto **chỉ** ở vải, gỗ, tường, nền. **Không** chữ, **không** nhãn tên, **không** watermark, **không** viền giấy kem comic cũ, **không** da sần đắp vữa, **không** mặt búp bê/anime/glossy.

## 1. Đối chiếu nhanh: `12` anchor cũ vì sao lỗi thời

| File cũ (`assets/anchors/`) | Kết luận kiểm tra | Dùng làm tham chiếu phụ? |
| :--- | :--- | :--- |
| `01-huyen-anchor.png` | **Lỗi thời nặng:** phong cách giấy kem comic; chặng 4 ghi *"Tiều tụy / 30+"* hốc hác (trái khóa *~24–26 luôn đẹp, phẩm giá*); chặng 3 búi tóc; ghi *"Tập"* thay vì **nhật ký**; thiếu đồ ngủ, áo cánh bếp, măng tô, xanh ngọc | **Đã xóa `2026-12-28`** *(thay bằng `huyen-5-stages-board.png` + `refs-huyen-owner/`)* |
| `02-quy-anchor.png` | **Lỗi thời phong cách/đồ:** dáng mặt hiền buồn dùng được, nhưng phong cách giấy kem và thiếu đồ học trò / vét than sẫm + mũ phớt xám | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-quy.png`)* |
| `03-nguoi-ke-toi-anchor.jpg` | **Sai thang sắc đẹp:** vẽ quá điển trai kiểu tài tử, vét be (bản khóa yêu cầu **mặt thường, trí thức trẻ giản dị, vét sẫm**) | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-nguoi-dan-toi.png`)* |
| `04-cha-huyen-ong-phan-anchor.jpg` | **Sai hoàn toàn (`BP-05` anti-pattern):** vẽ ông lão `~70t` khăn xếp, râu dê, chống gậy (bản khóa yêu cầu **`~50t`, vét Tây thẳng tắp, không khăn xếp, không gậy**) | **Đã xóa `2026-12-28`** *(thay bằng `ong-phan-cha.png` `PASS`)* |
| `05-me-huyen-anchor.jpg` | **Quá mờ (`313×234`, `20 KB`)** và thiếu áo bà ba nâu ở nhà | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-me-huyen.png`)* |
| `06-vo-be-cua-cha-anchor.png` | **Sai thang sắc đẹp:** đẹp ngang Huyền (bản khóa yêu cầu **mặt sắc sảo bình thường, không cạnh tranh Huyền**) | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-ba-hai-vo-be.png`)* |
| `07-kim-anchor.webp` | **Sai khóa nhân vật:** **có ria mép**, da mặt sần impasto nặng, cả hàm răng vàng bóng (bản khóa: **`~38–42t`, KHÔNG ria, KHÔNG kính, bóng rượu, ánh vàng rất nhẹ ở 1 răng**) | **Đã xóa `2026-12-28`** *(thay bằng `kim.png` `ACCEPT_MINOR`)* |
| `08-tan-anchor.webp` | **Sai thang sắc đẹp:** quá đẹp kiểu nam thần, da sần impasto, nhẫn lệch tay (bản `08-tan-anchor-plain.webp` chỉ còn trên Drive) | **Đã xóa `2026-12-28`** *(xem `tan.png` + `boards/board-tan-vp905.png`)* |
| `09-luu-anchor.webp` | **Sai thang sắc đẹp:** mặt kiểu idol trẻ (bản `09-luu-anchor-owner.png` chỉ còn trên Drive) | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-luu.png`)* |
| `10-ba-chu-anchor.webp` | **Sai tạo hình:** vẽ thon gọn sang trọng mặc áo dài nhung (bản khóa: **bà ấm to béo, áo bà ba lụa đen**) | **Đã xóa `2026-12-28`** *(thay bằng `boards/board-ba-am-ba-chu.png`)* |
| `11-kim-huyen-wedding-anchor.png` | **Xung đột:** Kim **đeo kính** (bị cấm) | **Đã xóa `2026-12-28`** *(xem `refs-huyen-owner/ref-01-huyen-burgundy-defiant.jpg`)* |
| `12-huyen-den-do-anchor.png` | **Thiếu góc mặt:** chỉ quay lưng, đầm hở lưng rườm rà; bản khóa cần **áo dài đỏ sẫm cổ đứng, khuyên nụ tròn nhỏ** | **Đã xóa `2026-12-28`** *(xem `refs-huyen-owner/ref-04-huyen-redlight-defiant.jpg`)* |

*(Ghi chú: `neo-anh-trai-Huyen` đã **lỗi thời hoàn toàn** — `0` lần xuất hiện trong `05_SCRIPT.md` bản khóa `2026-12-27`.)*

## 2. Ảnh tham chiếu chung nên đính kèm

- **Khóa mặt & khí chất Huyền chuẩn chủ dự án (`5` giai đoạn `assets/anchors/refs-huyen-owner/` — **bắt buộc dùng làm ref mặt gốc** cho mọi cảnh/bảng đồ của Huyền):**
  - `ref-02-huyen-age16-white.jpg` *(Chặng 1 — ~16t áo dài trắng + nhật ký: ngây thơ nhưng ngẩng cằm bướng nhẹ)*
  - *(Chặng 1b — ~19–20t **chưa tân thời**: áo dài trắng/kem kín đáo, mặt mộc hoặc rất nhẹ, tóc đen dài tự nhiên, trưởng thành hơn tuổi 16 nhưng chưa vào pha áo hồng/son phấn tân thời — lọc ứng viên tại `assets/anchors/candidates/huyen/stage1b-age20-premodern/`)*
  - `ref-05-huyen-cafe-downcast.jpg` *(Chặng 2 — tân thời/cafe áo kem: trầm lắng cúi mắt mong manh)*
  - `ref-01-huyen-burgundy-defiant.jpg` *(Chặng 3 — lấy chồng gấm đỏ vàng: kiêu kỳ, vừa yếu đuối vừa nhìn thẳng thách thức)*
  - `ref-03-huyen-indigo-vulnerable.jpg` *(Chặng 4 — sa cơ/từng trải áo xanh chàm + nhật ký: mệt mỏi nhưng ánh mắt không gãy)*
  - `ref-04-huyen-redlight-defiant.jpg` *(Chặng 5 — phố đèn đỏ: từng trải, ánh mắt bất khuất không xin thương hại)*
- **Phong cách sơn dầu da mịn & ánh sáng chuẩn kênh (`VP-906`, `BP-06` — **chỉ lấy chất sơn dầu/ánh sáng/bảng màu**, KHÔNG copy mặt/áo gile/mũ/sổ tay/khung vuông `1:1`; dùng `bp05-do-*` riêng khi cần khóa bố cục):**
  - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-redlight-interior-male-mood.jpg` *(nội thất tối / ánh sáng ấm `2000×1125`)*
  - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-rainy-hanoi-night-tramway.jpg` *(đêm mưa vàng–xanh lạnh `640×640`)*
  - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-golden-hanoi-courtyard-daylight.jpg` *(nắng vàng ngày `640×640`)*
- **Lưu file sau khi tạo:** chép vào `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/assets/anchors/`.
- **Kích thước đề xuất:** `16:9` widescreen (`1920×1080` hoặc `2048×1152`), nền xám nâu ấm/giấy tối trung tính sạch để tách nhân vật rõ mà vẫn giữ ánh sáng điện ảnh. **Mọi sheet tuyệt đối không vẽ chữ/nhãn tiếng Anh hay tiếng Việt lên ảnh.**

## 3. Tổng hợp số lượng: **`18` anchor cần tạo**

- **Nhóm 1 — Nhân vật chính & tủ đồ cốt lõi (`12` ảnh):**
  1. `huyen-01-identity.png` *(Huyền — mặt gốc 4 góc + 3 mốc tuổi `16 → 20 → 24–26`)*
  2. `huyen-02-outfits-youth-home.png` *(Huyền — học trò quần thâm · học trò quần trắng · áo dài hồng tiệc · đồ ngủ cotton)*
  3. `huyen-03-outfits-marriage-fall.png` *(Huyền — cưới gấm đỏ rượu · xanh ngọc Tam Thanh · áo cánh nâu xó bếp · măng tô xám tàu)*
  4. `huyen-04-outfits-redlight.png` *(Huyền — áo dài đèn đỏ cổ đứng lụa đỏ sẫm, khuyên nụ tròn nhỏ)*
  5. `nguoi-dan-toi.png` *(Tôi / Người dẫn — mặt thường, vét sẫm + góc áo học trò)*
  6. `quy.png` *(Quý — mặt hiền buồn, vét than sẫm + mũ phớt xám + góc áo học trò)*
  7. `ong-phan-cha.png` *(Ông Phán — `~50t`, vét Tây thẳng + góc áo lụa xộc xệch khi say)*
  8. `me-huyen.png` *(Mẹ Huyền — `~45–48t`, áo bà ba nâu ở nhà + áo dài tối đi xa)*
  9. `ba-hai-vo-be.png` *(Bà Hai — `~25–28t`, sắc sảo mặt thường, áo dài kem hoa hồng phấn)*
  10. `luu.png` *(Lưu — `~24t`, gầy hiền mặt thường, áo dài the đen sờn + sơ mi thô)*
  11. `kim.png` *(Kim — `~38–42t`, KHÔNG ria, KHÔNG kính, bóng rượu, ánh vàng nhẹ 1 răng)*
  12. `tan.png` *(Tân — `~32–36t`, mặt thường không tài tử, vét trắng, nhẫn kim cương tay trái)*
- **Nhóm 2 — Nhân vật phụ lặp lại nhiều (`4` ảnh):**
  13. `ba-am-brothel-madam.png` *(Bà ấm `SC-15` — to béo, áo bà ba lụa đen)*
  14. `ba-hoi-chaperone.png` *(Bà Hội `SC-11` — `22` lần nhắc, áo dài nâu khăn choàng)*
  15. `chu-khach-san-saigon.png` *(Chủ KS Sài Gòn `SC-14` — `11` lần nhắc, áo bà ba trắng cổ tàu Nam Bộ)*
  16. `nguoi-hau-nha-kim.png` *(Người hầu nhà Kim `SC-09/10/12/13` — `~40t` mặt thường, áo cánh nâu)*
- **Nhóm 3 — Nhóm bạn `SC-06` & đạo cụ chứng cứ (`2` ảnh — tiết kiệm `6+` prompt lẻ):**
  17. `sc06-ban-tan-thoi-lineup.png` *(Ngân, Paul Sanh, Mai Thiên Tố, Huỳnh Liên, Bích Ngọc, giáo sư khiêu vũ — tất cả mặt thường)*
  18. `props-evidence-sheet.png` *(nhật ký sờn + bút máy, mũ phớt xám, thư đánh máy + sách toán, 2 nhẫn kim cương, gấm đỏ + thước dây, va ly cũ, đôi giày cao gót đen đồng màu)*
- **Cố ý KHÔNG tạo anchor (`0` tốn công):** `CHỦ KÊNH` (`SC-19`, chỉ bóng ngược sáng), `Khách Bạc Liêu` (`SC-14`, giấu sau cửa), `Anh trai Huyền` (`0` lần xuất hiện), và vai 1 cảnh (`thợ may`, `vú già`, `thằng xe`, `bồi` — khóa bằng mô tả thường khi tạo khung).

---

## 4. Toàn bộ `18` Prompt copy-paste (tiếng Anh)

### Nhóm 0 — Bổ sung gấp (`4` bộ đồ còn thiếu của Huyền theo `06_COMIC_PAGE_DIRECTION.md §1b`)

#### 0. `assets/anchors/huyen-outfits-missing.png` — Huyền (đồ ngủ · xanh ngọc · măng tô · KS Sài Gòn)
- **Tham chiếu đính kèm (đúng `1` file):** `assets/anchors/huyen-5-stages-board.png` *(khóa mặt gốc & khí chất vừa yếu đuối vừa thách thức)*.
```text
16:9 widescreen four-column wardrobe reference sheet on a clean seamless muted warm-taupe/olive-grey oil-painted studio backdrop (NO text, NO labels, NO outer borders, NO grid seams). Match the EXACT woman's face, delicate heart-tapered V-soft chin, fragile-yet-defiant dark almond eyes, smooth luminous natural matte skin, realistic 7.2-head proportions, and long glossy wavy black hair past the shoulders from the attached 5-stage reference board. Classical romantic Vietnamese Indochina oil painting; painterly brushwork ONLY on fabrics and backdrop. Show 4 full-body standing views side by side, ONE exact 1930s outfit per column: (1) At-home sleepwear (SC-06/07/09/10): loose modest ivory-cotton long-sleeve high-collar ao canh pajama top with wide dark charcoal sleep trousers, slightly tousled loose long black hair, completely bare face, reed slippers; (2) Highland outing (SC-11): fitted elegant jade-green silk 1930s ao dai, soft off-white wide trousers, gently waved long black hair, subtle red lipstick, low black heels; (3) Train travel & return (SC-13/14/15): worn dark charcoal wool overcoat layered over a crumpled muted grey ao dai, scuffed dark leather shoes, ZERO jewelry, bare tired yet dignified face, carrying one small battered vintage brown leather suitcase; (4) Cheap Saigon hotel room (SC-14): faded pale muted-cream coarse cotton home ao canh blouse, black wide trousers, simple cloth slippers, ZERO jewelry, completely bare face, loose hair past shoulders, vulnerable yet unbowed eyes. Soft upper-left studio key light, grounded contact shadows. Negative: text, labels, watermarks, crusty impasto stucco skin, glossy doll face, jewelry in columns 1/3/4, ao dai in sleepwear column 1, crying/tears, haggard 30+ look, modern zippers/wheels, bun hair.
```

---

### Nhóm 1 — Nhân vật chính & tủ đồ cốt lõi

#### 1. `assets/anchors/huyen-01-identity.png` — Huyền (Identity Master)
- **Tham chiếu đính kèm (tối đa `4` ref):** `refs-huyen-owner/ref-01-huyen-burgundy-defiant.jpg` *(khóa mặt & ánh mắt thách thức chính)* + `ref-02-huyen-age16-white.jpg` *(mốc 16t)* + `ref-03-huyen-indigo-vulnerable.jpg` *(mốc sa cơ mong manh)* + `ong-phan-cha.png` *(chỉ lấy nền warm-taupe liền mạch & bố cục sơn dầu, KHÔNG lấy mặt/vét nam)*. *(Ghi chú: 2 ref còn lại `ref-04-redlight` & `ref-05-cafe` dùng khi tạo bảng đồ `huyen-02` / `huyen-04` và các cảnh tương ứng.)*
```text
16:9 widescreen character identity reference sheet on a clean muted warm-taupe neutral studio backdrop, NO text, NO labels, NO borders, NO cream comic paper. Romantic Vietnamese literary oil painting style matching the attached style reference: smooth, luminous, natural matte skin on faces, neck, and hands; subtle painterly brushwork only on hair edges and muted neutral backdrop. Subject: HUYEN, a Vietnamese heroine in 1930s Hanoi, strikingly beautiful with unforgettable literary duality — BOTH fragile/vulnerable AND quietly defiant/challenging in the very same face (never passive porcelain doll, never hard villain). Realistic human proportions (7.2 head-heights). Sculpted delicate face (refined slender cheekbones and softly defined chin, NOT a bland generic soft oval), straight fine nose, softly arched expressive brows with faint stubborn tension, haunting naturalistic dark-brown eyes (human size, never oversized) carrying glistening restraint — tender hurt right beneath a steady, unblinking, almost daring gaze — dry eyes (no crying), delicately parted muted-rose lips holding quiet pride, long glossy black hair falling naturally past the shoulders in every view, slender poised neck and lightly braced shoulders (fragile frame that refuses to shrink). Show clearly arranged neutral views with identical face and hair: (top row, left to right) front close-up age 16 fresh bare face (innocent curiosity mixed with quiet stubborn chin lift), three-quarter close-up age 20 subtle poise (soft mouth, guarded challenging eyes), profile close-up age 24–26 serene resilient expression (vulnerable softness around lips/eyes paired with an unyielding steady gaze — still strikingly beautiful and dignified, never haggard), and relaxed neutral head-and-shoulders turn holding that quiet fragile-yet-defiant presence; (bottom row) standing neutral front, side profile, three-quarter, and back view in a simple plain ivory high-collar tunic and dark trousers so ONLY her face, proportions, hair length, and fragile-yet-defiant posture are anchored. Soft directional warm studio key light from upper-left with consistent contact shadows. Negative: text, letters, numbers, labels, watermarks, bland generic sweet oval doll face, passive vacant stare, crusty impasto stucco skin, glossy plastic face, anime/chibi eyes, wrinkles/haggard 30+ look, hair in a bun, crying/tears, aggressive scowl, sexualized pose, uneven eye proportions.
```

#### 2. `assets/anchors/huyen-02-outfits-youth-home.png` — Huyền (Wardrobe A: học trò, tiệc hồng, đồ ngủ)
- **Tham chiếu đính kèm:** `huyen-01-identity.png` *(khóa mặt & tóc dài)* + `style-ref-golden-hanoi-courtyard-daylight.jpg` *(`BP-06` style, không copy bố cục/khung vuông)*.
```text
16:9 widescreen four-panel wardrobe reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO frame borders. Match the attached HUYEN identity sheet exactly for face (sculpted delicate cheekbones, softly defined chin, BOTH fragile/vulnerable AND quietly defiant/challenging eyes — never a bland passive doll), realistic 7.2-head proportions, smooth luminous matte skin, dry eyes, and long glossy black hair past the shoulders. Romantic Vietnamese literary oil painting, impasto texture ONLY on fabrics and neutral backdrop. Show HUYEN full-body standing/seated side by side across 4 distinct 1930s Hanoi real-life contexts with zero outfit mixing: (1) Age 16 schoolgirl: crisp plain white silk ao dai, DARK black/charcoal wide trousers (NOT white), bare face, wooden clogs, holding worn brown leather satchel, vulnerable slight frame with quiet questioning chin lift. (2) Age 17–18 conflict turning point: white silk ao dai with brand-new WHITE wide trousers, bare face, wooden clogs, gripping satchel strap firmly with steady daring gaze. (3) Age 19–20 modern afternoon outing: fitted dusty-rose pink 1930s ao dai, pale pink trousers, gentle waved long black hair, subtle light lipstick, modest low black leather heels, small burgundy clutch, poised yet guarded smileless eyes. (4) At home night/morning sleepwear: loose modest ivory-cotton long-sleeve high-collar ao canh pajama top with dark wide sleep trousers, slightly tousled loose long hair, completely bare face, reed slippers (NO ao dai), tender vulnerable posture hugging herself slightly yet meeting the viewer with calm unyielding eyes. Consistent soft upper-left lighting, grounded contact shadows. Negative: text, labels, watermarks, bland vacant doll face, crusty skin, anime face, modern zippers/watches, crying, high-slit revealing cut, swapping pants colors.
```

#### 3. `assets/anchors/huyen-03-outfits-marriage-fall.png` — Huyền (Wardrobe B: cưới, xanh ngọc, xó bếp, măng tô)
- **Tham chiếu đính kèm:** `huyen-5-stages-board.png` *(khóa mặt & tóc dài)* + `refs-huyen-owner/ref-01-huyen-burgundy-defiant.jpg` *(tông gấm đỏ vàng cưới)* + `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, không copy mặt/gile/mũ/sổ)*.
```text
16:9 widescreen four-panel wardrobe reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO frame borders. Match the attached HUYEN identity sheet exactly for face (sculpted delicate cheekbones, softly defined chin, BOTH fragile/vulnerable AND quietly defiant/challenging eyes), realistic 7.2-head proportions, smooth luminous matte skin, dry dignified eyes, and long black hair past shoulders (never haggard or aged beyond 24–26). Romantic Vietnamese literary oil painting, painterly impasto ONLY on fabrics and backdrop. Four full-body 1930s contexts, one exact outfit per column: (1) Wedding bride: deep burgundy-red silk brocade ao dai embroidered with muted gold motifs, antique-gold wide trousers, refined gold pendant necklace, red lipstick, composed fragile-yet-unbroken expression (no tears, no catalog smile). (2) Highland outing: elegant jade-green silk fitted 1930s ao dai, soft pale trousers, gently waved long black hair, red lipstick, black heels, soft yearning mixed with guarded pride. (3) Kitchen/scullery servant punishment: faded coarse brown cotton home ao canh blouse and black trousers, completely bare face, ZERO jewelry, low simple loose tie keeping long hair past shoulder line, tired slender frame refusing to bow her head. (4) Long-distance train travel & return: worn dark charcoal wool overcoat layered over a crumpled muted grey ao dai, worn scuffed dark leather shoes, ZERO jewelry, bare tired face, carrying one small battered vintage leather suitcase, eyes wounded yet fiercely unbowed. Consistent upper-left key light and grounded shadows. Negative: text, labels, watermarks, bland passive doll face, crusty stucco skin, glossy look, jewelry in outfits 3–4, crying, haggard 35+ face, modern luggage wheels, zippers.
```

#### 4. `assets/anchors/huyen-04-outfits-redlight.png` — Huyền (Wardrobe C: đêm đèn đỏ `SC-01`, `SC-16–17`)
- **Tham chiếu đính kèm:** `huyen-5-stages-board.png` *(khóa mặt & tóc)* + `refs-huyen-owner/ref-04-huyen-redlight-defiant.jpg` *(tông đỏ đèn ấm)* + `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style ánh sáng đèn đỏ, không copy mặt/gile/mũ/sổ)*.
```text
16:9 widescreen character state reference sheet on a dark muted warm-charcoal backdrop kissed by subtle warm red-amber rim light from the right, NO text, NO labels, NO borders. Match the attached HUYEN identity sheet exactly: Vietnamese woman age 24–26, strikingly beautiful with unforgettable literary duality — BOTH vulnerable/wounded underneath AND quietly defiant/challenging in her steady unblinking eyes and slightly lifted chin — realistic 7.2-head proportions, smooth luminous matte skin, dry fearless eyes, red lipstick, long glossy black hair worn loose past the shoulders. Exact locked costume: modest tailored dark crimson-red silk 1930s ao dai with HIGH standing collar and fitted waist (opaque dignified silk, NOT sheer open-back gown), tiny simple round gold stud earrings ONLY (no dangling earrings, no hair ornaments, no heavy necklaces), dark trousers. Show 4 views: full-body front standing poised (slender yet unyielding), full-body three-quarter, close-up front face looking straight back as if refusing to be judged, and seated side-three-quarter profile resting one hand beside a worn 1930s cloth-bound diary. Painterly brushwork ONLY on silk folds and dark backdrop. Negative: text, labels, watermarks, bland sweet oval doll face, sheer/revealing dress, open back, dangling earrings, hairpins, crusty skin, glossy plastic face, tears/crying, cigarettes, melodramatic seduction pose.
```

#### 5. `assets/anchors/nguoi-dan-toi.png` — Tôi / Người dẫn
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style da mịn matte, KHÔNG copy mặt/gile/mũ/sổ; **KHÔNG** đính `03-nguoi-ke-toi-anchor.jpg` cũ)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting with smooth natural matte skin and painterly brushwork only on fabric/backdrop. Subject: NARRATOR ("TOI"), a young Vietnamese intellectual/writer in 1930s Hanoi, age 24–26, ordinary unremarkable pleasant face (definitely NOT movie-star handsome, never outshining the heroine), average slender build (7.2 head-heights), neat short parted black hair, observant calm eyes, quiet witness posture. Main outfit: modest dark charcoal-brown tailored 1930s wool suit, off-white shirt, dark tie, worn brown leather oxford shoes. Include 5 clear views: full-body front, side profile, three-quarter, back, and close-up front/3-4 face holding a small worn brown cloth-bound notebook and vintage black fountain pen. Plus one small waist-up inset showing his teenage age-16 schoolboy look: plain crisp white cotton button-up shirt, no tie, bare youthful face. Soft upper-left light, consistent contact shadows. Negative: text, labels, watermarks, handsome model/actor jawline, beige luxury suit, crusty impasto skin, glasses, fedora, anime/glossy face.
```

#### 6. `assets/anchors/quy.png` — Quý
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ)* + `boards/board-quy.png` *(nếu có cục bộ; `02-quy-anchor.png` cũ đã xóa khỏi repo)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on clothing/backdrop. Subject: QUY, a Vietnamese scholar friend in 1930s Hanoi, age 24–26, slightly stocky medium-short build (7 head-heights), plain earnest round-oval face, slightly drooping eyebrows, melancholic wistful dark eyes, neat short black hair (definitely ordinary, not handsome). Main outfit: dark charcoal 1930s three-piece suit, off-white shirt, dark tie, slightly worn classic GREY wool fedora with dark ribbon, modest brass pocket-watch chain across vest. Show 5 clear views: full-body front wearing fedora, side profile, three-quarter holding grey fedora to chest, back view, and close-up headshots (one with fedora, one bareheaded showing hairline). Plus one small waist-up inset of his age-16 schoolboy look in plain white cotton shirt. Soft upper-left lighting, grounded shadows. Negative: text, labels, watermarks, movie-star face, crusty stucco skin, glossy plastic face, brown/beige suit, crying, modern attire.
```

#### 7. `assets/anchors/ong-phan-cha.png` — Ông Phán (Cha Huyền)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **tuyệt đối KHÔNG** đính `04-cha-huyen-ong-phan-anchor.jpg` cũ)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on fabric and backdrop. Subject: ONG PHAN (Huyen's father), a strict patriarchal Vietnamese colonial clerk in 1930s Hanoi, AGE 50 (vigorous middle-aged, NOT elderly 70), ordinary stern weathered square-oval face, dark hair with only slight silver at the temples, thick brows, clean-shaven or very faint neat stubble (NO long goatee, NO elderly beard), firm upright posture (7.2 head-heights), NO cane. Main outfit: crisp pressed dark-grey Western tailored 1930s wool suit, stiff white collar, dark tie, polished black leather shoes. Show 5 views: full-body front, side profile, three-quarter, back, and close-up stern face. Plus one small waist-up late-night drunk variant inset: wrinkled half-unbuttoned pale silk traditional shirt, slightly disheveled hair, flushed stern face. Soft upper-left light, contact shadows. Negative: text, labels, watermarks, khan xep turban, traditional ao dai tunic, walking cane, elderly 65–75 look, grey goatee beard, glasses, crusty stucco skin, glossy doll face.
```

#### 8. `assets/anchors/me-huyen.png` — Mẹ Huyền
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ)* + `boards/board-me-huyen.png` *(nếu có cục bộ; `05-me-huyen-anchor.jpg` cũ đã xóa khỏi repo)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on fabrics/backdrop. Subject: HUYEN'S MOTHER, a meek resigned middle-aged Vietnamese woman in 1930s Hanoi, age 45–48, plain gentle tired face with soft fine age lines, eyes lowered calmly, black hair parted neatly into a low tidy chignon bun (subtle plain dark fabric headband/khan van optional). Show 2 exact outfits clearly separated: (left half, 3 views: front, side, 3/4) everyday HOME outfit — plain dark-brown cotton ao ba ba blouse over black wide trousers, simple cloth slippers, holding sewing needle/cloth or white handkerchief; (right half, 2 views: front leaving home, close-up face) OUTING/DEPARTURE outfit — modest plain dark charcoal-brown traditional ao dai with off-white trousers, carrying a small cloth-tied bundle (tay nai). Realistic 7-head proportions, grounded contact shadows. Negative: text, labels, watermarks, crusty impasto skin, glossy plastic face, glamorous youthful face, bright floral prints, jewelry, crying/screaming.
```

#### 9. `assets/anchors/ba-hai-vo-be.png` — Bà Hai (Vợ bé của cha)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **KHÔNG** đính `06-vo-be-cua-cha-anchor.png` để tránh lỗi đẹp ngang Huyền)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on silk/backdrop. Subject: BA HAI (the father's young second wife), 1930s Hanoi, age 25–28, sharp-featured ORDINARY woman (shrewd, slightly smug eyes, thinner lips, distinct everyday Vietnamese face — deliberately NOT stunningly beautiful and NOT rivaling the heroine), slim average build (7.1 head-heights), black hair gathered into a tight neat low bun with one simple dark hairpin. Exact costume: cream-ivory 1930s silk ao dai patterned with muted blush-pink florals, cream-white wide trousers, pointed dark cloth/leather slippers, tiny modest pearl studs, holding one bamboo folding fan. Show 5 views: full-body front, side profile, three-quarter slowly fanning, back, and close-up sharp-eyed face. Consistent soft upper-left lighting, grounded contact shadows. Negative: text, labels, watermarks, movie-star beauty, heroine-level face, crusty stucco skin, glossy doll look, modern makeup, red ao dai.
```

#### 10. `assets/anchors/luu.png` — Lưu (Anh họ nghèo)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **KHÔNG** đính `09-luu-anchor.webp` kiểu idol cũ)*. *(Ghi chú: nếu chủ dự án còn giữ `09-luu-anchor-owner.png` từ Drive thì đính ảnh đó để giữ đúng mặt đã chốt `2026-12-23`.)*
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on worn cloth/backdrop. Subject: LUU, a poor studious Vietnamese cousin in 1930s Hanoi, age 24, thin slightly gaunt narrow shoulders (7.2 head-heights), PLAIN gentle humble face, soft slightly tired dark eyes, straight unstyled short black hair (definitely NOT a handsome idol or K-drama boy). Main outfit: worn faded black traditional ao dai the tunic over plain off-white wide trousers, simple coconut-fiber sandals (dep dua), carrying a battered cloth-bound mathematics textbook. Show 4 full-body/close views in main outfit (front, side profile, 3/4 holding book to chest, close-up quiet face). Plus 1 waist-up indoor night variant inset: simple worn off-white coarse cotton button-up shirt (no tunic). Consistent soft warm upper-left light, grounded shadows. Negative: text, labels, watermarks, handsome idol face, sharp model jaw, modern hair styling, shiny leather shoes, glasses, crusty stucco skin, wealthy suit.
```

#### 11. `assets/anchors/kim.png` — Kim (Chồng Huyền)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **tuyệt đối KHÔNG** đính `07-kim-anchor.webp` hay `11-kim-huyen-wedding-anchor.png` vì có ria/kính)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin (no crusty texture), painterly brushwork only on clothing/backdrop. Subject: KIM, a wealthy self-satisfied Vietnamese colonial clerk in 1930s Hanoi, age 38–42, slightly stocky thick-necked build (7.1 head-heights), plain fleshy ordinary face with a subtle warm flushed sheen from alcohol, completely CLEAN-SHAVEN (ZERO mustache, ZERO beard), NO eyeglasses of any kind, slicked-back dark hair (no grey hair). Show 5 clear views: full-body front, side profile, three-quarter smugly crossing arms, back, and two close-up headshots — one closed-mouth smirk and one slight grin revealing ONLY a faint yellowish glint on one side tooth (subtle, NOT a row of bright gold teeth). Main outfit: tailored rich slate-grey 1930s Western three-piece suit, crisp shirt, silk tie, modest gold wristwatch, dark fedora held in one hand. Include one small waist-up inset of expensive dark-ivory silk pajama top for bedroom scenes. Consistent upper-left key light, grounded shadows. Negative: text, labels, watermarks, mustache, facial hair, eyeglasses, spectacles, full row of gold teeth, grey elderly hair, handsome actor face, crusty impasto skin, glossy plastic face.
```

#### 12. `assets/anchors/tan.png` — Tân (Người tình giàu)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **tuyệt đối KHÔNG** đính `08-tan-anchor.webp` kiểu nam thần cũ)*. *(Ghi chú: nếu còn file `08-tan-anchor-plain.webp` trên Drive thì đính kèm.)*
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on crisp suit linen and backdrop. Subject: TAN, a slick wealthy Vietnamese businessman in 1930s Hanoi, age 32–36, medium-average fit build (7.2 head-heights), PLAIN ORDINARY everyday Vietnamese face with slightly calculating narrow eyes and smooth polite half-smile (deliberately NOT handsome, NOT a movie-star leading man — all charm comes solely from crisp wealth, tailoring, and poise), neatly combed glossy black hair, clean-shaven, NO glasses. Exact costume: immaculate cream-WHITE tailored 1930s double-breasted Western suit, crisp shirt, silk tie, polished brown/white spectator or tan leather shoes, ONE clear diamond ring worn strictly on the LEFT hand (pinky or ring finger — never on right hand), vintage brass car key. Show 5 views: full-body front, side profile, three-quarter casually resting left hand to show diamond ring, back, and close-up face. Plus one small waist-up inset seated holding a classical wooden violin. Soft upper-left lighting, contact shadows. Negative: text, labels, watermarks, handsome actor/model face, sharp sculpted jaw, ring on right hand, mustache, glasses, crusty stucco skin, glossy doll look.
```

---

### Nhóm 2 — Nhân vật phụ lặp lại nhiều (`SC-09..SC-15`)

#### 13. `assets/anchors/ba-am-brothel-madam.png` — Bà ấm (`SC-15`, phố đèn đỏ)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ; **KHÔNG** đính `10-ba-chu-anchor.webp` bản thon gọn sang trọng cũ)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on fabric/backdrop. Subject: BA AM, a stout heavy-set middle-aged brothel madam in 1930s Hanoi red-light district, age 46–52, broad sturdy shoulders and heavy build (6.8 head-heights), plain shrewd worldly round face, calculating calm eyes, black hair tied tightly in a practical low bun with simple comb. Exact locked costume: modest loose BLACK silk traditional ao ba ba blouse over wide BLACK silk trousers (strictly ALL BLACK, never red), practical dark cloth slippers, holding a worn cloth-bound debt ledger and a small iron key ring. Show 4 clear views: full-body front blocking space solidly, side profile, three-quarter holding ledger, and close-up calculating face. Soft warm upper-left light, grounded contact shadows. Negative: text, labels, watermarks, red ao dai, slim glamorous figure, seductive pose, heavy jewelry, crusty stucco skin, anime/glossy face.
```

#### 14. `assets/anchors/ba-hoi-chaperone.png` — Bà Hội (`SC-11`, `22` lần nhắc)
- **Tham chiếu đính kèm:** `style-ref-golden-hanoi-courtyard-daylight.jpg` *(`BP-06` style ánh sáng ngày, không copy khung vuông `1:1`)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on clothing/backdrop. Subject: BA HOI, a kind plain elderly Vietnamese female chaperone in 1930s northern Vietnam, age 58–65, slightly plump soft posture (6.6 head-heights), warm gentle ordinary face with natural soft age lines, thinning grey-streaked hair tucked under a simple dark fabric headscarf/khan van. Exact costume: plain modest earthy-brown traditional ao dai over off-white wide trousers, soft draped muted grey-beige knitted shawl across shoulders, plain dark flat slippers. Show 4 clear views: full-body front, side profile, three-quarter gentle smile, and seated dozing/sleeping pose wrapped in shawl under calm repose (used for the ironic hillside chaperone scene). Soft warm upper-left light, grounded contact shadows. Negative: text, labels, watermarks, glamorous face, modern coat, jewelry, crusty stucco skin, caricature wrinkles, glossy face.
```

#### 15. `assets/anchors/chu-khach-san-saigon.png` — Chủ khách sạn Sài Gòn (`SC-14`, `11` lần nhắc)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style `2000×1125`, KHÔNG copy mặt/gile/mũ/sổ)*.
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on cotton fabric/backdrop. Subject: SAIGON HOTEL OWNER, a Southern Vietnamese middle-aged man in 1930s Saigon, age 45–52, moderately stout rounded belly (6.9 head-heights), plain fleshy smiling-but-calculating face, shrewd narrow eyes, short neat receding black hair, clean-shaven, NO glasses. Exact costume: loose white Southern-style Mandarin-collar cotton ao ba ba shirt (slightly open top button only), loose dark cotton trousers, practical leather sandals, holding a small brass room key or old paper ledger. Show 4 clear views: full-body front standing casually, side profile, three-quarter leaning forward with falsely polite smile, and close-up shrewd face. Soft warm directional light, grounded contact shadows. Negative: text, labels, watermarks, Northern Western suit, handsome face, mustache, glasses, crusty stucco skin, modern polo shirt, anime/glossy look.
```

#### 16. `assets/anchors/nguoi-hau-nha-kim.png` — Người hầu nhà Kim (`SC-09, 10, 12, 13`)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style `2000×1125`, KHÔNG copy mặt/gile/mũ/sổ)*. *(Ghi chú: nếu còn file `14-nguoi-hau-anchor.webp` trên Drive thì đính kèm.)*
```text
16:9 widescreen character reference sheet on a clean muted warm-taupe neutral backdrop, NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on coarse cotton/backdrop. Subject: KIM HOUSEHOLD MAID, a plain working-class Vietnamese woman in 1930s Hanoi, age 38–42, ordinary humble tired face (deliberately plain and modest, never glamorous or rivaling the heroine), average wiry build (6.8 head-heights), black hair tied neatly into a tight low working bun. Exact costume: plain faded coarse brown cotton ao canh blouse, black wide trousers, simple dark cloth shoes/bare ankles, ZERO jewelry, carrying a round wooden tea tray with plain ceramic cups or a traditional straw broom. Show 4 clear views: full-body front, side profile carrying tray, three-quarter looking downward politely, and close-up plain face. Soft upper-left lighting, grounded contact shadows. Negative: text, labels, watermarks, pretty heroine face, silk ao dai, jewelry, makeup, crusty stucco skin, glossy plastic face.
```

---

### Nhóm 3 — Nhóm bạn `SC-06` & Đạo cụ chứng cứ (tiết kiệm `6+` prompt lẻ)

#### 17. `assets/anchors/sc06-ban-tan-thoi-lineup.png` — Nhóm bạn tân thời & giáo sư khiêu vũ (`SC-06`)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style `2000×1125`, KHÔNG copy mặt/gile/mũ/sổ)*.
```text
16:9 widescreen ensemble reference lineup of 6 distinct secondary 1930s Hanoi characters standing comfortably spaced in ONE clean horizontal studio row on a muted warm-taupe backdrop (strictly a costume/identity reference lineup — NOT a movie scene), NO text, NO labels, NO borders. Romantic Vietnamese literary oil painting, smooth natural matte skin, painterly brushwork only on fabrics/backdrop. Every character MUST have an ordinary everyday Vietnamese face (NO stunning beauty rivaling the heroine, realistic 7–7.2 head-heights, shared human scale): (1) NGAN: young woman ~20, plain friendly face, modest modern pastel-blue 1930s ao dai, short wavy bob; (2) PAUL SANH: young man ~23, plain slick grinning face, overly dandy navy Western suit with pocket square; (3) MAI THIEN TO: young woman ~20, plain sharp face, ROUND WHITE-RIMMED EYEGLASSES, bright lipstick, modest patterned ao dai; (4) HUYNH LIEN: young woman ~21, ordinary bold face, flashy saturated YELLOW 1930s ao dai; (5) BICH NGOC: young woman ~21, slightly Westernized curled hair and dressy cream-green 1930s silk dress (ordinary features, NOT movie-star beauty); (6) DANCE TEACHER: middle-aged man ~40, plain tired slick face, plain dark Western suit, shiny black dress shoes. Consistent soft upper-left key light and grounded contact shadows. Negative: text, labels, watermarks, heroine-level stunning faces, anime/doll proportions, modern 2020s clothes, crusty impasto skin.
```

#### 18. `assets/anchors/props-evidence-sheet.png` — Bảng khóa đạo cụ chứng cứ (`DEF-6`)
- **Tham chiếu đính kèm:** `style-ref-redlight-interior-male-mood.jpg` *(`BP-06` style, KHÔNG copy mặt/gile/mũ/sổ)* + tùy chọn `bp05-do-01` *(`BP-05`, chỉ lấy phản chiếu vật liệu kính/kim loại)*.
```text
16:9 widescreen neatly arranged object prop reference sheet on a clean muted dark warm-wood tabletop backdrop, NO people, NO text, NO readable letters, NO brand logos, NO labels, NO borders. Romantic Vietnamese literary oil painting, rich tactile brushwork on wood/paper/cloth with physically grounded contact shadows and consistent upper-left warm lighting. Show 8 distinct recurring 1930s Hanoi story props clearly separated: (1) one worn cloth-bound hardcover personal diary (faded brown-olive spine, aged blank/unreadable cursive pages) beside one vintage black fountain pen; (2) one slightly battered classic grey wool fedora with dark ribbon; (3) one aged cream envelope with plain illegible blurred ink markings beside a worn mathematics textbook; (4) two matching vintage diamond rings resting separately on dark cloth; (5) one folded bolt of deep burgundy-gold silk brocade fabric beside a coiled cloth tailor's measuring tape; (6) one small battered vintage brown leather suitcase with tarnished brass clasps; (7) ONE MATCHING PAIR of classic 1930s black leather women's low-heeled shoes (IDENTICAL deep black color and shape on BOTH left and right shoe); (8) one weathered antique brass pocket watch on a short chain. Negative: text, readable words, Vietnamese/English titles, watermarks, mismatched left/right shoe colors, modern luggage wheels, zippers, smartphones, glowing magic effects.
```

---

## 5. Quy trình khi chủ dự án trả ảnh

1. **Còn cần tạo ngay** tại `assets/anchors/`: **`#0 huyen-outfits-missing.png`**, **`#14 ba-hoi-chaperone.png`**, **`#15 chu-khach-san-saigon.png`**, và **`#17 sc06-ban-tan-thoi-lineup.png`** *(biến thể phụ nhỏ tùy chọn: Lưu sơ mi trắng thô `SC-07`, Mẹ áo dài tối mang tay nải `SC-03.01`, Người dẫn sơ mi học trò `SC-02`; nhóm pilot `#1/#7/#11/#12` đã có mặt trên đĩa; các vai khác đã có `boards/` `4K` — xem [assets/anchors/README.md](../../assets/anchors/README.md))*.
2. Khi nhận ảnh về, chuyển thẳng sang kiểm tra độc lập bằng **`image-qa`** (`DEF-1..DEF-8`, soi đủ kích thước thật — đặc biệt kiểm tra: Kim **không ria/không kính**, Ông Phán **`~50t` vét thẳng**, Tân **mặt thường + nhẫn tay trái**, Huyền **da mịn matte + tóc dài đúng tuổi**, đôi giày **đồng màu đen**, và **không có chữ bịa**).
3. Chỉ sau khi `image-qa` báo `PASS` và chủ dự án chốt mắt (`owner-approved`), mới cập nhật `asset-register.md` / Drive và chuyển sang tạo `MASTER_KF` cho tập phim.
