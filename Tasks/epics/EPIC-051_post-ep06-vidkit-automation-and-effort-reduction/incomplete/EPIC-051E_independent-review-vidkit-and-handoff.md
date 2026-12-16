# EPIC-051E — Rà soát độc lập code `tools/vidkit/`, `prepublish.py` và quy trình đóng tập

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** High — independent design & code audit under `D-070` across `tools/vidkit/`, `prepublish.py`, and production guides
**Readiness:** Draft — waiting on completion of `EPIC-051B`, `EPIC-051C`, and `EPIC-051D`
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟢 — read-only review task finding defects before closing `EPIC-051`
**Size:** S — one independent verification pass
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-051B](../completed/EPIC-051B_implement-vidkit-bp08-lint-rules.md), [EPIC-051C](../completed/EPIC-051C_implement-draft-fps-1-and-safezone-overlay.md), [EPIC-051D](../completed/EPIC-051D_streamline-handoff-prepublish-and-video-close.md)

---

## 1. Context and problem

### 1.1 Context
Mọi thay đổi trong `tools/vidkit/` và công cụ kiểm tra phải được một phiên độc lập thẩm tra trước khi đóng `EPIC-051` theo [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-6 | Người viết code hoặc tài liệu không được tự chứng nhận đạt chuẩn trước khi đóng Epic | Rủi ro bỏ sót trường hợp biên hoặc lệch với `.agents/rules/vidkit-code-rules.md` | AC3, AC5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | Full file | Authoritative | HEAD |
| [EPIC-051A](../completed/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md) | Design spec & `CR-1..CR-2` | Authoritative | After `EPIC-051A` |
| [EPIC-051D](../completed/EPIC-051D_streamline-handoff-prepublish-and-video-close.md) | `§3` Acceptance criteria `1–2` | Authoritative | `2026-12-16` |

### 1.4 Scope
- **In-scope:** Đọc diff và chạy test độc lập cho toàn bộ mã sửa đổi của `EPIC-051B/C/D`, phân loại lỗi (nếu có) thành lỗi thực thi vs lỗi thiết kế.
- **Out-of-scope:** Tự ý sửa mã trong lúc đang rà soát.
- **Invariants to preserve:** Không tự chứng nhận bởi người thực hiện `EPIC-051B/C/D`; báo cáo trung thực mọi ca bỏ qua hoặc thất bại.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Kết luận kiểm định độc lập | `0` lỗi Critical/Major còn mở trên code `vidkit`, `prepublish.py` và tài liệu | PRB-6 |

## 3. Acceptance criteria
- [ ] 1. Phiên độc lập chạy đầy đủ test của `tools/vidkit/run_tests.py`, `prepublish.py` và `check_docs.py` sau lần sửa cuối cùng (`AC3, AC5`).
- [ ] 2. Ghi nhận biên bản rà soát (và danh sách lỗi nếu có) trong `## Notes`, xác nhận đủ điều kiện đóng `EPIC-051` (`O2, O3, AC5`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Rà soát đọc chéo code và chạy thực nghiệm theo khung [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md) trong ngữ cảnh sạch tách biệt hoàn toàn với người thực hiện `B/C/D`.
- **Rationale:** Tuân thủ quy trình kiểm tra độc lập của dự án.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/`, `prepublish.py`, các guide đã sửa | Chạy toàn bộ bộ test và soi mã nguồn theo `.agents/rules/vidkit-code-rules.md` | Có kết luận PASS hoặc danh sách lỗi gửi về Executor/Planner |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Lỗi thực thi trả về `EPIC-051B/C/D`; lỗi thiết kế trả về `EPIC-051A`.
- **Stop conditions:** Dừng ngay nếu phát hiện hồi quy làm hỏng các bài kiểm thử `vidkit` đang chạy ổn định.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/incomplete/EPIC-051E_independent-review-vidkit-and-handoff.md` | Biên bản kết luận rà soát độc lập |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py; python .github/scripts/check_docs.py` | Toàn bộ test PASS và `0` findings | Not done | Not done |
| 2 | `python .agents/skills/publish-video/scripts/prepublish.py Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/tanks-and-armored-vehicles-of-vietnam-war/short/en` | `0 FLAG` | Not done | Not done |

- **Independent review:** Phiên rà soát này đóng vai trò kiểm định độc lập cho `EPIC-051`.

## Notes (written when done)
Not done.
