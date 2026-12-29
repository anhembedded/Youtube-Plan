# IMAGE QA LOG — SC-03.01 outfit audit (2026-12-29)

> Phạm vi: **chỉ outfit/body-state (DEF-2)** trên 25 take `06` mục Take SC-03.01, đối chiếu `subframes/SC02-05.md` mục SC-03.01 + `06` §1b (Huyền ~19–20 đầu cảnh chưa tân thời áo trắng/kem kín đáo → cuối cảnh tân thời áo lụa phớt hồng/màu nhẹ, tóc uốn sóng nhẹ, son nhẹ, giày cao gót; bà Hai áo dài kem hoa hồng phấn cầm quạt gấp, bụng hơi lùm nhẹ kín đáo; cha vét thẳng ban ngày / áo lụa xộc xệch đêm say; mẹ áo tối, rời đi xách tay nải).
> Ảnh thiếu trên đĩa đã khôi phục nguyên trạng từ commit `e3867792` (25/25 take, gồm mặt ref-08 `KF01d-v2/01e-v3/02b-v2/02e-v2/06a-v2/06b-v3`).
> **Độc lập giảm:** cùng section audit + gen lại Major + recheck (image-qa skill: không tự PASS tuyệt đối) — kết quả dưới là QA nội bộ độc lập với bộ gen gốc, **chờ owner duyệt**, không phải owner duyệt. Chưa sửa `06`, chưa commit/push/upload.
> Lưu ý xung đột tóc: subframe ghi tóc uốn sóng; ghi chú take `06` ghi tóc thẳng khô theo khóa owner mới nhất. Audit này chấm theo subframe/task (tóc sóng) nhưng tóc thẳng chỉ tính Minor, không gen lại vì riêng điểm này.

## Kết quả

- Trước gen lại: **PASS 11 · Minor 11 · Major 3 · Critical 0** (Major: `KF04a`, `KF05a`, `KF05c`).
- Sau gen lại Major (Intent-Lock, mặt ref-08, anti-stage, không đính ảnh lỗi; master 2048×1152, phụ 1920×1080): **PASS 13 · Minor 12 · Major 0 · Critical 0**.
- **Take đổi đề xuất (chưa ghi vào `06`):** `SC0301-KF04a.png` → `SC0301-KF04a-v2.png` · `SC0301-KF05a.png` → `SC0301-KF05a-v2.png` · `SC0301-KF05c.png` → `SC0301-KF05c-v2.png`. File cũ giữ trên đĩa ngoài take đề xuất.

