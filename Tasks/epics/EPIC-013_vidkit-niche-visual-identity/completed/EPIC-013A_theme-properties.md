# EPIC-013A — Thuộc tính diện mạo mới trong `Theme` và `pack.json`

**Status:** 🟢 Completed
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Gói ngách chỉ đổi được màu nền, chữ, nhấn, viền, vị trí vùng an toàn và họ chữ ([PRO-003](../../../proposal/PRO-003.md) mục 1; `tools/vidkit/vidkit/core/models/types.py` lớp `Theme`; `tools/vidkit/vidkit/project/impl/json_niche_pack_loader.py`). Bản sắc đã duyệt ([D-111](../../../../Docs/Decisions/D-111_amn8-approve-pro003-option-b-serif.md), [D-112](../../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md)) cần thêm thuộc tính.
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Màu chữ mặc định (`text`) vừa dùng cho thẻ vừa cho phụ đề, nên đổi cho thẻ làm hỏng phụ đề | Một thuộc tính cho hai việc | D-111 |
| PRB-2 | Kiểu dáng (bo tròn, độ trong suốt, xung nhịp) không là thuộc tính nên không đổi được bằng gói | Hằng số trong mã | D-076, D-111 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Gói không có khóa mới ra hình giống hệt trước (so ảnh vàng video 07) | 0 điểm ảnh khác ở các ảnh vàng hiện có | PRB-2 |
| CR-2 | Mỗi thuộc tính mới có tên, kiểu, mặc định và nguồn giá trị ghi một chỗ | Bảng ở `docs/USAGE.md` mục `pack.json` khớp mã | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `Theme` có thêm các trường: `paper`, `ink`, `accent_deep`, `patina`, `rule` (màu); `rule_weight`; `subtitle_text`, `subtitle_stroke` (tách khỏi `text`, `stroke`); `card_style` (`panel` mặc định, `label`), `corner_radius`, `panel_opacity`, `pulse`, `caps_tracking`; mọi mặc định giữ hành vi cũ, mỗi trường có ví dụ chạy được (VK-40). (O3, PB-48)
- [x] 2. `pack.json` đọc khối `theme` với các khóa trên; khóa lạ hoặc giá trị sai là lỗi nêu tên tệp, khóa và cách sửa (VK-42). (O3, PB-48)
- [x] 3. Ảnh vàng của video 07 và video 06 không đổi khi gói không ghi khóa mới (VK-30, VK-48); chạy đủ bốn tầng test. (O3, PB-48)
- [x] 4. `docs/USAGE.md`, SPEC (yêu cầu `VK` mới: VK-67) và SAD cập nhật cùng commit; kiểm tài liệu qua. (O3, PB-48)

## 4. Approach
Thêm trường vào `Theme` (dataclass bất biến) có mặc định; mở rộng `JsonNichePackLoader` và mô hình gói; không đụng lớp vẽ (việc của EPIC-013C). Giá trị của AMN-8 ghi ở EPIC-013G và của AMN-13 ở EPIC-013H, không ghi ở đây.

## 5. Output
`tools/vidkit/vidkit/core/models/types.py`, `project/impl/json_niche_pack_loader.py`, tests ba tầng đầu (`test_theme.py`, `test_niche_pack.py`, `test_subtitle_theme.py`), `docs/USAGE.md`, `docs/SPEC.md`, `docs/SAD.md`.

## 6. Verification
Đã kiểm bằng:
- Unit tests (`tests/unit/core/test_theme.py`): 113 tests qua (Theme mặc định, giá trị tùy biến, lỗi giá trị sai card_style, corner_radius, panel_opacity, rule_weight kèm fix, doctest VK-40).
- Module tests (`tests/module/project/test_niche_pack.py`, `tests/module/fx/test_subtitle_theme.py`): 12 tests nạp gói ngách có theme tùy biến, khóa lạ, giá trị sai báo VidkitError kèm file và fix (VK-42); test SubtitleLayer vẽ đúng theo subtitle_text/stroke (VK-67).
- Architecture tests (`tests/module/architecture/test_classes.py`, `test_traceability.py`): kiểm tra cấu trúc thư mục, giới hạn 400 dòng, truy xuất vết VK-67.
- Integration tests: 41 tests qua.
- Regression tests: 14 tests qua, ảnh vàng video 06 và 07 không đổi một điểm ảnh nào.
- Tài liệu: `SPEC.md` thêm `VK-67`, `SAD.md` và `USAGE.md` cập nhật cùng commit. `check_docs.py` qua hoàn toàn.
