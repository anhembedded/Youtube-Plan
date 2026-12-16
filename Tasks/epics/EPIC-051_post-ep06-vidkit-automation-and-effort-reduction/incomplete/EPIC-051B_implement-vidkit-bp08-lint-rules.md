# EPIC-051B — Cài đặt các rule kiểm tự động `BP-08` trong `tools/vidkit/`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — implementing deterministic lint rules and audio/crop telemetry checks inside `tools/vidkit/` after design lock
**Readiness:** Draft — waiting on `EPIC-051A` design lock before filling exact line-level `DoR-1..DoR-7`
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟡 — false-positive lint thresholds could block valid creative cuts if not verified on `EP-06` regression fixture
**Size:** M — lint module additions + unit tests in `tools/vidkit/`
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-051A](EPIC-051A_design-vidkit-bp08-draftfps-safezone.md)

---

## 1. Context and problem

### 1.1 Context
Thực hiện phần cài đặt kiểm tự động `BP-08` theo bản thiết kế đã chốt ở `EPIC-051A`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem `EPIC-051A` `PRB-1` (`VA-nn` dwell Short `> 7 s`, double-crop `MO-13`) | Chưa có rule máy kiểm tra tự động | O2, AC3 |
| PRB-2 | Xem `EPIC-051A` `PRB-2` (chữ chung ảnh `zoompan`, `zoom-in > 45%`, `BGM > 15 dB`) | Chưa có rule máy kiểm tra tự động | O2, AC3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/incomplete/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md` | Full approved design spec reference | Authoritative | Pending `EPIC-051A` |
| `.agents/rules/vidkit-code-rules.md` | All sections | Authoritative | HEAD |

### 1.4 Scope
- **In-scope:** Triển khai các hàm kiểm `BP-08` và bài test đơn vị tương ứng trong `tools/vidkit/` theo đặc tả `EPIC-051A`.
- **Out-of-scope:** `--draft-fps 1` và `safezone` overlay (thuộc `EPIC-051C`).
- **Invariants to preserve:** Không làm gãy test hiện hữu của `tools/vidkit/run_tests.py`; không xóa hoặc hạ ngưỡng kiểm tra sẵn có; giữ giới hạn chiều dài hàm và thiết kế sạch theo `.agents/rules/vidkit-code-rules.md`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khớp thiết kế `EPIC-051A` `CR-1` | Bộ test mới và hồi quy trong `tools/vidkit/run_tests.py` đạt 100% | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Cài đặt đủ các rule lint `BP-08` theo thiết kế `EPIC-051A` trong `tools/vidkit/` kèm unit test (`O2, AC3`).
- [ ] 2. Chạy toàn bộ test suite `tools/vidkit/` đạt 100% và kiểm chứng lại trên kịch bản hồi quy của `EP-06` (`O2, AC5`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Draft — điền giải pháp chốt sau khi `EPIC-051A` hoàn tất.
- **Rationale:** Chờ `EPIC-051A`.
- **Decision / authority reference:** [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/` | Sửa theo kế hoạch được `EPIC-051A` khóa | Lint mới hoạt động đúng hợp đồng |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Theo `EPIC-051A`.
- **Stop conditions:** Dừng và quay lại `EPIC-051A` nếu phát hiện mâu thuẫn hợp đồng với module render hiện hữu.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | Mã lint `BP-08` và unit tests |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py` | Toàn bộ unit test mới và cũ đều PASS | Not done | Not done |
| 2 | `python .github/scripts/check_docs.py` | `0` findings | Not done | Not done |

- **Independent review:** Giao `EPIC-051E` rà soát độc lập sau khi hoàn tất.

## Notes (written when done)
Not done.
