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

## 2. Chọn kiểu tờ ghép
| Kiểu | Bố cục | Khung | Khi nào dùng |
| :--- | :--- | :--- | :--- |
| **A. 2×2 khung dọc (khuyến nghị)** | Tờ gần vuông, 2 cột 2 hàng, mỗi khung dọc 9:16 | 4 cảnh mỗi tờ; ở tờ 2048×2048 mỗi khung khoảng 1024×1820, gần đủ 1080×1920 | Video 8 đến 12 cảnh: 2 đến 3 tờ. Hình dùng được nguyên khổ dọc |
| **B. 4×2 khung ngang (đã thử)** | 2 cột 4 hàng, mỗi khung 4:3 | 8 cảnh một tờ; tờ 1024×1536 chỉ ra mỗi khung 512×384 | Chỉ để xem trước nhanh hay làm hình phụ: phải phóng khoảng 2,1 lần và đặt giữa nền mờ để thành khổ dọc, nên mềm (đo ở video Aladdin) |

Kích thước thật phụ thuộc công cụ; chọn mức phân giải cao nhất công cụ cho. Nếu khung cắt ra dưới khoảng 1000 px chiều ngang, dùng làm hình phụ chứ không làm hình mở đầu.

## 3. Câu lệnh mẫu (thay phần trong ngoặc vuông)
Dán một lần cho mỗi tờ. Điền cảnh theo kịch bản của video; điền mô tả nhân vật một lần và giữ nguyên ở mọi tờ.

```text
Create ONE image that is a contact sheet of [4] separate scenes in a [2x2] grid, for a documentary short about [TOPIC, PLACE, ERA]. Each cell is a separate vertical 9:16 painting, with thin dark gutters between cells and NO text, numbers, labels or borders drawn in the image. All cells share the same cast, palette and painting style. Output the largest resolution you can.

STYLE for every cell: realistic documentary oil painting in the manner of [ERA/REGION] history painting; serious, adult, restrained; muted earthy palette; low warm candlelight or soft daylight; visible brush texture, slight film grain; cinematic composition. Keep the top 10% and bottom 25% of every cell visually calm and dark (captions go there).

HARD RULES: no text, letters, signatures, logos or watermarks anywhere; no cartoon, anime, 3D-render, glossy or toy-like look; nothing aimed at children; no magic, no sparkles; no modern objects or clothing; do NOT show any real person's face (people are seen from behind, in profile, in deep shadow or small in the frame, faces unrecognizable); no gore, no nudity.

RECURRING CAST (identical in every cell where they appear):
- [NAME/ROLE 1]: [age, build, clothing in 2 to 3 colours, hair/headgear].
- [NAME/ROLE 2]: [same detail].
- [EXTRAS]: [generic description, faces hidden].

THE [4] CELLS, in reading order (left to right, top to bottom):
1. [Scene 1: place, time of day, who, what they are doing, light, mood.]
2. [Scene 2.]
3. [Scene 3.]
4. [Scene 4.]
```

Hai khung đầu của một tờ nên là cảnh có nhân vật chính để chốt trang phục; nếu công cụ cho đính ảnh tham chiếu, dùng tờ đầu làm tham chiếu cho các tờ sau.

## 4. Cắt tờ ghép
1. Lưu tờ nguyên bản vào `images/` của video (tên `VA-n_sheet-m.png`) hoặc giữ ngoài repo nếu nặng; ghi tên tờ trong danh sách tài sản.
2. Cắt theo lưới đều, bỏ khoảng 3 px quanh mỗi khung để mất viền trắng; xem từng khung trước khi dùng.
3. Khung dọc dùng nguyên khổ; khung ngang đặt giữa nền mờ cùng hình, phủ tối khoảng 60%, mép trên dưới làm mờ dần.
4. Kiểm từng khung: không chữ, không mặt rõ, không thiếu nhi, nhân vật đúng trang phục; khung nào trượt thì nhờ công cụ tạo lại riêng khung đó (câu "sửa" ở [Image-Prompts](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Image-Prompts.md) §3).
