# Nghiên cứu toàn bộ cách diễn đạt AMN-15 → áp dụng Làm Đĩ

*Nguồn repo upstream `anhembedded/Youtube-Plan`, thư mục `Docs/Niches/AMN-15_English-Learning-System/`, đọc 2026-12-21: `Niche.md`, `Research/Creative-Vision-and-Animation-Direction.md`, `Research/Comic-Visual-Language-System_CVLS.md` (CVLS v0.2), `Channel/Shared-Presentation-Design-System.md` (v0.4), `Research/S2_cvls-coffee-spill-spike.md`, `rules/00_PROJECT_CONSTITUTION.md`, `rules/01_EDITORIAL_RULES.md`, `rules/03_STYLE_GUIDE.md`, `Channel/Banner-Art-Direction.md`, `Channel/Poster-Art-Direction.md`, `Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md`. Lưu ý trạng thái: CVLS là Proposed Visual Grammar chờ kiểm chứng Spike S-2; Creative Vision là Owner vision chưa thành hard rule. Áp dụng chọn lọc cho AMN-16, không bê nguyên hệ học tiếng Anh.*

## 1. Triết lý diễn đạt
- Không trình chiếu ảnh tĩnh pan/zoom đơn điệu (Level 1), không hoạt hình xương khớp. Đích: **Expressive Comic Animation** — chia ô, bong bóng, ký hiệu cảm xúc, đường tốc độ, ánh sáng, màu, khoảng lặng và typography cùng kể chuyện.
- **Show, Don't Explain:** nghĩa/cảm xúc truyền qua hành động, biểu cảm, ngữ điệu, đạo cụ, ngữ cảnh, hệ quả, tương phản — không giảng giải. Với Làm Đĩ: inset vật chứng (hai nhẫn, sổ ghi tên, cuốn vở) thay lời kết tội; người dẫn châm biếm nhưng hình tự nói.
- **Master-Frame-First:** mỗi nhịp một master frame 16:9 đồng nhất ánh sáng/phối cảnh/nét, rồi tách lớp tạo chuyển động 2.5D. Không ghép sprite + đạo cụ rời lên nền trống (lệch phối cảnh/ánh sáng). Đây là lý do bản test dán sheet neo/inset rời bị sai.
- Chất lượng đến từ đạo diễn nhịp: một hành động = vài key pose + cận cảnh + âm thanh + biểu cảm, khán giả tự nối. Không thêm hiệu ứng chỉ để màn hình động.

## 2. Hình (image)
- Nhân vật nhất quán tuyệt đối: tỷ lệ người lớn, hình học mặt, tóc, silhouette, fashion DNA, giọng. Master reference là chuẩn, không lấy ảnh gen gần nhất làm chuẩn mới (tránh trôi tích lũy). → Làm Đĩ: neo mỹ thuật 12 nhân vật là chuẩn, mọi cảnh/inset đối chiếu neo.
- Đa dạng ánh sáng/màu/bố cục/nhịp cảm xúc; không mọi cảnh thành poster. Cảnh hài táo bạo, cảnh tâm sự ít hiệu ứng giàu không khí.
- Lớp cảnh chuẩn 7 lớp: 01 nền (mở rộng biên cho pan/zoom) → 02 đạo cụ độc lập → 03 nhân vật/biểu cảm → 04 tiền cảnh/khí quyển (mưa, bụi nắng, hơi nước) → 05 ánh sáng/màu → 06 comic FX/viền panel → 07 typography/bong bóng. Âm thanh điều khiển điểm rơi cả 7 lớp.

## 3. Panel (CVLS-P)
| Kỹ thuật | Dùng khi | Làm Đĩ |
|---|---|---|
| Sequential Panel Reveal 1→2→3 | Ý định → hành động → hệ quả | Gõ cửa nhà Tân → cửa khép → mặt Huyền (cảnh 35–36) |
| Confrontation Split (chéo) | Đối chất, hiểu lầm hai chiều | Kim–Huyền cảnh 32; Huyền–Tân 36 |
| **Inset Panel** | Ô cận nhỏ đè khung rộng: mắt, tay, vật chứng | 39 inset detail đã vẽ: tay mẹ, hai nhẫn, sổ ghi tên, cuốn vở |
| Panel Breaking | Cảm xúc bùng nổ, đạo cụ vượt viền | Mũ Quý rơi vượt khung hook; đèn đỏ tràn viền cảnh 44 |
| Rapid Micro-panels | Rối bời, hoảng, trước cú ngã | Huyền nghe tin Lưu, đếm tiền cạn |
| Full Bleed | Lắng đọng điện ảnh | Bình minh cảnh 60, đêm mưa 58 |
- Từ vựng thiết kế 9 dạng: Rectangular, Diagonal, Inset, Panel Breaking, Full Bleed, Organic/Torn, Triptych, Asymmetric Grid, Polaroid Collage. vidkit.comic đã có Polygon/Diagonal/Inset/PanelBreaking; dạng giấy xé/Polaroid dựng bằng lớp trình bày.
- Viền panel 8–11px ở 1080p (0,4–0,6% bề rộng), gutter 16–24px.

