# Image QA Log — `SC-01` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-01` Mở khung — gặp lại
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` §1a–§1b + pilot SC-01 + Take SC-01 (34 hình; SC-01 không có file subframes riêng) + `assets/anchors/README.md` + `rules/image-producer.md` + skill `youtube_plan_image_producer` bản mới
- **Thư mục take:** `images/sc01-20261229/` (34 file take khôi phục từ commit `e3867792`, không reset; tất cả `2048×1152`)
- **Bối cảnh reviewer:** Tự tách vai — producer audit outfit trước, QA độc lập chấm lại sau trên ảnh thật (contact sheet theo thứ tự take + zoom khung nghi vấn KF01a/KF04_H1/KF06a); không phải owner duyệt
- **Kết luận lô:** **`APPROVE BATCH`** (trục outfit) · `PASS: 24` · `Minor: 10` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có

> Quy tắc owner chốt `2026-12-29` (06 Take SC-01): Minor giữ nguyên bản 1, chỉ gen lại Major. Đợt audit outfit này **0 Major → 0 hình gen lại**, không đổi file take nào. Không sửa `06`, không commit/push/upload.

## 1. Bảng outfit theo bối cảnh

| Bối cảnh | Khóa brief/ma trận | Frame | Kết quả |
|---|---|---|---|
| Phòng đèn đỏ mở khung + gặp lại | Huyền áo dài đèn đỏ ôm eo cổ đứng lụa đỏ sẫm, tóc đen dài xõa, son đỏ, khuyên nụ tròn nhỏ stud, không trang sức thừa; Quý/Tôi vét than/sẫm | KF01a, KF01d, KF01e, KF02a/b, KF03a, KF04b/c, KF02_BLK, KF05a, KF06a/b/c/g, KF07a/b, KF08a, KF09a/b/c, KF10a/b, KF11a/c, KF12a | Đạt màu/kiểu/cổ đứng toàn bộ, không rò outfit anchor cổ sâu; Minor khuyên giọt/son nhạt/tóc xoăn ướt ở vài khung |
| Nhà người kể 1 giờ trước (đèn vàng) | Quý vét than sẫm, Tôi vét sẫm giản dị 1930, mâm cơm/chén nước | KF03_H1, KF03b, KF03d, KF03f, KF03g | Đạt; Minor mũ trên ghế đẩu KF03_H1 |
| Phố/cổng/hành lang/phòng chờ | Tôi vét sẫm, Quý vét than sẫm + mũ phớt xám (đội → cầm → trên gối → trong tay → trượt rơi KF06c; bỏ mũ từ KF08a theo owner) | KF04_H1, KF04e, KF04g, KF04h, KF05a, KF06a, KF06c, KF08a, KF09a/b | Đạt chuỗi mũ + bỏ mũ sau KF08a đúng owner chốt |

## 2. Bảng chấm từng frame (outfit là trục chính)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `SC01-KF01a` | `MASTER_KF` | `SC01-KF01a.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Áo dài lụa đỏ sẫm cổ đứng ôm eo, tóc xõa, son đỏ đúng; khuyên giọt ngọc thay stud nụ tròn, tóc xoăn ướt hơn brief | Chờ owner |
| 2 | `SC01-KF01d` | `EDIT_FROM_KF` | `SC01-KF01d-v2.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; stud không đọc rõ, tóc xoăn sóng ướt | Chờ owner |
| 3 | `SC01-KF01e` | `NEW_IMG` | `SC01-KF01e.png` | PASS | — | — | Ống quần than sẫm, giày da tối, 1 mũ phớt xám rơi gạch đúng chuỗi mũ | Chờ owner |
| 4 | `SC01-KF02a` | `NEW_IMG` | `SC01-KF02a.png` | PASS | — | — | Tĩnh vật vở, không outfit | Chờ owner |
| 5 | `SC01-KF02b` | `EDIT_FROM_KF` | `SC01-KF02b-v2.png` | PASS | — | — | Vai/tay áo đỏ Huyền FG; Quý + Tôi vét than/sẫm đúng | Chờ owner |
| 6 | `SC01-KF03a` | `NEW_IMG` | `SC01-KF03a-v2.png` | PASS | — | — | Quý vét than sẫm không mũ, vai đỏ Huyền FG đúng | Chờ owner |
| 7 | `SC01-KF04b` | `NEW_IMG` | `SC01-KF04b-v5.png` | Minor | DEF-2 | ACCEPT_MINOR | Huyền áo dài đỏ sẫm, hai nam vét sẫm đúng; xẻ tà/quần dưới áo dài không đọc rõ ở WS cao | Chờ owner |
| 8 | `SC01-KF04c` | `EDIT_FROM_KF` | `SC01-KF04c.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; son nhạt hơn khóa son đỏ, stud không thấy | Chờ owner |
| 9 | `SC01-KF02_BLK` | `MASTER_KF` | `SC01-KF02_BLK.png` | Minor | DEF-2 | ACCEPT_MINOR | Cổ/vai áo đỏ cổ đứng đúng; son nhạt, stud không thấy | Chờ owner |
| 10 | `SC01-KF03_H1` | `MASTER_KF` | `SC01-KF03_H1-v2.png` | Minor | DEF-6 | ACCEPT_MINOR | Nhà người kể 1h trước: Quý + Tôi vét than/sẫm đúng; mũ phớt trên ghế đẩu là đạo cụ phụ ngoài brief | Chờ owner |
| 11 | `SC01-KF03b` | `NEW_IMG` | `SC01-KF03b-v2.png` | PASS | — | — | Quý vét than sẫm tại bàn cơm đèn vàng đúng | Chờ owner |
| 12 | `SC01-KF03d` | `EDIT_FROM_KF` | `SC01-KF03d-v2.png` | PASS | — | — | Quý vét than sẫm, chén nước đúng | Chờ owner |
| 13 | `SC01-KF03f` | `NEW_IMG` | `SC01-KF03f.png` | PASS | — | — | Tôi vét sẫm, vai Quý than sẫm FG đúng | Chờ owner |
| 14 | `SC01-KF03g` | `EDIT_FROM_KF` | `SC01-KF03g.png` | PASS | — | — | Hai vét sẫm rời bàn, Quý cầm 1 mũ phớt xám đúng | Chờ owner |
| 15 | `SC01-KF04_H1` | `MASTER_KF` | `SC01-KF04_H1.png` | PASS | — | — | Phố đêm: Tôi vét sẫm gõ cổng, Quý vét than sẫm đội mũ phớt xám lùi nửa bước đúng | Chờ owner |
| 16 | `SC01-KF04e` | `NEW_IMG` | `SC01-KF04e-v2.png` | PASS | — | — | Tay áo vét sẫm qua song cổng đúng | Chờ owner |
| 17 | `SC01-KF04g` | `EDIT_FROM_KF` | `SC01-KF04g-v2.png` | PASS | — | — | Không người rõ, rèm đỏ ngưỡng cửa đúng withhold | Chờ owner |
| 18 | `SC01-KF04h` | `NEW_IMG` | `SC01-KF04h-v3.png` | PASS | — | — | Phòng chờ: hai vét sẫm lệch trục, Quý cầm mũ đúng | Chờ owner |
| 19 | `SC01-KF05a` | `MASTER_KF` | `SC01-KF05a.png` | PASS | — | — | Quý vét than sẫm siết mũ trên gối, Tôi vét sẫm rót rượu, 3 ly + ghế trống đúng | Chờ owner |
| 20 | `SC01-KF06a` | `MASTER_KF` | `SC01-KF06a-v4.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Huyền áo dài đỏ cổ đứng + quần đen, Quý vét than sẫm cầm mũ đúng chuỗi; khuyên giọt thay stud, guốc sáng màu ngoài brief, tóc xoăn ướt | Chờ owner |
| 21 | `SC01-KF06b` | `EDIT_FROM_KF` | `SC01-KF06b.png` | Minor | DEF-2 | ACCEPT_MINOR | Cổ áo đỏ đứng đúng; son nhạt hơn khóa, stud không đọc rõ | Chờ owner |
| 22 | `SC01-KF06c` | `NEW_IMG` | `SC01-KF06c-v3.png` | PASS | — | — | Quý vét than sẫm bật dậy mũ trượt rơi, bóng áo đỏ ngưỡng cửa đúng | Chờ owner |
| 23 | `SC01-KF06g` | `EDIT_FROM_KF` | `SC01-KF06g.png` | PASS | — | — | Quý vét than sẫm, vai/tóc đỏ Huyền FG đúng outfit | Chờ owner |
| 24 | `SC01-KF07a` | `MASTER_KF` | `SC01-KF07a.png` | PASS | — | — | Áo đỏ cổ đứng, khuyên nụ nhỏ bắt sáng, son đỏ nhẹ đúng | Chờ owner |
| 25 | `SC01-KF07b` | `EDIT_FROM_KF` | `SC01-KF07b.png` | PASS | — | — | Áo đỏ cổ đứng, tóc xõa đúng | Chờ owner |
| 26 | `SC01-KF08a` | `MASTER_KF` | `SC01-KF08a-v5.png` | PASS | — | — | Quý vét than sẫm, Huyền áo dài đỏ xa sau bàn; KHÔNG mũ theo owner chốt 2026-12-29 | Chờ owner |
| 27 | `SC01-KF09a` | `MASTER_KF` | `SC01-KF09a-v2.png` | PASS | — | — | Quý vét than sẫm, bóng áo đỏ khuất rèm; không mũ đúng owner chốt | Chờ owner |
| 28 | `SC01-KF09b` | `EDIT_FROM_KF` | `SC01-KF09b-v2.png` | PASS | — | — | Quý vét than sẫm nhỏ góc phòng, sàn trống không mũ đúng | Chờ owner |
| 29 | `SC01-KF09c` | `NEW_IMG` | `SC01-KF09c.png` | PASS | — | — | Tay áo dài đỏ qua khe rèm lấy vở đúng | Chờ owner |
| 30 | `SC01-KF10a` | `MASTER_KF` | `SC01-KF10a.png` | Minor | DEF-1 | ACCEPT_MINOR | Outfit áo đỏ cổ đứng đúng; mặt Huyền hơi trẻ/ngọt hơn ~24-26t đèn đỏ (ngoài trục outfit, ghi nhận) | Chờ owner |
| 31 | `SC01-KF10b` | `EDIT_FROM_KF` | `SC01-KF10b.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; hoa văn gấm trên áo đậm hơn lụa trơn brief | Chờ owner |
| 32 | `SC01-KF11a` | `MASTER_KF` | `SC01-KF11a.png` | PASS | — | — | Huyền áo dài đỏ ngồi bàn, Tôi/Quý vét sẫm đúng | Chờ owner |
| 33 | `SC01-KF11c` | `NEW_IMG` | `SC01-KF11c.png` | PASS | — | — | Tĩnh vật vở + ly rượu, không outfit | Chờ owner |
| 34 | `SC01-KF12a` | `MASTER_KF` | `SC01-KF12a.png` | PASS | — | — | Tay áo vét sẫm mở trang vở đúng | Chờ owner |

