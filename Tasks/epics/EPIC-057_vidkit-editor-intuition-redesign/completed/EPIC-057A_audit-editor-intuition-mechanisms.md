# EPIC-057A — Kiểm toán toàn bộ cơ chế dựng `vidkit` theo trực giác editor

**Status:** ✅ Done (2026-12-30)
**Task type:** Research
**Reasoning demand:** High — đòi hỏi đối chiếu hành vi thực tế của nhiều module `vidkit` với tư duy của một editor NLE/compositor (DaVinci Resolve, Premiere Pro, After Effects), phân biệt rõ lỗi kỹ thuật với lỗi mô hình user-end.
**Readiness:** Ready — đầu vào đầy đủ, không phụ thuộc quyết định mở.
**Source:** Owner trong chat (2026-12-30): *"có task ra soat là các cơ chế, xem xem có cái nào phải trược giác ko, sai trược giác cảu 1 editor dùng phần mềm?"*
**Risk:** 🟡 — bỏ sót cơ chế phản trực giác sẽ khiến bản thiết kế lại ở `EPIC-057B` chỉ vá triệu chứng.
**Size:** M — đọc có chọn lọc 7 nhóm cơ chế user-facing và lập báo cáo có dẫn chứng mã nguồn.
**Epic:** [README.md](../README.md)
**Gate:** Implement (cải tiến công cụ nội bộ)
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Ngày 2026-12-30, owner phát hiện một sự cố giật hình ở giây 4 khi thoát cảnh hero 2.5D (`depth_stack`). Phân tích ban đầu cho thấy vấn đề không chỉ là lỗi cài đặt lẻ mà là **red flag về triết lý thiết kế user-end**: `depth_stack` parallax reset theo từng clip, `parallax_px` ngầm dịch `-0.5..+0.5` lệch khỏi gốc master, `depth_stack` gắn vào từng clip thay vì shot/master, và `LINT-CAM-CONT` chỉ in `WARNING`. Cần rà soát toàn bộ các cơ chế user-facing còn lại trước khi thiết kế lại.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người dựng (hoặc AI) phải tự bù trừ toán học khi nối chuyển động qua nhiều clip cùng master | Mô hình lấy đơn vị clip/beat làm chủ thể độc lập cho camera và hiệu ứng thay vì một shot liên tục | Tốc độ dựng, lỗi giật khung, độ tin cậy của AI authoring |
| PRB-2 | Một số tham số có ngữ nghĩa mặc định ngược với trực giác của editor NLE | Giá trị mặc định được chọn để tiện công thức nội bộ (ví dụ căn giữa `u - 0.5`) thay vì neo vào trạng thái gốc của ảnh | Chất lượng chuyển cảnh, thời gian debug |
| PRB-3 | Một số lỗi hình ảnh/liên tục nghiêm trọng chỉ phát `WARNING` thay vì chặn build | Phân loại `ERROR`/`WARNING` chưa được chuẩn hóa theo mức độ phá hỏng đầu ra thật | Lọt lỗi sang bản render cuối |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/USAGE.md` | Toàn bộ mục lệnh & hợp đồng `cinematic-fullbleed` / `depth_stack` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/docs/SPEC.md` | Các yêu cầu `VK-nn` liên quan timeline, camera, depth, lint, intent | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/docs/fx/README.md` | Danh sách `FX-nn`, `cinematic-fullbleed`, `comic-*` | Reference | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/fx/impl/cinematic_depth.py` | Toàn bộ file (ngữ nghĩa dịch chuyển & scale) | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | Camera progress, easing, `crop_at`, `depth_offsets`, `letterbox`, `grain` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/project/impl/cinematic_continuity.py` | Kiểm tra liên tục & `continuity_findings` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | Cách xử lý finding `ERROR` vs `WARNING` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/project/impl/lint_rule_set.py` | Danh sách quy tắc lint và severity mặc định | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/intent/` | Cách `intent` mở rộng shot/beat/camera/transition | Reference | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/comic/` | Cách `comic-panel`, `comic-motion`, `comic-bubble` tính đồng hồ thời gian | Reference | Working tree 2026-12-30 |

### 1.4 Scope
- **In-scope:** Rà soát chỉ đọc (read-only audit) và xuất báo cáo `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` bao quát 7 nhóm cơ chế: (1) Timeline / Clip vs Continuous Shot, (2) Camera / Zoom / Focal / Pan / Easing, (3) `depth_stack` / 2.5D Parallax / Scale / Blur, (4) Keyframe & Animation Clock (`keys`, `enter`, `exit`, `fade`), (5) Transitions / Joins / Hold frames / Audio overlap, (6) Lint Severity (`ERROR` vs `WARNING`), (7) `intent` & `comic` authoring.
- **Out-of-scope:** Chỉnh sửa mã nguồn trong `tools/vidkit/`, viết quyết định thiết kế `D-nnn` (`EPIC-057B`), hoặc sửa timeline của các video đang sản xuất.
- **Invariants to preserve:** Mọi nhận định phải dẫn chứng đường dẫn file + dòng/hàm thật trong repo; phân biệt rõ Fact (hành vi đã đọc) và Assumption/Opinion (kỳ vọng editor NLE).

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Độ bao phủ nhóm cơ chế | Đủ 7/7 nhóm cơ chế user-facing có mục rà soát và dẫn chứng file/symbol | PRB-1, PRB-2 |
| CR-2 | Khả năng hành động của từng `RF-nn` | 100% red flag ghi đủ: cơ chế, kỳ vọng editor NLE, hành vi thực tế của `vidkit`, ví dụ gây lỗi, mức nghiêm trọng (`High`/`Medium`/`Low`), đề xuất hướng sửa user-end | PRB-1, PRB-2, PRB-3 |

