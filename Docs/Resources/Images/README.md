# Hình AI vẽ tái hiện: tờ ghép nhiều cảnh (quy tắc dùng chung)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-12-15) |
| Áp dụng | Mọi video cần hình AI vẽ tái hiện, mọi ngách (owner quyết, chat 2026-12-15: *"viết lại prompt để tạo một ảnh có nhiều cảnh […] dùng nó để làm quy tắc chung"*) |
| Căn cứ | Lần thử ở video Aladdin của AMN-16: [D-226](../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md), [Image-Prompts](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Image-Prompts.md) |

## 1. Quy tắc
1. **Tạo hình theo tờ ghép, không tạo từng hình.** Một câu lệnh sinh một ảnh có nhiều khung cảnh cùng nhân vật, cùng phong cách; sau đó cắt từng khung. Nhờ vậy nhân vật, trang phục và màu nhất quán, và owner chỉ chạy vài lần thay vì hàng loạt.
2. **Mỗi khung là một cảnh kịch bản khác nhau**, không có hai khung cùng một cảnh; nếu thiếu hình cho một câu thì thêm khung, không dùng lại hình cũ.
3. **Giữ các quy tắc của video:** không chữ trong hình, không mặt người thật rõ, không dấu hiệu thiếu nhi (`PB-1`, `R-48` của ngách trẻ em; xem Pilot-Brief của video), không vật hiện đại. Chú thích "Minh họa do AI vẽ" trên màn hình; ô "Altered content" của YouTube chọn Yes.
4. **Ảnh thật vẫn là chứng cứ.** Hình AI chỉ minh họa; dữ kiện có ảnh tư liệu thì dùng ảnh tư liệu.
5. **Ghi vào danh sách tài sản của kịch bản** từng khung cắt (một mã `VA-n` mỗi khung), kèm công cụ, ngày tạo, ghi chú đã cắt từ tờ ghép; giấy phép theo điều khoản của công cụ, owner xác nhận trước khi đăng.

## 1b. Cần bao nhiêu hình và bao nhiêu tờ
Số hình phụ thuộc độ dài video và nội dung, không cố định:
1. **Lập danh sách cảnh từ kịch bản** (mỗi cảnh một ý, một khoảng lời đọc). Mỗi cảnh cần một hình khác nhau.
2. **Trừ cảnh đã có ảnh tư liệu thật** (CC0 hoặc miền công cộng đã kiểm); phần còn lại là số hình AI cần vẽ.
3. **Số tờ = số hình AI chia 8, làm tròn lên.** Ô còn dư của tờ cuối dùng làm hình dự phòng (thay hình trượt, thêm cảnh khi video dài ra).
4. **Ước lượng ban đầu:** khoảng một hình cho mỗi 8 giây lời đọc (đo ở video Aladdin, 88 s, 11 hình gồm 8 hình AI và 3 ảnh thật); đây là Assumption cho video khác, đo lại ở mỗi video và điều chỉnh. Video 60 giây cần khoảng 7 hình, 3 phút khoảng 22 hình (ba tờ).
5. Báo số tờ và danh sách cảnh cho từng tờ trước khi owner tạo hình, để owner không phải tạo thừa hay thiếu.

## 2. Kiểu tờ ghép chuẩn: 8 khung (2 cột × 4 hàng)
Owner chốt kiểu này làm quy ước (chat 2026-12-15, kèm ảnh mẫu là tờ "Hành trình qua tám khung cảnh lịch sử" của video Aladdin):
- Một ảnh dọc tỉ lệ khoảng 2:3 (mẫu: 1024×1536), gồm **8 khung ngang 4:3**, 2 cột × 4 hàng, đọc từ trái sang phải, từ trên xuống dưới.
- Các khung cách nhau bằng đường mảnh tối, không viền, không số, không chữ.
- Mỗi tờ chứa tối đa 8 cảnh; số tờ theo §1b; video nhiều cảnh hơn thì tạo thêm tờ cùng nhân vật.
- Hạn chế đo được (video Aladdin): mỗi khung chỉ 512×384 nên khi dùng khổ dọc phải phóng khoảng 2,1 lần và đặt giữa nền mờ, hình mềm hơn hình tạo riêng. Dùng làm hình chính khi chấp nhận độ mềm; nếu một cảnh quan trọng (mở đầu, câu hỏi cuối) cần nét thì nhờ công cụ tạo lại riêng khung đó khổ 9:16.