## 4. Slow zoom / pan / parallax
- AMN-15 **cấm** pan/zoom đơn điệu làm chuyển động duy nhất. Zoom chậm chỉ là một gia vị (chữ ký Cap: khung cân đối + zoom chậm + lặng deadpan).
- Chuyển động thật đến từ: pose/expression swapping, cutout, đạo cụ độc lập, nền nhiều lớp, tiền cảnh che phủ, camera, ánh sáng/khí quyển, panel motion, sound design, voice acting.
- Parallax nhiều lớp: nền–đạo cụ–nhân vật–tiền cảnh trôi lệch tốc độ nhẹ; nền phải vẽ mở rộng biên để pan/zoom không lộ mép.
- Áp dụng Làm Đĩ (khớp rule AMN-16 đã chốt): zoom một chiều chậm 102–108% mỗi cảnh, không pan qua lại; inset trượt/scale-in nhẹ; mưa/đèn dầu/hạt bụi lớp khí quyển; đổi cỡ cảnh mỗi nhịp thoại thay vì kéo dài một khung.

## 5. Chuyển cảnh (CVLS-X) + số đo thật
- DiagonalSplit 0,35–0,45s; Comic-to-Notebook thu khung thành Polaroid trên giấy `#F3E9D9` hoặc lật trang 0,4–0,6s; Page Slide/Hold/Fade 0,2–0,35s.
- Panel-to-fullscreen: ô nhỏ bung toàn màn hình ở cao trào; match cut vật chứng (nhẫn trên tay Tân → hai nhẫn trên bàn).
- Freeze frame + nhãn/khoảng lặng cho điểm rơi hài/bi; Impact Frame đảo tương phản 2–4 khung ở va chạm; Dutch tilt 3–8° mất kiểm soát; rung máy 150–250ms chấn động.
- Không đặt hiệu ứng mạnh đè lên cửa sổ thoại khóa (split-attention).

## 6. Nhịp cắt
- **Split-Attention Guard:** hiệu ứng mạnh chỉ trước/sau câu thoại khóa 0,3–0,8s; trong lúc nói câu khóa màn hình thu về 1 tiêu điểm (mặt/cử chỉ + tối đa 1 bong bóng/ký hiệu). Không nổ nhiều ô/chữ tranh chú ý với giọng.
- Spike S-2 15s mẫu nhịp: setup → va chạm → hoảng → xin lỗi 4,36s → lặng deadpan 1,0s tắt nhạc → punchline 1,99s → freeze giữ hình cho khán giả cười. Bài học: khoảng lặng 1s trước câu chốt mạnh hơn thêm hiệu ứng.
- Bong bóng normal scale-in 120–160ms khớp đầu câu; shout pop-in + rung 2–3 khung; whisper fade nhẹ; hesitation chữ hiện ngắt theo ngập ngừng.
- Áp dụng Làm Đĩ: cắt/đổi layout 4–8s đoạn thoại (rule AMN-16), intro cắt 2–4s, thẻ câu hỏi giữ 2–3s, lặng 0,8–1s trước câu bi kịch chốt (hai nhẫn đặt xuống, “chỉ đổi chủ”), freeze nhẹ sau meme người dẫn.

