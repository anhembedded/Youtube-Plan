# EPIC-051 — Tự động hóa Kiểm định Hậu kiểm `EP-06` (`BP-08`, `--draft-fps 1`, `safezone`) và Giảm Thao tác Chủ kênh

- **Status:** 🟡 In progress (`1/5`: `EPIC-051D` xong; `EPIC-051A` đang chờ rà soát độc lập vòng 2)
- **Origin:** Chỉ đạo của Owner sau nghiệm thu `EP-06` ngày `2026-12-16` (*"còn lại thì pull, sau đó lập epic cho tui, sau đó push và merge"*) và [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
- **North star:** [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md), [D-233](../../../Docs/Decisions/D-233_audience-first-packaging-system-standard.md) và [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) (`O2, O3, AC3, AC5, C3, C5`)
- **Phases:** `Charter: skipped — phạm vi đã khóa tại D-234 và Clarify (O2, O3, C3) · Discover: skipped — chứng cứ lấy trực tiếp từ lỗi và quyết định thực tế của EP-06 (VD-01..VD-15) · De-risk: skipped — khóa thiết kế vidkit riêng tại EPIC-051A trước khi lập trình · Tracking: TRACKING.md`
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions (optional):** [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
- **Dependencies:** [D-056](../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md), [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), [D-173](../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md), [D-233](../../../Docs/Decisions/D-233_audience-first-packaging-system-standard.md)

---

## 1. Decisions already made
1. [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md): Giữ quy trình Owner dùng Prompt chuẩn + ảnh tham chiếu `VA-*` sinh ảnh Thumbnail/Cover AI có hậu kiểm 5 điểm (thay vì ép ghép chữ Pillow mặc định), và mở `EPIC-051` để tự động hóa kiểm định `vidkit` + giảm thao tác hậu kỳ.
2. [D-233](../../../Docs/Decisions/D-233_audience-first-packaging-system-standard.md): Chuẩn Audience-First Packaging áp dụng từ Tầng 1 đến đọc số liệu sau đăng.
3. [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): Mọi thay đổi kiến trúc/mã trong `tools/vidkit/` qua vòng thiết kế trước và rà soát độc lập ở `EPIC-051E`.

## 2. Goals — measurable
| Metric | Today (measured 2026-12-16) | When the epic is done |
| :--- | :-: | :-: |
| Lỗi `BP-08` bắt cơ học trước khi render final (`VA-nn` dwell Short `> 7 s`, `MO-13` double-crop, chữ dính `zoompan`, `VF-*` sót, `zoom-in > 45%`, sàn `BGM 8–15 dB`) | `0` trong `vidkit lint` (mới là chữ trong quy định) | `100%` cảnh báo tự động trong `video-build --lint-only` / `review-video` kèm test đơn vị đạt |
| Thời gian render kiểm khung/chữ bản dài (`1080p`) trước `--quality final` | Chỉ có `480p @ 10 fps` mờ hoặc `1080p @ 30 fps` (~15–30 phút) | Cờ `--draft-fps 1` (`1080p @ 1 fps`, tốc độ dựng nhanh hơn `>= 10x`) + ảnh lưới `safezone` gỡ lỗi |
| Bàn giao worktree (`D-173`) & kiểm kích thước ảnh bìa trong `prepublish.py` | Báo lỗi `UnboundLocalError` khi truyền `--cut` thủ công (vừa vá nóng); chưa kiểm phân giải ảnh bìa (`>= 720p/1080p`) | `prepublish.py` kiểm `PP-18` (phân giải ảnh bìa), tự tìm manifest/worktree sạch và có quy trình đóng tập 1 bước |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-051A](incomplete/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md) | Thiết kế kiến trúc cho `vidkit` lint `BP-08`, `--draft-fps 1` (`1080p`) và lưới `safezone` (`Design` · Reasoning: `High`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-051D](completed/EPIC-051D_streamline-handoff-prepublish-and-video-close.md) | Tinh gọn cập nhật hồ sơ hậu `HG-2`, thêm kiểm phân giải bìa `PP-18` & quy trình 1 bước đóng tập (`Execution` · Reasoning: `Low`) | None | 🟢 | ✅ Done (2026-12-16) |
| [EPIC-051B](incomplete/EPIC-051B_implement-vidkit-bp08-lint-rules.md) | Cài đặt các rule lint `BP-08` trong `tools/vidkit/` kèm unit test (`Execution` · Reasoning: `Medium`) | `EPIC-051A` | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-051C](incomplete/EPIC-051C_implement-draft-fps-1-and-safezone-overlay.md) | Cài đặt cờ `--draft-fps 1` (`1080p`) và chế độ lưới kiểm `safezone` trong `tools/vidkit/` (`Execution` · Reasoning: `Medium`) | `EPIC-051A` | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-051E](incomplete/EPIC-051E_independent-review-vidkit-and-handoff.md) | Rà soát độc lập code `tools/vidkit/`, `prepublish.py` và chạy thử hồi quy (`Review` · Reasoning: `High`) | `EPIC-051B`, `EPIC-051C`, `EPIC-051D` | 🟢 | 🔵 Planned (`Draft`) |

**Quy tắc rà soát (Owner, 2026-12-16):** *mỗi* task con có một rà soát độc lập riêng (tác nhân ngữ cảnh mới, không đọc lập luận của người viết) trước khi đóng; `EPIC-051E` là rà soát tổng thể cuối cùng của cả epic, không thay cho rà soát từng task.

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Design (`EPIC-051A`) | Chốt hợp đồng giao diện & test cho lint `BP-08`, `--draft-fps 1` và `safezone` trong `tools/vidkit/docs/` | Tài liệu thiết kế được Owner duyệt khi nâng `B/C` sang `Ready` |
| Execution & Review (`EPIC-051B..E`) | Bộ test `tools/vidkit/run_tests.py`, `prepublish.py` `PP-1..18` và `check_docs.py` đều đạt; rà soát độc lập `0` lỗi mở | Kết quả test chạy sau lần sửa cuối, bản ghi rà soát `EPIC-051E` và xác nhận Owner |

## 5. Out of scope
- Không đổi quy trình sinh ảnh Thumbnail/Cover AI đã chốt ngay ở [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md).
- Không sửa hàng loạt hay dựng lại các tập đã phát hành/đã khóa trước `EP-06` (`Migration Policy`).
- Không trùng lặp công việc rút gọn cổng duyệt của [EPIC-050](../EPIC-050_video-process-fewer-approvals/README.md) (`PRO-023`).

## Notes (newest first)
- **2026-12-16** — Khởi tạo `EPIC-051` từ đánh giá hậu kiểm `EP-06` và [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md).
