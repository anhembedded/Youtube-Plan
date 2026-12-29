# Bộ Prompt Tạo Anchor Nhân Vật & Đạo Cụ Mới — *Lão Hạc* (`AMN-16`, `2026-12-29`)

> **Mục đích:** Tạo mới bộ anchor sạch nền, không chữ/nhãn pill, đúng phong cách **`VP-906` / `BP-06`** (sơn dầu văn học Đông Dương, **da/tay mịn matte tự nhiên**, impasto chỉ ở tóc/vải/gỗ/nền) để thay thế các bảng cũ `neo-nhan-vat/` (vốn ghép nhiều ô kèm nhãn pill dưới chân) và sẵn sàng cắt solo vào `assets/anchors/boards/`.
>
> **Cách dùng:** Chủ dự án tự tạo ảnh bằng công cụ ngoài và lưu về đúng đường dẫn `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lao-hac-nam-cao/assets/anchors/<tên-file>.png`. Sau đó cắt solo từng ô sạch người lạ nếu dùng làm `image ref` cho từng cảnh `subframes/*.md`.

## 1. Quy tắc ảnh tham chiếu đính kèm (đúng `≤ 4` ảnh/lượt)

- **Chỉ đính `1` ảnh `STYLE REF` (`BP-06`) từ kho chung kênh** để khóa nét cọ & chất sơn dầu da mịn:
  - **Ngoại cảnh ban ngày / sáng dịu:** `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-golden-hanoi-courtyard-daylight.jpg`
  - **Ánh sáng đèn dầu tối / nội thất ấm:** `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-redlight-interior-male-mood.jpg`
  - **Mưa lạnh / đêm xanh chàm:** `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/samples/style-ref-rainy-hanoi-night-tramway.jpg`
- **Bắt buộc chép kèm câu khóa chặn đô thị hóa khi dùng `BP-06`:**
  > *`Use reference ONLY for painterly Indochine oil brushwork, atmospheric lighting, and smooth matte skin texture. DO NOT copy modern urban Hanoi streets, red-light glamour, western suits, vests, fedora hats, diaries, or square 1:1 crop.`*
- **Thông số chung mọi sheet:** tỷ lệ **`16:9` widescreen** (`1920×1080` hoặc `2048×1152`), nền xám nâu ấm trung tính phẳng sạch (giúp tách cắt solo không dính viền ô), **KHÔNG chữ, KHÔNG nhãn tên, KHÔNG mũi tên, KHÔNG khung comic, KHÔNG watermark**.
- **Lưu ý riêng `02-lao-hac-rituals-outfits.png` và `07-con-trai-lao-hac.png`:** tạo **`01`** trước rồi đính làm `identity ref` cho **`02`** (giữ cùng khuôn mặt) và **`07`** (Con trai mang nét trẻ của Lão Hạc). Các bảng còn lại (`03–06, 08–14`) tạo độc lập với `BP-06`.

## 2. Danh mục **`14` bảng anchor** (`LH-NV-01..12` + quần chúng & `14` đạo cụ)

