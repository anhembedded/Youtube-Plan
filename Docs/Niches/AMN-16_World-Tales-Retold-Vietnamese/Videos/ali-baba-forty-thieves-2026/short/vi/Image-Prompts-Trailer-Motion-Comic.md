# Bộ ảnh duyệt storyboard · Ali Baba Short

- **Trạng thái.** Bản thử bố cục 9:16 cho [storyboard đủ 22 câu](06_VISUAL_STORYBOARD.md). Tạo bằng ImageGen từ hồ sơ mẫu Cassim. Cắt 16 panel riêng, giữ tranh nguồn và khung xem thử.
- **Quy tắc.** [Bảng rule AMN-16](../../../../Workflow/Bang-Rule-AMN16-van-tat.md) · [CH-8](../../../../Channel/Visual-Storytelling-Direction.md) · [BP-01–03](../../../../Channel/visual-references/README.md).
- **Dàn trang mới.** Các tờ dưới đây là kho tranh nguồn. [Các trạng thái trang](preview/comic-page-states.jpg) cho thấy ô giữ lại và ô chen từ cùng tranh đã cắt. VA-02 cấp hai crop riêng cho tay và mặt. Không yêu cầu AI vẽ thêm cảnh khi một crop cùng trục đã trả đúng nhịp.
- **Phạm vi.** Tranh tạo theo cửa sổ Short để duyệt. Tờ nguồn 941 × 1672 px, ảnh cắt 459 × 816 px. Các crop 9:16 chỉnh từ tờ gốc, chừa 4 px mỗi cạnh quanh ranh chia trước khi canh tỷ lệ. Ảnh độ phân giải sản xuất và cổng duyệt bản dài vẫn mở.
- **Tham chiếu Cassim.** [Tờ mẫu Cassim](sheets/Cassim-reference.png) lần lượt cho thấy nét mặt, dáng và trang phục, cùng tư thế nghe qua đá. Tình huống dựa trên [SRC-638 và SRC-639](../../02_SOURCE_DOSSIER.md). Tạo hình và trang phục là lựa chọn mỹ thuật.

| Tờ nguồn | Ô theo hàng, trái sang phải | Kiểm khi duyệt |
| :--- | :--- | :--- |
| [S1 · Cửa hang và hồi tưởng](sheets/S1-door-and-flashback.png) | VA-01, VA-02, VA-03, VA-04 | Thấy cửa và vàng ở khung đầu. VA-03 lật theo chiều ngang để giữ hướng nhìn. VA-04 cần kiểm mép áo khi tạo bản độ phân giải sản xuất. |
| [S2 · Ngưỡng cửa và băng ngựa](sheets/S2-threshold-and-return.png) | VA-05, VA-06, VA-11, VA-12 | Dải sáng tắt theo cửa, túi vàng ở chân vách, kỵ mã xuất hiện sau tiếng vó, kết cục còn bỏ ngỏ. |
| [S3 · Bốn trạng thái cùng góc](sheets/S3-acting.png) | VA-07, VA-08, VA-09, VA-10 | Vai, mặt và tay thay đổi trong cùng bố cục. Canh chỗ đặt khe đá và cỡ mặt khi dựng. |

## Ảnh đã cắt

[VA-01](images/VA-01_ket-trong-hang.jpg) · [VA-02](images/VA-02_co-nho.jpg) · [VA-03](images/VA-03_tro-lai-vach-da.jpg) · [VA-04](images/VA-04_goi-dung.jpg) · [VA-05](images/VA-05_cua-khep.jpg) · [VA-06](images/VA-06_bao-vang.jpg) · [VA-07](images/VA-07_goi-sai.jpg) · [VA-08](images/VA-08_cho-cua.jpg) · [VA-09](images/VA-09_thu-lai.jpg) · [VA-10](images/VA-10_nghe-vo.jpg) · [VA-11](images/VA-11_bong-ngua.jpg) · [VA-12](images/VA-12_sau-cua.jpg)

## Prompt tạo tờ mẫu Cassim

```text
Create a landscape 3:2 character reference sheet, as a serious adult historical-folktale oil painting, for a fictional merchant Cassim in Ali Baba (original visualization, not based on any adaptation or real person). Three equally sized aligned vertical studies of the same man, no writing at all: left a clear head-and-shoulder 3/4 face in soft daylight; center a full figure including clothing and boots in neutral pose; right a comparable 3/4 medium pose listening toward an unseen rock seam, one hand half-raised. This is the canonical continuity sheet, unobstructed face, no props blocking clothes, no graphic borders or text. Cassim is a well-fed middle-aged West Asian merchant, about 48, stocky adult frame and rounded shoulders, olive tan complexion, broad slightly hooked nose, heavy dark eyebrows and dark attentive eyes, short squared dark beard with grey at both temples, black-ink turban neatly wrapped low, deep indigo merchant robe with plain thin ochre-gold trim and a dark oxblood belt, scuffed brown leather boots. No jewelry except a plain brass signet ring on his right hand. Personality: socially confident and proud, gestures economical, tries to stay composed as certainty drains into glancing unease. He plays the joke earnestly and never mugs. Earth ochre, ash slate and indigo, subdued amber edges, restrained tactile brushwork, durable garments, anatomically accurate, no caricature, no glossy lighting, no modern objects. Simple muted studio backdrop, easy to see face, clothing, hands and proportions.
```

