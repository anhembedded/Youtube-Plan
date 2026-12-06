# Handover — EPIC-039 closed (2026-12-03)

EPIC-039 (vidkit: per-scene cache, scene syntax, infrastructure) is done: tasks A to I are in `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/`.

- The scene cache stays **off by default**. It carries the class-code digest in its salt; an unreadable or mismatching segment is deleted; `prune` runs even when the encoder stops early; `--scene-cache-gb` must be above 0.
- Measured targets not reached: editing one of five scenes costs 76% of a whole build (example target under 30%); OpenCV warp saves 13% of a whole final build (target 26%, owner accepted, D-210).
- Real new-voice rebuild (F AC3): a 2 s longer scene 1 redrew only SC-1; one earlier try that redrew all five scenes (map dataset not yet local) was not reproduced.
- Open review items (not blocking): see `review-D-H.md` section 6: N10 (single-run noise of the H baseline), M8 (repeated phrase always matches the first occurrence) and M9 (OpenCV border pixels are semi-transparent for fractional shifts).
- Environment: optional OpenCV lives in `/tmp/epic39-python` (`PYTHONPATH`); use `TMPDIR=/dev/shm` for tests. Two `test_motion_wiring` tests need OpenCV.
- Delivery: this session pushed to branch `claude/vibrant-cannon-57e6j4`, not `main`; no pull request was opened.


---
# Handover — EPIC-042 / Pilot 01 (2026-12-05)

Owner yêu cầu hoàn thành Pilot 01 rồi trình Human Gate, sau đó yêu cầu push và bàn giao AI khác. Owner đã duyệt art direction và cho phép tiếp tục, không hỏi lại. Worktree `C:/Users/hoang/.codex/worktrees/amn15/Youtube-Plan`, branch `codex/amn15-pilot01`; không PR, không merge trước khi video hoàn tất hoặc Owner yêu cầu (D-173).

Đọc [EPIC-042E Resume](../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md#resume), [EPIC-042F](../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md) và [gói preview](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md). E còn mở; F Draft. Khung giấy TPL-05 có geometry guard nhưng test screenshot độc lập còn thiếu; TPL-06/08 chữ đã tăng và PL dim 0.96. `integration-next/acting.mp4` lặp không báo; `acting-single-exchange.mp4` chỉ 10.42s, không phải PL đầy đủ. Sprite chọn theo speaker/listener, eye-line và cảm xúc. Tập 8 phần, đồng bộ 04/05/06, master, timeline, QC, phone và Studio còn chưa làm. ENV-3 thiếu raqm; manifest VP-026 báo AU-2 cũ. Không gen artwork, không thêm framework; dùng asset và audio hiện có.

**Prompt tiếp tục:** “Tiếp tục EPIC-042 theo `.agents/HANDOVER.md` và Resume E. Hoàn thiện kiểm/sửa text fit TPL-05 và diễn xuất PL theo review Owner, hoàn thiện DoR F và tích hợp Pilot 01 đủ 8 phần cùng booklet và Passive Listening bằng asset/audio hiện có. Dựng và tự kiểm bản thật, xử lý lỗi trong phạm vi, trình Human Gate khi đủ bằng chứng; không hỏi lại quyết định đã duyệt. Cập nhật Resume, board, commit/push worktree AMN-15.”
