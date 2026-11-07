# Discover — Hình của kênh (ảnh đại diện, ảnh bìa) cho AMN-8

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-04) |
| Status | Hồ sơ nghiên cứu (đã đóng): **Owner chọn ảnh đại diện `avatar-B-bear-wide.jpg`** ([D-024](../../../Decisions/D-024_amn8-channel-name-and-avatar.md), 2026-11-05); thông số chính thức của kênh nằm ở [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md) (`CH-2`) |
| Task | [EPIC-006H](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006H_channel-art-discover.md) |
| Tên kênh | Theo [Discover tên kênh](Channel-Name.md); bản nháp dùng đề xuất **Objects of Asia**, chưa chốt |
| Next step | Owner chọn ảnh đại diện và ảnh bìa; trợ lý ghi decision record; owner tải lên khi tạo tài khoản (EPIC-006C) |

## At a glance
| | |
| :--- | :--- |
| Đề xuất | Ảnh đại diện **B: tượng gấu thời Hán** (Cleveland 1994.203, CC0), dùng chung cho YouTube, TikTok, Facebook; ảnh bìa YouTube: tên kênh và câu "One object. Its story." cạnh tượng gấu |
| Vì sao | Nhận ra được ở cỡ nhỏ nhất (40 px), ấm và gần gũi, không phải tượng thờ, ảnh có giấy phép CC0, không tốn tiền |
| Bản nháp | Đã làm sẵn (§4): ba ảnh đại diện 800×800, một ảnh bìa 2560×1440, ảnh xem trước ở cỡ hiển thị thật |
| Giới hạn | Kích thước của TikTok và Facebook chỉ có từ trang bên thứ ba, không có trang chính thức; trợ lý làm bản nháp, chưa có người thiết kế xem |

## 1. Cần những hình gì
| Nền tảng | Hình | Kích thước | Nguồn |
| :--- | :--- | :--- | :--- |
| YouTube | Ảnh đại diện | Hiển thị 98×98 px; JPG, PNG, không GIF động; tối đa 15 MB | SRC-159 |
| YouTube | Ảnh bìa | Khuyến nghị 2560×1440; tối thiểu 2048×1152 (16:9); chữ và logo nằm trong vùng an toàn 1235×338; tối đa 6 MB | SRC-159 |
| YouTube | Dấu kênh trên video (tùy chọn) | Tối thiểu 150×150, dưới 1 MB | SRC-159; video 01 không dùng (PB-10: không logo trên video) |
| TikTok | Ảnh đại diện | e.g. vuông, từ 200×200 trở lên; hiển thị tròn | Trang bên thứ ba, không thống nhất; không phải Fact |
| Facebook Page | Ảnh đại diện, ảnh bìa | e.g. vuông, cắt tròn; ảnh bìa khoảng 851×315 | Trang bên thứ ba, không thống nhất; không phải Fact |

Một ảnh vuông 800×800 dùng được cho cả ba ảnh đại diện. Kích thước TikTok và Facebook: owner xem trước khi tải lên (`TODO → De-risk phase`, EPIC-006C).

## 2. Vấn đề và tiêu chí
| ID | Vấn đề |
| :--- | :--- |
| PRB-1 | Ảnh đại diện hiện rất nhỏ (98 px trên YouTube, nhỏ hơn trong bình luận và Shorts); hình nhiều chi tiết hoặc chữ dài sẽ không đọc được |
| PRB-2 | Dùng tượng thờ làm biểu tượng thương hiệu có thể bị coi là thiếu tôn trọng (R-15, PB-8) |
| PRB-3 | Hình giống logo bảo tàng làm người xem tưởng có bảo trợ (SRC-127) |
| PRB-4 | Hình không có giấy phép rõ là vi phạm C1, C7 |
| PRB-5 | Ba nền tảng ba hình khác nhau làm người xem khó nhận ra kênh |

