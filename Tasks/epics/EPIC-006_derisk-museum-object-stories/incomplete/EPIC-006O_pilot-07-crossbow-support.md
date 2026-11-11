# EPIC-006O — Video thử 07: khung nỏ khảm bạc thời Chiến Quốc (`1947.3`)

**Status:** 🟡 In progress
**Source:** [D-058](../../../../Docs/Decisions/D-058_amn8-video07-crossbow-support.md), [D-053](../../../../Docs/Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-054](../../../../Docs/Decisions/D-054_amn8-subtle-comment-prompt-every-video.md), [D-055](../../../../Docs/Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md), [D-056](../../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** D-058
**Who:** Trợ lý làm brief, dữ kiện, kịch bản song ngữ, hình, dựng cục bộ; phiên riêng kiểm hai lăng kính; owner đọc to, duyệt, tạo giọng, ghi giờ, đăng

---

## 1. Context and problem
Video 07 mở dạng chuyện *cách dùng* (cái khung này làm gì, vì sao trang trí như trang sức), khác 01 đến 06 (R-16), bằng một hiện vật vũ khí CC0 của Cleveland với giọng trung lập.

## 3. Acceptance criteria
- [ ] 1. Brief và bảng dữ kiện `F-n` hoàn chỉnh: bản ghi `1947.3` (`SRC-325`) cộng ít nhất một nguồn thứ hai đọc được về nỏ thời Chiến Quốc; điều không có nguồn thì bỏ hoặc ghi rõ là chưa chắc (PB-1, PB-8).
- [ ] 2. Kịch bản song ngữ Anh–Việt (D-053, D-055) biên tập cho tai, kiểm độc lập tối đa hai vòng không còn lỗi chặn, có một câu mời bình luận tinh tế (D-054), owner đọc to và duyệt.
- [ ] 3. Bản dựng cuối Anh và Việt dựng bằng `build.py` (D-056): `check` đạt, bộ kiểm bản dựng `0` FLAG, đủ tiếng động `CH-11` gồm `SFX-07` ở thẻ cuối; manifest được commit, file `.mp4` không vào Git; owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy ghi ở `Results.md` (KPI-7, R-18).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crossbow-support-2026/` | Thư mục video 07 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** D-058 chọn `1947.3`; bản ghi Cleveland qua API (`SRC-325`) và hai ảnh CC0 (3.400 × 2.058 và 3.400 × 2.241 px) đã lưu trong thư mục video; brief v0.1 mở.
- **Unchecked:** tiêu chí 1 đến 4.
- **Blocker:** không; cần nguồn thứ hai về nỏ thời Chiến Quốc (tìm ở bước dữ kiện; nếu trang bị chặn thì nhờ owner dán).
- **Next action:** tìm nguồn thứ hai đọc được (học giả hoặc bảo tàng khác) cho: nỏ thời Chiến Quốc và bộ phận khung đỡ cung; viết bảng `F-n`; kịch bản song ngữ; kiểm độc lập; gửi owner đọc to.
