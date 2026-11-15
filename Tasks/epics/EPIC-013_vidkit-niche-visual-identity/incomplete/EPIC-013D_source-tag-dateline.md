# EPIC-013D — Thẻ nguồn và dòng định vị (hai hiệu ứng mới)

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B

---

## 1. Context and problem

### 1.1 Context
[PRO-004](../../../proposal/PRO-004.md) mục 4 và [bộ sáu thẻ C4](../../../proposal/PRO-004_assets/C4_card-family.jpg): mỗi nguồn một loại thẻ, một màu (`LỜI KỂ`, `HỒ SƠ`, `ẢNH`, `NGÀY NAY`), nước xuất xứ ghi bằng chữ; mỗi cảnh mở bằng dòng định vị.
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa có hiệu ứng nào vẽ thẻ nguồn có màu theo loại nguồn và dòng định vị | Kit chỉ có dòng nguồn ảnh (`source_line_layer`) | D-112 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Màu thẻ lấy từ `theme` (`source_testimony`, `source_record`, `source_photo`, `source_today`), không hằng số | Test mô-đun đổi giá trị gói thì màu đổi | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Hai hiệu ứng mới, số `FX-` kế tiếp trong `docs/fx/README.md` (D-078), mỗi hiệu ứng một lớp cài hợp đồng `Layer`, đăng ký (VK-14); `test_effect_index.py` khớp bảng và mã. (O3, PB-48)
- [ ] 2. Bốn khóa màu nguồn có trong `theme` của gói (mở rộng việc của EPIC-013A nếu chưa có). (O3, PB-48)
- [ ] 3. Ảnh vàng cho thẻ nguồn bốn loại và dòng định vị; chữ đúng vai trò chữ (EPIC-013B). (O3, PB-48)

## 4. Approach
Dùng `LabelCardPainter` hoặc vẽ riêng nhỏ; thẻ nguồn là thẻ phẳng nhỏ đặt cùng vị trí ở mọi cảnh (vị trí là tham số của cảnh, có mặc định).

## 5. Output
`fx/impl/` (hai lớp mới), `docs/fx/README.md`, tests, ảnh vàng.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
