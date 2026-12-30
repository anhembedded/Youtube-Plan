# EPIC-057 — Rà soát và thiết kế lại triết lý dựng phim của `vidkit` theo trực giác editor

- **Status:** ✅ Done (2026-12-30) — `D-251` `OPT-B` + redesign sạch `EPIC-057E`, Round 2 review **`PASS WITH MINOR`** (`0` Blocking / `0` Needs fixing)
- **Origin:** Owner trong chat (2026-12-30): *"đây là red flag, tui muốn bnaj tạo epic, có task ra soat là các cơ chế, xem xem có cái nào phải trược giác ko, sai trược giác cảu 1 editor dùng phần mềm? sau đó lên plan design lại triết lý, sau đó lập task fix"*
- **North star:** [tools/vidkit/docs/SPEC.md](../../../tools/vidkit/docs/SPEC.md) · [tools/vidkit/docs/USAGE.md](../../../tools/vidkit/docs/USAGE.md)
- **Phases:** Charter: skipped — phạm vi và thứ tự bước do owner chốt trực tiếp ngày 2026-12-30 · Discover: written — [Editor-Intuition-Audit.md](../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md) (`EPIC-057A`) · De-risk: skipped — toàn bộ thay đổi nằm trong `tools/vidkit/` và có thể đảo ngược bằng git · Decisions: pending (`EPIC-057B`)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions (optional):** [D-251 — Thiết kế lại triết lý user-end `vidkit` (`OPT-B`)](../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) (`Accepted`, 2026-12-30)
- **Dependencies:** Liên quan bản vá working-tree chưa commit (`parallax_from`/`parallax_to`, `LINT-CAM-CONT = error`) trên `tools/vidkit/` — giữ làm tham chiếu cho `EPIC-057A` và quyết định gộp/thay tại `EPIC-057B`/`057C`.

---

## 1. Decisions already made
1. Khởi tạo epic rà soát triết lý **user-end (trực giác người dựng phim)** trước khi mở rộng thêm bản vá cục bộ (owner, 2026-12-30).
2. Thứ tự bắt buộc: **Rà soát cơ chế (`Research`) → Thiết kế lại triết lý & chốt hợp đồng (`Design`) → Sửa cài đặt (`Execution`) → Rà soát độc lập & mẫu thiết kế (`Review`)**.

## 2. Goals — measurable
| Metric | Today (measured 2026-12-30) | When the epic is done |
| :--- | :-: | :-: |
| Số cơ chế dựng của `vidkit` được kiểm toán theo trực giác editor NLE | 0 (mới phát hiện cục bộ 1 red flag: `depth_stack` + `LINT-CAM-CONT`) | 100% nhóm cơ chế chính (`timeline`, `camera`, `depth_stack`, `keys/easing`, `join/transition`, `lint`, `intent/comic`) có mục đánh giá và xếp hạng `RF-nn` |
| Số red flag mức **High** còn để cảnh báo im lặng (`WARNING`) thay vì chặn build (`ERROR`) | `>= 1` (`LINT-CAM-CONT` trên HEAD hiện tại) | `0` (mọi lỗi phá vỡ liên tục hình/chuyển động mức High đều chặn build rõ ràng kèm hướng sửa) |
| Mô hình continuous shot / parallax xuyên clip | Phải tự chia `zoom/focal/parallax` tay cho từng clip cùng master | Thiết kế mới được owner duyệt (`D-nnn`), cài đặt và kiểm chứng bằng contact sheet `>= 3 fps` trên tài sản thật |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-057A](completed/EPIC-057A_audit-editor-intuition-mechanisms.md) | Kiểm toán toàn bộ cơ chế dựng `vidkit` theo trực giác editor, lập bảng `RF-nn` (`Research` · Reasoning: `High`) | None | 🟡 | ✅ Done (2026-12-30) |
| [EPIC-057B](completed/EPIC-057B_redesign-editor-philosophy-and-spec.md) | Đề xuất phương án và chốt thiết kế lại triết lý user-end (`D-251` `OPT-B`, `Design` · Reasoning: `High`) | EPIC-057A | 🔴 | ✅ Done (2026-12-30) |
| [EPIC-057C1](completed/EPIC-057C1_foundation-lint-bugs-and-camera-hold.md) | Nền an toàn: bug `Finding`, hold-frame, kiểm `scale`, bỏ clamp ngầm (`LINT-CLAMP`), severity (`Execution` · Reasoning: `Medium`) | EPIC-057B | 🟡 | ✅ Done (2026-12-30) |
| [EPIC-057C2](completed/EPIC-057C2_origin-parallax-and-default-cut.md) | Đổi mặc định mới: `parallax_px` neo `0` & bỏ trống `transition` = hard cut (`Execution` · Reasoning: `Medium`) | EPIC-057C1 | 🔴 | ✅ Done (2026-12-30) |
| [EPIC-057C3](completed/EPIC-057C3_continuous-shot-and-comic-phase.md) | Continuous visual shot xuyên beat thoại & pha liên tục `comic` (`Execution` · Reasoning: `High`) | EPIC-057C2 | 🔴 | ✅ Done (2026-12-30) |
| [EPIC-057D](completed/EPIC-057D_redesign-pattern-review.md) | Rà soát độc lập 2 vòng ([Pattern-Review.md](../../../Docs/Evidence/EPIC-057/Pattern-Review.md)) | EPIC-057C3 | 🟡 | ✅ Done (`PASS WITH MINOR`) |
| [EPIC-057E](completed/EPIC-057E_code-architecture-redesign-assessment.md) | Đánh giá & thực hiện tái thiết kế sạch 4 file lõi ([Architecture-Redesign-Assessment.md](../../../Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md)) | EPIC-057D | 🟡 | ✅ Done (2026-12-30) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Audit (`EPIC-057A`) | Bảng kiểm toán đầy đủ các cơ chế user-facing của `vidkit`, phân loại `RF-nn` có dẫn chứng mã nguồn/tài liệu thật | `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` được tạo và liên kết đủ bằng chứng |
| Redesign (`EPIC-057B`) | Phương án thiết kế lại triết lý dựng phim, bảng so sánh phương án, chính sách `ERROR`/`WARNING` và tách các task `Execution` cụ thể được owner duyệt | `Docs/Decisions/D-nnn_*.md` được duyệt; `EPIC-057C` (hoặc các slice con) đủ DoR-1..7 |
| Implementation (`EPIC-057C`) | Cài đặt sạch, có test hồi quy cho từng `RF-nn` đã chốt, cập nhật `USAGE.md` và hướng dẫn vận hành | Test unit/module/architecture xanh + contact sheet `>= 3 fps` trên tài sản thật |
| Final Review (`EPIC-057D`) | Không còn lỗi blocking sau rà soát độc lập cả code lẫn hình ảnh | Báo cáo review lưu tại `Docs/Evidence/EPIC-057/Pattern-Review.md` |