| ID | Tiêu chí |
| :--- | :--- |
| CR-1 | Nhận ra được ở 98 px và 40 px (xem trước ở §4) |
| CR-2 | Nói lên "hiện vật châu Á" mà không cần đọc chữ |
| CR-3 | Không phải tượng thờ hay hình tôn giáo |
| CR-4 | Không giống logo bảo tàng; không dùng tên hay nhãn hiệu bảo tàng |
| CR-5 | Giấy phép rõ: ảnh CC0 của hiện vật, font OFL, hoặc kênh tự làm; không tốn tiền (C2) |
| CR-6 | Một hình dùng chung cho ba nền tảng |

## 3. Phương án và chấm điểm
✅ đạt, 🟡 một phần, ❌ không đạt.

| SL | Phương án | CR-1, CR-2 | CR-3, CR-4 | CR-5, CR-6 |
| :--- | :--- | :--- | :--- | :--- |
| SL-1 | A: chữ "OA" (Be Vietnam Pro) trên nền xanh men ngọc | ✅ ❌ không nói gì về hiện vật | ✅ ✅ | ✅ font OFL, kênh tự làm ✅ |
| SL-2 | B: ảnh tượng gấu đồng mạ vàng thời Tây Hán, dùng làm vật chặn chiếu (Cleveland 1994.203) | ✅ hình khối rõ, màu vàng nổi trên nền xám ✅ | ✅ đồ dùng, không phải tượng thờ ✅ | ✅ CC0 (SRC-149) ✅ |
| SL-3 | C: ảnh bình mai men ngọc Goryeo (Cleveland 1918.472) | 🟡 ở 40 px chỉ còn dáng bình ✅ | ✅ ✅ | ✅ CC0 (SRC-149) ✅ |
| SL-4 | Hình thần tinh tú Đồng Dương của video 01 | ✅ ✅ | ❌ tượng thờ | ✅ ✅ |
| SL-5 | Logo do AI tạo hoặc thuê thiết kế | ? | ? | ❌ tốn tiền hoặc quyền chưa rõ; thêm công cụ cần owner duyệt (C7) |

Loại: SL-4 (tượng thờ), SL-5 (chi phí, quyền). SL-1 rõ nhất ở cỡ nhỏ nhưng không nói gì về ngách.

**Đề xuất: SL-2 (tượng gấu).** Lưu ý: tượng gấu là hiện vật Trung Quốc, trong khi kênh có mạch Việt Nam (DS-10). Ảnh đại diện không phải lời hứa về một nước; nếu loạt thử nghiêng hẳn về Việt Nam, đổi ảnh đại diện sang một hiện vật Việt Nam đạt quy tắc nguồn gốc của S-1 là việc vài phút.

**Ảnh bìa YouTube:** tên kênh và câu "One object. Its story." bên trái, tượng gấu bên phải, nằm trong vùng an toàn 1235×338. Nền là màu nền của chính ảnh bảo tàng, kéo dài ra toàn khung. Facebook dùng bản cắt của ảnh này.

## 4. Bản nháp (trợ lý làm, 2026-11-04)
Ảnh đại diện ở cỡ 196, 98 và 40 px, cắt tròn như khi hiển thị:

<img src="Channel-Art/preview-avatars.png" alt="Ba phương án ảnh đại diện ở cỡ hiển thị" width="640">

Ảnh bìa (khung đỏ là vùng an toàn 1235×338, chỉ có trong ảnh xem trước):

<img src="Channel-Art/preview-banner.png" alt="Ảnh bìa YouTube nháp" width="640">

| File | Dùng cho |
| :--- | :--- |
| [avatar-B-bear-wide.jpg](Channel-Art/avatar-B-bear-wide.jpg) (800×800) | Ảnh đại diện ba nền tảng (đề xuất, bản 2: khung rộng hơn để tai và chân không bị cắt trong khung tròn; owner yêu cầu 2026-11-04) |
| [avatar-B-bear-wider.jpg](Channel-Art/avatar-B-bear-wider.jpg) | Bản rộng hơn nữa; [xem trước](Channel-Art/preview-wide.png) |
| [avatar-B-bear.jpg](Channel-Art/avatar-B-bear.jpg) | Bản 1 (khung chặt, tai bị cắt) |
| [avatar-A-monogram.png](Channel-Art/avatar-A-monogram.png), [avatar-C-vase.jpg](Channel-Art/avatar-C-vase.jpg) | Phương án khác |
| [banner-2560x1440.jpg](Channel-Art/banner-2560x1440.jpg) | Ảnh bìa YouTube (không có khung đỏ) |

