# Bổ sung tranh · Ali Baba Short Rev 3

Bộ này xuất phát từ [review bố cục Rev 3](06_VISUAL_STORYBOARD.md) và [animatic có ô chờ tranh](preview/rev3/Rev3-geometry-80s.mp4). Tranh mới giữ chất sơn dầu và tạo hình đã dùng cho pilot. Mỗi AX là một file riêng đúng tỷ lệ vùng lên hình, tối thiểu 1080 × 1920 cho toàn khung dọc. Dải ngang có bề rộng nguồn tối thiểu 1080 px và đúng hình dạng của ô. Cấm nướng chữ hoặc viền lên ảnh.

**Đích lưu.** Đặt ảnh cạnh [VA-01](images/VA-01_ket-trong-hang.jpg) trong thư mục short/vi/images, đúng tên ghi ở từng mục. Tạo ảnh theo từng nhóm đã được duyệt, rồi kiểm nhất quán trước khi cắt. Theo [quy tắc tạo ảnh của repo](../../../../../../../.agents/rules/image-generation.md), Owner là người tạo ảnh mặc định. Bộ prompt đi với [tờ định danh Cassim](sheets/Cassim-reference.png), gồm mặt nghiêng, toàn thân/trang phục và tư thế áp vách. Gắn thêm [S1 · vách ngoài](sheets/S1-door-and-flashback.png), [S2 · ngưỡng và tai nghe](sheets/S2-threshold-and-return.png), [S3 · diễn xuất cùng góc](sheets/S3-acting.png) hoặc [S4 · bao vàng](sheets/S4-full-dialogue.png) theo vai trò mô tả dưới đây.

**Cặp cùng trục.** Duyệt ảnh tham chiếu của AX05B rồi dùng làm ảnh đầu vào cho AX05C. Duyệt AX06A trước AX06C. AX08 thử bằng [VA-07](images/VA-07_goi-sai.jpg) và được dùng nguyên hình qua S09 trong animatic; vòng tranh sản xuất có thể làm controlled edit trên ảnh gọi đúng [VA-04](images/VA-04_goi-dung.jpg) nếu cần đồng nhất hơn. AX02A/B đã tạo thành hai tranh độc lập, giữ nguồn cũ làm tham chiếu động tác từ [VA-02](images/VA-02_co-nho.jpg); đã thay vào hai ô landscape ở S02. Kiểm AX04A/AX07B là chi tiết vật liệu đọc được, AX10B lộ các ngón tay và AX14 đủ lớn để nhận ra ngựa.

## Kết quả tạo ảnh

Đã tạo đủ 14 AX bằng ImageGen theo chỉ đạo Owner. [Bản duyệt có tranh và âm](preview/rev3/Rev3-art-review-80s.mp4) thay toàn bộ ô chờ. Xem [kích thước, mã băm và kiểm audio](preview/rev3/Rev3-art-register.json). Bốn cặp giữ ở dạng tờ để kiểm trục: [tay và mặt S02](sheets/AX02AB_Rev3-matched.jpg), [cửa nhìn từ ngoài](sheets/AX05BC_Rev3-matched.jpg), [cửa nhìn từ trong](sheets/AX06AC_Rev3-matched.jpg) và [Cassim ngồi / bao bỏ lại](sheets/AX12AB_Rev3-matched.jpg). Cặp cửa trong dùng bố cục tờ gần vuông để hai ô riêng gần đúng 9:16. Cảnh bước qua ngưỡng dùng crop chân và vạt áo từ AX06A để giữ phương vị cửa.

