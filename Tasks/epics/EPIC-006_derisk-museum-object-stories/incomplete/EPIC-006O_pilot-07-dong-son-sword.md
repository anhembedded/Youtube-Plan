# EPIC-006O — Video thử 07: đoản kiếm Đông Sơn (`2000.139`)

**Status:** 🟡 In progress
**Source:** [D-060](../../../../Docs/Decisions/D-060_amn8-video07-dong-son-sword.md), [D-058](../../../../Docs/Decisions/D-058_amn8-video07-crossbow-support.md), [D-053](../../../../Docs/Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-054](../../../../Docs/Decisions/D-054_amn8-subtle-comment-prompt-every-video.md), [D-055](../../../../Docs/Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md), [D-056](../../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** D-060
**Who:** Trợ lý làm brief, dữ kiện, kịch bản song ngữ, hình, dựng cục bộ; phiên riêng kiểm hai lăng kính; owner đọc to, duyệt, tạo giọng, ghi giờ, đăng

---

## 1. Context and problem
Video 07 mở dạng chuyện *cái nàng đang chơi cho biết âm nhạc đến từ đâu*, khác 01 đến 06 (R-16), bằng một tượng gốm Đường CC0 của Cleveland; đã đổi từ khung nỏ `1947.3` vì thiếu nguồn thứ hai (D-059).

## 3. Acceptance criteria
- [ ] 1. Brief và bảng dữ kiện `F-n` hoàn chỉnh: bản ghi `2000.139` (`SRC-329`) cộng ít nhất một nguồn thứ hai đọc được về Đông Sơn và kiếm đồng–sắt; điều không có nguồn thì bỏ hoặc ghi rõ là chưa chắc (PB-1, PB-8).
- [ ] 2. Kịch bản song ngữ Anh–Việt (D-053, D-055) biên tập cho tai, kiểm độc lập tối đa hai vòng không còn lỗi chặn, có một câu mời bình luận tinh tế (D-054), owner đọc to và duyệt.
- [ ] 3. Bản dựng cuối Anh và Việt dựng bằng `build.py` (D-056): `check` đạt, bộ kiểm bản dựng `0` FLAG, đủ tiếng động `CH-11` gồm `SFX-07` ở thẻ cuối; manifest được commit, file `.mp4` không vào Git; owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy ghi ở `Results.md` (KPI-7, R-18).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/` | Thư mục video 07 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** D-060 chọn kiếm Đông Sơn `2000.139`; bản ghi Met do owner dán (`SRC-329`), ảnh VA-01 (4.000 × 2.627 px) và VA-02 (đen trắng) lưu; brief v0.1 mở; chưa có nguồn thứ hai riêng cho thanh kiếm (`SRC-330` chỉ bối cảnh).
- **Unchecked:** tiêu chí 1 đến 4.
- **Blocker:** không chặn; nguồn thứ hai còn mỏng, kịch bản giữ lời Met kèm "the Met says" nếu không có thêm.
- **Next action:** bảng `F-n`, kịch bản song ngữ (ưu tiên bản tiếng Việt), kiểm độc lập, gửi owner đọc to.
