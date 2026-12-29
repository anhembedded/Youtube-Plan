# Image QA Log — `SC-04` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-04` Người anh họ
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` + `subframes/SC02-05.md` mục SC-04 + `assets/anchors/README.md` + `rules/image-producer.md`
- **Thư mục take:** `images/sc04-20261229/`
- **Bối cảnh reviewer:** Phiên độc lập — không phải producer đã gen lô này
- **Kết luận lô:** **`APPROVE BATCH`** · `PASS: 19` · `Minor: 12` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có

> Lỗi Minor giữ nguyên không gen lại trừ khi chủ kênh chỉ đạo. Major/Critical chặn timeline — đợt này 0.

## 1. Bốn bối cảnh trang phục Huyền

| Bối cảnh | Frame | Trước | Sau |
|---|---|---|---|
| Áo dài lụa phớt hồng nhạt + quần trắng | KF01a/c/d/j (+FG KF01g cũ) | Đạt hồng | Giữ; KF01g gen lại vì anh ruột sai áo/Huyền thừa |
| Áo cánh lụa kem kín cổ + quần lụa đen | KF02b/h/i | Áo dài hồng — Major | `-v2` đúng kem+đen |
| Áo dài lụa xanh lam phấn nhạt + quần trắng | KF03a/c/d, KF04a/b/c/e/g | Áo dài hồng — Major | `-v2` đúng xanh lam phấn |
| Áo cánh lụa vàng ngà kín cổ + quần lụa đen | KF05a/b/f, KF06a/c/d | Áo dài hồng — Major | `-v2` đúng vàng ngà+đen |

Major bản gốc khác: KF02a nhân đôi Lưu + Huyền hồng catalog, KF02c Huyền hồng dàn hàng nắng ngày, KF05d vai Huyền hồng trong tĩnh vật — cả ba đã gen `-v2`, QA lại PASS/Minor.

## 2. Bảng chấm từng frame (bản take mới nhất)

| Frame | File | Mức | Ghi chú |
|---|---|---|---|
| KF01a | KF01a.png | PASS | Hồng phớt FG, Lưu cổng |
| KF01c | KF01c.png | PASS | OTS vai hồng |
| KF01d | KF01d.png | PASS | Huyền hồng ngoài sân |
| KF01f | KF01f.png | Minor DEF-1 | Lưu hơi bảnh |
| KF01g | KF01g-v2.png | PASS | Anh ruột sơ mi trắng, không Huyền |
| KF01i | KF01i.png | Minor DEF-4 | Cửa sáng ngày, brief tối |
| KF01j | KF01j.png | PASS | Huyền hồng lướt hành lang |
| KF02a | KF02a-v2.png | PASS | Chỉ 1 Lưu đêm đèn dầu |
| KF02b | KF02b-v2.png | Minor DEF-7 | Kem+đen đúng, pose hơi catalog |
| KF02c | KF02c-v2.png | Minor | Đêm Hàng Gai đúng, đường/suit hơi bóng ướt |
| KF02d | KF02d.png | PASS | Lưu chép bài |
| KF02f | KF02f.png | PASS | Một quầng đèn |
| KF02h | KF02h-v2.png | PASS | Kem+đen hành lang |
| KF02i | KF02i-v2.png | PASS | Ánh nhìn Lưu giữ lại |
| KF03a | KF03a-v2.png | PASS | Xanh lam phấn về khuya |
| KF03c | KF03c-v2.png | PASS | Cận mặt thách thức ref-08 |
| KF03d | KF03d-v2.png | PASS | Lưu cúi ôm sách |
| KF04a | KF04a-v2.png | PASS | Bóng xanh cuối hành lang |
| KF04b | KF04b-v2.png | Minor DEF-1 | Bạn ngoài cổng quá mờ |
| KF04c | KF04c-v2.png | PASS | Ngưỡng cửa né mắt |
| KF04e | KF04e-v2.png | Minor | Huyền xanh xa ngoài brief, hỗ trợ ý ghen |
| KF04g | KF04g-v2.png | Minor | Huyền xanh cuối hành lang |
| KF04i | KF04i.png | PASS | Máy chữ tĩnh vật |
| KF05a | KF05a-v2.png | Minor DEF-5 | Vàng ngà đúng, tóc bay mạnh |
| KF05b | KF05b-v2.png | Minor DEF-2 | Hở eo nhỏ dưới gấu |
| KF05d | KF05d-v2.png | PASS | Tĩnh vật không người |
| KF05f | KF05f-v2.png | PASS | Cầm thư nắng xiên |
| KF05h | KF05h.png | Minor | Lưu rõ hơn bóng mờ brief |
| KF06a | KF06a-v2.png | Minor DEF-5 | Thư trong gương gấp đôi |
| KF06c | KF06c-v2.png | PASS | Gấp thư vàng ngà+đen |
| KF06d | KF06d-v2.png | Minor DEF-6 | Thư tay trái, brief tay phải |

## 3. Intent-Lock Diff (21 frame v2)

- **KEEP:** subtext/POV/Z-depth/eye path/light split/eyeline/withhold + hoàn cảnh + Lưu áo the đen từ `subframes/SC02-05.md`; mặt Huyền ref-08 render 18–19t.
- **CHANGE:** chỉ trang phục Huyền đúng 4 bối cảnh (17 frame) và lỗi Major nhân vật/thời gian/tĩnh vật (KF01g/KF02a/KF02c/KF05d). Không đính ảnh fail làm ref.
- **Regression gate:** QA độc lập chấm lại — Fix Check đạt 21/21, không trôi ý đồ đạo diễn, Major 0.

## 4. Ký nhận chủ kênh

- **Duyệt vào timeline:** Chưa duyệt — chờ owner duyệt mắt 2026-12-29.
- **File loại khỏi timeline:** bản gốc của 21 frame `-v2` giữ trên đĩa, không dùng.
