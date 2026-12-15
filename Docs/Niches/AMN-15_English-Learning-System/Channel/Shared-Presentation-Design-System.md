# Shared Presentation Design System (`v0.4`) — *The Corner Stories · The Corner Notebook · Your Turn*

> [Quy tắc biên tập AMN-15](../rules/01_EDITORIAL_RULES.md) · Giữ nhịp câu chuyện khi chuyển sang lớp học. Các ví dụ trong Notebook cần làm rõ sắc thái và hoàn cảnh dùng bằng ngôn ngữ gọn, dựa trên hành động khán giả đã xem.

- **Trạng thái:** `v0.4` (**Complete Artwork First — Selective Asset Separation**, `2026-12-05`; cập nhật theo *Owner Correction — Complete Artwork First* và *Wave 1 Visual Review*).
- **Mục tiêu tối thượng:** *"The objective is not to decorate an educational slide with comic artwork. The objective is to deliver education through a graphic novel experience."* — **Quality first. Reuse where valuable. Separate only what needs control.**
- **Tham chiếu nghệ thuật (`Art Direction`):** [BP-29..BP-54](visual-references/README.md); **Primary Material Reference:** [BP-14](visual-references/samples/ref-08_rooftop-want-some-company.jpg) (*Rio & Libby rooftop*) + 2 sprite `Tactile Ink & Print` (`9/10`); **Primary UI Scrapbook Reference:** [BP-53](visual-references/samples/ui-ref-01_organic-scrapbook-summary.jpg) & [BP-54](visual-references/samples/ui-ref-02_4-template-organic-sheet.jpg).
- **Thứ tự thiết kế.** Chốt trải nghiệm và yêu cầu của màn hình, rồi mới chọn artwork hoặc template phù hợp theo [CH-7 và CH-8](README.md). Phương thức tách lớp là lựa chọn triển khai sau khi bố cục, diễn xuất và thứ tự đọc đã rõ.
- **Nguyên tắc phân công `ImageGen` vs `vidkit` (`3` Phương thức Sản xuất):** Không phân rã toàn bộ artwork thành các sticker nhỏ để ghép lại bằng code khi không có nhu cầu điều khiển độc lập. Chỉ tách hoặc dùng asset rời khi có ít nhất `1` nhu cầu thực tế: *independent animation, expression/pose swap, foreground occlusion, dynamic text/dialogue, timed reveal/highlight, independent transitions, hoặc genuine cross-screen reuse*.
  * **`Approach A — Complete Artwork`:** `ImageGen` tạo toàn bộ bố cục, minh họa, trang trí và art direction. Ưu tiên cho static screens, illustrated booklet pages, covers, summary screens và cinematic master frames.
  * **`Approach B — Complete Artwork + Dynamic Overlay`:** `ImageGen` tạo bố cục nghệ thuật hoàn chỉnh có sẵn vùng giấy sạch; `vidkit` chỉ render phần cần kiểm soát (chữ động, subtitle, highlight sweep, answer reveal, chú thích theo nhịp).
  * **`Approach C — Layered Asset Composition`:** Chỉ dùng khi cần Sprite Dialogue (`Mode B`), parallax, foreground occlusion hoặc animation độc lập giữa các lớp.
  * **Notebook (`BK-01..06`):** Là ấn phẩm nghệ thuật sưu tầm mang cá tính nhân vật (*collectible illustrated publication*). **Ưu tiên full-page illustrated generation** (cho phép `ImageGen` vẽ cả chữ khi đẹp và sạch); qua cổng **`QG-BK-1`** (English, spelling, visual QA) — chỉ sửa cục bộ (*controlled edit*) hoặc đè chữ bằng code vào đúng ô sai/cần khóa chính xác. **Không bắt buộc xây procedural booklet rendering engine.**

---

## 0. Shared Learning Content
Main Video (`TPL-01..08`), Learning Notebook (`BK-01..06`) và Passive Listening (`PL-01`) **bắt buộc dùng chung một nguồn nội dung bài học đã kiểm định** (`episode-learning.json` đối chiếu `02_SOURCE_DOSSIER.md` & `05_SCRIPT.md`). Cho phép trình bày và ví dụ ngữ cảnh khác nhau theo từng sản phẩm, nhưng phải giữ nguyên độ chính xác và đồng nhất của các learning targets (`CK-*`).

---

## 1. Design System Hierarchy (`4` Tầng)