## 5. Out of scope
- Không thêm gói thư viện bên thứ ba mới hoặc đổi engine render (`ffmpeg`/Pillow/Remotion).
- Không sửa nội dung kịch bản, ảnh, voice hay timeline của các video đang sản xuất ở ngách khác (nếu thay đổi schema, phần di chuyển video cụ thể sẽ là task riêng).
- Không thay đổi kiến trúc phân tầng `core`/`scene`/`fx`/`project` ngoài phạm vi cần thiết để phục vụ triết lý user-end mới.

## Notes (newest first)
- **2026-12-30** — Hoàn tất redesign sạch 5 bước (`DepthPlate`, tách `cinematic_fullbleed.py` thành 3 file, `continuity_lint_findings()`, canonical shot grouping + `comic` phase test pixel), pass `47/47` test + `13/13` doctest; Round 2 re-review **`PASS WITH MINOR`** (`0` Blocking, `0` Needs fixing). Đóng **`EPIC-057`**.
- **2026-12-30** — Hoàn tất cài đặt `C1–C3` (`47/47` test xanh), chạy review độc lập `EPIC-057D` (`Refactor`: [Pattern-Review.md](../../../Docs/Evidence/EPIC-057/Pattern-Review.md)) và đánh giá kiến trúc `EPIC-057E` (`Redesign needed` cho 4 file lõi: [Architecture-Redesign-Assessment.md](../../../Docs/Evidence/EPIC-057/Architecture-Redesign-Assessment.md)). Đã sửa ngay `B2` (doctest `cinematic_depth.py`) và `M1`.
- **2026-12-30** — Owner duyệt **`OPT-B`** tại [D-251](../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md); đóng `EPIC-057B`, tách `EPIC-057C` (đã chuyển vào `cancelled/`) thành 3 slice `Ready`: `EPIC-057C1`, `C2`, `C3`.
- **2026-12-30** — Hoàn tất bản nháp `D-251` tại `EPIC-057B` (kiến nghị `OPT-C`: 2 đợt `C1` nền an toàn + `C2` continuous shot & origin-anchored); chờ owner duyệt trước khi chốt DoR cho `C1`/`C2`.
- **2026-12-30** — Hoàn tất `EPIC-057A` ([Editor-Intuition-Audit.md](../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md)): 25 `RF-nn` (`4` Critical, `6` High, `12` Medium, `3` Low), phát hiện thêm bug đối số `Finding` ở `MaskSubjectRule`/`LookDriftRule` (`RF-21`), `easing` hold-frame (`RF-04`) và `transition` mặc định (`RF-17`). Mở `EPIC-057B` (`Ready`).
- **2026-12-30** — Khởi tạo `EPIC-057` sau sự cố giật giây 4 khi thoát hero 2.5D (`depth_stack` reset mỗi clip, `parallax_px` ngầm lệch `-0.5..+0.5`, `LINT-CAM-CONT` chỉ cảnh báo) và phản hồi red flag từ owner.
