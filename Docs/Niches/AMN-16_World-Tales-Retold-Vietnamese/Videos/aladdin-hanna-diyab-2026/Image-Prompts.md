# Kịch bản câu lệnh để nhờ AI khác vẽ — video Aladdin và Hanna Diyab (AMN-16)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.1 (2026-12-15) |
| Dành cho | Owner dán vào công cụ tạo ảnh bên ngoài; nội dung dán viết bằng tiếng Anh |
| Nối với | [Image-Brief](Image-Brief.md) (quy tắc và lý do), [D-226](../../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md) |

> Từ 2026-12-15 owner chọn tạo hình theo tờ ghép nhiều cảnh làm quy tắc chung: [Resources/Images](../../../../Resources/Images/README.md). Tệp này là lần thử đầu, từng hình một.

## Cách dùng
1. Mở một cuộc trò chuyện mới trong công cụ. Dán **§1 (câu lệnh chung)** trước, chờ công cụ xác nhận đã hiểu.
2. Dán lần lượt **§2** từng hình; mỗi lần một hình. Hình đầu tiên nên là `IL-3` (có nhân vật chính) để chốt trang phục, rồi dùng hình đó làm ảnh mẫu cho các hình có người (nếu công cụ cho đính ảnh tham chiếu).
3. Kiểm theo **§3**; hình nào trượt thì dán lại câu "sửa" ở §3.
4. Lưu tệp `IL-n.png` vào `images/`, báo công cụ và ngày tạo.

## 1. Câu lệnh chung (dán đầu tiên)
```text
You are an illustrator for a documentary short about the origin of the story "Aladdin". I will send you 8 scene descriptions, one at a time. Keep all of them in one consistent visual style and one consistent cast.

OUTPUT: vertical 9:16, at least 1080x1920 px, PNG. Keep the bottom 25% and the top 10% of the frame visually calm (dark or simple), because captions will be placed there.

STYLE (apply to every image): realistic documentary oil painting in the manner of 18th-century European and Ottoman-world history painting; serious, adult, restrained; muted earthy palette (umber, ochre, deep indigo, soot black, dusty olive), low warm candlelight or soft daylight, visible brush texture, slight film grain. Cinematic composition, moderate depth of field.

HARD RULES (never break):
- No text, letters, captions, signatures, logos or watermarks anywhere in the image.
- No cartoon, anime, comic, 3D-render, glossy or toy-like look; nothing that appeals to children.
- No genie, no magic lamp, no flying carpet, no sparkles or magic effects, no Disney-style Aladdin.
- No modern objects, no modern clothing, no electric light.
- Do NOT show any real person's face. All people are seen from behind, in profile, in deep shadow, or small in the frame; faces must be unrecognizable and not detailed.
- No gore, no nudity, no weapons drawn.

RECURRING CAST (keep identical across images):
- THE YOUNG NARRATOR: a man of about 20 from Aleppo. Slim, dark hair, short dark beard shadow. Wears a long indigo-blue ankle-length robe with a red-brown fabric sash at the waist, a plain dark skullcap or a small simple turban in off-white. Same clothes in every image where he appears.
- THE FRENCH SCHOLAR: a man of about 60 in early-1700s Paris dress: dark brown coat with large cuffs, white neckcloth, long grey wig. Always seen from behind or in shadow.
- FRENCH GENTLEMEN (extras): black or dark-grey 1700s coats, tricorn or wig, faces hidden.

Reply only "Ready" and wait for scene 1.
```

## 2. Câu lệnh từng hình (dán lần lượt)
Hình đã nhận (2026-12-15): `IL-1` đến `IL-6`. Còn thiếu: `IL-7`, `IL-8`, `IL-9`, `IL-10`.
Mỗi câu độc lập để dán riêng; câu lệnh chung §1 phải đã gửi trước.

**IL-1 — SC-1 và SC-9 (cảnh mở đầu và cuối)**
```text
SCENE IL-1. A scholar's desk at night. An open old Arabic manuscript with dense calligraphy lies in the centre, one page curling at the edge. Beside it a plain brass oil lamp (an ordinary lamp, not magical) gives a small pool of warm light. Behind the desk, dark shelves with books and a few rolled papers. Nobody in the scene. The mood is quiet, curious, slightly mysterious. Dark upper and lower thirds.
```

**IL-2 — SC-2 (Galland dịch bản thảo)**
```text
SCENE IL-2. The FRENCH SCHOLAR seen from behind, writing at a large wooden desk in his Paris study around 1709. Piles of books and loose pages, an open Arabic manuscript at his left, a goose quill in his hand, a candle in a brass holder. Tall bookshelves in the dark. Warm light only from the candle. He is small in the frame; the room is large and heavy with paper.
```

