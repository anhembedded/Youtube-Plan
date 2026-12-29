# Brief Giao Gen Pilot `SC01` — *Cụ Hạc không còn nữa rồi* (*Lão Hạc*, `AMN-16`, `long/vi`)

- **Ngày lập:** `2026-12-29`
- **Nguồn đối chiếu bắt buộc (`1:1`):** [`subframes/SC01-24.md`](subframes/SC01-24.md) (`SC01`) · [`05_SCRIPT.md`](05_SCRIPT.md) (`T001–T005`) · [`06_COMIC_PAGE_DIRECTION.md`](06_COMIC_PAGE_DIRECTION.md) · [`RETRO-IMAGE-DIRECTION.md`](RETRO-IMAGE-DIRECTION.md) · [`../../assets/anchors/README.md`](../../assets/anchors/README.md).
- **Trạng thái:** 🟡 **Chờ anchor đợt 1** (`#01, #02, #03, #04, #06, #13, #14` — riêng **`SC01` cần `#04 Ông giáo` + `#06 Binh Tư` + `#13` đạo cụ chén trà sành** đã cắt solo sạch vào `assets/anchors/boards/`). **Chưa gen ảnh nào.**
- **Vùng an toàn:** **`[NO-HUMOR ZONE]`** (hook tin dữ mở đầu — nghiêm tĩnh, lạnh sáng sớm, `0` đùa hình/hiệu ứng vui, `0` chữ/UI/dải phụ đề đáy).
- **Canonical prop (chốt QA 2026-12-29):** chén trà của ông giáo là **chén sành nhỏ** theo `assets/anchors/boards/prop-am-chen-tra.png` (sành nâu xám thô, miệng nhỏ vừa tay) — cấm sứ trắng hoa văn xanh, cấm bát/chén to; mọi khung SC01 dùng cùng chén này.
- **Canonical hand KF03a (owner bắt lỗi 2026-12-29):** macro chén trà chỉ **một bàn tay** ông giáo 30–35 từ mép trái, đúng **5 ngón tách rõ** (ngón cái phía trước ép nhẹ thành chén, 4 ngón còn lại cong đỡ sau/dưới chén, khớp/móng tự nhiên, grip đúng trọng lực) — cấm bàn tay thứ hai/tay ma chồng lớp, cấm ngón dính/thừa/thiếu. Mọi macro tay bắt buộc crop zoom đếm ngón trước khi trình.

> **PHẠM VI NHÂN VẬT `SC01`:** Cảnh `SC01` chỉ có **Ông giáo (`LH-NV-03`)** và **Binh Tư (`LH-NV-05`)** tại sân/hiên nhà ông giáo sáng sớm (tin dữ: cụ Hạc đã mất). **Tuyệt đối KHÔNG vẽ Lão Hạc** xuất hiện trong khung hiện tại `SC01` *(đã dọn sạch `**Ai:**` trong `subframes/SC01-24.md`)*.

## 1. Ngân sách & Thư mục lưu
- **Tổng nhịp `SC01`:** `8` nhịp (`45.2 s*`): **`4` ảnh cần tạo** (`1` `MASTER_KF` + `1` `EDIT_FROM_KF` + `2` `NEW_IMG`) + **`4` nhịp `0 gen`** (`3` `VIDKIT_REFRAME` + `1` `HOLD`).
- **Tỷ lệ & kích thước nguồn:** `16:9` full-bleed (`2560×1440` PNG lossless `< 50 MiB`, tối thiểu `1920×1080`).
- **Lưu file tại:** `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lao-hac-nam-cao/long/vi/images/sc01-YYYYMMDD/` (chấm độc lập vào [`IMAGE_QA_LOG.md`](IMAGE_QA_LOG.md)).
- **Ref budget (`≤ 4` ảnh/lượt):**
  1. `STYLE REF` (`BP-06`): `Channel/visual-references/samples/style-ref-golden-hanoi-courtyard-daylight.jpg` *(chỉ lấy chất sơn dầu, da mịn matte, ánh sáng sáng dịu — **cấm** copy kiến trúc đô thị Hà Nội/áo Tây/khung `1:1`!)*
  2. `Identity #1`: `assets/anchors/boards/ong-giao-home.png` *(cắt solo từ `#04`)*
  3. `Identity #2`: `assets/anchors/boards/binh-tu-daily.png` *(cắt solo từ `#06`)*
  4. *(Tùy chọn, riêng `KF03a`)* `Prop`: `assets/anchors/boards/prop-am-chen-tra.png` *(cắt solo từ `#13`)*.