| # | Tên file lưu (`assets/anchors/`) | Nhân vật (`LH-NV-*`) | Cảnh trọng yếu | Ghi chú khóa |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `01-lao-hac-identity-stages.png` | `LH-NV-01` Lão Hạc (mặt & `3` trạng thái) | `SC02–83` | `~60–65t`, gầy khắc khổ, râu thưa bạc |
| 2 | `02-lao-hac-rituals-outfits.png` | `LH-NV-01` Lão Hạc (dịp lễ & ốm) | `SC12, 23, 31–34, 72–80` | **Check #5:** `SC23` áo dài nâu + khăn xếp đen cũ |
| 3 | `03-cau-vang-stages.png` | `LH-NV-02` Cậu Vàng | `SC02–50` | Chó vàng ta thật, không hoạt hình hóa |
| 4 | `04-ong-giao-identity-outfits.png` | `LH-NV-03` Ông giáo | Toàn tập, `SC07/85/91` | Mặt thường trí thức nghèo, kèm khăn tang `SC85` |
| 5 | `05-vo-ong-giao.png` | `LH-NV-04` Vợ ông giáo | `SC05, 09, 25, 32, 85, 90, 92` | `~28–35t`, mặt hiền thực tế, kèm khăn tang `SC85` |
| 6 | `06-binh-tu.png` | `LH-NV-05` Binh Tư | `SC01, 18, 67, 77–89` | Nông dân plain, **không** vẽ mặt ác quỷ |
| 7 | `07-con-trai-lao-hac.png` | `LH-NV-06` Con trai Lão Hạc | `SC12, 16` (hồi tưởng) | `~20–24t`, nét giống Lão Hạc trẻ |
| 8 | `08-co-gai-hoi-tuong-sc12.png` | `LH-NV-12` Cô gái (hồi tưởng) | `SC12` | Áo tứ thân nâu non, váy đụp đen, **0 trang sức vàng cưới** |
| 9 | `09-nguoi-ban-ca-nam.png` | `LH-NV-08` Người bán cá | `SC08, 59` | **NAM (`chú`) — CẤM vẽ nữ!** |
| 10 | `10-hoc-tro-lop-hoc.png` | `LH-NV-09` Học trò lớp ông giáo | `SC07, 43, 66, 91` | Bé trai `~8–11t` chính + bạn làng |
| 11 | `11-nguoi-mua-cau-vang.png` | `LH-NV-10` Người mua Cậu Vàng | `SC49, 50` | Nam bình thường thản nhiên, dây thừng gai |
| 12 | `12-nguoi-ga-mua-vuon.png` | `LH-NV-11` Người gạ mua vườn | `SC36, 89` | Áo dài vải the xám bóng, đối lập giai cấp |
| 13 | `13-hang-xom-va-dao-cu.png` | `LH-NV-07` Hàng xóm + `8` đạo cụ | Toàn tập | `4` dân làng plain + `8` đạo cụ cốt lõi |
| 14 | `14-dao-cu-bo-sung.png` | Đạo cụ lặp lại (`6` món) | `SC08/11/15/24/32/34/46/59/66/72/73/76/87/89/90` | Gói cá lá chuối, bát cháo, lá thư, cuốc, chổi tre, gậy tre |

*(Cố ý KHÔNG tạo anchor cho: Nhà gái `SC12`, chủ thuê việc, người đưa thư — chỉ nhắc thoại, không cần vẽ mặt riêng.)*

---

## 3. Toàn bộ `14` Prompt copy-paste (tiếng Anh)

### 1. `01-lao-hac-identity-stages.png` — Lão Hạc (`LH-NV-01`, mặt gốc & `3` chặng đời thường)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm muted grey-brown studio background, 16:9 widescreen, generous spacing between poses with NO panel borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil painting style matching reference brushwork ONLY (DO NOT copy urban streets, vests, hats, red-light glamour, or square 1:1 crop). Smooth natural matte skin on face, neck, and hands; subtle impasto brushwork ONLY in cloth, hair, and background. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Old rural northern Vietnamese peasant man (Lao Hac), age 62-65, very lean weathered wiry frame, deeply lined gentle tired face, thin wispy grey-white goatee and thin short-cropped grey hair, dark warm humble eyes filled with quiet dignity and unspoken sorrow, bare feet calloused from soil.

