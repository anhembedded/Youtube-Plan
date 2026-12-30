# EPIC-057D — Rà soát độc lập thiết kế, mã nguồn và đầu ra hình ảnh của `EPIC-057`

**Status:** 🔵 Planned
**Task type:** Review
**Reasoning demand:** High — cần ngữ cảnh độc lập để kiểm tra lại toàn bộ diff, design pattern (`Keep` / `Refactor` / `Follow-up`) và chất lượng hình ảnh thật (`>= 3 fps`).
**Readiness:** Draft — chạy sau khi `EPIC-057C` hoàn thành.
**Source:** Quy trình kết thúc epic bắt buộc của dự án (`.agents/skills/epic-planner/SKILL.md` §6).
**Risk:** 🟡 — bỏ qua review độc lập có thể để lọt lại đúng dạng lỗi phản trực giác cũ.
**Size:** S — một vòng review mã + hình ảnh + ghi nhận quyết định.
**Epic:** [README.md](../README.md)
**Gate:** Validate
**Depends on:** [EPIC-057C3](EPIC-057C3_continuous-shot-and-comic-phase.md)

---

## 1. Context and problem

### 1.1 Context
Task rà soát cuối epic để kiểm chứng độc lập toàn bộ thay đổi của `EPIC-057C` so với `D-nnn` và trực giác của người dựng phim.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết code không được tự xác nhận kết quả cuối cùng của mình | Thiên kiến xác nhận đối với mã và hình ảnh vừa sửa | Độ tin cậy của `EPIC-057` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Toàn bộ bảng `RF-nn` | Authoritative | Từ `EPIC-057A` |
| `Docs/Decisions/D-nnn_*.md` | Quyết định thiết kế đã duyệt | Authoritative | Từ `EPIC-057B` |
| `tools/vidkit/` | Toàn bộ `git diff` của `EPIC-057C` | Authoritative | Sau `EPIC-057C` |

### 1.4 Scope
- **In-scope:** Review thiết kế, mã nguồn, test, docs, và contact sheet `>= 3 fps`; xuất `Docs/Evidence/EPIC-057/Pattern-Review.md`.
- **Out-of-scope:** Tự sửa mã nguồn trong phiên review (nếu có lỗi blocking thì trả về `EPIC-057C`).
- **Invariants to preserve:** Ngữ cảnh review tách biệt khỏi phiên viết mã.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hoàn tất review đủ 3 mặt (design, code, hình ảnh) | Ghi rõ `Keep` / `Refactor` / `Follow-up` cho từng phần chính | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Tạo `Docs/Evidence/EPIC-057/Pattern-Review.md` đánh giá diff so với `D-nnn`, phân loại phát hiện thành Blocking / Needs fixing / Minor (`PRB-1`, `CR-1`).
- [ ] 2. Kiểm tra trực tiếp contact sheet `>= 3 fps` trên tài sản thật, xác nhận không còn snap/giật khi nối clip hoặc thoát hero (`PRB-1`, `CR-1`).
- [ ] 3. Xác nhận `0` lỗi Blocking còn mở trước khi đóng `EPIC-057` (`PRB-1`, `CR-1`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Đọc độc lập toàn bộ diff + `D-nnn` + `Editor-Intuition-Audit.md` + contact sheet thật.
- **Rationale:** Bảo đảm khách quan trước khi đóng epic.
- **Decision / authority reference:** `.agents/skills/epic-planner/SKILL.md` §6.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `git diff` của `EPIC-057C` + `D-nnn` | Kiểm tra hợp đồng, single source of truth, test, docs | Danh sách finding |
| 2 | Contact sheet `>= 3 fps` | Soi bằng mắt mọi mối nối và cảnh thoát hero | Xác nhận hình ảnh |
| 3 | `Docs/Evidence/EPIC-057/Pattern-Review.md` | Ghi biên bản và kết luận `Keep`/`Refactor`/`Follow-up` | Đủ điều kiện đóng epic |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Lỗi nhỏ ghi mục `Follow-up`.
- **Stop conditions:** Có lỗi Blocking → dừng đóng epic, trả về `EPIC-057C` (lỗi thực thi) hoặc `EPIC-057B` (lỗi thiết kế).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Evidence/EPIC-057/Pattern-Review.md` | Biên bản rà soát độc lập cuối epic |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra file `Pattern-Review.md` có đủ 3 mức finding và bảng `Keep`/`Refactor`/`Follow-up` | Đầy đủ | Not done | Not done |
| 2 | Biên bản ghi nhận rõ kết quả xem contact sheet `>= 3 fps` | Không còn snap/giật | Not done | Not done |
| 3 | Đếm số Blocking còn mở trong biên bản | `0` Blocking | Not done | Not done |

- **Independent review:** Chính task này là vòng rà soát độc lập.

## Notes (written when done)
Chưa thực hiện.