```text
Layer 1 — Shared Brand Design Tokens (Typography, Grid, Paper, Ink, Spacing, Audio Identity)
   └──▶ Layer 2 — Character Design Profiles (Gemma, Cap, Rio, Leo, Archer, Libby — phối hợp được trong 1 tập/booklet)
           └──▶ Layer 3 — Episode-specific Art Direction (Theme, Location, Mood, Character combination)
                   └──▶ Layer 4 — Product Presentation Templates
                          ├── Main Video (TPL-01..TPL-08)
                          ├── Learning Notebook (BK-01..BK-06)
                          └── Passive Listening (PL-01)
```

Hệ thống dùng chung nền tảng cho cả `3` sản phẩm, đồng thời cho phép mỗi sản phẩm giữ bố cục và cách trình bày riêng phù hợp ngữ cảnh sử dụng (xem động, đọc/in, nghe lặp).

---

## 2. Layer 1 — Shared Brand Design Tokens (Defaults & Presets)

### 2.1 Color Tokens (Bảng màu UI chung)
| Token | Default Hex | Vai trò | Ghi chú |
| :--- | :---: | :--- | :--- |
| `color.paper` | `#F3E9D9` | Nền giấy lì chủ đạo (*The Corner Notebook*, thẻ, trang Booklet) | Giảm chói màn hình |
| `color.paper_alt` | `#EAE0CE` | Nền phụ, băng giấy dán, thẻ lồng | Phân tầng nhẹ |
| `color.ink` | `#29242D` | Chữ chính, viền panel, icon nét mực, viền bong bóng | Tương phản `> 11:1` trên `#F3E9D9` |
| `color.ink_muted` | `#5C5462` | Chú thích phụ, số thứ tự, nhãn phụ | Đạt `>= 4.5:1` |
| `color.rose` | `#AC557E` | Nhấn thương hiệu *The Corner Notebook*, highlight mục tiêu | Chữ `#FFFFFF` khi làm badge |
| `color.lavender` | `#9580A9` | Nhấn thứ cấp (*Replay*, câu hỏi, khung phụ) | — |
| `color.slate` | `#70849E` | Nhấn cấu trúc (*Sentence pattern*, *Before/After*) | — |
| `color.gold` | `#C7A057` | Nhấn ấm (*Answer Reveal*, *One natural reply*) | Thường dùng dạng highlight wash |

### 2.2 Typography Hierarchy & Font Pack (`Portrait-Fit` vs `Landscape` vs `Booklet`)
* **Yêu cầu phông chữ bắt buộc (`v0.3.1` — loại bỏ cảm giác font slide doanh nghiệp, không thay thế im lặng):** Toàn bộ chữ render bằng code phải nạp trực tiếp từ bộ font chính thức tại [Resources/Fonts](../../../../Resources/Fonts/README.md) (kèm giấy phép `OFL.txt`):
  * `font.display` & `font.phrase` (tiêu đề chính và cụm tiếng Anh mục tiêu): **`Kalam Bold`** (`Kalam-Bold.ttf`).
  * `font.annotation` (ghi chú lề nhân vật, chú thích Polaroid): **`Caveat`** (`Caveat-Variable.ttf`).
  * `font.body` (nghĩa `A2→B1`, ví dụ, hội thoại `PL-01` & `TPL-03`): **`Nunito Sans`** (`NunitoSans-Variable.ttf`).
  * `font.cap_editorial` (kiểu chữ biên tập riêng cho nhân vật **Cap**): **`Fraunces`** (`Fraunces-Variable.ttf`).
  * *Brand Identity cố định:* Dùng custom illustrated lettering (`presentation-assets/08_brand_identity/`) cho *The Corner Notebook* / *The Corner Stories*.
  * *Thư viện Asset Trình bày (`8` nhóm):* Quản lý tại [presentation-assets/README.md](presentation-assets/README.md) & [manifest.json](presentation-assets/manifest.json).
  * *Quy tắc ngắt dòng:* Không tách cụm thời gian hay cụm khóa thành từ lẻ (ví dụ dùng `10&nbsp;AM`, `EP.&nbsp;01`).
* **Educational QA cho nội dung chữ:**
  * Diễn giải `A2→B1` đơn giản, tự nhiên, chính xác ngữ nghĩa (ví dụ *"Something came up."* = *"Something unexpected happened."* — không bó hẹp thành *"problem"*; *"I ended up..."* = *"What I finally did."* — không bắt buộc kết quả phải *"unexpected"*).