---

## 2. Prompt copy-paste cho **`4` ảnh cần tạo `SC01`**

### 2.1 `SC01-KF01a` (`MASTER_KF` · **`Hero 2.5D`** · `0.0–5.8 s` · `T001`)
- **Mục tiêu:** Toàn cảnh thiết lập hook tin dữ — chén trà nóng bốc khói tiền cảnh, cổng tre bật mở, Binh Tư xông vào mặt tái, ông giáo khựng lại.
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` + `ong-giao-home.png` + `binh-tu-daily.png`
```text
16:9 widescreen cinematic full-bleed literary oil painting (NO bottom subtitle band, NO text, NO borders, NO UI, NO watermarks). Painterly 1940s Indochine oil brushwork matching reference style ONLY (DO NOT copy urban Hanoi streets, French colonial buildings, tiled floors, western suits, vests, fedora hats, or square 1:1 crop). Smooth natural matte skin on faces, necks, and hands; subtle impasto ONLY on cloth, thatch, mud walls, bamboo, and foliage. Realistic 7-7.5 head-height adult proportions, natural five-finger hands.

Setting: Early cool misty morning in a humble 1940s rural northern Vietnamese dirt courtyard outside a thatched mud-wall peasant house (nha tranh vach dat, mai ra, san dat nen), weathered bamboo gate (cong tre) thrown abruptly open in the mid-background, dense bamboo grove and grey-gold dawn mist beyond.

Composition (7 cinematic pillars — NO flat horizontal lineup, NO cutaway dollhouse):
- Subtext: Sudden devastating news interrupts an ordinary quiet morning before a single word is spoken.
- Camera/POV: Slightly low diagonal 30-degree wide shot from beside the low wooden veranda table looking deep toward the thrown-open bamboo gate.
- Z-depth & Occlusion: FG (close blurred right edge) rustic chipped stoneware teacup on a simple wooden tray with faint wisps of warm steam and a bamboo veranda pillar partially framing the edge; MG (left-center, off-axis 1/3) Ong Giao (man 30-35, plain humble face, faded off-white worn cotton collared shirt so mi vai phin with small shell buttons and rolled sleeves, loose black cotton trousers, barefoot) stiffening mid-motion holding the teacup slightly tilted, eyes locked toward the gate; BG (mid-deep right through open gate) Binh Tu (man 30-35, moderately lean hardy poor labourer — NOT burly/muscular, NOT famine-thin; bony sly face, messy upright unparted hair, light stubble, sun-darkened skin, patched earthy-brown coarse cotton shirt ao canh nau song with cloth frog-knot buttons cuc vai, deep-crotch wide-leg black drawstring trousers quan la toa rolled to knees, barefoot) bursting inward pale and breathless, hand still pushing the bamboo gate frame.
- Eye path: Steaming teacup (FG) -> frozen Ong Giao (MG) -> wide-open gate and startled Binh Tu (BG).
- Framing/Divider: Veranda pillar and bamboo fence slats slice the courtyard, isolating the two men.
- Light split: Cool pale blue-grey early morning shadow across the foreground table vs harsh slanting pale-gold dawn light cutting across the open bamboo gate behind Binh Tu.
- Eyeline/Withhold: Binh Tu looks urgently toward Ong Giao; Ong Giao looks back stunned (dry eyes, restrained shock, NO theatrical screaming); DO NOT show Lao Hac anywhere in this frame.

