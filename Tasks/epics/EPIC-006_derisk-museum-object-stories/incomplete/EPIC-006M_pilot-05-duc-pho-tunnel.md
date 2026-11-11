# EPIC-006M — Video thử 05: "Một cái hầm ở Đức Phổ", tư liệu lưu trữ, câu mời bình luận tinh tế (D-054)

**Status:** 🟡 In progress
**Source:** [D-052](../../../../Docs/Decisions/D-052_amn8-video05-duc-pho-tunnel.md), [D-051](../../../../Docs/Decisions/D-051_amn8-public-domain-archive-for-vietnam-wartime.md), [D-049](../../../../Docs/Decisions/D-049_amn8-cta-ab-test.md)
**Risk:** 🟠
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** D-051
**Who:** Trợ lý làm dữ kiện, kịch bản, hình, dựng; owner tạo giọng, ghi giờ phần mình, duyệt, đăng

---

## 1. Context and problem
Phép thử đầu tiên của hướng 3: chủ đề Việt Nam thời chiến bằng ảnh lưu trữ miền công cộng (R-14, R-16, R-17), giọng trung lập, hai phía nguồn.

## 3. Acceptance criteria
- [x] 1. Dữ kiện F-n có nguồn hai phía (SRC-311 phía Việt, SRC-307 và SRC-312 phía Mỹ); trang catalog gốc của NARA đối chiếu cho hai ảnh (PB-8, PB-12, PB-30).
- [ ] 2. Kịch bản S-2 xong, tự kiểm hai lăng kính (D-041), không nói hầm trong ảnh là hầm Sầu Đâu hay Củ Chi (PB-8, PB-29); owner duyệt. (Bản 0.2 đã tự kiểm hai vòng; chờ owner duyệt.)
- [ ] 3. Bản dựng đạt kiểm bản dựng và kiểm trước khi đăng; owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy ghi ở `Results.md` (KPI-7, R-18).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/duc-pho-tunnel-1967/` | Thư mục video 05 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** S-2 bản 0.7 (174 từ, ước tính khoảng 77 giây) và bản Việt 0.4: hai vòng kiểm độc lập bởi phiên làm việc riêng xong (D-053; vòng 1: 5 lỗi chặn, vòng 2: không còn lỗi chặn), chữ đổi sau vòng 2 chỉ được tự kiểm; `strip_voice_tags.py`, `check_vi.py`, `check_docs.py` đạt.
- **Unchecked:** owner duyệt cả hai bản (tiêu chí 2), tiêu chí 3, 4; `VA-04` bỏ khỏi bản dựng; quyền ảnh `VA-01`, `VA-02` đã đối chiếu catalog.
- **Blocker:** chờ owner duyệt. Câu hỏi mở cho owner: cụm "human-researched script" trên thẻ cuối (Pilot-Brief §3).
- **Next action:** theo D-055 (2026-11-11): chạy `check_narration.py` trên hai bản (máy rà 2026-11-11: 3 dòng REVIEW ở bản Anh, 2 ở bản Việt: ba câu "A…/Một…" ở SC-7, hai mốc năm trong một câu ở SC-3), biên tập lời bằng `edit-narration` nếu cần, gửi owner hai bản để **owner đọc to** và đánh dấu câu vấp, sửa các câu đó; sau khi owner duyệt: viết `examples/amn8-05/segments.py` (cắt bỏ viền đen và vạch phim của VA-01, tránh băng tên của VA-02), dựng mẫu, ghi số phút đọc ở Results §1, giọng AI theo D-025, SRT, bản cuối, `review-video`, Publish-Pack với bình luận nguồn (D-053).
