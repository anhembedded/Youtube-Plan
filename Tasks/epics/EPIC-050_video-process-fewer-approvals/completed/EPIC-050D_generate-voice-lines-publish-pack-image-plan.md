# EPIC-050D — Tự sinh danh sách câu thoại, khung Publish-Pack và kế hoạch số tờ ảnh từ kịch bản

**Status:** ✅ Done (2026-12-15)
**Task type:** Design
**Reasoning demand:** High — quyết định cách kịch bản đưa ra cảnh, câu thoại và hình
**Readiness:** Draft — chưa đủ điều kiện sẵn sàng: cần chốt ngưỡng đo và đầu vào chính xác trước khi giao làm
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — khung sinh sai bị owner dán nhầm
**Size:** L
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Danh sách câu thoại, Publish-Pack và số tờ ảnh đang viết tay từng video. [PRO-023](../../../proposal/PRO-023.md) §4 và [quy ước hình](../../../../Docs/Resources/Images/README.md) §1b muốn tự sinh từ kịch bản (`AC3`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Danh sách câu thoại viết tay dễ lệch kịch bản | Hai nơi chứa cùng một văn bản | `AC2` |
| PRB-2 | Publish-Pack phải viết lại mỗi video | Chưa có khung tự điền | `AC2` |
| PRB-3 | Số tờ ảnh tính tay | Quy tắc §1b chưa thành công cụ | `AC2` |

## 3. Acceptance criteria
- [x] 1. `AC3`: một thiết kế (bản nháp) nêu đầu vào từ kịch bản, đầu ra và phần owner phải điền, với ba phương án so sánh.
- [x] 2. `AC3`: owner duyệt thiết kế trước khi viết mã. Owner duyệt phương án A trong chat 2026-12-15 (*"Duyệt phương án A"*).
- [x] 3. Có ví dụ sinh thử từ kịch bản S1 của Aladdin và so với bản viết tay (`AC3`).
- [x] 4. `AC3`: phương án A phần danh sách câu thoại và số tờ ảnh chạy được: `video-script-lines` (`VK-183`) tách 22 câu từ S1 của Aladdin, trùng 22 trên 22 với `Voice-Lines.md`, và tính 1 tờ ảnh.
- [ ] 5. Khung Publish-Pack: hoãn theo thiết kế (làm sau khi hai tệp đầu chạy ổn trên video thứ hai). Chuyển thành việc mới khi có video thứ hai.

## Notes (written when done)
Làm xong 2026-12-15, phần danh sách câu thoại và kế hoạch số tờ ảnh; tiêu chí 5 (Publish-Pack) hoãn có chủ ý. Mã nằm ở `tools/vidkit/vidkit/project/` (`MarkdownScriptLineExtractor`, `EightSecondPicturePlanner`, lệnh `video-script-lines`), thiết kế ở [Script-Derived-Files](../../../../Docs/Resources/Script-Derived-Files/README.md). Đo: `python -X utf8 -m vidkit video-script-lines <S1> --voice-lines <Voice-Lines.md> --seconds 88.1 --real 3` cho "22 lines, 1493 characters; 11 pictures, 8 AI, 1 sheet; the hand-written list matches the script" (2026-12-15). 12 kiểm thử mới qua. Chưa thử trên kịch bản nào ngoài Aladdin. Việc này là Design, không có bảng kiểm chứng DoR; không có rà soát độc lập (D-041).