Strict negative locks: NO Lao Hac, NO dog, NO urban Hanoi street, NO red-light glamour, NO western suit, NO plastic buttons, NO comic panels, NO procedural dust/rain particles, NO stucco impasto on faces, NO text.
```

### 2.2 `SC01-KF02a` (`EDIT_FROM_KF` · `10.4–16.1 s` · `T001–T003`)
- **Mục tiêu:** Cận phản ứng — Binh Tư thốt *"Cụ Hạc không còn nữa rồi ông ạ!"*, ông giáo sững người nghe tin dữ.
- **Ref:** `SC01-KF01a.png` *(liền mạch bối cảnh & ánh sáng)* + `ong-giao-home.png` + `binh-tu-daily.png`
```text
16:9 widescreen cinematic full-bleed literary oil painting (NO subtitle band, NO text, NO borders, NO UI). Painterly 1940s Indochine oil brushwork matching reference ONLY; smooth natural matte skin and hands; subtle impasto only on cloth, mud wall, and foliage. Keep exact courtyard morning lighting, costumes, and bamboo fence continuity from SC01-KF01a.

Composition (7 cinematic pillars — OTS reaction shot, NO flat front-on two-shot):
- Subtext: The news lands like a physical blow; the village teacher who always has answers suddenly has none.
- Camera/POV: Tight over-the-shoulder medium close-up (OTS) slightly angled from just behind Binh Tu's right shoulder (blurred FG left), focusing sharply on Ong Giao's pale stunned three-quarter face (MG right).
- Z-depth & Occlusion: FG blurred earthy-brown patched shoulder & tense jawline edge of Binh Tu; MG Ong Giao in faded off-white worn cotton collared shirt (so mi vai phin, small shell buttons) holding the rim of his teacup rigidly at chest level, lips slightly parted, dry shocked eyes staring past camera toward Binh Tu; BG out-of-focus thatched eaves, mud wall, and cool morning bamboo grove.
- Eye path: Binh Tu's dark blurred shoulder (FG) -> Ong Giao's stunned eyes (MG) -> cool empty shadow behind veranda (BG).
- Framing/Divider: Veranda wooden post edge softly divides the cool shadowed space behind Ong Giao.
- Light split: Pale cool morning light grazes one side of Ong Giao's cheek and eyes while the other side sinks into quiet shadow.
- Eyeline/Withhold: Restrained grief/shock — NO crying tears yet, NO open screaming mouth, NO Lao Hac.

Strict negative locks: NO Lao Hac, NO dog, NO urban Hanoi elements, NO western clothes, NO stucco impasto on skin, NO glossy doll face, NO text.
```

### 2.3 `SC01-KF03a` (`NEW_IMG` · `20.5–27.5 s` · `T003–T005`)
- **Mục tiêu:** Cận vật chứng / motif — chén trà sành còn nóng chao nghiêng trên tay ông giáo (*zoom hậu kỳ `macro-push ≤ 1.12`*).
- **Ref:** `style-ref-golden-hanoi-courtyard-daylight.jpg` + `SC01-KF01a.png` *(ánh sáng/chất sành)* + *(tùy chọn)* `prop-am-chen-tra.png`
```text
16:9 widescreen cinematic full-bleed literary oil painting (NO subtitle band, NO text, NO borders, NO UI). Painterly 1940s Indochine oil brushwork matching reference ONLY; smooth natural matte skin on hands and fingers; subtle impasto ONLY on rustic ceramic, weathered wood, and background. Realistic natural five-finger hands.

Composition (7 cinematic pillars — macro evidence close-up):
- Subtext: Warm everyday life (hot tea) suddenly collides with cold sudden death.
- Camera/POV: High angled oblique macro close-up looking down across Ong Giao's trembling right hand gripping a small chipped rustic stoneware teacup (chen tra sanh) tilted slightly above a dark weathered wooden table edge.
- Z-depth & Occlusion: FG blurred dark corner of wooden tray and faint rising pale tea steam; MG sharp focus on the rippled amber tea surface trembling inside the chipped cup, two tiny drops spilled on the wood, and Ong Giao's slender pale matte fingers clenched tightly around the cup; BG deeply blurred courtyard dirt floor and two bare villager feet frozen far behind by the gate.
- Eye path: Rippling tea surface -> clenched knuckles -> faint blurred silhouettes standing silently in distance.
- Framing/Divider: Edge of wooden table cuts diagonally across frame separating warm steam from cold dirt yard.
- Light split: Soft pale-gold steam highlight caught against cool blue-grey morning shadow.
- Eyeline/Withhold: Faces withheld completely — emotion carried strictly by trembling tea ripples and tense grip.

