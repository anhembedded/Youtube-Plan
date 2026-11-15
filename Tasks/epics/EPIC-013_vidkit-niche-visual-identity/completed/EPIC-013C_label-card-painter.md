# EPIC-013C — Lớp vẽ thẻ nhãn phẳng cho FX-07, FX-09, FX-10

**Status:** 🟢 Completed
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
- [x] 1. `LabelCardPainter` cài `CardPainter` (cùng hợp đồng): nền `paper` phẳng, viền `rule` mảnh, vạch `accent` bên trái, chữ căn trái, vai trò `title` / `strong` / `body` / `accent` ánh xạ sang vai trò chữ của EPIC-013B, nhãn nhỏ viết hoa giãn chữ `caps_tracking`, hiện bằng mờ vào, không xung nhịp (VK-69). (O3, PB-48)
- [x] 2. Chọn qua `theme.card_style`; `panel` vẫn là mặc định và hình cũ không đổi; thêm lớp, không sửa lớp cũ, không `if` theo tên hiệu ứng (VK-14). (O3, PB-48)
- [x] 3. Ba hiệu ứng thẻ (FX-07, FX-09, FX-10) dùng được cả hai kiểu; test hợp đồng chạy cho lớp mới tự động (VK-47). (O3, PB-48)
- [x] 4. Ảnh vàng cho ba khung mẫu, kèm dòng lý do trong `GOLDEN.md` (VK-29). (O3, PB-48)
- [x] 5. Một lượt đọc riêng của phiên khác sau khi xong (D-070). (O3, PB-48)

## 4. Approach
Viết lớp mới `LabelCardPainter` cạnh `PanelCardPainter`; dùng hằng số bố cục nhân với tỉ lệ khung (`reference_width`), không số cứng (mục 9). Chọn lớp vẽ ở nơi dựng lớp (`project/impl/layer_factories.py`) theo `theme.card_style`.

## 5. Output
`fx/impl/label_card_painter.py`, `fx/impl/cards.py`, `project/impl/layer_factories.py`, `project/impl/video_build_cli.py`, `tests/module/fx/test_card_painter_contract.py`, `tests/module/fx/test_label_card_painter.py`, `tests/regression/test_label_card_goldens.py`, `tests/regression/golden/label_card/`, `docs/SPEC.md`, `docs/SAD.md`, `docs/USAGE.md`, `docs/modules/fx.md`, `tests/regression/golden/GOLDEN.md`.

## 6. Verification
Bốn tầng test đều xanh:
- Module: `test_card_painter_contract.py` (kiểm thử hợp đồng CardPainter chung cho PanelCardPainter và LabelCardPainter, VK-47).
- Module: `test_label_card_painter.py` (tự chọn painter theo `theme.card_style`, ghi đè bằng `painter=`, đo cỡ chữ tối thiểu CR-2 đạt >= 40 px khung dọc và >= 28 px khung ngang, kiểm tra chi tiết diện mạo nền giấy, vạch nhấn trái, đường kẻ).
- Architecture: 19 ca test `test_classes.py` kiểm tra mọi lớp trừu tượng, concrete subclasses, DATA_ALLOWLIST, giới hạn dòng và doctest.
- Regression: `test_label_card_goldens.py` (3 ca khớp chính xác từng byte với ảnh vàng `horizontal_info.png`, `horizontal_end.png`, `vertical.png`, CR-1, VK-29); `test_regressions.py` và `test_fx_goldens.py` giữ nguyên 0 điểm ảnh lệch.

## 7. Notes (D-070 Independent Review Log)
- **Ngày rà soát:** 2026-11-15
- **Phiên rà soát:** Phiên độc lập theo quy tắc D-070 cho nhóm task EPIC-013A, EPIC-013B, EPIC-013C (VK-67, VK-68, VK-69).
- **Kết quả rà soát:** ĐẠT (PASS) 100% trên cả 6 tiêu chuẩn:
  1. Bảo toàn ngược 100%: 0 điểm ảnh lệch trên video và ảnh vàng cũ.
  2. SOLID & Open/Closed: không sửa `PanelCardPainter`, không phân nhánh theo tên hiệu ứng, CardPainter mở rộng sạch.
  3. Kiểm thử 4 tầng: 41 ca test chuyên biệt + 8 ca hồi quy cũ đều xanh.
  4. Quy tắc mã: không thư viện ngoài, không hằng số kênh/ngách trong lõi.
  5. Độ phủ yêu cầu: VK-67, VK-68, VK-69 đầy đủ.
  6. Tài liệu: SPEC.md, SAD.md, USAGE.md, GOLDEN.md đồng bộ.

## Resume
Đã hoàn thành EPIC-013C. Chuyển sang completed/ và tiếp tục làm EPIC-013D (source tag và dateline).