## 3. Acceptance criteria
- [x] 1. Tạo `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` có bảng tổng hợp tất cả `RF-nn` phát hiện được across 7 nhóm cơ chế (bao gồm cả cụm `depth_stack` + `LINT-CAM-CONT` đã thấy ngày 2026-12-30) (`PRB-1`, `PRB-2`, `CR-1`).
- [x] 2. Mỗi `RF-nn` trích dẫn chính xác file, hàm/khóa cấu hình thật trong `tools/vidkit/` và nêu rõ kịch bản làm người dùng/editor bị bất ngờ hoặc tạo lỗi hình ảnh (`PRB-2`, `CR-2`).
- [x] 3. Có một mục riêng phân loại lại danh sách mã lint hiện có thành nhóm nên là `ERROR` (chặn build) vs nên giữ `WARNING` (gợi ý) (`PRB-3`, `CR-2`).
- [x] 4. Có đề xuất ngắn gọn 2–3 hướng tái thiết kế triết lý cho `EPIC-057B` xử lý (không chốt thay owner) (`PRB-1`, `CR-1`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Kiểm toán có cấu trúc theo 7 lăng kính NLE (mental model của DaVinci Resolve / Premiere / After Effects), bắt đầu từ `timeline`/`camera`/`depth_stack`, rồi quét `keys`/transitions/lint/`intent`/`comic`.
- **Rationale:** Đảm bảo không chỉ nhìn lại lỗi `depth_stack` mà bắt được các lỗi cùng họ (reset đồng hồ theo clip, ngữ nghĩa mặc định ẩn, cảnh báo im lặng).
- **Decision / authority reference:** Yêu cầu trực tiếp của owner (2026-12-30).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `cinematic_depth.py`, `cinematic_fullbleed.py`, `cinematic_continuity.py` | Ghi nhận lại chính xác các `RF-nn` của camera/depth hiện trạng (đối chiếu cả HEAD và working-tree patch) | Nhóm 1–3 hoàn chỉnh |
| 2 | `vidkit/project/impl/lint_rule_set.py`, `video_build_cli.py`, `vidkit/qa/` | Quét toàn bộ mã `LINT-*` và phân loại mức chặn lỗi | Bảng phân loại `ERROR`/`WARNING` |
| 3 | `vidkit/fx/`, `vidkit/scene/`, `vidkit/intent/`, `vidkit/comic/` | Kiểm tra đồng hồ `t` / `u`, `keys`, `fade`, `join`, default anchor/origin/units | Nhóm 4, 5, 7 hoàn chỉnh |
| 4 | `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Tổng hợp bảng `RF-nn`, xếp hạng theo tác động user-end, nêu hướng cho `EPIC-057B` | Báo cáo hoàn chỉnh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát hiện bug nghiêm trọng đang chặn sản xuất ngoài phạm vi audit, ghi vào `RF-nn` với nhãn `Critical` và báo owner thay vì tự sửa mã nguồn trong task này.
- **Stop conditions:** Không tìm thấy file trong mục `1.3` hoặc phạm vi mở rộng vượt quá `tools/vidkit/`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Tạo mới báo cáo kiểm toán `RF-nn` và phân loại severity lint |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra cấu trúc `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` có đủ 7 nhóm và bảng `RF-nn` | Đủ 7/7 nhóm cơ chế | [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md) (2026-12-30) | Pass (25 `RF-01..RF-25`, đủ 7/7 nhóm) |
| 2 | Đối chiếu ngẫu nhiên dẫn chứng file/symbol trong báo cáo với mã nguồn thật | 100% đường dẫn và symbol tồn tại | Đã đọc trực tiếp toàn bộ 20+ file nguồn dẫn chiếu | Pass |
| 3 | Kiểm tra mục phân loại `ERROR` vs `WARNING` của các mã `LINT-*` | Có đủ bảng phân loại và lý do | Mục §3 của `Editor-Intuition-Audit.md` (14 dòng) | Pass |
| 4 | Kiểm tra mục bàn giao cho `EPIC-057B` | Có 2–3 phương án rõ ưu/nhược điểm | Mục §4 (`OPT-A`, `OPT-B`, `OPT-C`) | Pass |

- **Independent review:** Completed (2026-12-30, fresh read-only context `8bc57dea-ae7d-4c4e-9429-bb22fd7e2b9f`; independent in context, not in model family) on [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md). Verdict: `PASS WITH FIXES` (`0` Blocking, `4` Needs fixing đã sửa hết: `LINT-BANDING`, `LINT-COMIC-SPLIT-ATTENTION`, bổ sung 5 mã lint còn thiếu vào §3, sửa mô tả crash `AttributeError` của `RF-21`; đã sửa 5 offset số dòng và ghi thêm `depth_prep.py` + `crop_at()`).

## Notes (written when done)
- **2026-12-30** — Hoàn tất kiểm toán 7 nhóm cơ chế dựng `vidkit` tại [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md): **25 red flags** (`4` Critical, `6` High, `12` Medium, `3` Low).
- Phát hiện thêm **3 lỗi ngoài `depth_stack`**: (1) `easing` âm thầm thay đổi hành vi giữ khung cuối khi dissolve (`RF-04`, chỉ `"linear"` mới giữ khung); (2) `MaskSubjectRule` và `LookDriftRule` truyền sai thứ tự đối số cho `Finding(...)` khiến `"error"`/`"warning"` rơi vào `message` và số giây rơi vào `severity` (`RF-21`); (3) bỏ trống `transition` ở clip `k >= 1` không phải hard cut mà ngầm chèn transition mặc định của pack (`RF-17`).
- Sẵn sàng chuyển sang `EPIC-057B` (`Design`) để chọn giữa `OPT-A`, `OPT-B`, `OPT-C`.