Strict negative locks: NO extra fingers, NO porcelain luxury tea set, NO modern glass mug, NO blood, NO poison packet, NO Lao Hac body, NO text.
```

### 2.4 `SC01-KF04a` (`NEW_IMG` · `33.0–39.8 s` · `T005`)
- **Mục tiêu:** Toàn cảnh thu / lia ngược — khoảng sân im phăng phắc, chén trà còn bốc khói, câu cuối *"còn người hàng xóm thì đã thành người của buổi sáng hôm qua rồi"* (`fade-black 0.8s`).
- **Ref:** `SC01-KF01a.png` + `ong-giao-home.png` + `binh-tu-daily.png`
```text
16:9 widescreen cinematic full-bleed literary oil painting (NO subtitle band, NO text, NO borders, NO UI). Painterly 1940s Indochine oil brushwork matching reference ONLY; smooth natural matte skin on hands/faces; subtle impasto only on bamboo, mud walls, thatch, and earth. Realistic 7-7.5 head-height adult proportions.

Composition (7 cinematic pillars — reverse pull-back ending frame of SC01):
- Subtext: Words fail completely; the courtyard feels abruptly vast and empty around two silent men.
- Camera/POV: Reverse diagonal medium-wide shot looking from outside the open bamboo gate back into Ong Giao's quiet veranda and yard (opposite axis of SC01-KF01a), slightly elevated angle emphasizing empty ground.
- Z-depth & Occlusion: FG blurred weathered bamboo gate slats and wild grass edge framing left & right; MG small silent figures standing separated across the pale dirt yard — Binh Tu bowed forward near the gate right side (patched earthy-brown ao canh nau song with cloth frog-knot buttons cuc vai, deep-crotch wide-leg black drawstring trousers quan la toa rolled to knees, barefoot) and Ong Giao standing rigid on the thatched veranda left side (faded off-white worn cotton collared shirt so mi vai phin with small shell buttons, loose black cotton trousers, barefoot), teacup forgotten on the low wooden table beside him; BG dim thatched mud-wall house interior resting in shadow.
- Eye path: Bamboo gate slats (FG) -> wide empty dirt gap between the two men -> forgotten steaming teacup on table (left).
- Framing/Divider: Strong negative space across center dirt yard physically splits Binh Tu and Ong Giao.
- Light split: Cool desaturated morning mist fills the yard with faint dying pale-gold warmth strictly clinging to the forgotten teacup.
- Eyeline/Withhold: Binh Tu looks down at dirt; Ong Giao stares blankly toward the neighboring hedge off-camera (dry eyes, NO Lao Hac visible anywhere).

Strict negative locks: NO Lao Hac, NO dog, NO urban Hanoi street, NO modern concrete, NO crowds, NO theatrical weeping, NO stucco impasto on skin, NO text.
```

---

## 3. Ánh xạ `4` nhịp `0 gen` (`VIDKIT_REFRAME` / `HOLD` — KHÔNG gen thêm ảnh)
| Nhịp | Mốc (`s`) | Nguồn ảnh | Chuyển động `vidkit` (đúng trần zoom) |
| :--- | :---: | :--- | :--- |
| `SC01-KF01b` | `5.8–10.4` | `SC01-KF01a.png` | `profile-drift` (`≤ 1.05`) crop nhẹ sang Ong Giao & mép cổng mở |
| `SC01-KF02b` | `16.1–20.5` | `SC01-KF02a.png` | `profile-drift` (`≤ 1.05`) giữ ánh mắt sững lặng của Ông giáo |
| `SC01-KF03b` | `27.5–33.0` | `SC01-KF03a.png` | `profile-drift` (`≤ 1.05`) trôi nhẹ qua giọt trà tràn bàn gỗ |
| `SC01-KF04b` | `39.8–45.2` | `SC01-KF04a.png` | `quiet-hold` (`≤ 1.04`) rồi `fade-black 0.8s` sang `SC02` |
