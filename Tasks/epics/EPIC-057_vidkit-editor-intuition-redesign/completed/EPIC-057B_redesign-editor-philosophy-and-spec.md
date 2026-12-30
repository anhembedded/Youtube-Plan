# EPIC-057B — Thiết kế lại triết lý dựng phim user-end của `vidkit` và lập kế hoạch sửa

**Status:** ✅ Done (2026-12-30) — owner chốt `OPT-B` tại [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md)
**Task type:** Design
**Reasoning demand:** High — phải đánh đổi giữa trải nghiệm editor trực quan (continuous shot, origin-anchored parameters, fail-loud lint) và tương thích ngược với các timeline/test hiện có.
**Readiness:** Ready — `EPIC-057A` đã hoàn tất ([Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md)), sẵn sàng thiết kế phương án trình owner.
**Source:** Owner trong chat (2026-12-30): *"sau đó lên plan design lại triết lý, sau đó lập task fix"*
**Risk:** 🔴 — thay đổi triết lý authoring có thể ảnh hưởng schema `timeline.json`, `intent`, `USAGE.md` và nhiều test module.
**Size:** M — viết 1 bản quyết định thiết kế `D-nnn` kèm sơ đồ mô hình mới và tách task `Execution` cụ thể.
**Epic:** [README.md](../README.md)
**Gate:** Plan (cho `tools/vidkit/`)
**Depends on:** [EPIC-057A](../completed/EPIC-057A_audit-editor-intuition-mechanisms.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-057A` hoàn tất danh sách red flag `RF-nn`, task này chuyển toàn bộ phát hiện thành một thiết kế triết lý user-end mạch lạc (lấy trực giác của editor làm trung tâm), chốt các quyết định đổi schema/ngữ nghĩa bằng `Docs/Decisions/D-nnn_*.md`, và phân rã cụ thể các task sửa mã nguồn (`EPIC-057C` hoặc nhiều slice nhỏ độc lập).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem `PRB-1..3` tại [EPIC-057A](../completed/EPIC-057A_audit-editor-intuition-mechanisms.md) | Sẽ dẫn chiếu trực tiếp danh sách `RF-nn` sau khi `EPIC-057A` đóng | Toàn bộ authoring `vidkit` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Toàn bộ bảng `RF-nn` và phân loại lint | Authoritative | Tạo bởi `EPIC-057A` |
| `tools/vidkit/docs/SPEC.md` | Các `VK-nn` chịu ảnh hưởng | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/docs/SAD.md` | Ranh giới module `core`/`scene`/`fx`/`intent`/`project` | Authoritative | Working tree 2026-12-30 |
| `Docs/VOCABULARY/README.md` | §4 thuật ngữ `vidkit` | Authoritative | Working tree 2026-12-30 |

### 1.4 Scope
- **In-scope:** Khảo sát phương án (`OPT-A`, `OPT-B`, `OPT-C`), thiết kế mô hình dữ liệu & seam mở rộng (tương thích ngược hoặc báo lỗi di chuyển rõ ràng), định nghĩa chính sách lint `ERROR`/`WARNING`, trình owner duyệt `D-nnn`, và cập nhật DoR-1..7 cho task sửa (`EPIC-057C`).
- **Out-of-scope:** Tự cài đặt code trước khi owner duyệt thiết kế `D-nnn`.
- **Invariants to preserve:** Ranh giới phụ thuộc module (`core`/`scene`/`fx` thuần, không I/O), không thêm gói thư viện ngoài, giữ cơ chế phát hiện lỗi ồn ào (fail-loud) kèm chỉ dẫn sửa rõ.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Giảm gánh nặng tinh thần cho editor | Không bắt tự tính biên toán học tay cho chuỗi clip cùng master | `RF-nn` nhóm timeline/camera/depth |
| CR-2 | Ngữ nghĩa mặc định đúng trực giác | Không có tham số tự động dịch lệch khỏi vị trí gốc của ảnh mà không báo | `RF-nn` nhóm parallax/easing |
| CR-3 | Đường chuyển đổi an toàn | Có chiến lược rõ cho bản vá working-tree (`parallax_from/to`, `LINT-CAM-CONT`) và các timeline cũ | PRB-1, PRB-2, PRB-3 |

## 3. Acceptance criteria
- [x] 1. Tạo `Docs/Decisions/D-nnn_*.md` so sánh ít nhất 2–3 phương án (`OPT-A`, `OPT-B`, `OPT-C`), nêu trade-off và kiến nghị rõ.
- [x] 2. Mỗi `RF-nn` mức High/Medium từ `EPIC-057A` đều có quyết định xử lý (`Fix now` / `Compat layer` / `Defer` kèm lý do).
- [x] 3. Định nghĩa rõ cách giữ hoặc thay bản vá working-tree (`parallax_from/to`, `LINT-CAM-CONT = error`).
- [x] 4. Owner duyệt thiết kế; các task `Execution` (`EPIC-057C1`, `C2`, `C3`) được điền đầy đủ DoR-1..7 và chuyển sang `Ready`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chưa chốt — sẽ so sánh sau khi có `EPIC-057A` (dự kiến cân nhắc `OPT-A`: vá fail-loud + `*_from/*_to`; `OPT-B`: continuous visual shot spanning multiple beats + origin-anchored defaults; `OPT-C`: hybrid giữ compat cũ và mặc định mới cho project mới).
- **Rationale:** Đợi bằng chứng từ `EPIC-057A` để không thiết kế dựa trên phỏng đoán.
- **Decision / authority reference:** Chờ owner duyệt `D-nnn`.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Nhóm `RF-nn` theo nguyên nhân gốc và mức ưu tiên | Bản đồ vấn đề sạch |
| 2 | `Docs/Decisions/D-nnn_*.md` | Soạn các phương án kiến trúc user-end + migration seam + lint policy | Bản đề xuất trình owner |
| 3 | `Tasks/epics/EPIC-057_vidkit-editor-intuition-redesign/` | Sau khi owner duyệt, hoàn thiện DoR cho `EPIC-057C` (hoặc tách thêm slice) | Task thực thi sẵn sàng |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu thiết kế đòi hỏi phá vỡ schema của các video đang chạy, tách thành 2 giai đoạn (seam tương thích ngược trước, mặc định mới sau).
- **Stop conditions:** Chưa có kết quả `EPIC-057A` hoặc owner chưa duyệt `D-nnn`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-nnn_*.md` | Bản quyết định thiết kế lại triết lý user-end của `vidkit` |
| `incomplete/EPIC-057C_*.md` (hoặc thêm slice) | Chuyển sang `Ready` sau khi owner duyệt |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra file `Docs/Decisions/D-nnn_*.md` đủ options/trade-offs/recommendation | Đủ >= 2 phương án | [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) (`OPT-A/B/C`) | Pass |
| 2 | Đối chiếu danh sách `RF-nn` với bảng quyết định xử lý | 100% High/Medium được map | Bảng xử lý `RF-01..RF-25` trong `D-251` §3 | Pass |
| 3 | Kiểm tra mục quyết định cho bản vá working-tree ngày 2026-12-30 | Có kết luận rõ giữ/sửa/bỏ | `D-251` §3 Đợt 1 mục 1 | Pass |
| 4 | Xác nhận của owner và kiểm DoR của `EPIC-057C` | Owner duyệt + `Readiness: Ready` | Owner chốt `"ok B"` (2026-12-30); đã tạo `C1/C2/C3` `Ready` | Pass |

- **Independent review:** Completed (2026-12-30, fresh read-only context `0e5cc6d4-6335-4e85-89b6-12e2a86e2000`; independent in context, not in model family) on [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md). Verdict: `PASS WITH FIXES` (`1` Blocking — bug `as_plate_spec()` cắt 9-tuple trong `composite_depth()` ĐÃ SỬA ngay cùng ngày + test `720p`; `4` Needs fixing đã cập nhật vào `D-251`: `LINT-BANDING`/`LINT-UNKNOWN`, ảnh hưởng doctest `zoom_range` & `test_cinematic_fullbleed.py`, đánh đổi vận tốc `"through"` khi hold-frame, seam `SceneEditCompiler` & ưu tiên `parallax_from/to` trên `parallax_anchor`).

## Notes (written when done)
- **2026-12-30** — Owner duyệt **`OPT-B`** (`"ok B"`): khóa [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) `Accepted`, tách `EPIC-057C` thành 3 slice `Execution` độc lập (`EPIC-057C1`, `C2`, `C3`) đều `Ready`.
- Review độc lập đã phát hiện và sửa ngay 1 bug Blocking (`as_plate_spec()` cắt 9-tuple trong `composite_depth()`) kèm test dịch `+16 px` ở `720p`.
