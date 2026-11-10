# EPIC-008C — Kiểm thử giọng tiếng Việt có thuật ngữ tiếng Anh và niềm tin

**Status:** 🟡 In progress
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🟡 — Giọng đọc thuật ngữ kém làm người làm nghề không tin (A14, AX-7)
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem
Eleven v4 có tiếng Việt (SRC-254) nhưng chưa nghe cách đọc thuật ngữ tiếng Anh; chưa kiểm gói đã mua có Eleven v4 không.

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [x] 1. Kiểm gói ElevenLabs đã mua có Eleven v4 (D-006): owner đã dùng Eleven v4 trên tài khoản này (D-025); v4 có tiếng Việt (SRC-254).
- [ ] 2. Owner thu một mẫu 30–45 giây đọc đoạn thử ([S-2](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S2_voice-test.md) §2, thuật ngữ nói tự nhiên): trợ lý đo âm lượng và độ ồn nền; đạt khi nghe rõ trên điện thoại và không cần thu lại vì ồn (ngưỡng e.g., owner chỉnh).
- [x] 3. ~~5–10 người nghe~~ không còn cần để chọn giọng: owner tự thu âm ([D-045](../../../../Docs/Decisions/D-045_amn11-owner-records-own-voice.md), SRC-271); niềm tin đo bằng KPI-3 trên người xem thật (A14).
- [x] 4. Kết luận: giữ giọng AI, đổi giọng, hay giọng thật (R-23): giọng thật của owner (D-045).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Discover AMN-11 (A14) | Kết quả nghe thử |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.

## Resume
- **Last verified (2026-11-10):** owner nghe giọng AI phiên âm, thấy tệ (SRC-270) và quyết tự thu âm (D-045, SRC-271). Tiêu chí 3 và 4 đóng.
- **Unchecked:** tiêu chí 2 (mẫu thu của owner để đo âm lượng, độ ồn).
- **Blocker:** chờ owner thu mẫu.
- **Next action:** nhận mẫu, đo bằng ffmpeg (LUFS, độ ồn nền), ghi vào S-2 §6, cập nhật A14 và R-23; chuyển EPIC-008C sang `completed/`; rồi EPIC-008D video 1.