## Prompt dùng chung cho ba tờ truyện

Đính kèm tờ Cassim làm tham chiếu mặt, dáng, áo và cử chỉ. Ghép phần chung dưới đây với nội dung riêng của từng tờ.

```text
Create ONE tall 9:16 full-bleed storyboard contact sheet, exactly FOUR portrait paintings in a mathematically equal two-column two-row grid, each panel itself 9:16, with the horizontal and vertical divisions precisely at 50%. No gutters, no frames, no letters, no panel numerals, no render of this prompt. Exact panel positions described below. Each panel is reusable as an independent vertical shot. In every panel place faces, hands, and story signals in the central portion (between 18% and 68% of panel height), with uncluttered rock or dark floor at bottom 26% for captions. Full bleed compositions, no fake bokeh side pillars. Cinematic adult historical folktale oil illustration, tactile painterly surface, no cartoon, no gore, no neon or motif stickers. Shadowed slate-gray rock, subdued earthen ochre and restrained lamplight, readable midtones. Cave identity: tall slab with one near-vertical unadorned split and an off-center diagonal crack, no keyhole, no wood or door handle. The attached character dossier gives Cassim's exact face on the left, outfit/build in the center, listening pose on the right. Cassim is a 48-year-old well-fed stocky West Asian merchant, olive-tan broad face, heavy black brows, broad hooked nose, dark eyes, squared beard grey at temples, low black ink turban, deep indigo robe with fine thin ochre gold edging, muted oxblood sash, leather boots, plain brass signet on his right hand. Earnest, socially sure of himself, proud, economical gestures and deadpan restraint, falling from certainty into unease; no mugging. Use only fictional characters.
```

### Tờ S1

```text
TOP LEFT (VA-01): from INSIDE cave, medium-wide over the merchant's right shoulder. He is on the right facing left toward the imposing closed slab, with warm believable heaped gold and one sack in the near lower-right background, behind his shoulder. Three distinct depth planes, no visually competing figures. Large dark split visibly blocked. Dramatic reading even on a phone.
TOP RIGHT (VA-02): same inside axis, meaningful close crop; Cassim's three-quarter leftward profile and right index finger touching rough slit sit at middle height; brows pinch, lips nearly open but frozen, no exaggerated fear. Rock occupies left half, diagonal crack above hand. Bottom mostly blank rock shadow.
BOTTOM LEFT (VA-03): daylight mist flashback at the OUTSIDE of the same cliff. Cassim seen in three-quarter rear, striding toward the vertical break on his left. A couple of loaded pack mules small in the background imply the rest outside the frame. Cool slate woodland with warm browns. His proud upper body is visible and readable.
BOTTOM RIGHT (VA-04): outside cliff, medium 3/4 profile in daylight, Cassim on right facing left speaking confidently toward slit, lips open with one open right palm next to it. Thin warm reflected light appears INSIDE the narrow vertical slit only, in contrast to cool woodland light. No light rays, no bright spectacle.
```

### Tờ S2

```text
TOP LEFT (VA-05): long camera from DEEP INSIDE toward closing stone gate. A dark silhouette of Cassim, matching outfit, moves deeper into cave, near right, sideways to camera. The last cool forest daylight forms a narrow line at the tall slab and a narrow line on the rocky floor; doorway almost closed, no other cave mouth or modern light.
TOP RIGHT (VA-06): close detail at the stone floor immediately inside the slab. Cassim's recognizable indigo gold-edged sleeve, right hand and brass signet with a cloth sack of gold; a lone subdued coin rolled close to the rock split. Adult believable hand, exact five fingers, his sleeve not overly ornate. Highlight lands around the center, enough darkness around corners.
BOTTOM LEFT (VA-11): outside at fading light, low long shot from rock edge, three unnamed distant riders are mostly silhouettes and approaching the cliff through a sparse rocky grove, one horse in front, rear ones legible smaller. Earth and low dust, no weapons foreground, no graphic action, no identifiable separate faces. Keep their heads and legs within center staging.
BOTTOM RIGHT (VA-12): from INSIDE, medium-close again, Cassim on right facing left with leftward profile visible, his right palm flat on the split at chest height, holding breath; paint brows drawn and mouth shut. Gold is an extremely muted accent at edge behind him. No opening, no resolution. Give a little space to the top and clear dark area below for end caption.
```

### Tờ S3

