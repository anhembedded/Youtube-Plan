# EPIC-051C — Cài đặt cờ `--draft-fps 1` (`1080p`) và lưới `safezone` trong `tools/vidkit/`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — extending `vidkit` render & inspect pipeline for 1-fps 1080p draft builds and platform UI safe-zone visualization
**Readiness:** Draft — waiting on `EPIC-051A` design lock
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟡 — frame-rate resampling mismatch could desynchronize audio/subtitle cues if filter graph timestamps drift
**Size:** M — CLI flag, render adapter update, safe-zone overlay helper, and unit tests
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-051A](EPIC-051A_design-vidkit-bp08-draftfps-safezone.md)

---

## 1. Context and problem

### 1.1 Context
Triển khai cơ chế dựng nhanh `1080p @ 1 fps` (`--draft-fps 1`) và ảnh/frame kiểm lưới vùng an toàn YouTube/Reels (`safezone`) theo thiết kế của `EPIC-051A`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-3 | Xem `EPIC-051A` `PRB-3` (thiếu `1080p @ 1 fps` nhanh và lưới `safezone` trực quan) | `render_adapters` chưa hỗ trợ cờ `--draft-fps 1` và vẽ khung vùng che nền tảng | O3, C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/incomplete/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md` | Full approved design spec reference | Authoritative | Pending `EPIC-051A` |
| `.agents/rules/vidkit-code-rules.md` | All sections | Authoritative | HEAD |

### 1.4 Scope
- **In-scope:** Thêm cờ `--draft-fps 1` (hoặc tương đương theo `EPIC-051A`), xuất khung kiểm `safezone`, cập nhật `tools/vidkit/docs/USAGE.md` và viết test.
- **Out-of-scope:** Các rule lint `BP-08` (thuộc `EPIC-051B`).
- **Invariants to preserve:** Không làm thay đổi kết xuất mặc định của `--quality final` (`30 fps` hoặc `24 fps` theo `D-183`) và giữ tương thích hoàn toàn với `D-185`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-2 | Khớp thiết kế `EPIC-051A` `CR-2` | Xuất thành công file kiểm `1080p @ 1 fps` kèm `safezone` và pass 100% unit tests | PRB-3 |

## 3. Acceptance criteria
- [ ] 1. Hỗ trợ dựng kiểm tra `1080p` tốc độ `1 fps` đồng bộ đúng mốc giây phụ đề/lời (`O3, C3`).
- [ ] 2. Hỗ trợ xuất lưới `safezone` cho `9:16` (Shorts/Reels) và `16:9` (góc thời lượng & End Screen) kèm cập nhật `tools/vidkit/docs/USAGE.md` và test pass 100% (`O2, AC3`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Draft — điền giải pháp chốt sau khi `EPIC-051A` hoàn tất.
- **Rationale:** Chờ `EPIC-051A`.
- **Decision / authority reference:** [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/` & `tools/vidkit/docs/USAGE.md` | Thực thi theo hợp đồng `EPIC-051A` | Lệnh mới chạy sạch kèm test |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Theo `EPIC-051A`.
- **Stop conditions:** Dừng ngay nếu cờ `--draft-fps 1` làm sai lệch thời lượng đầu ra hoặc phụ đề > `0.5 s`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | Tính năng `--draft-fps 1`, `safezone` overlay, docs và tests |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py` | Toàn bộ test `--draft-fps 1` & cũ PASS | Not done | Not done |
| 2 | `python .github/scripts/check_docs.py` | `0` findings | Not done | Not done |

- **Independent review:** Giao `EPIC-051E` rà soát độc lập sau khi hoàn tất.

## Notes (written when done)
Not done.
