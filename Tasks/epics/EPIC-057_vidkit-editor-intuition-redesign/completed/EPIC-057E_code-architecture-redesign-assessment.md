# EPIC-057E — Đánh giá thiết kế lại mã nguồn (không chấp vá) sau `EPIC-057D`

**Status:** 🔵 Planned
**Task type:** Review
**Reasoning demand:** High — nhìn toàn cục cấu trúc `cinematic`, `timeline`, `fx`, `comic`, `qa` sau `C1–C3` để kết luận dứt khoát phần nào giữ nguyên, phần nào cần tái thiết kế sạch từ gốc (không chấp vá).
**Readiness:** Draft — chạy sau khi `EPIC-057D` hoàn tất.
**Source:** Owner trong chat (2026-12-30): *"thêm 1 task nữa là sau khi sau D, tì đánh giá xem có cần design lại code ko, ko chấp vá"*
**Risk:** 🟡 — bỏ qua bước đánh giá kiến trúc dễ để tích tụ mã chấp vá sau nhiều đợt sửa mặc định.
**Size:** S — một biên bản đánh giá kiến trúc rõ ràng (`Keep` / `Clean Redesign` + đề xuất epic/task kế tiếp nếu cần).
**Epic:** [README.md](../README.md)
**Gate:** Validate
**Depends on:** [EPIC-057D](EPIC-057D_redesign-pattern-review.md)

---

## 1. Context and problem
### 1.1 Context
Sau khi hoàn thành toàn bộ sửa đổi `C1`, `C2`, `C3` và review độc lập `D`, cần một bước đánh giá độc lập xem **mã nguồn có đang mang cấu trúc chấp vá** (nhiều cờ, hàm quá dài, 2 hệ camera/đơn vị, tuple 7 vs 9 phần tử, hoặc `cinematic_fullbleed.py` vượt `400` dòng) cần thiết kế lại sạch từ gốc hay không.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các bản sửa nối tiếp (`EPIC-054..057`) có thể tạo mã phức tạp/chấp vá làm tăng chi phí bảo trì | Tích tụ tương thích ngược và hàm dài | Toàn bộ `tools/vidkit/` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-057/Pattern-Review.md` | Biên bản review `EPIC-057D` | Authoritative | Tạo bởi `EPIC-057D` |
| `tools/vidkit/vidkit/{fx,timeline,comic,qa,project}/` | Các file đã chạm trong `EPIC-057C1..C3` | Authoritative | Sau `EPIC-057C3` |

### 1.4 Scope
- **In-scope:** Đánh giá độ sạch kiến trúc, độ dài file/hàm, độ trùng lặp công thức, tính dễ mở rộng (`Keep` vs `Clean Redesign`); xuất `Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md`.
- **Out-of-scope:** Không tự refactor lớn trong task này (chỉ đề xuất thiết kế rõ để owner quyết định mở epic refactor mới).
- **Invariants to preserve:** Ngữ cảnh đánh giá độc lập, kết luận dựa trên bằng chứng đo thực (số dòng, độ phức tạp, coupling).

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận dứt khoát không né tránh | Mỗi module trọng yếu có phán quyết `Clean` / `Minor cleanup` / `Redesign needed` kèm lý do và bằng chứng | `PRB-1` |

## 3. Acceptance criteria
- [ ] 1. Tạo `Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md` đánh giá các file đã chạm (`cinematic_depth.py`, `cinematic_fullbleed.py`, `cinematic_continuity.py`, `cinematic_factory.py`, `scene_edit_compiler.py`, `master_frame_motion.py`, `qa/impl/*`) (`PRB-1`, `CR-1`).
- [ ] 2. Chỉ rõ mọi điểm chấp vá còn sót lại (ví dụ tuple 7/9 phần tử, `cinematic_fullbleed.py > 400` dòng, `draw > 40` dòng, 2 ngôn ngữ camera) và đề xuất phương án tái thiết kế sạch nếu có (`PRB-1`, `CR-1`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** Kiểm tra tĩnh + đọc kiến trúc toàn cục sau `EPIC-057D`.
- **Rationale:** Đảm bảo không mang nợ kỹ thuật sau khi đổi triết lý `OPT-B`.
- **Decision / authority reference:** Yêu cầu trực tiếp của owner (2026-12-30).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/` | Đo số dòng, coupling, điểm trùng lặp | Số liệu thực tế |
| 2 | `Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md` | Ghi kết luận `Clean`/`Redesign needed` và lộ trình đề xuất | Biên bản hoàn chỉnh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Chưa có kết quả `EPIC-057D`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md` | Biên bản đánh giá tái thiết kế code |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra báo cáo đủ bảng đánh giá 7 file/nhóm chính | Đầy đủ | Not done | Not done |
| 2 | Kiểm tra mỗi phán quyết có số liệu/bằng chứng mã nguồn thật | Rõ ràng | Not done | Not done |

- **Independent review:** Chính task này là đánh giá kiến trúc độc lập sau `EPIC-057D`.

## Notes (written when done)
Chưa thực hiện.