* **Kiểm tra theo kích thước hiển thị thực tế trên điện thoại** *(các cỡ chữ dưới đây là **provisional baselines**, chưa khóa trước Owner Visual Acceptance; luôn ưu tiên **giảm mật độ nội dung hoặc chia trang** thay vì thu nhỏ chữ)*:
  * **Portrait-fit (`16:9` xem dọc trên feed điện thoại, bề rộng hiển thị ~360–412 CSS px, tỉ lệ thu nhỏ ~`1/5` so với `1920px`):** chữ chính (`H1`/`H2` và câu thoại/target trong thẻ) thử nghiệm từ **`>= 44–48 px` trên nguồn `1080p`** để vẫn đọc rõ khi chưa xoay ngang; chú thích phụ không dưới `32 px`.
  * **Landscape playback (`1920×1080` xoay ngang):** thân chữ `>= 32–38 px`, tối đa `2` dòng mỗi gloss.
  * **Mobile Booklet Reading (`Portrait 1200×1700` @ `150 DPI` ≈ `203×288 mm` gần khổ `A4`):** `H1 52–64 px` (`25–31 pt`), `H2 36–44 px` (`17–21 pt`), `Body 24–28 px` (`11.5–13.5 pt`), `Caption 18–20 px` (`8.5–9.5 pt`). *(Quy đổi in ấn: `1 pt = 1/72 in`, `1 mm ≈ 2.835 pt`, `px@150DPI = pt × 150 / 72`).*
  * **Cổng khóa token:** Static screen prototypes, actual render tests (`portrait-fit`, `landscape`, `mobile booklet`) và **Owner visual acceptance** (`EPIC-042C`) bắt buộc hoàn tất trước khi đóng băng bộ token cuối.

### 2.3 Safe Areas, Spacing & Creative Freedom
* **Hard Technical Safe Areas (Bắt buộc):**
  * Video `16:9`: lề an toàn ngang `>= 5.5%` (`106 px`), dọc `>= 6%` (`65 px`); dải phụ đề `y = 0.80..0.92`; vùng `TPL-08` YouTube End Screen thật bên phải (`x = 0.56..0.95`, `y = 0.14..0.82`, **0** bake nút CTA giả).
  * Booklet `Portrait`: lề in & đọc điện thoại `>= 6%` (`72 px` trên `1200px`), chừa gáy sổ lò xo bên trái (`x = 0.00..0.06`) khi dùng họa tiết gáy.
* **Design Defaults (Tùy chỉnh theo nhân vật/tập):** lưới cơ sở `8 px`, padding thẻ mặc định `24–32 px`, vân *matte paper* `4–8%`, *halftone* góc/viền `6–12%` (tuyệt đối **không** glossy AI gradient hay phủ halftone lên mặt nhân vật/chữ nhỏ).

---

### 2.4 Art direction cho UI video và chương học

