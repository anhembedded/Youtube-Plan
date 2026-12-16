# D-236 — `vidkit`: số tiến trình dựng mặc định tính theo nhân thật và RAM trống, bỏ mức cố định 4

**Scope:** `tools/vidkit/` ([EPIC-052C](../../Tasks/epics/EPIC-052_vidkit-host-utilisation/incomplete/EPIC-052C_implement-frame-transport-and-ram.md))
**Date:** 2026-12-16
**Status:** Accepted
**Decided by:** The owner: *"duyệt Q-055 và Q-056, duyệt"* (chat, 2026-12-16). Dịch: duyệt cả hai khuyến nghị.
**Supersedes / superseded by (optional):** Thay mức mặc định 4 tiến trình owner đặt ở commit `5dc2a87e`
**Answers (optional):** Q-056

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã đo, kèm ngày |
| 🟢 Owner decision | do owner quyết định |

## 1. Context
- ✅ `VP-040_en` (vẽ và mã hóa, không đệm cảnh): 70,7 s với 4 tiến trình, 56,0 s với 8, 56,9 s với 10, trên máy 6 nhân thật (2026-12-16).
- ✅ `VP-039_en` với 8 tiến trình chỉ còn 0,08 đến 0,39 GiB RAM trống, trên các bản vá thử ([bản soát hiệu năng](../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §1). Một con số cố định không hợp cho cả hai loại video.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Giữ 4 | Không bao giờ thiếu RAM trên hai video đã đo | Bỏ phí CPU ở video ngắn | Bản soát §1 |
| **B. Tính theo nhân thật và RAM trống** | Video ngắn dùng khoảng 8, video dài ít hơn | Phải ước lượng RAM mỗi tiến trình trước khi dựng | Bản soát §3, `PF-5` |

## 3. Decision
🟢 Chọn **B**. `--workers N` vẫn thắng mọi phép tính. Công thức cụ thể do `EPIC-052B` chọn bằng số đo.

## 4. Consequences
- `EPIC-052C` sửa `workers_for`, `USAGE.md` và `VK-32` trong cùng commit. Tới lúc đó mã vẫn mặc định 4; muốn nhiều hơn thì gõ `--workers`.
- Khó hơn: hai lần dựng cùng một video có thể dùng số tiến trình khác nhau tùy RAM trống, nên bản dựng phải in ra số đã chọn.
