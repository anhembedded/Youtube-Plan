# D-145 — Duyệt PRO-006: ba cải tiến vidkit cho phim tài liệu chiến tranh dài (bản đồ nền tối, clip nhỏ ở góc khung, gạch chân và làm nổi bật tài liệu) cộng chớp sáng nhịp pháo tùy chọn

**Scope:** [PRO-006](../../Tasks/proposal/PRO-006.md); [EPIC-018](../../Tasks/epics/EPIC-018_war-documentary-vidkit-effects/README.md); ngách [AMN-13](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md)
**Date:** 2026-11-19
**Status:** Accepted
**Decided by:** The owner: *"duyệt"*, chọn "PRO-006" trong câu hỏi nêu rõ nội dung (chat, 2026-11-19); trước đó owner yêu cầu mở epic cho PRO-006 (*"tạo epic cho PRO-006.md"*). Dịch: duyệt đề xuất PRO-006 và mở epic để làm.
**Supersedes / superseded by (optional):** Bổ sung cho [D-112](D-112_amn13-approve-pro004-identity-many-sources.md): thêm một biến thể bản đồ nền tối cạnh kiểu nhãn bảo tàng giấy, không thay kiểu cũ.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |
| ❓ Open | câu hỏi còn mở |

## 1. Context
- ✅ Khi duyệt storyboard `gulf-of-tonkin-1964` (2026-11-19), owner chấm "cần sửa" S01 (bản đồ nhàm), S07 và S23 (radar nhỏ ở góc), S08 và S31 (gạch chân và làm nổi bật chữ); S24 cần chớp sáng nhịp pháo (`06_VISUAL_STORYBOARD.md` §4.6 và §4.7).
- ✅ vidkit chưa có các hiệu ứng đó ([`USAGE.md`](../../tools/vidkit/docs/USAGE.md)); [PRO-005](../../Tasks/proposal/PRO-005.md) loại trừ hiệu ứng mới, nên cần đề xuất riêng.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ như hiện nay | Không tốn công vidkit | Năm shot owner đã chấm sửa không dựng được như muốn |
| **B. Làm theo PRO-006 (khuyến nghị)** | Đủ cho các shot đã chấm | Công vidkit theo quy tắc của kit (SPEC, test bốn cấp, review độc lập) |

## 3. Decision
Chọn **Phương án B** (🟢 Owner decision):
1. Làm ba cải tiến của PRO-006 và mục chớp sáng nhịp pháo tùy chọn, theo [EPIC-018](../../Tasks/epics/EPIC-018_war-documentary-vidkit-effects/README.md).
2. 🤖 Assistant decision: bản đồ nền tối là biến thể thêm vào, không thay kiểu giấy của AMN-8 và các video cũ; khi dự án không khai khóa mới thì ra đúng ảnh vàng hiện có. Owner chưa nói gì về việc dùng cho cả hai ngách; mặc định làm cho AMN-13 trước.
3. Khuyến nghị của PRO-006, được duyệt: mục gạch chân thử bằng FX-05 và FX-16 trên S08 trước, chỉ viết mã mới nếu chưa đủ. ❓ Open: [EPIC-018C](../../Tasks/epics/EPIC-018_war-documentary-vidkit-effects/incomplete/EPIC-018C_document-highlight-and-underline.md) hiện viết thẳng hiệu ứng mới (FX-24) và chưa ghi bước thử này; cần sửa cho khớp.

## 4. Consequences
- S01, S07, S23, S08, S31 và S24 trong storyboard chờ EPIC-018 trước khi dựng `scenes.json`; storyboard ghi sẵn thông số.