Four cleanly separated full-body/bust poses left to right:
1. Front-facing head-and-shoulders neutral calm portrait, wearing a neat old faded dark-brown coarse cotton buttoned shirt (ao canh vai tho nau sam).
2. Three-quarter profile head-and-shoulders quiet weary expression looking slightly off-camera, wearing the same faded dark-brown shirt.
3. Full-body standing pose (healthy early act, SC02-25): slightly stooped gentle posture, old dark-brown coarse cotton shirt with chest placket (cua ga) and knotted cloth frog-knot buttons (cuc vai), rolled deep-crotch wide-leg black drawstring trousers (quan la toa), barefoot.
4. Full-body standing pose (thin worn later act, SC55-68): noticeably thinner shoulders, heavily faded patched earthy-brown shirt with visible hand-sewn shoulder patch and cloth frog-knot buttons (cuc vai), worn rolled black wide-leg drawstring trousers (quan la toa), barefoot, hands resting calmly.

Restrained literary realism, humble northern Vietnamese village 1940s, no theatrical grimacing, no cartoon exaggeration, no glossy plastic skin, no stucco impasto on face.
```

### 2. `02-lao-hac-rituals-outfits.png` — Lão Hạc (`LH-NV-01`, tạo hình nghi lễ, ốm & sạch sẽ cuối đời)
- **Ref:** `01-lao-hac-identity-stages.png` *(identity ONLY — do NOT lock bare head or daily shirt)* + `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Costume and state reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing between poses, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop); smooth matte skin and hands; subtle impasto only on cloth and background. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Same elderly northern Vietnamese man from identity reference (age 62-65, very lean, thin grey-white goatee, gentle dignified weathered face). Face identity ONLY — change headwear and outfits exactly as specified for each occasion:

Four cleanly separated poses left to right:
1. Death anniversary ceremony (SC23): clean neatly buttoned long dark-brown coarse cotton traditional tunic (ao dai vai tho nau sam), worn black pleated cotton turban wrap (khan xep den cu) neatly on head, black cotton trousers, barefoot, serene solemn upright posture.
2. Failed modest betrothal memory (SC12): cleanest patched dark-brown long-sleeved cotton shirt buttoned up to collar with chest placket (cua ga) and traditional knotted cloth frog-knot buttons (cuc vai), deep-crotch wide-leg black drawstring trousers (quan la toa), bare head, barefoot, wistful humble face.
3. Sick in bed (SC31-34): rumpled loose dark-brown old cotton shirt slightly open at collar, thin faded grey cotton blanket (chan chien xam) draped over shoulders while seated weakly, sparse messy grey hair, pale tired face with dry lips.
4. Unusually neat final days (SC72-80): cleanest dark-brown long-sleeved cotton shirt neatly buttoned and smoothed, tidy combed hair and trimmed beard, pressed black trousers, barefoot, eerily calm composed dignity.

No modern clothes, no bright saturated colors, no jewelry, no theatrical crying, no text anywhere.
```

### 3. `03-cau-vang-stages.png` — Cậu Vàng (`LH-NV-02`, chó vàng ta Việt Nam)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Animal character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing between poses, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil painting style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Soft natural fur texture with expressive dark soulful eyes — strictly realistic Vietnamese native dog (cho vang ta), ZERO cartoon or Pixar anthropomorphism.

Subject: Medium-sized lean native northern Vietnamese yellow village dog (cho co vang ta, 10-20 kg), tall slender agile build, short sleek flat straw-gold coat close to skin (suitable for humid northern Vietnam — NOT fluffy double coat), long slender V-shaped tapered muzzle (NOT fox-faced or bear-faced), thin mobile triangular shell-like ears, long gently curved crescent shrimp tail (duoi tom — NOT tightly curled over back), gentle loyal dark brown eyes.

Four cleanly separated poses left to right:
1. Healthy sitting upright facing three-quarter view (SC02-25): attentive thin ears perked, calm trusting gaze, sleek healthy golden-yellow coat.
2. Lying peacefully resting head on front paws (sunbathing courtyard pose, SC07/23).
3. Standing side profile slightly thinner lean body (hardship stage, SC42-48): visible mild rib/waist leanness, slightly duller short golden coat, faithful quiet posture.
4. Sitting head slightly turned back looking loyally over shoulder wearing a simple weathered old hemp rope loop around neck (SC49-50, no metal chain, no flashy collar).

Strictly native Vietnamese village dog — NOT Shiba Inu, NOT Akita, NOT Golden Retriever, NOT Corgi, no fluffy thick fur, no tightly curled ring tail, no exaggerated smiling mouth, no human eyebrows, no text, no background clutter.
```

