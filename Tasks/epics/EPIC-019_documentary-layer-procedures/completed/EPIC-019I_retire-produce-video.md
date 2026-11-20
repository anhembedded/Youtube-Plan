# EPIC-019I — Bỏ kỹ năng `produce-video` sau khi tám kỹ năng tầng đã được duyệt

**Status:** ✅ Done (2026-11-20)
**Source:** Owner, chat 2026-11-20: *"Mình có 8 tầng đúng ko, tui muốn mỗi tầng có 1 kỹ năng"* (dịch: có 8 tầng đúng không, tôi muốn mỗi tầng một kỹ năng), *"produce-video sẽ ko còn nữa"* (dịch: `produce-video` sẽ không còn), *"tui sẽ review từ kỹ năng rồi mới qua kỹ năng khác"* (dịch: tôi xem từng kỹ năng, xong mới qua kỹ năng khác).
**Risk:** 🔴 — khoảng 61 file trong kho nhắc tới `produce-video`; hai dự án AMN-8 (`dong-son-short-sword-2026`, VP-001_en và VP-002_vi) còn gọi `examples/amn8-07/segments.py` qua `legacy_segments`; mã bảo vệ `check_docs.py` nhắc đường dẫn `build.py`
**Size:** L — nhiều file, nhưng việc cơ học
**Epic:** [EPIC-019](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-019H](../completed/EPIC-019H_validate-production.md) đã xong và Owner đã duyệt

---

## 1. Context and problem

### 1.1 Context
Owner chốt `produce-video` sẽ không còn ([D-150](../../../../Docs/Decisions/D-150_one-procedure-per-documentary-layer.md)). Thư mục có `SKILL.md`, 13 script, 2 file `references/` và `examples/` (video cũ của AMN-8 và AMN-11). Kiểm 2026-11-20: chỉ `examples/amn8-07/segments.py` còn được dự án gọi; script `storyboard_html.py` dời ở EPIC-019F, `pdf_crop.py` dời ở EPIC-019B.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xóa thư mục làm hỏng đường dẫn đang dùng | Dự án AMN-8, tài liệu BGM, SFX và mã bảo vệ trỏ vào bên trong thư mục | EPIC-019 |
| PRB-2 | Nội dung `produce-video` chưa được kỹ năng tầng nào nhận thì sẽ mất | Quy trình 10 bước chia cho 6 kỹ năng mới | EPIC-019 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn tham chiếu tới `produce-video` trong file hướng dẫn đang dùng | `grep -r produce-video` chỉ còn trong lịch sử (quyết định, epic đã xong) | PRB-1 |
| CR-2 | Mọi bước của `produce-video` có nơi mới | Bảng đối chiếu bước cũ với kỹ năng tầng, mỗi dòng có đích | PRB-2 |
| CR-3 | Không dự án nào hỏng | `check_docs.py` đầy đủ xanh; test tích hợp "mọi dự án dựng được" xanh | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Bảng đối chiếu từng bước và từng script của `produce-video` với nơi mới, ghi vào Notes (trả lời CR-2, PRB-2).
- [ ] 2. Script còn lại dời về nơi mới: nhóm render cũ (`render_lib.py`, `build.py`, `make_srt.py`, `retime_voice.py`, `maps*.py`, `museum_plates.py`, `stack_plate.py`, `scroll_rows.py`, `ruler_overlay.py`, `colour_grid.py`) và `examples/amn8-07` vào một thư mục cũ có tên rõ; đường `legacy_segments` của hai dự án AMN-8 sửa theo; các ví dụ AMN-8-01 đến 05 và AMN-11 xóa nếu không ai gọi (trả lời CR-3, PRB-1).
- [ ] 3. Mọi tham chiếu sống (`CLAUDE.md`, `GEMINI.md`, kỹ năng khác, mẫu, tài liệu vidkit, README của kho âm thanh, `check_docs.py`) trỏ nơi mới; tham chiếu trong quyết định và epic đã xong để nguyên (lịch sử) (trả lời CR-1).
- [ ] 4. Thư mục `.agents/skills/produce-video/` đã xóa; tên bỏ khỏi bảng thuật ngữ và `create-skill`; `check_docs.py` chạy đầy đủ và test tích hợp dự án xanh (trả lời CR-3).
- [ ] 5. **Owner duyệt bảng đối chiếu trước khi xóa thư mục** (xóa là việc khó hoàn tác; trả lời CR-1).

## 4. Approach
Làm theo thứ tự: lập bảng đối chiếu, trình Owner, rồi dời, sửa tham chiếu, chạy kiểm, cuối cùng xóa. Chọn nơi cho phần render cũ khi làm (đề xuất: một thư mục cũ dưới `.agents/`, vì hai dự án AMN-8 còn cần một file của nó). Việc xóa thuộc loại khó hoàn tác: dừng lấy xác nhận của Owner ngay trước khi xóa.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/produce-video/` | xóa |
| thư mục render cũ mới | nhận script và ví dụ còn được gọi |
| ~60 file tham chiếu | sửa đường dẫn hoặc bỏ nhắc |

## 6. Verification
Tiêu chí 1 đến 5: Not done.

## Notes (written when done)
Owner duyệt bảng đối chiếu kèm chỉ đạo: *"ok, ma legacy thì xoá hết đi"* (chat, 2026-11-20; dịch: được, còn legacy thì xóa hết). Vì vậy không tạo thư mục legacy: đã xóa toàn bộ `.agents/skills/produce-video/` (tệp hướng dẫn chính, 11 script render cũ, mọi ví dụ, tài liệu `references/`; Git giữ lịch sử). Phần S2 cũ của reviewer vẫn nằm ở `.agents/skills/review-preproduction/references/legacy-s2-package-audit.md` (chưa xóa, chờ Owner quyết). `storyboard_html.py` đã ở `write-storyboard`, `pdf_crop.py` ở `build-evidence-ledger`. Đã sửa các tham chiếu sống: `CLAUDE.md`, `GEMINI.md`, `create-epic`, các kỹ năng khác, mẫu `editor-brief`, README kho âm thanh và của AMN-8 (mô tả `render_lib.py` thay bằng vidkit), `check_docs.py`, hai storyboard AMN-13, ghi chú AMN-11. Tham chiếu trong quyết định và epic cũ giữ nguyên (lịch sử). Hai dự án AMN-8 `dong-son-short-sword-2026` (VP-001_en, VP-002_vi) bỏ khóa `legacy_segments`; vì thế manifest cũ báo `MANIFEST-STALE`, Owner chọn xóa hai file `build-manifest.json` (hai dự án về trạng thái chưa dựng; `video-check` báo complete). Muốn dựng lại thì phải nghe 6 ghi chú phụ đề rồi `video-make --accept`. Tiêu chí 5 (Owner duyệt trước khi xóa): đã duyệt ở lời trên. Sau đó Owner đồng ý xóa luôn `legacy-s2-package-audit.md` (2026-11-20).