## 7. Chữ (CVLS-S/T + Shared Presentation)
- Chỉ bật bong bóng cho câu trọng tâm; còn lại giữ nhịp điện ảnh + sub karaoke. 6 kiểu: normal oval đuôi nhọn, spiky shout, dashed whisper, cloud thought, hesitation, deadpan minimal/không bong bóng. Bong bóng gần đầu người nói, không che mắt/miệng/đạo cụ khóa/dải sub y=0,80–0,92; thứ tự đọc trái→phải, trên→dưới.
- SFX typography bung theo hướng lực, biến mất trước thoại chính. Kinetic typography chọn lọc, không chạy chữ liên tục.
- Font hệ AMN-15: Kalam Bold (tiêu đề/cụm), Caveat (ghi chú lề), Nunito Sans (thân/nhãn), Fraunces (biên tập). **Cảnh báo Làm Đĩ:** kiểm dấu tiếng Việt từng font trước khi dùng; chữ thẻ render bằng code để đúng dấu, hình master không chữ để localize.
- Cỡ chữ điện thoại: chữ chính ≥44–48px nguồn 1080p, phụ ≥32px; tối đa 2 dòng; giảm mật độ/chia trang thay vì thu nhỏ chữ. Lề an toàn ngang ≥5,5%, dọc ≥6%.
- Notebook/sticky/banner: giấy scrapbook, Polaroid lệch nhẹ, băng dán, tab màu, sticky note ít chữ; một điểm đọc chính mỗi nhịp; reveal viền+ảnh+chữ như một khối; tiếng giấy ngắn khi sang mục mới.

## 8. Màu (CVLS-L/C/A + tokens)
- Tokens trình bày: giấy `#F3E9D9`, giấy phụ `#EAE0CE`, mực `#29242D` (tương phản >11:1), rose `#AC557E`, lavender `#9580A9` (câu hỏi), slate `#70849E` (cấu trúc), gold `#C7A057` (đáp án/nhấn ấm).
- Màu cảm xúc: giận tông ấm/đỏ gắt; sốc tia hội tụ/nền sập; xấu hổ vệt hồng/giọt mồ hôi; tuyệt vọng sọc tối rút bão hòa lạnh; ấm áp sáng vàng dịu viền mềm; deadpan nền phẳng + cắt nhạc.
- Kỹ thuật: Isolation Spotlight, Hard Shadow, Memory Wash (flashback hạ bão hòa), Color Drop (xám toàn cảnh giữ 1 màu nhấn lúc sốc), lớp khí quyển mưa/bụi/hơi.
- Áp dụng Làm Đĩ theo chặng: trắng học trò → hồng tân thời → vàng giàu sang/gấm đỏ → đỏ đèn đêm; flashback Nàng Thơ Memory Wash; cảnh hai nhẫn Color Drop giữ đỏ nhẫn/son; xó bếp rút bão hòa lạnh.

## 9. Inset (điểm giao trực tiếp)
- Inset Panel nhấn mắt/tay/vật chứng nhỏ trên khung rộng — đúng bộ 39 inset detail đã vẽ. Inset xuất hiện đúng dòng thoại (delay theo onset giọng), scale-in êm, giữ đủ đọc, rút trước câu khóa tiếp theo; không che mặt/sub, không chồng karaoke.
- Ẩn dụ vẽ riêng tối đa 1–2 khung đắt mỗi tập ở AMN-15; Làm Đĩ nới theo rule AMN-16 mỗi cảnh chính một inset nhưng tái dùng có ý nghĩa đổi framing (cuốn vở 35→36→37 là một chuỗi ý nghĩa, không lặp nguyên trạng).
- Inset quan hệ/gia phả: line đúng quan hệ thật, mặt đúng neo, nhãn ruy băng — mẫu hướng 2 đã chốt.

## 10. Sản xuất vidkit
- vidkit Python: ghép tập, -14 LUFS, sub, Full Bleed parallax/zoom/shake/hạt/màu. Remotion chọn lọc: chia khung đa giác động, Panel Breaking, bong bóng biến hình, SFX cong/nổ, speed lines.
- Tài nguyên 4 loại tách bạch: tài liệu ý đồ / component thủ tục dùng lại / overlay vẽ dùng chung / asset riêng cảnh. Không xây 10 engine trước khi có video kiểm chứng — Làm Đĩ cũng vậy: đoạn test 30s duyệt đúng nhịp trước, mới nhân toàn tập.

## Checklist áp dụng đoạn test Làm Đĩ tiếp theo
1. Master frame đồng nhất, không dán sheet/inset rời lên nền trống.
2. Mỗi nhịp 1 tiêu điểm; hiệu ứng mạnh ngoài cửa sổ thoại khóa ±0,3–0,8s.
3. Zoom một chiều 102–108% + parallax lớp + khí quyển; cắt/đổi layout 4–8s, intro 2–4s.
4. Inset scale-in đúng onset, góc không che mặt/sub; thẻ tiến độ/câu hỏi giấy ấm chữ ít to.
5. Màu theo chặng + Memory Wash/Color Drop đúng điểm; lặng deadpan 0,8–1s trước câu chốt.
6. QC điện thoại 360–412px: chữ, inset, karaoke không chồng.