### 4. `04-ong-giao-identity-outfits.png` — Ông giáo (`LH-NV-03`, người dẫn & thầy giáo làng)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, vests, fedora hats, or square 1:1 crop). Smooth matte skin and hands; subtle impasto only on cloth and hair. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Poor rural northern Vietnamese village schoolteacher (Ong Giao), man aged 30-35, ordinary relatable plain handsome-free face, slender slightly narrow shoulders, neat parted short black hair, thoughtful tired eyes carrying quiet empathy and slight guilt.

Four cleanly separated poses left to right:
1. Head-and-shoulders neutral reflective portrait, wearing a humble off-white worn cotton shirt (so mi vai phin trang nga son co).
2. Full-body everyday home pose: faded off-white cotton shirt with rolled sleeves, loose black cotton trousers, barefoot.
3. Full-body teaching pose (SC07/43/91): worn humble dark-charcoal sheer-cotton traditional tunic (ao dai the tham son), black cotton trousers, simple wooden clogs (guoc moc), calm attentive posture.
4. Full-body rural funeral mourning pose (SC85): buttoned dark-black traditional cotton tunic (ao dai the den) and a plain rough unbleached white coarse-gauze mourning headband (khan tang vai xo trang tho) tied neatly around head, wooden clogs, restrained grieving expression with dry reddened eyes. (NO straw mourning hat mu rom and NO straw waist rope — those belong strictly to biological sons, who are absent.)

No modern eyeglasses, no wristwatch, no luxury western suit, no text.
```

### 5. `05-vo-ong-giao.png` — Vợ ông giáo (`LH-NV-04`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Rural northern Vietnamese schoolteacher's wife (Vo Ong Giao), woman aged 28-35, plain warm grounded face marked by modest household labor, quiet practical eyes (stern mouth yet kind heart), dark black hair, zero makeup, zero jewelry.

Four cleanly separated poses left to right:
1. Head-and-shoulders slight guarded expression, dark-brown coarse cotton northern Vietnamese traditional short blouse with vertical cloth-knot buttons in a single column (ao canh vai tho nau sam cuc vai tet doc; NO Chinese frog buttons, NO horizontal toggle closures), neat low bun hair.
2. Full-body daytime household pose: dark-brown coarse cotton blouse with cloth frog-knot buttons (ao canh nau sam cuc vai), long black coarse cotton wrap skirt (vay dup den), black triangular scarf wrap (khan mo qua den), barefoot.
3. Full-body quiet night home pose: faded pale-grey worn coarse cotton blouse with cloth frog-knot buttons (ao canh xam nhat cuc vai), black coarse cotton wrap skirt (vay dup den), neat low bun hair.
4. Full-body rural funeral mourning pose (SC85): clean dark-brown cotton blouse with cloth frog-knot buttons (ao canh nau sam cuc vai), black coarse cotton wrap skirt (vay dup den), thin rough unbleached white mourning headband (khan tang vai xo mong) neatly tied around head, barefoot, dry somber eyes.

Humble 1940s northern Vietnamese village realism (NOT southern ao ba ba, NOT glamorous ao dai, NO silk shine, NO straw mourning hat mu rom, NO straw waist rope — straw mourning gear is strictly for biological sons who are absent), no text.
```

