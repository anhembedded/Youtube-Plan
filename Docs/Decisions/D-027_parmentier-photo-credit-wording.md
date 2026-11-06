# D-027 — Dòng ghi nguồn ảnh 1918 trên video: "Source: H. Parmentier, 1918" thay cho "Photo: H. Parmentier, 1918"

**Scope:** AMN-8, video thử 01 (VA-02, VA-03 ở SC-5) và mọi ảnh lấy từ sách cũ không ghi người chụp
**Date:** 2026-11-06
**Status:** Accepted
**Decided by:** Trợ lý (lựa chọn trong cách dùng owner đã duyệt ở D-020; báo owner trong chat 2026-11-06), sau kiểm độc lập lần 6 của S-2.

| Label | Meaning |
| :--- | :--- |
| 🔵 Assistant decision | trợ lý quyết trong phạm vi đã duyệt, ghi lại và báo owner |

## 1. Context
D-020 cho dùng ảnh trong sách Parmentier 1918 và ghi "Photo: H. Parmentier, 1918". Kiểm độc lập lần 6 chỉ ra chữ "Photo:" khẳng định Parmentier là người chụp. Đọc lại bản scan (SRC-172): chú thích Fig. 2 và Fig. 167 không ghi người chụp; Fig. 139 trong cùng sách ghi "Cliché de Ch. Carpeaux". Người chụp hai ảnh đang dùng là chưa rõ.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. "Source: H. Parmentier, 1918" | Đúng điều nguồn nói: ảnh lấy từ sách của Parmentier, in năm 1918 | Không nêu người chụp (nguồn không nêu) |
| B. Giữ "Photo: H. Parmentier, 1918" | Không phải sửa | Có thể ghi sai tác giả ảnh, trái với quyền ghi tên tác giả (SRC-174) |
| C. Tìm người chụp trong lời nói đầu hay danh mục ảnh của sách | Ghi đúng tên người chụp nếu tìm thấy | Tốn thời gian; chưa chắc sách có ghi |

## 3. Decision
🔵 Phương án A cho video 01; nếu sau này tìm được người chụp (C), thêm tên người chụp vào dòng ghi nguồn. Giấy phép không đổi: ảnh in năm 1918 là miền công cộng ở Mỹ và ở Việt Nam (D-020).

## 4. Consequences
- S-2 bản 0.9 §2, §5, §7; Editor-Brief §2, §4a, §8; mẫu dựng VA-19 dựng lại; công cụ `segments.py` (`CREDIT`).
- Quy tắc cho video sau: ghi người chụp chỉ khi nguồn ghi người chụp; nếu không, ghi nguồn (sách hay kho lưu trữ) và năm in.
- Ảnh hưởng (mã): C1, C7, PB-12, PB-18, D-020.