Giữ BP-14 cho chất liệu tranh, BP-53/54 cho nhịp đọc trên giấy. Với video mới, xem lại clip đã duyệt ở chương tương ứng. Dùng BP-53/54 để kiểm phần trình bày và [Prompt Kit §4](ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#4-visual-qa-checklist-13-tiêu-chí-nghiệm-thu-ảnh-sau-khi-gen) để kiểm chất liệu, nhận diện và ánh sáng đúng cảnh. Current của Pilot 01 giữ môi trường điện ảnh, scrapbook, Polaroid, sticker, hoa văn và chất liệu giấy. Tổ chức một điểm đọc chính mỗi nhịp bằng cấp chữ, vị trí và thời điểm reveal, đồng thời giữ bản sắc họa tiết. Gemma dùng chất Y2K qua bố cục Polaroid lệch nhẹ, rose, băng dán và một điểm caro; Cap dùng đường kẻ mảnh, slate, Fraunces và trật tự tĩnh. Điều tiết theo loại hoạt động để cùng họ AMN-15 qua từ truyện sang học.

| Chương | Vật thể dẫn hướng | Khi lời dẫn hết |
|---|---|---|
| Explore · Notebook | Polaroid và tab màu trống | Đặt cụm và nghĩa lên trước trong phân cấp chữ; Polaroid giữ bối cảnh, lịch và ví dụ vào theo nhịp. |
| Listen Again / Story Replay | Headphone trên giấy xé và artwork truyện | Tùy nhánh của tập. Listen Again dùng nghe sạch rồi transcript. Story Replay mở bằng lời dẫn ngắn và chạy trọn truyện bằng master sạch. |
| Comic Recall | Thẻ chương và strip câu hỏi trên artwork full-frame | Mở câu hỏi sau định hướng; giữ frame qua lúc nhớ và peel đáp án. |
| Your Turn | Khung hội thoại từ thế giới truyện và giấy rose | Chuyển qua POV; giữ prompt, im và mẫu đáp thành ba trạng thái. |
| Summary / End | Cột đọc năm cụm / bìa booklet thật | Summary dành cho nội dung học. Outro giới thiệu Notebook bằng lời, End Screen giữ CTA hình và chừa vùng native. |

Fraunces cho title biên tập, Kalam cho cụm và thoại/trích dẫn, Nunito Sans cho nghĩa, chỉ dẫn và nhãn trạng thái. Giữ cỡ đó khi xuống hai dòng; lời nghe Pass 2 dùng một nhấn màu trên cụm, không lặp dòng nghĩa. Câu hỏi, giữ im và đáp án có cấp chữ và cue khác nhau. Luôn giữ mặt và vùng thao tác trong khung. Chuyển trang một lần với âm giấy nhẹ nếu phù hợp. Lời hướng dẫn đứng trong khung mở trước bài đầu; không rút khoảng học để bù lời dẫn. Dùng các cỡ portrait-fit trong §2.2 và kiểm toàn bộ ở 360/412 px, cả hai dòng dài nhất, cân nặng Nunito và chỗ trú subtitle. Slate phiên bản, khung đen và dấu đo thuộc sản xuất. [Pilot 01 v2.23 và màn hình so trên điện thoại](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#v223--ui-refinement--brand-preservation--tpl-0108)

#### Đạo diễn trang học và đoạn kết

- **Notebook.** Ưu tiên hiểu qua tình huống, rồi chốt cách dùng bằng tiếng Anh đơn giản. Mỗi cụm mở bằng câu thật trong truyện, mặc định có hai bối cảnh đời thường khác nhau, rồi một câu ngắn giải thích khi dùng. Mỗi ví dụ cần hình thể hiện khác biệt có nghĩa, lời thoại tự nhiên và khoảng nhìn trước câu đầu. Reveal bối cảnh rồi hệ quả, nhấn chính cụm khi nói đến. Giữ chữ ổn định, cho máy trôi nhẹ trong vùng ảnh, đưa một tiếng giấy ngắn khi sang cụm mới. Khi reveal một thẻ, viền, ảnh và chữ lên như một khối. Soi khung đang mở ở tốc độ nguồn để phát hiện dấu viền ló ra hoặc chữ bị cắt giữa từ. [Năm Note và mười ví dụ của Pilot](../Videos/pilot01-weekend-plans/owner-review/notebook-v233/README.md)
- **Recall và Your Turn.** Recall giữ ba trạng thái câu hỏi, khoảng nhớ có gợi ý khi cần, rồi đáp án. Your Turn cho nhân vật hỏi, chuyển sang pose lắng nghe suốt cửa sổ tự nói, rồi hiện thẻ **Example reply** rõ vai người xem. Tiến trình và thời gian giữ nằm trong timeline, bảo vệ khoảng đáp trước khi mở đáp án. [Mẫu chỉnh phân cấp UI Current](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#v223--ui-refinement--brand-preservation--tpl-0108)
- **Takeaways và Signature Outro.** Dành phần chính của Summary cho vùng đọc. Với outro Gemma–Cap, dùng nền riêng và sprite đăng ký neo trái/phải, diễn xuất theo người đang nói và người đang nghe. Gemma lấy đà, bật lên, đưa Notebook, rồi chào. Cap phản ứng tiết chế để tạo điểm rơi hài. Đoạn giới thiệu link phải khớp nơi thực sự đặt link của tập. End Screen có một CTA rõ cỡ điện thoại và vùng trống cho thành phần YouTube. [Mẫu outro hai nhân vật có thoại](../Videos/pilot01-weekend-plans/owner-review/signature-outro/pilot01-gemma-cap-outro-with-voice.mp4)

## 3. Layer 2 — Six Character-Driven Design Profiles (`ZUP-01`) & Character Authorship

* **Nguyên tắc Character Authorship:** *The Corner Notebook* không chỉ mượn bảng màu hay dán hình nhân vật lên một mẫu sách giáo khoa, mà phải thể hiện **cách suy nghĩ, khiếu hài hước, lời ghi chú bên lề, sở thích và góc nhìn** lấy trực tiếp từ [Zodiac-Universe_Character-Bible.md](Zodiac-Universe_Character-Bible.md) (`CH-9`: Gemma *freelance designer/DJ*, Cap *strategist*, Rio *silent observer*, Leo *showman*, Archer *wanderer*, Libby *adaptive soul*). Người đọc phải cảm nhận cuốn sổ bước ra trực tiếp từ thế giới của họ. Cho phép **phối hợp nhiều profile** trong cùng một booklet/tập.

| Nhân vật | Character Palette (từ `profile.json`) | Graphic Motifs & Decorative Assets | Editorial Personality | Layout Tendencies & Annotation Style | Tham chiếu |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Gemma** (*Y2K Maximalist*) | Hồng tóc `[255,41,157]`, tím áo `[168,114,224]`, vàng nhấn `[255,214,52]` | Sticker bướm, ngôi sao, băng cassette, ảnh polaroid dán washi tape caro, giấy xé hồng phấn | Nhiệt huyết, giàu cảm xúc, bốc đồng dễ thương | Bố cục năng động, thẻ hơi nghiêng nhẹ, lời chú viết tay cảm thán, gạch chân đậm, bong bóng tâm trạng (`Sigh...`, `♡`) | [BP-45](characters/gemma/dossier/gemma_dossier_style-profile.jpg) |
| **Cap** (*Dark Academia*) | Nâu tweed `[132,92,58]`, đen cổ lọ `[28,28,34]`, xám slate `[76,92,112]` | Giấy kẻ ô vuông (*grid*), kẹp giấy đồng, vết tách cà phê nhẹ, ký họa kiến trúc/laptop, băng dán xám rêu | Điềm tĩnh, thực tế, tư duy cấu trúc | Bố cục gọn thẳng hàng, sơ đồ *Cause → Effect*, checklist vuông ngắn gọn, chú thích súc tích kiểu sổ tay nghiên cứu | [BP-46](characters/cap/dossier/cap_dossier_style-profile.jpg) |
| **Rio** (*Romantic Goth*) | Nền ấm `[169,107,79]`, nhấn mận/rượu vang `[129,59,100]` | Trăng khuyết, sao mảnh, dải phim 35mm, hoa/lá ép khô, mực rượu vang đậm | Trầm lắng, quan sát tinh tế, giàu chất thơ | Khoảng thở rộng, khung dải phim (*filmstrip*), dòng chú nhẹ nhàng sâu lắng, gạch chân nét mực kép | [BP-47](characters/rio/dossier/rio_dossier_style-profile.jpg) |
| **Leo** (*90s Hip-hop*) | Nền ấm `[201,138,89]`, vàng nghệ `[210,161,42]` | Tường gạch, vệt cọ vàng, vé nhạc, băng cassette, vương miện nhỏ, họa tiết đường phố *(0 logo thật `C1`)* | Phóng khoáng, vui vẻ, giàu năng lượng nhóm | Khối thẻ đa cột kiểu zine/poster, tiêu đề nghiêng táo bạo, mũi tên chỉ lựa chọn *Try this instead* | [BP-48](characters/leo/dossier/leo_dossier_style-profile.jpg) |
| **Archer** (*Classic Western*) | Nền ấm `[185,130,95]`, nâu da `[150,99,58]` | Sổ tay hành trình, bản đồ tuyến nét đứt/nét liền, ký họa núi/thông, polaroid kẹp ghim | Tự do, chiêm nghiệm, thực địa | Bố cục *Planned path vs Actual path*, thẻ giấy cũ rách mép, ghi chú ngắn theo chặng đi | [BP-49](characters/archer/dossier/archer_dossier_style-profile.jpg) |
| **Libby** (*Acubi Minimalism*) | Nền sáng `[227,179,147]`, tím khói `[137,134,190]` | Tím khói/than chì tối giản, giấy xé mép sạch, hoa oải hương ép, ánh sao nhỏ | Nhẹ nhàng, chọn lọc, tinh gọn | Nhiều khoảng trắng sạch, đối chiếu lựa chọn tối giản (`A ... or B ...`), ít họa tiết trang trí | [BP-50](characters/libby/dossier/libby_dossier_style-profile.jpg) |

---

## 4. Comic Visual Language & Reference Units

### 4.1 Design Vocabulary (`9` Hình thức Panel) vs. Trạng thái Mã `vidkit`
* **Được phép trong thiết kế (`Design Vocabulary` — dùng cho Storyboard, Booklet & Prototypes):** `Rectangular`, `Diagonal`, `Inset`, `Panel Breaking`, `Full Bleed`, `Organic / Torn Panels`, `Triptych`, `Asymmetric Grid`, `Polaroid Collage` (minh họa tại *Owner Review*).
* **Đã triển khai trong `vidkit.comic` (kiểm chứng trên `main` ngày `2026-12-05`, chưa tự xác nhận tính năng mới):** `PolygonPanelLayout` (`polygon` / chữ nhật), `DiagonalSplitLayer` (hiện là chia chéo tĩnh — nâng cấp động ở `PRO-014`), `InsetPanelLayer`, `PanelBreakingLayer`. Các hình thức như `Organic / Torn`, `Triptych`, `Asymmetric Grid`, `Polaroid Collage` ưu tiên dựng bằng HTML/CSS/SVG trong *Booklet* / *Presentation Templates* (`TPL`), không ép code tất cả vào `vidkit.comic` cùng lúc.

### 4.2 Đơn vị Tham chiếu Chuẩn (`Units`)
| Thành phần | Video `1920×1080` (`vidkit` / `TPL` / `PL`) | Booklet `Portrait` (`1200×1700` / `A4`) |
| :--- | :--- | :--- |
| **Panel Border (`border_width`)** | `ratio` theo bề rộng khung (`0.004–0.006` of `W`, mặc định `~8–11 px`) | `pt` / `px` (`2–3 pt` / `4–6 px` khi xuất `1200px`) |
| **Gutter (`gutter_width`)** | `ratio` theo bề rộng khung (`0.006–0.010` of `W`) | `mm` / `px` (`4–6 mm` / `16–24 px`) |
| **Icon Stroke** | `px` theo `1080p` (`2.5–3.5 px`, `viewBox` SVG chuẩn `24×24`) | `pt` / `px` (`1.5–2 pt` trên SVG vector) |
| **Padding & Spacing** | Grid `8 px` hoặc `ratio` (`0.015–0.03` of `W/H`) | Grid `8 px` (`24–40 px` @ `150 DPI` ≈ `4–7 mm`) |

### 4.3 Regression Baseline (Iconography, Speech Bubbles, Transition Grammar & Split-Attention)
* **Iconography:** Bộ SVG nét mực `#29242D` (`viewBox 24×24`, `stroke-width 2.5–3.5 px` @ `1080p` / `1.5–2 pt` print): `calendar`, `clock`, `notebook`, `pencil`, `lightbulb`, `check-circle`, `headphones`, `waveform-static` *(chỉ minh họa, không làm nút giả)*, `coffee-cup`, `chat-bubble`, `location-pin`.
* **Speech Bubble Styles:** Giữ đủ `6` kiểu của [vidkit.comic](../../../../tools/vidkit/docs/fx/KEYS.md#hiệu-ứng-comic-bubble) (`normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`, `deadpan_minimal`), nền `#FFFFFF` (Video) / `#F3E9D9` (Booklet), viền `#29242D`.
* **Transition Grammar & Comic-to-Notebook:** `DiagonalSplit` (`PRO-014` `0.35–0.45s` preset), `Comic-to-Notebook` (`TPL-02`: thu khung truyện thành *Polaroid* trên nền `#F3E9D9` hoặc lật trang `0.4–0.6s`), `Page Slide / Hold / Fade` (`0.2–0.35s`). Không đặt hiệu ứng mạnh đè lên cửa sổ phát âm cụm mục tiêu `CK-*` (`LINT-COMIC-SPLIT-ATTENTION`).

---

## 5. Semantic Highlight & Dialogue Rules

* **4 Semantic Highlight Roles (chỉ dùng có mục đích học tập, không trang trí vô nghĩa):**
  1. `target_phrase`: Vệt bút dạ `color.gold` / `color.rose` (`25–30%` alpha) + gạch chân mực; dùng cho cụm mục tiêu `CK-*`.
  2. `sentence_pattern`: Khung hoặc nhãn cấu trúc `color.slate` (ví dụ `I ended up + V-ing`).
  3. `correction` / contrast: So sánh trực quan `✕` (`color.rose`) vs `✓` (`color.slate` / `color.gold`), ví dụ `Fri 6 PM ✕ → Sat 10 AM ✓`.
  4. `active_spoken_text`: Nhấn cụm/dòng đang được đọc ở `TPL-03` (lượt 2) hoặc `PL-01`.
* **Quy tắc Speech Bubble (`vidkit.comic` & Booklet):**
  * **Vị trí & che khuất:** Đặt gần đầu người nói, **tuyệt đối không** che mắt, miệng, đạo cụ cốt lõi (đồng hồ, màn hình điện thoại) hay dải phụ đề `y = 0.80..0.92`.
  * **Thứ tự đọc (`Reading Order`):** Trái → phải, trên → dưới; câu hỏi/mở trước nằm cao hơn câu đáp.
  * **Speaker Attribution:** Đuôi bong bóng chỉ rõ về miệng/vai người nói (hoặc avatar nhỏ khi ở chế độ *Transcript* `TPL-03`).

---

### 5.1 Comic Experience và Story Replay

- Render bubble bằng FX `comic-bubble` hoặc biến thể ảnh giấy của Vidkit, trên track overlay có thể bật, tắt. Artwork và master truyện giữ sạch. Dùng **Kalam Bold** của pack cho thoại truyện. Dùng giấy organic cho Gemma và dáng tiết chế cho Cap. Lời tự nói ra tiếng dùng whisper nét đứt, nội tâm dùng thought dạng mây. Với lời ngoài khung hay qua điện thoại, thêm chỉ dấu người nói hoặc dấu hiệu thiết bị. Burst chỉ dùng ở cú nhấn thật. Giữ thoại tiếng Anh nguyên ý và đúng người. [Mẫu phân vai và mốc cue](../Videos/pilot01-weekend-plans/owner-review/comic-story-replay/review-v227/REVIEW.md)
- FX đo dòng chữ theo font thật và lòng giấy an toàn của từng hình. Tự ngắt dòng, tự fit theo giới hạn thiết kế và kiểm cả vùng viền cong. Khi vượt ngưỡng đọc trên điện thoại, mở rộng vùng an toàn hoặc tách cú thoại theo cụm ý. So khung lúc xuất hiện và lúc giữ ở cỡ đích để kiểm chữ, đuôi bubble, mắt, tay và đạo cụ. Câu nối giữ vị trí và nhịp xuất hiện liền mạch.
- Canh vào lúc cụm lời được nói, giữ đủ thời gian đọc và để punchline xuất hiện theo audio. Nhấn cụm mục tiêu theo âm đầu đã đối chiếu với take thật, giữ màu đến khi bubble ra. Replay giữ nguyên hình, camera, giọng, Foley, nhạc và thời lượng truyện. So một cặp khung cùng thời điểm và đo mốc âm thanh ở bản ráp. [Cặp hình Comic và Replay của Pilot](../Videos/pilot01-weekend-plans/owner-review/notebook-v233/comic-replay-pairs.jpg)

## 6. Sprite Dialogue (`Mode B`) & Passive Listening (`PL-01`)

* **Phương thức ưu tiên:** `Passive Listening` dùng **Mode B (`Sprite Dialogue Mode`)** — nền bối cảnh sạch (*Environment Pack*) + sprite nhân vật `ZUP-01 Tactile Ink & Print` (*Expression Pack*, *Pose Pack*) + **lớp tiền cảnh che phủ (`Foreground Table Occlusion Layer`)** (mặt bàn café, tách cà phê, bình hoa tách nền RGBA) để nhân vật ngồi tự nhiên *sau* mặt bàn thay vì dán nổi lên ảnh.
* **Kiểm soát alpha & ánh sáng:** Bắt buộc qua `vidkit video-cutout` + defringe không viền trắng/xám; đồng bộ tỷ lệ đầu `U` và ánh sáng ấm/mát giữa sprite và nền; làm mềm header và thanh thoại thành dải giấy xé (*torn-paper strip*).
* **Registration Anchors & Continuity:** Mọi sprite cùng nhân vật dùng chung điểm neo chân/hông và chuẩn chiều cao đầu `U` (`ZUP-01` / `Character Consistency Bible`) để không bị nhảy kích thước hay trôi vị trí khi `Pose Swap` / `Expression Swap`.
* **Cấm giảm Alpha sprite để nhấn người nói:** **Không** giảm `opacity` của người nghe xuống trong suốt (tránh nhìn xuyên nền). Thay bằng **tăng/giảm nhẹ độ sáng (`brightness 0.85–0.92`) hoặc color grading dịu nhẹ** trên người nghe, giữ người đang nói ở mức chuẩn `1.0`.
* **Hai Configurable Listening Presets (`PL-01`):**
  1. **`Sentence Repeat`:** Phát cụm mục tiêu hoặc câu ví dụ ngắn → khoảng nghỉ lặp lại (`pause_sec` configurable, mặc định `1.0–1.5s`) → phát lại hoặc biến thể ngắn.
  2. **`Dialogue Repeat`:** Phát cặp thoại ngắn hoàn chỉnh (`Gemma ↔ Cap`, giữ giọng canonical) → khoảng nghỉ chuyển lượt (`pause_sec` configurable) → lặp lại cụm/cặp tiếp theo.
* **Giới hạn trải nghiệm:** Đơn giản, ngắn (`~2–3` phút), không tạo storyline mới, không biến thành podcast, và không tạo pipeline sản xuất độc lập.

---

## 7. Audio Identity (Bao gồm Profile riêng cho Passive Listening)

| Profile | Giọng & Nhịp | BGM & SFX | Loudness & True Peak (`AU-1..AU-5`) |
| :--- | :--- | :--- | :--- |
| **Main Video (`TPL-01..08`)** | Giọng nhân vật canonical tự nhiên; khoảng nghỉ `Recall Hold` tĩnh sạch | `Opening Jingle` (`2–3s`), `Notebook Cue` (lật giấy `CC0`), `AUD-END` café; `0` tiếng click nút giả | **Per-asset:** cân thoại `-18..-16 LUFS`, nhạc nền dưới thoại `-20..-24 dB` · **Final mix:** `-14.0 LUFS` integrated, True Peak `<= -1.5 dBTP` |
| **Passive Listening (`PL-01`)** | Giọng canonical rõ ràng, nối âm tự nhiên, khoảng nghỉ `1.0–1.5s` giữa lượt | **Mặc định KHÔNG BGM và KHÔNG SFX gây phân tâm** (giữ mắt-tự-do, nghe sạch khi di chuyển) | **Per-asset:** thoại sạch đồng đều · **Final mix:** `-14.0 LUFS` integrated, True Peak `<= -1.5 dBTP` |

---

## 8. Cổng Nghiệm thu Token (`EPIC-042C`)
1. Mọi thông số `default` trên được kiểm chứng qua **Static Screen Prototypes** (`TPL-01..08`, `BK-01..06`, `PL-01`) và **Render Tests** thực tế (test đọc **portrait-fit**, **landscape playback**, và **mobile booklet reading** trên điện thoại).
2. Chỉ đóng băng token sau khi **Owner cấp Visual Acceptance** ở `EPIC-042C`.

---

## 9. Rà soát Phương thức Sản xuất (`Approach A/B/C`) cho Wave 1 & Wave 2

| Màn hình / Trang | Đợt | Phương thức | Thành phần cần điều khiển độc lập (`vidkit` / code) | Thành phần giữ nguyên khối (`ImageGen Complete Artwork`) | Asset tái sử dụng |
| :--- | :-: | :-: | :--- | :--- | :--- |
| **`TPL-01`** Episode Opening | W2 | **B** | Title tập, `Ep. nn`, nhạc hiệu `Opening Jingle` | Bức tranh bìa mở tập + *The Corner Stories* masthead | `masthead_the_corner_stories.png`, 4 fonts |
| **`TPL-02`** Learning Notebook | W1 | **B / C** | Cụm mục tiêu + highlight sweep, nghĩa `A2→B1`, `Before/After` flip, `Polaroid` trượt vào (`Learning Transition`) | Nền giấy scrapbook hoặc cảnh nền đã dựng sẵn | `paper_strip_wide`, `polaroid_frame`, `calendar_before/after`, `masthead_notebook`, `Kalam/Caveat/Nunito` |
| **`TPL-03`** Listen Again | W2 | **B** | Audio gốc 2 lượt (`sạch → transcript highlight`), chuyển highlight theo thời gian | Khung cảnh/nhân vật nền giữ nguyên khối | `paper_strip_wide`, `Nunito Sans`, `Kalam Bold` |
| **`TPL-04`** Comic Recall | W2 | **B** | `3` state (`Question → Hold [wait_sec] → Answer Reveal`), câu hỏi & đáp án hiện đúng nhịp | Khung truyện `MasterFrame` giữ nguyên khối | `paper_strip_medium`, `Kalam Bold` |
| **`TPL-05`** Your Turn (POV) | W2 | **B** | `wait_sec` đếm thầm, nét mặt lắng nghe rồi `Example reply` | Bối cảnh POV nhân vật giữ nguyên khối | `paper_strip_medium`, `Kalam Bold`, `Nunito Sans` |
| **`TPL-06`** Episode Summary | W1 | **B** | Danh sách động `items[]`; CTA dùng ở TPL-08 | Bố cục scrapbook nền + Polaroid kỷ niệm vẽ hoàn chỉnh (`BP-53`) | `icon_*`, `masthead_notebook`, `Kalam Bold`, `Nunito Sans` |
| **`TPL-07`** Episode Closure | W2 | **A / B** | Câu callback, giữ điểm nhìn ở nhân vật | Cảnh kết nhân vật giàu cảm xúc (tĩnh hoặc camera chậm) | Phụ đề riêng khi cần |
| **`TPL-08`** End Screen | W2 | **A / B** | Nhãn phụ nhẹ bên trái nếu cần (`0` nút YouTube giả) | Nền hoàn chỉnh chừa sẵn vùng thẻ YouTube bên phải | `4` fonts |
| **`PL-01`** Passive Listening | W1 | **C** | Swap sprite `Gemma/Cap`, nhấn sáng người nói (`brightness`), đổi chữ thoại theo câu | Nền *The Corner Café* + lớp bàn tiền cảnh (`cafe_table_foreground.png`) | `gemma/cap` tactile sprites, `cafe_table_fg`, `pl01_dialogue_strip`, `Nunito Sans` |
| **`BK-01..06`** Booklet | W1–2 | **A / B** | Chỉ patch/render chữ ở ô có sai chính tả, sai cụm `CK-*`, hoặc cần tách `Answer Key` (`QG-BK-1`) | **Toàn bộ trang sổ tay minh họa giàu cá tính `Gemma`/`Cap` do ImageGen vẽ nguyên trang** | `4` fonts (chỉ dùng khi cần patch) |