## 3. Câu lệnh mẫu (thay phần trong ngoặc vuông)
Dán một lần cho mỗi tờ. Điền chủ đề và nhân vật một lần; giữ nguyên mô tả nhân vật ở mọi tờ của cùng video.

```text
Create ONE image: a contact sheet of 8 separate scenes arranged in a grid of 2 columns by 4 rows (8 cells, each cell landscape 4:3), for a documentary short about [TOPIC, PLACE, ERA]. The whole image is vertical, about 2:3 (for example 1024x1536 or larger). Separate the cells only with thin dark gutters. Do NOT draw any text, numbers, captions, labels, frames or borders. Each cell is its own complete painting. All cells share the same cast, palette and painting style. Use the highest resolution you can.

STYLE for every cell: realistic documentary oil painting in the manner of [ERA/REGION] history painting; serious, adult, restrained; muted earthy palette; low warm candlelight or soft daylight; visible brush texture, slight film grain; cinematic composition with the main subject in the middle half of the cell (the cells will be cropped).

HARD RULES: no text, letters, signatures, logos or watermarks anywhere; no cartoon, anime, 3D-render, glossy or toy-like look; nothing aimed at children; no magic effects or sparkles; no modern objects or clothing; do NOT show any real person's face (people are seen from behind, in profile, in deep shadow or small in the frame, faces unrecognizable); no gore, no nudity. No two cells show the same scene.

RECURRING CAST (identical in every cell where they appear):
- [ROLE 1]: [age, build, clothing in 2 to 3 colours, hair or headgear].
- [ROLE 2]: [same level of detail].
- [EXTRAS]: [generic description, faces hidden].

THE 8 CELLS, in reading order (left to right, then top to bottom):
1. [Scene 1: place, time of day, who, what they are doing, light, mood.]
2. [Scene 2.]
3. [Scene 3.]
4. [Scene 4.]
5. [Scene 5.]
6. [Scene 6.]
7. [Scene 7.]
8. [Scene 8.]
```

Mẹo: cảnh 1 đến 4 nên có nhân vật chính để chốt trang phục; nếu công cụ cho đính ảnh tham chiếu, dùng tờ đầu làm tham chiếu cho tờ sau. Mỗi ô nên là một cảnh kịch bản khác nhau (quy tắc §1.2); dùng lại [danh sách cảnh của kịch bản](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Image-Brief.md) làm mẫu.

Ví dụ đã điền cho video Aladdin (bản gốc owner đã dùng): [Image-Prompts](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Image-Prompts.md).

## 4. Cắt tờ ghép
1. Lưu tờ nguyên bản vào `images/` của video (tên `VA-n_sheet-m.png`) hoặc giữ ngoài repo nếu nặng; ghi tên tờ trong danh sách tài sản.
2. Cắt theo lưới 2×4 đều (mỗi khung bằng một nửa bề ngang và một phần tư chiều cao), bỏ khoảng 3 px quanh mỗi khung để mất viền trắng; xem từng khung trước khi dùng.
3. Khung ngang (kiểu chuẩn) đặt giữa khổ dọc 1080×1920, nền là chính khung đó phóng to, làm mờ và phủ tối khoảng 60%, mép trên dưới của khung làm mờ dần; nếu công cụ cho tạo khung dọc 9:16 thì dùng nguyên khổ.
4. Kiểm từng khung: không chữ, không mặt rõ, không thiếu nhi, nhân vật đúng trang phục; khung nào trượt thì nhờ công cụ tạo lại riêng khung đó (câu "sửa" ở [Image-Prompts](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Image-Prompts.md) §3).
