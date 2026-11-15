# EPIC-013B — Vai trò chữ và họ chữ thứ hai

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A

---

## 1. Context and problem

### 1.1 Context
Bộ công cụ nạp một họ chữ qua `ctx.fonts.load(size, bold)` (`core/contracts/fonts.py`, `assets/impl/file_font_source.py`). Owner thêm họ chữ có chân Source Serif 4 ([D-111](../../../../Docs/Decisions/D-111_amn8-approve-pro003-option-b-serif.md); tệp ở `Docs/Resources/Fonts/`, bảng ở `README.md` của thư mục đó) để dùng cho tiêu đề và chú thích đồ họa; phụ đề giữ họ không chân.
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chỉ có một họ chữ, nên tiêu đề kiểu nhãn bảo tàng và tên tác phẩm in nghiêng không thể có | Hợp đồng chữ chỉ có `size` và `bold` | D-111 |
| PRB-2 | Thêm họ chữ phải không làm vỡ chữ Việt (dấu) | Phông thiếu ký tự dấu | D-111 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Mọi ký tự dấu tiếng Việt vẽ được ở cả năm kiểu chữ (sans thường, sans đậm, serif thường, serif bán đậm, serif nghiêng) | 0 ký tự trống trong bộ thử `ệ ữ ằ ẳ ẵ ặ ỷ Đ Ơ Ư` | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Hợp đồng chữ có khái niệm vai trò (`sans`, `sans_bold`, `serif`, `serif_semibold`, `serif_italic`), thêm lớp trừu tượng mới ở `core/contracts/`, không làm vỡ chữ ký cũ; bản giả cho test viết tay (`vidkit-code-rules` mục 2). (O3, PB-48)
- [ ] 2. `pack.json` khai tệp phông cho từng vai trò (mặc định: họ không chân hiện tại cho mọi vai trò); tìm tệp ở `Docs/Resources/Fonts/` hoặc thư mục ngách. (O3, PB-48)
- [ ] 3. Bộ thử dấu tiếng Việt qua cả năm kiểu chữ không có ký tự trống (test mô-đun). (O3, PB-48)
- [ ] 4. Gói không khai họ chữ thứ hai ra hình giống hệt trước. (O3, PB-48)

## 4. Approach
Mở rộng nguồn phông thay vì đổi hợp đồng cũ (nguyên tắc mở/đóng); vai trò chữ cho thẻ được chọn ở EPIC-013C.

## 5. Output
`core/contracts/`, `assets/impl/file_font_source.py` hoặc lớp mới, `project/impl/json_niche_pack_loader.py`, tests, `docs/USAGE.md`, `docs/modules/assets.md`.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
