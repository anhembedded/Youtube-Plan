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
- [ ] 2. (kịch bản viết xong, [S-2](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S2_voice-test.md) §2; owner tạo giọng) Một đoạn 30–45 giây tiếng Việt chứa dependency injection, race condition, unit testing, system architecture, RTOS.
- [ ] 3. 5–10 người làm kỹ thuật (owner mời) nghe, chấm độ tự nhiên, phát âm thuật ngữ, mức tin (A14, AX-6, AX-7); không ghi tên hay dữ liệu cá nhân của người nghe.
- [ ] 4. Kết luận: giữ giọng AI, đổi giọng, hay owner cân nhắc giọng thật (R-23).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Discover AMN-11 (A14) | Kết quả nghe thử |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.

## Resume
- **Last verified (2026-11-10):** kịch bản thử và phiếu nghe viết xong ([S-2](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S2_voice-test.md)); chưa có giọng, chưa có người nghe, chưa có số đo.
- **Tín hiệu (2026-11-10, SRC-270):** owner nghe bản giọng AI phiên âm, thấy tệ, nghĩ tới tự thu âm; chưa có tệp trong repo; chưa phải số đo.
- **Unchecked:** tiêu chí 2 (tệp giọng của owner), 3 (5–10 người nghe), 4 (kết luận).
- **Blocker:** owner tạo giọng trên ElevenLabs và mời người nghe (Q-016).
- **Next action:** owner gửi tệp giọng hoặc báo độ dài thật và cách đọc từng thuật ngữ; trợ lý gộp phiếu, cập nhật A14, R-23.