| AX | Ảnh đã tạo | Pixel nguồn sau cắt |
| :--- | :--- | :--- |
| AX02A | [Ảnh](images/AX02A_rev3.jpg) | 1246 × 618 |
| AX02B | [Ảnh](images/AX02B_rev3.jpg) | 1246 × 618 |
| AX03 | [Ảnh](images/AX03_rev3.jpg) | 941 × 1672 |
| AX05B | [Ảnh](images/AX05B_rev3.jpg) | 1664 × 461 |
| AX05C | [Ảnh](images/AX05C_rev3.jpg) | 1664 × 462 |
| AX06A | [Ảnh](images/AX06A_rev3.jpg) | 656 × 1174 |
| AX06C | [Ảnh](images/AX06C_rev3.jpg) | 656 × 1174 |
| AX07C | [Ảnh](images/AX07C_rev3.jpg) | 941 × 1672 |
| AX10A | [Ảnh](images/AX10A_rev3.jpg) | 1923 × 818 |
| AX10C | [Ảnh](images/AX10C_rev3.jpg) | 941 × 1672 |
| AX11 | [Ảnh](images/AX11_rev3.jpg) | 941 × 1672 |
| AX12A | [Ảnh](images/AX12A_rev3.jpg) | 1664 × 467 |
| AX12B | [Ảnh](images/AX12B_rev3.jpg) | 1664 × 456 |
| AX15 | [Ảnh](images/AX15_rev3.jpg) | 941 × 1672 |

Ảnh tỉ lệ đúng cho bản duyệt. Các ô toàn khung có kích thước nguồn nhỏ hơn mục tiêu Full HD, còn phải kiểm độ nét ở kích thước xuất bản. Giữ bộ brief bên dưới làm hồ sơ tái tạo.

## AX03

- **Đích:** images/AX03_rev3.jpg. **Khổ:** 2:3 hoặc dọc 9:16, full bleed.
- **Tham chiếu:** Cassim-reference; VA-03.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Wide two-shot at dawn before the journey, both brothers visible in three-quarter view, reading immediately as different people. Cassim in dark indigo at right, chest forward and eye on Ali Baba. Ali Baba is the approximately 40-year-old poor woodcutter from the original prompt, shown deliberately in side/back silhouette pending a face reference: worn earthy brown robe, plain sash, rough hands and relaxed modest posture. No shared facial silhouette or hat shape; keep Ali Baba face obscured. Both adults, no extra people.
```

## AX05B

- **Đích:** images/AX05B_rev3.jpg. **Khổ:** dải ngang rộng, khung phản hồi.
- **Tham chiếu:** VA-04; S1.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Door detail from the exterior matching VA-04; slab completely closed, seam dark, no glow. Exact tripod camera, stones, crack and framing will be used for AX05C. Door alone, no duplicate face or character.
```

## AX05C

- **Đích:** images/AX05C_rev3.jpg. **Khổ:** dải ngang cùng tỷ lệ AX05B.
- **Tham chiếu:** AX05B khi có; VA-04.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Edit AX05B with exact framing and light direction. Open the slab one narrow physical hand-width and reveal reflected amber room light behind it, natural stone edges. Preserve the crack shape, location and all surrounding rocks. Door alone, no painted glow.
```

## AX06A

- **Đích:** images/AX06A_rev3.jpg. **Khổ:** dọc 9:16.
- **Tham chiếu:** VA-05; Cassim-reference; S1.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

From inside looking toward the opening threshold, tall fully open stone door with the matching outdoor view. Cassim steps in with weight on the leading foot, rear three-quarter same clothes and signet, facing into the chamber. Keep this camera and doorway fixed for AX06C.
```

## AX06C

- **Đích:** images/AX06C_rev3.jpg. **Khổ:** dọc 9:16 cùng tỷ lệ AX06A.
- **Tham chiếu:** AX06A khi có; VA-05; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Matched end frame of AX06A with same viewpoint, seam and rock geometry; Cassim has finished taking the next step deeper toward the vault on the same screen direction. The slab is now fully closed and the last strip of daylight gone. Keep the adult figure clearly readable.
```

## AX07C

- **Đích ban đầu:** images/AX07C_rev3.jpg. **Khổ:** dọc 9:16.
- **Bản Final sau review 1 fps.** [AX07C Final](images/AX07C_final.jpg) dùng lại tạo hình, tư thế phủi tay và nguồn sáng của AX07C. Lùi máy để thấy toàn thân Cassim ở trái, bốn bao và vài đồng vàng ở phải. Không gian dưới bao dành cho phụ đề. ImageGen, 941 × 1672. SHA-256 `26a2acc0caa9fb289ac67e709180f8f531f36985893792e1728af350dd001a4f`.
- **Tham chiếu:** VA-14; VA-06; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Inside same cave beside the closed vertical seam, the bags already stacked by the exit. Cassim straightens his shoulders and brushes grit from his right palm after placing the last bag; body still weighted from work. Quiet confidence, gold texture and heavy cloth clear.
```