## 3. Phiếu sửa `v2+` — `Intent-Lock Diff`

Không có frame Major outfit → không phát hành `REGEN_PACKET`, không gen lại. Intent-Lock dự phòng nếu owner chỉ đạo sửa Minor: KEEP subtext/POV/Z-depth/eye path/light split/eyeline + chuỗi mũ + bỏ mũ từ KF08a; CHANGE chỉ stud nụ tròn/son đỏ/tóc xõa khô tự nhiên, mặt Huyền ~24–26t refer ref-04/06/07 (identity ONLY, cấm copy outfit cổ sâu anchor), Quý board-quy vét than sẫm, Tôi vét sẫm, anti-stage, master 2048 / phụ 1080.

## 4. Lỗi từ brief gốc (`BRIEF_FIX`)

| Frame | Lý do | Đã sửa tại |
| :--- | :--- | :--- |
| KF06a/KF08a/KF09a/KF09b (pilot) | Pilot còn ghi mũ rơi sàn ở KF06a và mũ sàn KF08a/KF09a/KF09b, trái chuỗi mũ + bỏ mũ owner chốt 2026-12-29 đã ghi ở Take SC-01 | Chưa sửa pilot — coordinator tích hợp vào `06`, không chặn take |

## 5. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** Chưa duyệt — chờ owner duyệt mắt.
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** không đổi so với bảng Take SC-01 hiện hành (`SC01-KF12b-v3.png`, `SC01-KF12c.png` đã loại từ trước).
- **Danh sách take đổi file đợt này:** không có (0 Major, 0 gen lại).