### 6. `06-binh-tu.png` — Binh Tư (`LH-NV-05`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Rural northern Vietnamese village laborer (Binh Tu), man aged 30-35, MODERATELY LEAN healthy poor-laborer build — the middle point (owner feedback round 4, 2026-12-29: round-3 take too big for a hungry era, round-4 take then over-emphasised famine thinness, "nhan qua tay roi"): neither big/muscular/well-fed nor famine-emaciated. Natural average shoulders, normal neck (no bulging tendons, no protruding Adam's apple), face with light bone structure and healthy flesh, cheeks only very slightly hollow, moderate jaw, moderately broad nose, thick natural eyebrows, average ears, short messy upright black hair with NO side part, thin sparse several-days stubble, warm sun-tanned healthy skin. Flat-to-normal chest and belly, shirt fitting normally with slight looseness (not hanging baggy), arms and legs lean-strong from labor WITH moderate flesh, normal forearms/hands/fingers, average calves, bare feet. SC18 "nguoi to khoe, tieng noi vang nhu chuong" means only relatively tough/enduring with a resonant voice, NEVER a big body and NEVER a starved body. Quick shrewd sidelong eyes — village rumour says he pilfers petty things, hands not clean, Cau Vang barks at him most (SC18) — everyday slyness readable in the image, BUT NOT an evil villain caricature, no sneer; underneath the most sincere neighbour in the lane (SC67), sleepless with guilt and weeping in remorse (SC86), later keeps the gate and tends the garden with Ong Giao (SC89). MUST look like a real flawed poor villager capable of remorse.

