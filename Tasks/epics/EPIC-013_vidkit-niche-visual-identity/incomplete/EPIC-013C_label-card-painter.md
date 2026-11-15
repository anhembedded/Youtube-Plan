# EPIC-013C — Lớp vẽ thẻ nhãn phẳng cho FX-07, FX-09, FX-10

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🔴 — đổi mã làm hình lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B

---

## 1. Context and problem

### 1.1 Context
Thẻ hiện nay vẽ bằng `PanelCardPainter` (`fx/impl/panel_card_painter.py`): tấm bo tròn trong suốt có vòng xung nhịp. Hình mẫu đã duyệt: [B3c, B3d, B3e và khung dọc ở B1](../../../proposal/PRO-003_assets/B1_before-after.jpg) (PRO-003 mục 4).
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thẻ có khuôn giao diện (bo tròn, trong suốt, xung nhịp) không hợp bản sắc nhãn bảo tàng | `PanelCardPainter` chỉ có một kiểu | D-111 |
| PRB-2 | Chữ thẻ phải đọc được trên điện thoại | Cỡ chữ và bố cục mới | PB-19 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Thẻ vẽ ra khớp hình mẫu ở ba khung (ngang thông tin, ngang kết, dọc) | So ảnh vàng với hình mẫu, dung sai chỉ siết (`vidkit-code-rules` mục 3.4) | PRB-1 |
| CR-2 | Chữ trong thẻ từ 40 px trở lên ở khung dọc 1080 × 1920, từ 28 px ở khung ngang 1080p | Đo trong test mô-đun | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. `LabelCardPainter` cài `CardPainter` (cùng hợp đồng): nền `paper` phẳng, viền `rule` mảnh, vạch `accent` bên trái, chữ căn trái, vai trò `title` / `strong` / `body` / `accent` ánh xạ sang vai trò chữ của EPIC-013B, nhãn nhỏ viết hoa giãn chữ `caps_tracking`, hiện bằng mờ vào, không xung nhịp (VK mới). (O3, PB-48)
- [ ] 2. Chọn qua `theme.card_style`; `panel` vẫn là mặc định và hình cũ không đổi; thêm lớp, không sửa lớp cũ, không `if` theo tên hiệu ứng (VK-14). (O3, PB-48)
- [ ] 3. Ba hiệu ứng thẻ (FX-07, FX-09, FX-10) dùng được cả hai kiểu; test hợp đồng chạy cho lớp mới tự động (VK-47). (O3, PB-48)
- [ ] 4. Ảnh vàng cho ba khung mẫu, kèm dòng lý do trong `GOLDEN.md` (VK-29). (O3, PB-48)
- [ ] 5. Một lượt đọc riêng của phiên khác sau khi xong (D-070). (O3, PB-48)

## 4. Approach
Viết lớp mới cạnh `PanelCardPainter`; dùng hằng số bố cục nhân với tỉ lệ khung (`reference_width`), không số cứng (mục 9). Chọn lớp vẽ ở nơi dựng lớp (`project/impl/layer_factories.py`) theo `theme.card_style`.

## 5. Output
`fx/impl/label_card_painter.py` (mới), `project/impl/layer_factories.py`, tests bốn tầng, `tests/regression/golden/`, `docs/fx/README.md`, `docs/modules/fx.md`.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
