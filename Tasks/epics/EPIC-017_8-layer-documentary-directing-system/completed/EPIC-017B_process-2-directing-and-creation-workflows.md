# EPIC-017B — Xây dựng Quy trình 2 (Đạo diễn & Sáng tác: `WORKFLOW_03` đến `WORKFLOW_06`) và bộ Hướng dẫn Đạo diễn (`GUIDE_DOCUMENTARY_DIRECTING`, `GUIDE_VISUAL_STORYTELLING`)

**Status:** 🟢 Completed
**Source:** Owner, chat 2026-11-18, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🟡 — trái tim của hệ thống mới; nếu viết chung chung thì trợ lý vẫn sinh ra kịch bản minh họa kiểu cũ
**Size:** M — 4 tệp quy trình chuẩn 9 mục và 2 tệp hướng dẫn chuyên sâu
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017A](../completed/EPIC-017A_scaffold-propose-dirs-templates-and-init-script.md)

---

## 1. Context and problem

### 1.1 Context
Tầng 3 (Documentary Directing) và các tầng sáng tác kế tiếp (Tầng 4 Story Architecture, Tầng 5 Scriptwriting 3 lượt, Tầng 6 Visual & Sound Direction) là phần tạo ra sự khác biệt lớn nhất của hệ thống ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)). Đạo diễn phải hoàn toàn tự do thiết kế trải nghiệm nhận thức của khán giả trước khi viết lời thoại, và tách riêng tài liệu phương pháp chuyên môn khỏi trình tự quy trình.

### 1.2 Core problems (PRB-3, PRB-4)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-3 | Trợ lý viết lời thoại ngay khi vừa có bảng dữ kiện, biến video thành bài thuyết minh kèm ảnh minh họa | Thiếu cổng chặn bắt buộc phải hoàn thành và duyệt `03_DIRECTOR_BLUEPRINT.md` + `04_STORY_ARCHITECTURE.md` trước khi viết thoại | O4, AC5, R-17 |
| PRB-4 | Khi viết kịch bản một lượt, câu văn vừa phải tải cấu trúc, vừa phải nghe tự nhiên, vừa phải ngắn gọn nên không đạt đỉnh ở mặt nào | Chưa tách khâu viết kịch bản thành 3 lượt độc lập (Pass A: Structural Draft $\rightarrow$ Pass B: Narrative & Voice $\rightarrow$ Pass C: Compression) | O4, AC5 |

## 2. Evaluation criteria (CR-3, CR-4)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-3 | Cấu trúc 9 mục đồng nhất cho mọi tệp quy trình | 100% tệp `WORKFLOW_03` đến `WORKFLOW_06` có đủ 9 mục: Role, Objective, Inputs, Non-negotiable rules, Tasks, Output format, Acceptance criteria, Self-critique, Handoff | PRB-3 |
| CR-4 | Đạo diễn tự do sáng tạo và tách bạch với kỹ thuật dựng | Quy tắc trong `WORKFLOW_03` và `WORKFLOW_06` ghi rõ: không giới hạn ý đồ đạo diễn bởi công cụ hiện tại; cấm viết lời thoại ở Tầng 3 và Tầng 4 | PRB-3, PRB-4 |

## 3. Acceptance criteria
- [x] 1. Viết `WORKFLOW_03_DOCUMENTARY_DIRECTING.md` (chuẩn 9 mục) hướng dẫn thiết kế 6 module đạo diễn (*Central idea, Audience transformation, Dramatic engine, Information architecture, Visual storytelling, Authorial perspective* + Bản đồ khoảng lặng) và dừng chờ Owner duyệt `03_DIRECTOR_BLUEPRINT.md` (Human Gate 1). (CR-3, CR-4; O4, AC5, C7)
- [x] 2. Viết `WORKFLOW_04_STORY_ARCHITECTURE.md` (chuẩn 9 mục) hướng dẫn lập *Sequence Map* và *Beat Sheet* (`04_STORY_ARCHITECTURE.md`) từ Blueprint đã duyệt. (CR-3; O4, AC5)
- [x] 3. Viết `WORKFLOW_05_SCRIPTWRITING.md` (chuẩn 9 mục) hướng dẫn viết kịch bản qua 3 lượt (*Pass A: Structural Draft, Pass B: Narrative & Voice, Pass C: Compression*) và lập hướng dẫn thu giọng `05b_VOICE_PRODUCTION.md`, cấm tự sửa độ chắc chắn của dữ kiện. (CR-3; O4, AC5, R-17)
- [x] 4. Viết `WORKFLOW_06_VISUAL_AND_SOUND.md` (chuẩn 9 mục) hướng dẫn chuyển kịch bản thành `06_VISUAL_STORYBOARD.md` (10 trường mỗi cảnh) và `06b_AUDIO_DESIGN.md` (4 lớp âm thanh: VO, BGM, Ambience, SFX). (CR-3, CR-4; O4, AC5)
- [x] 5. Viết `GUIDE_DOCUMENTARY_DIRECTING.md` (chứa phương pháp tư duy đạo diễn và 7 nguyên tắc chống biến hệ thống thành máy sản xuất nội dung công nghiệp) và `GUIDE_VISUAL_STORYTELLING.md` trong `propose/documentary-system/common/guides/`. (CR-4; O4, AC5, R-17)

## 4. Approach
- Soạn thảo trong `propose/documentary-system/common/workflows/P2_directing-and-creation/` và `common/guides/`, tham chiếu tới các tệp mẫu trong `niche-template/rules/` thay vì gán cứng vào một ngách cụ thể.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `propose/documentary-system/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md` | Quy trình Tầng 3 |
| `propose/documentary-system/common/workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md` | Quy trình Tầng 4 |
| `propose/documentary-system/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md` | Quy trình Tầng 5 |
| `propose/documentary-system/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md` | Quy trình Tầng 6 |
| `propose/documentary-system/common/guides/GUIDE_DOCUMENTARY_DIRECTING.md`, `GUIDE_VISUAL_STORYTELLING.md` | Bộ hướng dẫn đạo diễn và kể chuyện bằng hình ảnh |

## 6. Verification
Kiểm tra đủ 9 mục trên cả 4 tệp quy trình và 7 nguyên tắc chống công thức hóa trong tệp hướng dẫn; chạy `python3 .github/scripts/check_docs.py`.

## Notes (written when done)
- Đã soạn thảo hoàn chỉnh 4 tệp quy trình chuẩn 9 mục thuộc Quy trình 2 (`WORKFLOW_03` đến `WORKFLOW_06`).
- Đã quy định rõ ràng 2 Cổng cứng của Owner: 🔴 HG-1 (Duyệt Blueprint trước khi viết thoại) và 🔴 HG-2 (Duyệt Storyboard + Audio Design trước khi sản xuất).
- Đã tách bạch quy trình viết kịch bản thành 3 lượt độc lập (Pass A: Structural $\rightarrow$ Pass B: Narrative $\rightarrow$ Pass C: Compression) kèm hướng dẫn WPM và từ điển phát âm `05b_VOICE_PRODUCTION.md`.
- Đã soạn thảo 2 cẩm nang chuyên sâu: `GUIDE_DOCUMENTARY_DIRECTING.md` (với 7 nguyên tắc vàng chống công thức hóa máy móc) và `GUIDE_VISUAL_STORYTELLING.md` (ngữ pháp cú máy, nhịp dựng, quan hệ đa tầng giữa hình và tiếng).
- Toàn bộ 636 tệp tài liệu dự án vượt qua kiểm tra `check_docs.py` với 0 lỗi.