```text
A MATCHED ACTING SHEET. Lock all four panels to the identical medium close, exact light and camera, same slit geometry in upper and lower left, same horizontal position and scale of Cassim's head and shoulders in the right half, leftward three-quarter profile, muted lamp from camera right. Keep DOOR COMPLETELY SEALED in every panel. No environment progression. Painting should look like four frames from one locked-off take, each head and shoulder within the same registration.
TOP LEFT (VA-07): Cassim chin only slightly raised, mouth open mid confident call, right palm lifted and open toward the slit.
TOP RIGHT (VA-08): after calling, mouth now closed, the same lifted hand just freezes in place, eyes fixed on the same unmoving rock, brows nearly unchanged; subtle deadpan.
BOTTOM LEFT (VA-09): same framing, he starts counting names on two fingertips close to his chest, eyes briefly downwards, he tries to keep dignity. No sketch icons or floating objects.
BOTTOM RIGHT (VA-10): same exact wall and portrait camera, chin shifts inward and he angles his ear faintly toward the slit, palm resting against wall; tense brows, serious attention, no exaggerated pose or panic.
```

## Tờ bổ sung S4 · Đủ thoại T01–T22

[Tờ gốc S4](sheets/S4-full-dialogue.png) cấp bốn ô cho [bản dựng 80,70 s](preview/ali-baba-full-22-lines.mp4). Tạo bằng ImageGen với [mẫu Cassim](sheets/Cassim-reference.png) và [tờ S1](sheets/S1-door-and-flashback.png) làm tham chiếu. Tờ nguồn 941 × 1672 px, ảnh cắt 459 × 816 px. Đàn la xa chỉ đọc như một đoàn theo chiều sâu, không dùng hình để kiểm đếm.

| Ảnh | Câu | Vai trò |
| :--- | :--- | :--- |
| [VA-13](images/VA-13_doan-la-keo-ruong.jpg) | T05–T06 | Cho thấy đội hình vận chuyển và giữ đúng cảnh cho “bá khí”. |
| [VA-14](images/VA-14_gom-bao-vang.jpg) | T10 | Thấy trọng lượng bao, Cassim kéo về phía cửa. |
| [VA-15](images/VA-15_vang-vo-dung.jpg) | T17–T18 | Vàng nằm lại, Cassim xuống vai khi câu chuyện chuyển nghiêm. |
| [VA-16](images/VA-16_nguong-cua-nha.jpg) | T22 | Lặp hình tượng cửa trong không gian mới, giữ kín kết cục. |

### Prompt tờ S4

```text
Generate a single 9:16 tall contact sheet made from exactly FOUR independently framed 9:16 adult historical folktale oil paintings, mathematical 2 columns 2 rows, division at exact horizontal and vertical halves, no gutters, no writing. Reference 1 is exact Cassim face, costume and body guide. Reference 2 is the approved matte oil style and story geography. Keep realistic slight brushwork, ash slate rough rock, warm earth ochre, muted indigo, subdued amber. 48-year-old stocky West Asian merchant, broad hooked nose, olive tan, black eyebrows and dark eyes, short squared beard with grey at temples, wrapped matte black low turban, deep indigo robe with thin muted ochre-gold trim, oxblood sash and scuffed leather boots, solid brass signet on right hand. He's proud and earnest; never caricature. Fictional old folktale setting, no modern objects, no visible weapons or violent action. Space for captions in lowest 25%, eyes and hands in middle. ALL characters dark-haired mature adults.
TOP LEFT: broad layered outdoor daylight scene looking along a long orderly pack mule caravan below limestone cliffs. Cassim on foot in front leading, enough distance to see a long file of mules and their empty strapped wooden chests. Each visible animal distinct, orderly pairs front to back going into mist; rails and tack cloth believable. This illustrates a caravan of ten, two or three farthest may be partly obscured by distance; never place more than ten animals. Frame figures with foreground stone, realistic scale, no crops of foreground heads.
TOP RIGHT: inside expanded cave near the vertical stone door seam. A three-quarter medium-wide view of Cassim working to drag bulging rough linen sacks of coins to the exit, weight visibly pulling back his shoulders as his two hands hold one sack. Existing chest, vessels and piles of gold behind, big empty seam on left. Adult anatomy, no glamour.
BOTTOM LEFT: inside SAME cave, large closed stone slab with a vertical seam, Cassim standing near it with shoulders sunk, head angled down, one hand still touching his temple, other hand lowered. A heavy pile of gold sacks sits abandoned at his feet. The man and door dominate, gold less illuminated than in previous cell. He is in quiet fear, restrained disappointment giving way to tense alertness.
BOTTOM RIGHT: a quiet modest old stone home's shut wooden doorway and unlit courtyard before dawn, seen obliquely from outside, shallow arch and thin sliver of warm lamplight across the dark ground, distant unidentifiable visitor shadow stretches toward threshold, no person visible or identifiable, no jars, no outcome shown. Echo the vertical seam of cave but different textures and space. No text, graphic overlay or glare anywhere.
```