## AX10A

- **Đích:** images/AX10A_rev3.jpg. **Khổ:** dải ngang ở ô trên montage, landscape.
- **Tham chiếu:** VA-07; VA-09; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Inside same cave near the same stone seam. Cassim stubbornly retries, one arm still raised but notably lower than AX08, brows pinched, shoulders tilted forward, mouth attempting a new seed name. Show both face and gesture. Same axis and side light.
```

## AX10C

- **Đích:** images/AX10C_rev3.jpg. **Khổ:** dọc 9:16, dư khung để dùng ô dưới phải.
- **Tham chiếu:** VA-09; VA-07; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

At the same locked camera direction, Cassim leans into the unmoving slab with both open palms spread against the stone and shoulders strained. This silhouette visibly differs from raised-hand speech and counting fingers. Preserve both hands and eyes within phone readable area.
```

## AX11

- **Đích:** images/AX11_rev3.jpg. **Khổ:** dọc 9:16.
- **Tham chiếu:** VA-08; VA-05; Cassim-reference nếu có tay.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Unbroken blank slab occupies at least four fifths of the vertical picture. Blank seam, no lock or handle. Cassim appears only as a very small lowered sleeve and relaxed hand at the bottom edge, ring only if the hand is readable, surrendering posture, no close face.
```

## AX12A

- **Đích:** images/AX12A_rev3.jpg. **Khổ:** dải ngang rộng, panel trên.
- **Tham chiếu:** VA-15; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Cassim now seated at the base of the same cold wall, head and shoulders slumped downward, hands loose on thighs. Adult full upper silhouette readable. Bare wall seam remains in established position. Warm gold at the edge has dimmed.
```

## AX12B

- **Đích:** images/AX12B_rev3.jpg. **Khổ:** dải ngang rộng, panel dưới.
- **Tham chiếu:** VA-06; VA-14; VA-15.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Abandoned heavy gold sacks lie on the same stone floor with a few dormant coins, side-light fading. No visible hand or person and nothing being picked up. Compose large fabric shapes for a wide shallow strip.
```

## AX15

- **Đích:** images/AX15_rev3.jpg. **Khổ:** dọc 9:16, full bleed.
- **Tham chiếu:** VA-01; VA-12; Cassim-reference.

```text
Adult historical folktale oil painting, realistic period-adjacent forms, visible restrained brushwork, warm earth ochre against cold slate, credible cloth/stone/skin, no modern objects, text, watermark, frames, cartoon reaction symbols, weapons in foreground, or gore. Use the supplied images only as specified. Preserve the location's vertical seam and off-center diagonal crack; no lock or handle on the cave door. Keep eyes, mouth, hands and seam readable at phone size. Match left/right camera axis across paired states; do not stretch or flip the image. Cassim is the exact adult merchant from the portrait/outfit sheet: about 48, stocky with round shoulders, olive-tan broad face, hooked nose, black heavy brows, dark eyes, squared short beard with grey temples, low wrapped black turban, indigo robe with fine ochre trim, oxblood sash, brown boots, brass signet on right hand. Proud and earnest, economical gestures, tries to conceal uncertainty; no mugging.