CONTRAST LOCK vs Ong Giao (#04, owner feedback 2026-12-29 — first take looked like the teacher): Ong Giao is slender, narrow-shouldered, neat side-parted hair, refined intellectual face, off-white phin shirt / dark ao dai the. Binh Tu differs by face and aura, NOT by size: moderately lean laborer's face with light bone structure, messy unparted hair, sparse stubble, sly pilferer aura, sun-dark skin, earthy-brown patched shirt only. Side by side the two sheets must read instantly as two different men. When regenerating #06 do NOT attach #04 or the rejected #06 as reference (REGEN_PACKET, BP-06 style ref only).

Four cleanly separated poses left to right:
1. Head-and-shoulders bust — THE PILFERER'S GLANCE (owner feedback round 2, 2026-12-29: previous take still read too honest/plain; the petty-theft habit must read from the image itself): head tilted slightly down and to one side, shoulders slightly hunched in a furtive half-crouch, sharp eyes glancing sideways from under the brow as if checking whether anyone noticed him, one eyebrow raised slightly, lips pressed in a crooked half-smile of everyday cunning — instantly readable as a man who habitually takes small things that are not his, yet NOT an evil villain, no sneer, no cartoon thief face. Patched earthy-brown coarse cotton shirt with chest placket flap (cua ga) and cloth frog-knot buttons (ao canh nau dat va vai cuc vai tet).
2. Head-and-shoulders deep sincere remorse portrait (SC86, head bowed, dry shadowed downcast eyes — NO red eyes, guilt readable, coarse honest grief). Keep this pose fully sincere, NO slyness — the contrast with poses 1/3 is the character's depth.
3. Full-body everyday pose — FURTIVE BODY LANGUAGE: body slightly hunched and turned three-quarter away, one hand hidden behind his back in a loose fist as if concealing some small pilfered thing (hand EMPTY, no visible stolen object, no bulging pocket), other hand hanging loose and casual in front, head turned glancing back over his shoulder checking behind him, sly wary expression. Shirt slightly dishevelled (one frog-knot button fastened crooked, wrinkled hem): worn earthy-brown coarse cotton shirt with visible shoulder patch, cua ga placket and knotted cloth frog-knot buttons, sleeves rolled to forearm, deep-crotch wide-leg black drawstring trousers (quan la toa) rolled to knees with the two legs rolled slightly unevenly, bare feet.
4. Full-body rural funeral mourning pose (SC85): cleaner buttoned earthy-brown cotton shirt with cua ga and cloth frog-knot buttons (ao canh nau dat cuc vai), rough unbleached white coarse mourning headband (khan tang trang tho) tied around head, wide-leg black drawstring trousers (quan la toa), barefoot, respectful bowed posture, hands clasped low.

NO southern ao ba ba, NO diagonal cuc cheo buttons, NO plastic buttons, NO cloth tie/necktie, NO white scholar shirt, NO ao dai tunic, NO wooden clogs, NO straw mourning hat mu rom, NO straw waist rope (biological son is absent), no weapons, no villainous sneer, no bodybuilder build, no famine-emaciated build, no exaggerated veins/tendons, no modern clothes, no text.
```

### 7. `07-con-trai-lao-hac.png` — Con trai Lão Hạc (`LH-NV-06`, hồi tưởng)
- **Ref:** `01-lao-hac-identity-stages.png` *(family resemblance ONLY — younger version)* + `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Young rural northern Vietnamese peasant man (Lao Hac's unnamed son, flashback only), aged 20-24, lean strong frame, subtle facial resemblance to a much younger version of the elderly man in reference (gentle brow, humble determined eyes, clean-shaven, short black hair).

Three cleanly separated poses left to right:
1. Head-and-shoulders earnest bittersweet young portrait, wearing a worn faded indigo coarse cotton shirt.
2. Full-body departing for plantation work (SC16 flashback): worn faded indigo coarse cotton shirt (ao canh vai tho xanh cham son), black cotton trousers, barefoot, carrying a modest knotted brown cloth bundle (tay nai vai nau) slung over shoulder.
3. Full-body failed betrothal memory (SC12 flashback): worn dark-charcoal sheer traditional tunic (ao the tham son), old black pleated cotton turban wrap (khan xep den cu), off-white trousers, worn rubber sandals, quiet disappointed dignity.

No modern clothes, no smiling tourist pose, no text.
```

### 8. `08-co-gai-hoi-tuong-sc12.png` — Cô gái hồi tưởng (`LH-NV-12`, `SC12`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Young rural northern Vietnamese village woman (flashback SC12 only), aged 18-20, modest natural plain-pretty country face, gentle shy downcast eyes, ZERO makeup (completely bare natural face, no lipstick), ZERO gold jewelry, ZERO earrings, ZERO necklaces, ZERO bridal crown (emphasizing poverty preventing the marriage).

Three cleanly separated poses left to right:
1. Head-and-shoulders serene wistful three-quarter portrait, black hair neatly wrapped in a traditional black crow-beak cloth scarf (khan mo qua den gon).
2. Full-body modest country attire (SC12): traditional four-panel coarse light-brown tunic (ao tu than vai nau non), plain white coarse cotton bodice underneath (yem trang vai tho), long black cotton wrap skirt (vay dup den), barefoot, modest folded hands.
3. Side-profile gentle quiet pose looking slightly downward near shadow, same four-panel tunic.

Muted warm sepia-leaning natural palette, authentic 1940s northern Vietnamese poor village woman, no glossy bridal gown, no red brocade, no text.
```

### 9. `09-nguoi-ban-ca-nam.png` — Người bán cá (`LH-NV-08` — **BẮT BUỘC NAM `chú`**)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: MUST BE A MAN — rural northern Vietnamese village fish seller (Nguoi Ban Ca, male "chu", NEVER female!), aged 35-42, sturdy sun-tanned friendly ordinary face, short black hair, warm cheerful squinting grin lines, humble lively market-vendor energy.

Three cleanly separated poses left to right:
1. Head-and-shoulders cheerful teasing expression, faded blue-brown coarse cotton rolled-sleeve shirt, grey cloth towel draped over shoulder.
2. Full-body standing market vendor pose: faded blue-brown cotton shirt with cloth frog-knot buttons (ao canh vai nau xanh bac mau xan tay cuc vai), deep-crotch wide-leg black drawstring trousers (quan la toa) rolled to calves, weathered conical palm hat (non la cu) hanging on his back, barefoot.
3. Full-body pose holding bamboo carrying pole with two woven bamboo fish baskets (ganh thung ca tre dan) lined with green banana leaves containing small modest silver river fish.

Authentic 1940s northern Vietnamese village market man, strictly MALE, no women, no modern plastic buckets, no text.
```

### 10. `10-hoc-tro-lop-hoc.png` — Học trò lớp ông giáo (`LH-NV-09`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character ensemble reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte natural children's skin. Realistic child proportions (ages 8-11), natural five-finger hands.

Subject: Poor rural northern Vietnamese village schoolchildren (1940s), ages 8-11, humble curious bright eyes, neat modest haircuts, barefoot, zero modern uniforms or backpacks.

Four cleanly separated poses left to right:
1. Main boy student (the curious questioner, SC07/91), head-and-shoulders innocent attentive face, light-brown patched coarse cotton shirt.
2. Main boy student full-body standing politely holding an old worn stitched paper notebook: faded light-brown coarse cotton shirt with neat cloth patch, black cotton shorts, barefoot.
3. Second village boy student (age 9-10) full-body peeking sideways curiously: faded grey patched cotton shirt, black cotton shorts, barefoot.
4. Village girl student (age 8-9) full-body standing shyly: simple faded brown cotton blouse, black cotton trousers, dark hair neatly tied back in a low ponytail, barefoot.

Warm humble 1940s village realism, no cartoon eyes, no bright neon fabrics, no text.
```

### 11. `11-nguoi-mua-cau-vang.png` — Người mua Cậu Vàng (`LH-NV-10`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Ordinary rural northern Vietnamese man (dog buyer, SC49-50), aged 38-45, average stocky plain face, completely unremarkable calm matter-of-fact expression — MUST NOT look evil or monstrous (his chilling ordinariness makes the scene more painful).

Three cleanly separated poses left to right:
1. Head-and-shoulders neutral calm everyday expression, old faded dark indigo-blue cotton shirt.
2. Full-body standing calmly waiting: faded dark indigo-blue coarse cotton shirt with cloth frog-knot buttons (ao canh vai cham xanh den cu cuc vai), deep-crotch wide-leg black drawstring trousers (quan la toa), barefoot, loosely holding a weathered coiled hemp rope (day thung gai) in one hand.
3. Back/three-quarter receding walking pose holding coiled rope at side (for SC50 blurred departure silhouette).

No weapons, no villain face, no modern clothes, no blood, no text.
```

### 12. `12-nguoi-ga-mua-vuon.png` — Người gạ mua vườn (`LH-NV-11`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Character reference sheet on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin and hands. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Subject: Slightly wealthier rural land broker / townsman (Nguoi Ga Mua Vuon, SC36/89), man aged 40-48, neatly groomed plain sharp-eyed face with subtle polite calculating smile — visibly better dressed than poor villagers to show class contrast.

Three cleanly separated poses left to right:
1. Head-and-shoulders smooth polite calculating expression, neat glossy grey traditional silk-cotton tunic.
2. Full-body standing pose: clean smooth-finish grey sheer-cotton traditional long tunic (ao dai vai the xam bong), crisp off-white cotton trousers (quan trang nga), simple dark wooden clogs, holding a woven palm-leaf townsman hat (non dua).
3. Full-body casual walking-past nodding pose (for SC89 background by garden gate), same grey tunic and off-white trousers.

Authentic 1940s rural northern Vietnamese class contrast, no modern corporate suit, no sunglasses, no text.
```

### 13. `13-hang-xom-va-dao-cu.png` — Hàng xóm (`LH-NV-07`) & Bộ đạo cụ chứng cứ
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Reference sheet of rural northern Vietnamese villagers (background ensemble) and key story props on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing between items, NO borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop). Smooth matte skin on faces/hands.

Top row — 4 plain ordinary 1940s northern Vietnamese villagers (standing full-body, modest earthy-brown/grey-indigo coarse cotton clothes, black trousers, barefoot, modest headscarves or bare heads matching each numbered villager below, understated gossiping/somber everyday faces — none overshadowing main cast):
1. Middle-aged village woman in faded brown blouse and black scarf.
2. Older village man in worn earthy-brown shirt with cloth towel.
3. Young village woman in faded dark-grey blouse holding woven basket.
4. Thin village man in worn indigo shirt with rolled trousers.

Bottom row — 8 isolated key story props (authentic weathered 1940s rural craft, zero readable printed text/UI):
1. Chipped rustic ceramic rice bowl with bamboo chopsticks (bat su me + dua tre).
2. Aged stoneware teapot with small chipped teacup (am sanh + chen tra).
3. Tied weathered coarse brown cloth money pouch with a few old tarnished coins beside it (tui 30 dong).
4. Folded yellowed paper land deed tied with thin bamboo strip (giay vuon ba sao — blank weathered texture, NO readable text).
5. Small old tin kerosene oil lamp with warm dim flame (den dau).
6. Broken ceramic shard holding glowing orange charcoal embers (manh sanh than hong).
7. Simple worn rural bamboo water pipe (dieu cay).
8. Tiny plain tightly-folded old paper packet tied with straw string (goi giay nho — discrete, NO skull/poison symbol).

Restrained museum-accurate 1940s northern Vietnamese rural material realism, no text anywhere.
```

### 14. `14-dao-cu-bo-sung.png` — Bộ `6` đạo cụ lặp lại (`SC08/11/15/24/32/34/46/59/66/72/73/76/87/89/90`)
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` (`BP-06`)
```text
Prop reference sheet of 6 isolated recurring 1940s rural northern Vietnamese story objects on a clean flat warm grey-brown studio background, 16:9 widescreen, generous spacing between items in a 2x3 arrangement, NO panel borders, NO text, NO labels, NO arrows, NO watermarks. Painterly 1940s Indochine literary oil style matching reference brushwork ONLY (DO NOT copy urban streets, western suits, or square 1:1 crop).

Six cleanly separated authentic weathered rural objects:
1. Modest small parcel of river fish wrapped neatly in a fresh green banana leaf tied with thin straw string (goi ca la chuoi — SC08/15/46/59).
2. Rustic chipped stoneware bowl filled with pale thin white rice porridge gently steaming, wooden spoon resting beside it (bat chao — SC32/34/87).
3. Old slightly creased yellowish folded paper letter slipped halfway out of a plain blank weathered envelope with NO readable handwriting or stamps (la thu — SC11/24/73/90).
4. Simple worn rural forged-iron garden hoe with weathered bamboo handle showing light dry soil on blade (cuoc sat can tre — SC66/89).
5. Traditional handmade rural bamboo twig broom bound with rattan strips (choi tre — SC72).
6. Simple crooked aged weathered bamboo walking stick smooth from years of hand use (gay tre — SC76).

Authentic humble 1940s northern Vietnamese village materiality, muted earthy tones, zero modern plastic, zero printed text.
```

---

## 4. Gợi ý thứ tự tạo & duyệt để tiết kiệm công
1. **Đợt 1 (bắt buộc để mở pilot `SC01–02`):** `#01 Lão Hạc` → `#02 Lão Hạc lễ/ốm` → `#03 Cậu Vàng` → `#04 Ông giáo` → `#06 Binh Tư` → `#13 Hàng xóm & 8 đạo cụ` → `#14 6 đạo cụ bổ sung`.
2. **Đợt 2 (mở rộng toàn tập):** `#05 Vợ ông giáo`, `#07 Con trai`, `#08 Cô gái SC12`, `#09 Người bán cá (nam)`, `#10 Học trò`, `#11 Người mua Cậu Vàng`, `#12 Người gạ mua vườn`.
3. Lưu xong thả về `assets/anchors/` (tốt nhất `PNG` lossless `< 50 MiB`), báo mình để mình **cắt solo sạch viền vào `boards/`** và soát `DEF-1..DEF-8` trước khi gen pilot `6–8` khung `SC01–02`!
