# EPIC-018G — Bản đồ nền tối có phân cấp thị giác (art direction cho khung bản đồ Short)

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-19, nhận xét khung bản đồ S04: bản đồ giống bản đồ kỹ thuật chưa hoàn thiện hơn là bản đồ phim tài liệu; biển trống, chữ địa danh cùng cấp, đường nét đứt không rõ nghĩa, khung và nhãn vĩ độ thô.
**Risk:** 🟡 — tên vùng biển (Vịnh Bắc Bộ, Biển Đông) đang bị D-022 và D-108 cấm; cần Owner quyết
**Size:** M — mã trong `vidkit` (MapPlate, `DarkMapStyle`), SPEC, test bốn cấp
**Epic:** [EPIC-018](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-018A](../completed/EPIC-018A_dark-battlefield-map-style.md)

## 1. Context and problem
| ID | Problem | Cause | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Biển chiếm gần hết khung nhưng chỉ có một màu đặc | `MapPlate` không có nền biển phân lớp | S03, S04, S10 |
| PRB-2 | Mọi địa danh cùng cỡ chữ và cùng kiểu chấm | `places` chỉ có `name, lon, lat, side` | S04 |
| PRB-3 | Đường nét đứt trông như tuyến thật, không có chú giải | Không có khái niệm chú giải của đường | S04 |
| PRB-4 | Nhãn vĩ độ mép trái sát khung, khung viền thô, không có tên vùng biển | Chưa có lề cho nhãn, chưa có nhãn vùng | S03, S04, S10 |

## 2. Yêu cầu theo nhận xét của Owner
| Thành phần | Thiết kế |
| :--- | :--- |
| Việt Nam | Đường bờ rõ, màu đồng trầm |
| Hải Nam | Chấm và nhãn riêng (cấp phụ) |
| Hoàng Sa, Trường Sa | Chấm nhỏ, dễ nhận (cấp phụ) |
| Philippines | Nhãn rõ nhưng không nổi bật |
| Vịnh Bắc Bộ | Nhãn vùng biển, điểm chú ý chính |
| Biển Đông | Nhãn vùng biển tinh tế giữa vùng nước |
| Đường truyền | Nét đứt mảnh, có chú giải sơ đồ |
| Tọa độ | Lưới rất mờ, tick và số không bị cắt |
| Nền biển | Gradient xanh than nhẹ, không nhiễu chữ |
Nguyên tắc: không thêm chi tiết; Short 73 giây, người xem hiểu quan hệ không gian giữa Việt Nam, vịnh Bắc Bộ và Philippines.

## 2b. Evaluation criteria
| ID | Criterion | Addresses |
| :--- | :--- | :--- |
| CR-1 | Nhãn có ba cấp thị giác phân biệt được | PRB-2, PRB-4 |
| CR-2 | Nền biển và lưới có chiều sâu mà không nhiễu chữ | PRB-1, PRB-4 |
| CR-3 | Đường nối có nghĩa rõ cho người xem | PRB-3 |
| CR-4 | Tương thích ngược và Owner duyệt khung thử | PRB-1 đến PRB-4 |

## 3. Acceptance criteria
- [ ] 1. `places` có ba cấp (chính, phụ, vùng biển) khác cỡ chữ và kiểu chấm; nhãn vùng biển không có chấm (trả lời CR-1, PRB-2, PRB-4).
- [ ] 2. Nền biển có gradient nhẹ; lưới mờ hơn; nhãn vĩ độ không bị cắt (trả lời CR-2, PRB-1, PRB-4).
- [ ] 3. Đường nối có chú giải đi kèm đường (ví dụ "radio link · schematic") (trả lời CR-3, PRB-3).
- [ ] 4. Khung thử S03, S04, S10 qua mắt Owner; ảnh vàng cũ không đổi khi không khai khóa mới; bốn tầng test xanh (trả lời CR-4, PRB-1 đến PRB-4).

## 4. Decision
Owner cho ghi tên biển (chat, 2026-11-19: *"cho ghi tên biển"*), ghi ở [D-147](../../../../Docs/Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md) mục 5. Ranh giới tỉnh bị bỏ (EPIC-018F).

## Resume
Mã xong (2026-11-19): `place.tier` (major, minor, sea), nền biển gradient và lưới mờ và nhãn vĩ độ căn phải theo `DarkMapStyle`, `route_label` cho chú giải đường; `map_marks.py` mới; test đơn vị và kiến trúc xanh; ảnh vàng giấy giữ nguyên (so mã băm với bản trước khi sửa). Khung thử S03, S04, S10 đã dựng lại trong `short/en/preview/`. Chưa làm: Owner xem khung thử; ảnh vàng bản đồ có sẵn đang lệch từ trước trên máy này (cả ở bản gốc), chưa xử lý; ảnh vàng cho kiểu tối chưa thêm.