Low wide from inside the same vault, massive sealed slab dominates, Cassim small with shoulders tense. His near arm bends visibly from the shoulder to his right palm flat against the stone. His far arm and hand are hidden behind his torso and draped robe. Avoid cropped portrait near the seam; keep his pose and face scale clearly different from the listening close-up. Align the vertical seam for the hard match cut to VA-16.
```

## Prompt thực thi bằng ImageGen

Dùng phần mô tả chung cho các cảnh trong batch, ghép với yêu cầu cụ thể dưới đây. AX06AC và AX02AB dùng prompt đầy đủ riêng.

```text
Original adult historical folktale oil painting for one Ali Baba storyboard board. Match supplied Cassim face reference precisely (left face study, center outfit and body, right pose reference) whenever Cassim appears, and supplied story art for tactile matte oil technique and exact stone site continuity. Fictional Cassim, about 48, stocky mature West Asian man, olive-tan broad face, heavy dark brows, broad hooked nose, dark eyes, squared dark beard greying at temples, low black wrapped turban, deep indigo merchant robe with fine dull ochre edging, oxblood sash, scuffed leather boots, brass signet on his right ring finger. Proud, socially confident, economical gestures, plays the moment earnestly even when desperate. The cave gate is a tall smooth rough slab with a vertical seam and an off-center diagonal crack, no lock or handle. Main features inside safe center, preserve bottom caption space at 67–75% without clipping hands or key gestures. Adult and tactile, broad believable midtones, muted ochre and ash slate, no caricature, bright overlays, captions, logos, user interface, blood or violence. Never add any image labels.
```

#### AX03

```text
ONE full-bleed ultra detailed vertical 9:16 painting, as high resolution as available. Dawn at the threshold of a simple stone merchant courtyard before the trip, two brothers viewed from the knees up, distinct bodies and costume. At RIGHT Cassim upright, broad, elegant deep indigo and oxblood, practical posture with chin up, looking across at brother. At LEFT Ali Baba, working woodcutter around 40 years old, lean, modest, worn plain earth brown coarse robe and plain light brown sash, rough worker's hands holding a short wood bundle. Show Ali Baba in rear three-quarter silhouette in shade with face naturally hidden, no character canon face inventing and no duplicate facial identity. Contrast cloth and body language, neither mockery nor hostility. Plain documentary period art.
```

#### AX05BC

```text
ONE wide 16:9 image divided into EXACTLY TWO equal full-width landscape rows at y=50%, each row an independent very wide 32:9 painting with no gutter. A MATCHED DOOR DETAIL PLATE, entirely empty of people. Exterior gate from Cassim's established approach: precise diagonal crack used as matching feature, cool natural daylight. TOP AX05B: the vertical slab is absolutely shut, seam black. BOTTOM AX05C: identical tripod, surrounding marks and unchanged daylight; stone physically slides one narrow hand-width, narrow strip of warm RECESSED reflected amber light inside the gap, rock thickness visible, no glowing edges or magic beams. Keep the slight center opening visually legible at phone size. Identical stones and framing in both rows, no seams except cut between paintings.
```

#### AX07C

```text
ONE full-bleed high-resolution vertical 9:16 view inside same cave by sealed slab. Three clearly weighted piles of coarse linen gold sacks already placed by the stone exit, glint of just a few coins, no sparkling fantasy. Cassim has just straightened after lifting, chest raised, eyes swivel to closed seam, brushes dust OFF his right palm with the other hand, subtle warm self-satisfaction. Show waist/shoulders, both hands as clearly legible as face, not speaking yet. Door seam left, same chamber lighting as asset board.
```

#### AX10A

```text
ONE extra-wide landscape painting 2.35:1 for a shallow montage strip. Inside same sealed stone slab lock-gaze camera from acting sheet, same palette and slit on LEFT. Framed from just below chest to head with face and right hand in same shallow visual band. Cassim tries another password, eyebrows pinched one corner of mouth moving, raised palm noticeably lowered from commanding pose. Keep scene sincere and small, gaze firmly on same unmoving slate seam. No fantastical image cues.
```

#### AX10C

```text
ONE full-bleed portrait 9:16 painting. Same inside slate wall and direction of light, seam on left. Cassim's exaggerated effort through body posture alone: he leans with both natural broad hands pressing the wall, palms visibly flat a little apart at chest height, all fingers credible, shoulder weight forward, brow lowered, struggling to budge the unresponsive slab. Read as an entirely different silhouette from his one raised hand earlier. Face slightly more distant than VA-07 so elbows visible, eyes look left at stone. No anger or shouting, no motion blur.
```

#### AX11

```text
ONE ultra-detailed full-bleed portrait 9:16 painting. A blank shut piece of cold cave stone occupies approximately 90% of the picture, no handle, no lock, and no light in its vertical seam. Tiny lowered portion of Cassim's dark indigo sleeve and relaxed authentic hand at extreme lower right, the face is completely out of the frame. Right hand at rest with brass signet if visible, no lean or punching. Dry still mood. No subject larger than the blank slab; static reaction to a failed password, theatrical silhouette avoided.
```

#### AX12AB

```text
ONE wide landscape continuity board split into exactly TWO full-width horizontal 50% rows, no gutters. TOP AX12A: same cold rock seam, Cassim has sank seated near its base, body collapsed, shoulders slumped, gaze down, hands on thighs; from medium-wide side angle read whole seated posture in a shallow panoramic band. BOTTOM AX12B: cut to a distinct close low view of abandoned sacks and a few coins on the stone floor of exactly the same cave, no people, no hands, no sign of anyone collecting them; fold textures and shadow, same lamp direction and muted color, gold doesn't command the image. Depressed, quiet tension, both wide rows composition matched to use as landscape strips.
```

#### AX15

```text
ONE full-bleed high-resolution 9:16 layout. Extreme low wide view inside same dramatic vault, door is overwhelmingly tall and dominates on left and center, closed vertical seam around x=62% to match the wooden door seam in the next shot, Cassim small and away from camera in lower right, upright at human scale but emotionally trapped. One lowered hand pressed flat on rock just above waist, chin close to shoulder, clearly different from any portrait. Gold is mere dim edge behind him. Keep lower edge uncluttered for captions, make the strong diagonal floor and vertical seam real. No gore, no brigands, no peeking visitor.
```

#### AX06AC · cặp chọn ở tờ gần vuông

```text
Create one NEAR SQUARE 9:8 artwork, exactly two 9:16 portraits side by side with the vertical divide at 50%, no gutter and no labels. This is a matched-camera pair from inside the huge sealed cave of Ali Baba. Reference Cassim character sheet for exact adult face and robes, reference approved shot inside cave for location and palette. Adult painterly historical folktale, matte earthy slate, indigo, muted amber oil light. Both panels same tripod, same slab edges, lamp and room architecture. Put the gate entrance toward the left half of each panel and Cassim in the right half with body facing right as he moves toward the inner chamber. LEFT: the stone gate is physically fully open, a wide slit to a cool forest and daylight along floor, Cassim starts a step from threshold into the dark cave, three-quarter rear. RIGHT: slab is fully closed in exact same rectangular alignment, all outside light gone, Cassim one stride deeper/right, a dim amber oil light still silhouettes navy robe and human shape. Same 48-year-old stocky mature olive-tan West Asian man, short squared grey-edged beard, dark low wrapped turban, navy merchant robe, fine ochre edging, oxblood sash, brass right-hand ring, scuffed boots. No new props, no text, no gold border, no supernatural glow, no graphic action. The human must remain clear in the middle of both panels, fit head, hands and stance later into a 9:16 phone canvas. Render at maximum detail.
```

#### AX02AB · cận tay và cận mặt tách riêng

```text
Create one SQUARE-ish 1:1 tightly designed contact sheet with EXACTLY TWO full-width semicinematic landscape paintings stacked horizontally, top and bottom each exactly half, no gutter, no lettering. Each landscape cell should be about 2:1. This is two different camera framings from a serious adult folktale about a stocky proud olive-tan West Asian merchant Cassim, age 48, hooked broad nose, black thick brows and eyes, square dark beard gray at temples, black low turban, indigo merchant's robe with thin muted gold-ochre trim, oxblood sash and plain brass ring on right hand. He has an earnest personality and fears loss of control, small deliberate movements; fidelity to attached face/costume/pose reference. TOP: extreme close detail of right index fingertip palpating the cold dark vertical stone seam from the right side, his whole hand including fingertip and wrist and signet, horizontal action, NO face or other body. BOTTOM: close three-quarter face with the seam on the left and Cassim on right looking left, lips closed at realization and brows drop. Put BOTH eyes and mouth and beard/chin in the center of the SHALLOW wide cell, with a little breathing room all around, NO hand in this cell. Same rough slate vertical seam, same color and low lamp from right, restrained realistic oil brushwork with matte highlights. No letters, gutter, gold borders, FX, neon or gore. Unchanged fictional identity; choose camera and crop for a shallow phone panel. Render maximum available resolution.
```
