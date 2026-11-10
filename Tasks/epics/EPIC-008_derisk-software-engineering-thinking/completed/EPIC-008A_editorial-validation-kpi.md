# EPIC-008A — Xác nhận biên tập; ngưỡng KPI và tiêu chí dừng; thời điểm tạo kênh

**Status:** ✅ Done (2026-11-10, SRC-265, SRC-268)
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🔴 — Không có ngưỡng thì không đọc được loạt thử, dễ dừng sai nguyên nhân (R-23)
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem
D-041 đã duyệt ngôn ngữ, kênh riêng, C1, ranh giới AMN-9, Q-018. Còn thiếu: ngưỡng KPI riêng cho AMN-11, tiêu chí dừng tách theo tầng tín hiệu, và lúc tạo kênh (FIX-12).

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [x] 1. Ngôn ngữ, kênh riêng, C1, ranh giới AMN-9/AMN-11 (CH-6), giới hạn kinh nghiệm của owner (A17) đã duyệt (D-041).
- [x] 2. Owner duyệt ngưỡng cho loạt thử AMN-11, đề xuất theo [Chiến lược kiểm chứng §4](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md): KPI-1 e.g. ≥ 70%, KPI-2 e.g. ≥ 50%, KPI-3 e.g. ≥ 5 người theo dõi trên 1.000 lượt xem, KPI-4 e.g. ≥ 10, cộng chỉ số hiểu (A19): e.g. ≥ 30% bình luận có nội dung kỹ thuật đúng; số video tối thiểu trước khi đọc: 3.
- [x] 3. Bảng tín hiệu thất bại được duyệt: người xem không dừng → đổi câu mở; dừng nhưng rời sớm → mạch kể; xem nhưng không hiểu → giải thích, hình; hiểu nhưng không theo dõi → định vị, niềm tin; làm quá lâu → kiến trúc sản xuất. Một video nhiều lượt xem mà bình luận chỉ tranh luận AI không tính là xác nhận thị trường.
- [x] 4. Tiêu chí dừng: ít nhất một vòng chỉnh sau loạt đầu trước khi dừng, trừ lỗi nghiêm trọng về dữ kiện, chính sách hoặc sản xuất; KPI-3 không đạt sau hai loạt vẫn là đề xuất bỏ ngách (Chiến lược kiểm chứng §5), nhưng đọc kèm bảng ở tiêu chí 3 (đổi giọng hay định vị trước khi bỏ).
- [x] 5. Owner quyết lúc tạo kênh: trước video thử đầu ([D-043](../../../../Docs/Decisions/D-043_amn11-manim-and-channel-before-first-video.md), SRC-268). Việc tạo kênh do owner làm.

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Discover AMN-11 §6a2 (R-23), Channel/README | Ngưỡng và tiêu chí dừng đã duyệt |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.

## Resume
- **Last verified (2026-11-10):** owner duyệt ngưỡng KPI, bảng tín hiệu thất bại, tiêu chí dừng (*"OK duyệt ngưỡng"*, SRC-265).
- **Unchecked:** không còn; owner tạo kênh trước khi đăng video 1 (việc của owner, không chặn EPIC-008C).
- **Blocker:** chờ owner.
- **Next action:** hỏi owner lúc tạo kênh khi gửi kết quả kiểm thử kỹ thuật (EPIC-008B).
