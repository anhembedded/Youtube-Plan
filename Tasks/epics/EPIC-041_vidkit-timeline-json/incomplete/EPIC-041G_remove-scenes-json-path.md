# EPIC-041G — Gỡ đường `scenes.json` khỏi `main`, gắn nhãn git phiên bản cuối còn đường cũ

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — chi tiết sau thiết kế ở EPIC-041A
**Readiness:** Blocked — chưa có nhãn git an toàn (xem Resume)
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🟡 — xác định ở EPIC-041A
**Size:** M — ước lượng lại ở EPIC-041A
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041E, EPIC-041F

---

## 1. Context and problem

### 1.1 Context
Một bước của [PRO-013](../../../proposal/PRO-013.md) §4. Hợp đồng chi tiết viết ở EPIC-041A.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRO-013 §1 | Xem PRO-013 §1 | D-211, D-213 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-013](../../../proposal/PRO-013.md) | §2, §4 | Authoritative | Accepted 2026-12-04 |
| [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) | v0.3 §4, §8, §9 | Authoritative | 2026-12-04 |

### 1.4 Scope
- **In-scope:** TODO → De-risk phase (EPIC-041E).
- **Out-of-scope:** việc của các task khác trong EPIC-041.
- **Invariants to preserve:** như EPIC-041A §1.4.

## 2. Evaluation criteria
Dùng D-211, D-213 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [ ] 1. Gỡ đường `scenes.json` khỏi `main`, gắn nhãn git phiên bản cuối còn đường cũ (D-211, D-213, C3). Chi tiết: TODO → De-risk phase (EPIC-041E).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của PRO-013; chi tiết TODO → De-risk phase (EPIC-041E).
- **Rationale:** PRO-013 §4.
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | TODO → De-risk phase (EPIC-041E) | — | — |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** thiết kế EPIC-041A chưa duyệt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| TODO → De-risk phase (EPIC-041E) | — |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | TODO → De-risk phase (EPIC-041E) | — | Not done | Not done |

- **Independent review:** Pending fresh reviewer context.

## Notes (written when done)
—

## Resume
- **Kết quả kiểm gần nhất (2026-12-05):** A..F xong, trên `main`. Đã chạy thử mọi lệnh `video-*` trên `VP-026_en`: `video-frame`, `-scene`, `-storyboard`, `-motion`, `-review`, `-track`, `-check`, `-next`, `-make`, `-build` chạy được trên timeline; `video-sound` không chạy (đọc `scenes.json`): đã sửa trong commit này (`BuiltVideo.scene_file`, test tích hợp). Còn lại chỉ dùng được với `scenes.json`: `video-retime`, `-pacing`, `-subtitles`, `-join-voice`, `-describe` (một phần), `-scenes-units`, `-scenes-split`, `-new`.
- **Vì sao chưa gỡ:** nhãn git không đẩy lên được, nhưng commit `f1d9635` vẫn nằm vĩnh viễn trên `main`, nên không phải lý do chính. Lý do chính: `104` tệp test và `examples/sample-video` (nền của nhiều test tích hợp) còn dựa vào `scenes.json`; gỡ đường cũ nghĩa là chuyển mẫu và các test đó sang timeline, rồi gỡ các lệnh và mô-đun mồ côi, rồi đánh dấu `VK-nn` đã gỡ trong `SPEC.md`. Đó là một epic riêng, không phải việc xóa.
- **Quyết định (2026-12-05, Owner: *"làm cách nào tốt nhất, không bắt tôi làm kỹ thuật"*):** giữ đường cũ đóng băng ở `main`; hai đường cùng chạy; 12 video AMN-13 vẫn dựng được.
- **Việc tiếp theo:** (1) chuyển `examples/sample-video` sang timeline; (2) chuyển hoặc xóa các test dựa vào `scenes.json`; (3) gỡ lệnh và mô-đun mồ côi bằng quét import; (4) đánh dấu `VK-nn` đã gỡ; (5) chặn `project.json` không có `inputs.timeline` bằng lỗi trỏ về `f1d9635`. Nên tách thành `EPIC-041G1..G3` khi bắt đầu; đặt `Readiness: Ready` sau khi Owner xác nhận 12 video AMN-13 đã đăng hoặc chấp nhận dựng lại từ `f1d9635`.