| # | Frame / file take | Verdict outfit | Bằng chứng nhìn thấy |
|---:|---|---|---|
| 1 | `KF01a` MASTER `SC0301-KF01a.png` | Minor | Áo phớt hồng nhạt + quần trắng + giày cao gót đen đạt tân thời; tóc dài thẳng chưa sóng rõ. |
| 2 | `KF01c` `SC0301-KF01c.png` | PASS | Gấu áo phớt hồng, quần trắng, đôi giày cao gót đen đồng màu. |
| 3 | `KF01d` `SC0301-KF01d-v2.png` | Minor | Huyền áo trắng/kem kín đáo (hợp chặng đầu/chọn vải), tóc sóng, son nhẹ; chưa có màu tân thời, bạn bè tân thời màu đạt. |
| 4 | `KF01e` `SC0301-KF01e-v3.png` | Minor | Áo kem/trắng kín cổ, tóc sóng, son phớt nhẹ; trắng hơn áo màu nhẹ. |
| 5 | `KF02a` MASTER `SC0301-KF02a.png` | Minor | Áo vàng nhạt + quần trắng đạt màu nhẹ; giày trắng bệt thay cao gót đen, tóc thẳng, mặt nhỏ xa. |
| 6 | `KF02b` `SC0301-KF02b-v2.png` | Minor | Áo trắng kín cổ, tóc sóng dài, son nhẹ; rò trắng học trò, thêm túi đeo vai. |
| 7 | `KF02d` `SC0301-KF02d.png` | Minor | Huyền áo trắng xa cầm quạt mở (brief quạt gấp); họ hàng áo tối đạt. |
| 8 | `KF02e` `SC0301-KF02e-v2.png` | Minor | Áo trắng/kem, tóc sóng, son rất nhẹ; trắng hơn màu nhẹ. |
| 9 | `KF03a` MASTER `SC0301-KF03a.png` | PASS | Cha đêm say áo lụa trắng xộc xệch, quần tối, xe kéo/đèn cổng. |
| 10 | `KF03b` `SC0301-KF03b.png` | PASS | Cha áo lụa xộc xệch loạng choạng, phu xe bóng lưng. |
| 11 | `KF03c` `SC0301-KF03c.png` | PASS | Tĩnh vật đồng hồ 3h, không outfit. |
| 12 | `KF03d` `SC0301-KF03d.png` | PASS | Cha quay lưng vét sẫm thẳng tắp sáng hôm sau, không khăn đóng/gậy. |
| 13 | `KF03f` `SC0301-KF03f-v2.png` | PASS | Mẹ áo nâu sẫm ở nhà, tóc búi gọn, mâm nguội lồng bàn đèn dầu. |
| 14 | `KF03g` `SC0301-KF03g.png` | Minor | Mẹ áo tối đúng nhưng rất xa/tối, outfit khó đọc. |
| 15 | `KF04a` MASTER `SC0301-KF04a.png` → **`SC0301-KF04a-v2.png`** | **Major → PASS outfit** | V1: bà Hai bụng to rõ cuối thai kỳ chiếm sáng cửa (cùng lớp lỗi `KF04c` v1 từng Major DEF-2), trái khóa bụng hơi lùm nhẹ. V2 Intent-Lock KEEP OTS vai mẹ FG + cột chia tối/sáng + Huyền phớt hồng MG + cha vét/bà Hai cổng sáng / CHANGE bụng chỉ hơi lùm kín đáo, bỏ tay đỡ bụng; bà Hai kem hoa hồng phấn + quạt gấp, cha vét thẳng, mẹ áo tối tay nắm áo. Minor còn lại: cha/bà Hai bước hơi frontal. 2048×1152, md5 `0f4538555186276b631e2a22f44b26ba`. |
| 16 | `KF04c` `SC0301-KF04c-v2.png` | PASS | Bà Hai kem hoa hồng phấn, quạt mở phe phẩy, bụng kín đáo; Huyền FG phớt hồng. |
| 17 | `KF04d` `SC0301-KF04d.png` | PASS | Cha vét thẳng che chắn, bà Hai kem hoa + quạt gấp phía sau, Huyền FG hồng nhạt. |
| 18 | `KF05a` MASTER `SC0301-KF05a.png` → **`SC0301-KF05a-v2.png`** | **Major → Minor** | V1: cuối cảnh Huyền lùi về áo dài trắng tay lỡ + tóc thẳng kiểu học trò/chưa tân thời (DEF-2 rò anchor), trái áo màu nhạt/tóc sóng/giày cao gót và đứt continuity sau `KF04` phớt hồng. V2 Intent-Lock KEEP cửa FG phải + bà Hai cửa sổ trái + lưng Huyền MG + mẹ tay nải dắt 2 em cổng xa / CHANGE Huyền phớt hồng tay dài, quần trắng, giày cao gót đen, tóc sóng; bà Hai kem hoa + quạt, mẹ áo tối tay nải vai dắt con. Minor: tay nải hơi giống bọc vải đeo vai, tay áo chưa dài hẳn. 2048×1152, md5 `9d91bb2d451efe03dd6784638e67e441`. |
| 19 | `KF05c` `SC0301-KF05c.png` → **`SC0301-KF05c-v2.png`** | **Major → PASS** | V1 cùng lỗi trắng tay lỡ/tóc thẳng như master `KF05a` (EDIT_FROM_KF phụ thuộc). V2 bám master mới: phớt hồng, quần trắng, giày đen, tóc sóng, lưng giữa sân cổng đóng. 1920×1080, md5 `e3f0b49e575284af7a0aa10a2e228173`. |
| 20 | `KF05d` `SC0301-KF05d.png` | PASS | Tĩnh vật then cổng, không outfit. |
| 21 | `KF05f` `SC0301-KF05f.png` | Minor | Sau rèm xa: cha vét tối + bà Hai kem/quạt đọc được nhưng nhỏ. |
| 22 | `KF05g` `SC0301-KF05g.png` | Minor | Huyền áo trắng xa cuối sân; sau khi `KF05a/c` đổi phớt hồng, frame này còn lệch continuity màu — xa/nhỏ nên giữ Minor, owner quyết có gen nối hay không. |
| 23 | `KF06a` MASTER `SC0301-KF06a-v2.png` | Minor | Áo kem/trắng, tóc sóng, son nhẹ, đôi giày cao gót đen trong tủ kính đạt; áo chưa phớt hồng cuối cảnh. |
| 24 | `KF06b` `SC0301-KF06b-v3.png` | PASS | Áo phớt hồng nhạt, tóc sóng, giày đen đồng màu trong tủ, bạn tân thời mờ. |
| 25 | `KF06c` `SC0301-KF06c.png` | PASS | Tĩnh vật phong bì/hộp gương lược, không outfit. |

## Hệ thống / caveat

- Rò áo trắng/kem thay màu nhẹ là Minor hệ thống (`KF01d/01e/02b/02d/02e/05g/06a`) — chỉ nâng Major ở `KF05a/c` vì kèm tay lỡ + tóc thẳng + vị trí master/climax mẹ rời đi. Không gen lại toàn bộ Minor (bài học SC-01: sửa hết Minor làm bộ tệ hơn).
- Regression gate 3 frame v2: Fix Check đạt (bụng kín đáo; phớt hồng/tóc sóng/giày đen) và Director-Intent giữ (subtext, eyeline/withhold, cột/cửa chia, eye path, anti-stage FG/MG/BG) — chi tiết từng dòng trên.
- Chờ owner duyệt cả take đổi lẫn Minor còn lại; chưa canonical hoá.
