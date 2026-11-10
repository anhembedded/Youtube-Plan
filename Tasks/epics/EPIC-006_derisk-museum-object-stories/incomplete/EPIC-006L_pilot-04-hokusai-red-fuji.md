# EPIC-006L — Video thử 04: Hokusai "Phú Sĩ đỏ", nhóm có lời mời tương tác

**Status:** 🟡 In progress
**Source:** [D-050](../../../../Docs/Decisions/D-050_amn8-video04-hokusai-red-fuji.md), [D-049](../../../../Docs/Decisions/D-049_amn8-cta-ab-test.md)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** EPIC-006A (danh sách hiện vật)
**Who:** Trợ lý làm dữ kiện, kịch bản, hình, dựng; owner tạo giọng, ghi giờ phần mình, duyệt, đăng

---

## 1. Context and problem
Video 04 đổi dạng chuyện (R-16) và mở nhóm có lời mời của phép thử D-049 (A21).

## 3. Acceptance criteria
- [x] 1. Dữ kiện F-n: vân gỗ là lời của Cleveland, kèm V&A, Library of Congress và Met (PB-8, R-14); S-2 §1.
- [x] 2. Kịch bản S-2 bản 0.3 xong, có dòng mời ở SC-8 (D-049), tự kiểm hai lăng kính (D-041); owner duyệt 2026-11-10 (S-2 §10 vòng 5).
- [ ] 3. Bản dựng đạt kiểm bản dựng và kiểm trước khi đăng; owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy ghi ở `Results.md` (KPI-7, R-18); đăng cùng khung giờ với các video trước (D-038).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/hokusai-red-fuji-2026/` | Thư mục video 04 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-10):** owner duyệt kịch bản bản 0.3; ảnh bổ sung theo D-047 (hai khuôn in gỗ thật của Cleveland, SRC-297); đã viết `examples/amn8-04/segments.py` (8 cảnh), `check` đạt (không chữ trên vùng bảo vệ, không cắt vào cận cảnh), ảnh tờ đã xem và sửa (khung mở đầu, tiêu đề, chồng chữ); bản ghép không tiếng 94 giây đã dựng và gửi owner (2026-11-10).
- **Unchecked:** tiêu chí 3 (bản dựng cuối và kiểm bản dựng), 4 (giờ owner và giờ máy).
- **Blocker:** không.
- **Next action:** xem bản ghép không tiếng (đặc biệt cảnh 1 trên điện thoại), gửi owner; hỏi số phút đọc kịch bản; owner tạo giọng từ khối §4 của S-2; làm SRT, bản cuối (`final=`, `tail=4`), chạy bộ kiểm bản dựng, rồi Publish-Pack.
