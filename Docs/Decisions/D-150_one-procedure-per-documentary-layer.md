# D-150 — Mỗi tầng của hệ thống phim tài liệu có một kỹ năng riêng; bỏ `produce-video`

**Scope:** `.agents/skills/` (quy trình làm video); [EPIC-019](../../Tasks/epics/EPIC-019_documentary-layer-procedures/README.md)
**Date:** 2026-11-20
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-20: *"tui muốn mỗi tầng có 1 kỹ năng"* và *"produce-video sẽ ko còn nữa"*, rồi *"OK, làm theo đề xuất"* (dịch: tôi muốn mỗi tầng một kỹ năng; `produce-video` sẽ không còn; được, làm theo đề xuất).
**Supersedes / superseded by (optional):** Thay vai trò điều phối của `produce-video` (chia theo [D-141](D-141_three-process-8-layer-documentary-system.md) và [D-127](D-127_harmonize-video-production-process-rules.md))

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |

## 1. Context
- ✅ Kiểm 2026-11-20: `produce-video` có `SKILL.md` 116 dòng, 13 script, 2 file `references/`, `examples/`; khoảng 61 file nhắc tới nó. Hai kỹ năng đã đúng một tầng: `write-storyboard` (tầng 6) và `documentary-script-review` (tầng 7).
- ✅ Hai dự án AMN-8 (`dong-son-short-sword-2026`, VP-001_en và VP-002_vi) còn gọi `examples/amn8-07/segments.py` qua `legacy_segments`.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ `produce-video` làm kỹ năng điều phối, thêm 6 kỹ năng tầng | Ít sửa | Hai nơi giữ một quy trình |
| B. Tám kỹ năng tầng, bỏ `produce-video` | Mỗi tầng một chủ; không trùng | Phải dời script và sửa khoảng 61 tham chiếu |

## 3. Decision
🟢 Phương án B. Mỗi tầng một kỹ năng (tầng 1 `set-editorial-direction`, 2 `build-evidence-ledger`, 3 `design-director-blueprint`, 4 `architect-story`, 5 `write-script`, 6 `write-storyboard`, 7 `documentary-script-review`, 8 `validate-production`). Owner xem từng kỹ năng, duyệt rồi mới làm kỹ năng kế tiếp. 🤖 Phần mã render cũ và ví dụ còn được dự án gọi giữ lại ở một thư mục cũ; ví dụ không ai gọi thì xóa; chọn chi tiết ở EPIC-019I và Owner duyệt bảng đối chiếu trước khi xóa.

## 4. Consequences
- 9 task con ở EPIC-019; `produce-video` xóa ở EPIC-019I.
- Tên kỹ năng tầng 3 và tầng 7 có thể đổi khi duyệt.
- Ảnh hưởng (mã): D-141, D-127, D-083.