## 5. Sổ quyền
| Tài nguyên | Giấy phép |
| :--- | :--- |
| Ảnh tượng gấu 1994.203, ảnh bình 1918.472 | CC0 trong bản ghi của Cleveland (SRC-149); không dùng tên hay nhãn hiệu bảo tàng (SRC-127); owner đã cho phép ảnh CC0 (D-014) |
| Font Be Vietnam Pro | SIL OFL 1.1; giấy phép không áp lên tài liệu làm bằng font (SRC-154); owner đã duyệt font (D-018) |
| Bố cục, màu | Kênh tự làm |

Tượng gấu và bình mai đạt quy tắc nguồn gốc của S-1: tượng gấu thuộc bộ sưu tập Stoclet ở Brussels từ năm 1929; bình mai được Langdon Warner mua ở Hàn Quốc, bảo tàng nhận năm 1918 (SRC-149).

## 6. Còn mở
- Nếu owner chọn tên kênh khác, trợ lý làm lại chữ trên ảnh bìa (vài phút).
- Kích thước TikTok, Facebook: owner xem trước khi tải lên.

## Sources
SRC-127, SRC-149, SRC-154, SRC-159. Kích thước TikTok và Facebook: trang bên thứ ba (e.g. socialsizes.io, linearity.io), không dùng làm Fact.

## 7. Prompt cho công cụ thiết kế (owner dùng Claude Design, 2026-11-04)
Owner gửi kèm ba file: `Channel-Art/avatar-B-bear.jpg`, ảnh gốc bản print của hiện vật (đã tải sẵn: [Channel-Art/1994.203_print.jpg](Channel-Art/1994.203_print.jpg), 3400×2597) và font Be Vietnam Pro (Google Fonts). Kết quả quay về thư mục `Channel-Art/`, rồi kiểm lại theo CR-1 đến CR-6 trước khi tải lên.

```text
Design the channel art for a short-video channel called "Objects of Asia".

About the channel
- Vertical videos (1-2 minutes) in English, each telling the story of one Asian museum object: what it is, who made it, how people have read it over time.
- Tone: calm, curious, respectful, museum-quality. Not sensational: no "mystery", "cursed", "hidden", no horror or clickbait styling.
- Audience: English-speaking viewers who like history and art, including the Asian and Vietnamese diaspora.

Main image (use ONLY the attached photo, do not generate or redraw the object)
- Gilt-bronze mat weight in the form of a bear, China, Western Han dynasty (202 BCE-9 CE). Photo: The Cleveland Museum of Art, Open Access, CC0, object 1994.203.
- You may crop, mask the background, adjust light and colour, and place it on a new background. Do not change the object's shape, add details, or create an AI version of it.
- Do not use any museum name, museum logo or anything that suggests the channel is official or endorsed by a museum.

Typography
- Font: Be Vietnam Pro only (attached; Google Fonts, SIL Open Font License). Bold for the channel name, Regular for the tagline.
- Channel name: OBJECTS OF ASIA. Tagline: One object. Its story.

Colours
- Built from the object: gilt gold and bronze, with warm stone grey or deep celadon green as the background. High contrast, readable on phone screens, works in dark and light mode.

Deliverables
1. Profile picture, 800x800 px, PNG: the bear only, centred, filling most of the circle (it is shown as a circle at 98 px on YouTube and smaller in comments). No text. It must still be recognisable at 40 px; show me a preview at 98 px and 40 px.
2. YouTube banner, 2560x1440 px, JPG under 6 MB: channel name and tagline, plus the bear. All text and the bear's head must sit inside the central safe area of 1235x338 px (the only part shown on phones). The area outside it may only hold background. Show me a preview with the safe area outlined.
3. Facebook Page cover, 1640x624 px, from the same design; keep text in the centre.
4. Two or three variations of the profile picture (e.g. different background colour or crop) so I can choose.

Do not add: stock photos, other objects, AI-generated figures, maps, watermarks, social media icons, or any text other than the name and tagline.
```