**IL-3 — SC-3 (Paris, 25/3/1709, gặp Galland) — vẽ hình này trước**
```text
SCENE IL-3. Early evening in Paris, 1709. THE YOUNG NARRATOR stands in profile at the open door of a stone townhouse, lit from the doorway by warm light. Two FRENCH GENTLEMEN in dark coats and wigs greet him, seen from behind or in shadow. Cobblestone street, an iron lantern on the wall, a few lit windows above. The young man is in his indigo robe with red-brown sash, slightly smaller and more still than the gentlemen. Calm, curious, a little uncertain mood.
```

**IL-4 — SC-4 (Diyab kể, Galland ghi)**
```text
SCENE IL-4. Candlelit interior, 1709. THE YOUNG NARRATOR (seen in profile, in his indigo robe and sash) sits at a small table and speaks with one hand raised in a storytelling gesture. Opposite him the FRENCH SCHOLAR, seen from behind, writes quickly in a notebook. One candle between them, books at the edge of the frame. Faces unrecognizable. A sense of a story being passed from one person to another.
```

**IL-5 — SC-5 (đường từ Aleppo đến Paris, chưa ai biết truyện từ đâu)**
```text
SCENE IL-5. A long caravan of camels and small figures on a desert road at dusk, heading toward a distant harbour town where sailing ships stand with lowered sails. Vast sky in ochre and indigo, sparse dry land, tiny figures. No close faces. A feeling of distance and an unknown route.
```

**IL-6 — SC-6 (Aleppo, bị đuổi khỏi nghề buôn vải)**
```text
SCENE IL-6. A cloth merchant's shop in the covered market of Aleppo, early 1700s. Bolts of coloured fabric stacked on shelves in muted reds, blues and ochre. THE YOUNG NARRATOR stands outside the doorway in his indigo robe, looking in; the shop owner, turned away, is seen only as a dark figure at the back. Dusty warm light through a gap in the stone ceiling. Mood: rejection and loss, restrained, no melodrama.
```

**IL-7 — SC-6 (Versailles)**
```text
SCENE IL-7. The Hall of Mirrors at Versailles. THE YOUNG NARRATOR, seen from behind and small in the frame in his indigo robe and sash, looks up at the gilded ceiling and the tall mirrors with the reflections of chandeliers. Rows of candlelit chandeliers vanish into the distance. The mood is awe and a sense of scale, quiet and serious. Gold highlights kept soft, not glittering.
```

**IL-8 — SC-7 (trở về Aleppo, có nhà lớn)**
```text
SCENE IL-8. The stone courtyard of a large house in Aleppo, early 1700s, with a small fountain, an arched open hall (iwan) and a lemon tree. THE YOUNG NARRATOR, now somewhat older, sits alone in the late afternoon light on a stone bench in the same indigo robe, seen in profile at a distance. Calm and settled mood, warm light on pale stone.
```

**IL-9 — SC-8 (ý mang theo: ai là người kể đầu tiên) — thay cho hình lặp**
```text
SCENE IL-9. An old Arabic manuscript page and a European printed book lying side by side on a wooden table in warm candlelight, a pair of hands (no face, only the hands of an unseen person) just placing one on top of the other, as if a story is being handed from one person to another. Dark room, shallow depth of field. Quiet, thoughtful mood.
```

**IL-10 — SC-9 (câu hỏi cuối) — thay cho hình lặp**
```text
SCENE IL-10. A narrow old street in Aleppo at night, stone walls and arches, one lit iron lantern hanging on a wall casting a warm pool of light on the cobbles, a single small figure walking away into the dark seen from behind in a long indigo robe with a red-brown sash. Empty, quiet, open-ended mood. Dark upper and lower thirds.
```

## 3. Kiểm trước khi nhận hình
| Kiểm | Đạt khi |
| :--- | :--- |
| Chữ | Không có bất kỳ chữ, ký hiệu hay chữ ký nào trong hình |
| Mặt | Không có mặt rõ, không giống người thật |
| Thiếu nhi | Không hoạt hình, không đèn thần, không màu sặc sỡ (`PB-1`, `R-48`) |
| Nhất quán | Nhân vật trẻ mặc áo xanh chàm, đai đỏ nâu, giống nhau ở IL-3, 4, 6, 7, 8 |
| Khung | Dọc 9:16, vùng dưới và đỉnh để trống cho phụ đề và dòng nguồn |
| Hiện đại | Không vật hay quần áo hiện đại |

Câu sửa khi trượt (dán ngay sau hình lỗi):
```text
Regenerate this scene. Fix only: [no text / no visible face / less child-like, more serious painterly realism / same outfit as before / keep top and bottom quieter]. Keep the composition, palette and cast the same.
```
