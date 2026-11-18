# EPIC-016E — Một kiểu "mảnh ảnh" có khai báo thay cho các thuộc tính riêng gắn lên ảnh

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🔴 — nằm trên đường vẽ của mọi khung; sai một điểm ảnh ở mép hay độ mờ là đổi hình của mọi video
**Size:** L — hợp đồng của `core` (`Canvas`, `TextRenderer`, `ImageSampler`) và mọi lớp của `fx` dùng chúng
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (đo trước và sau)

---

## 1. Context and problem

### 1.1 Context
Để vẽ nhanh, EPIC-014 gắn bốn thuộc tính riêng lên ảnh Pillow: `_patch` (phần có mực và vị trí của nó), `_opaque` (ảnh đặc, dán thẳng được), `_ink_bounds`, `_shm_array`. `PillowCanvas`, `PillowTextRenderer` và hai bộ lấy mẫu đọc chúng bằng `hasattr`. Hợp đồng không nhắc tới, nên một lần `copy()` hay `convert()` làm mất thông tin mà không ai biết, và một cài đặt `Canvas` khác không thể đúng. Bộ vẽ chữ vẫn tạo lớp trong suốt to bằng cả khung (8,3 MB ở 1080 × 1920) cho một dòng chữ.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-4`; `tools/vidkit/docs/CONTRACTS.md`; `modules/core.md`, `modules/fx.md`; [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-4 | Hợp đồng ngầm trên ảnh: bốn thuộc tính riêng mang nghĩa giữa `fx`, `core`, `render`; chữ được vẽ trên lớp to bằng cả khung | Hợp đồng chỉ biết "một ảnh Pillow", không có kiểu cho "một mảnh ảnh đặt ở một vị trí" | O2, AC3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Thuộc tính riêng gắn lên hay đọc từ ảnh: từ 4 tên trong 7 tệp về 0, có test kiến trúc giữ | PRB-4 |
| CR-1 | Hình không đổi | 0 điểm ảnh khác trên mọi ảnh vàng và trên khung mỗi giây của `VP-001_en` | PRB-4 |
| CR-4 | Tốc độ được đo | ms mỗi khung của hai dự án mốc không tăng so với mốc của EPIC-016A | PRB-4 |

## 3. Acceptance criteria
- [ ] 1. `core` có một kiểu giá trị bất biến cho mảnh ảnh (ảnh, vị trí, có đặc không, hộp mực); tên tiếng Việt và tiếng Anh của nó vào Vocabulary §4 cùng commit; hợp đồng `Canvas`, `TextRenderer`, `ImageSampler` dùng kiểu này. (CR-5; O2)
- [ ] 2. Không còn dòng nào gắn hay đọc thuộc tính riêng trên ảnh Pillow trong cả gói; test kiến trúc quét mã và giữ số này ở 0. (CR-5)
- [ ] 3. Bộ vẽ chữ trả về mảnh chỉ bao phần mực (cộng lề bóng), không tạo lớp to bằng cả khung; bộ nhớ của một lớp chữ được đệm giảm, có số trước và sau trong Notes. (CR-4; C3)
- [ ] 4. Test hợp đồng của `Canvas` (VK-47) có thêm: ghép mảnh với độ mờ dưới 1, mảnh thò ra ngoài khung, dán mảnh đặc; mọi cài đặt `Canvas` đều qua. (CR-5; AC3)
- [ ] 5. 0 điểm ảnh khác trên ảnh vàng (không sửa tệp vàng nào) và trên khung mỗi giây của `VP-001_en`; ms mỗi khung không tăng, đo bằng lệnh của EPIC-016A. (CR-1, CR-4)
- [ ] 6. `CONTRACTS.md`, `modules/core.md`, `modules/fx.md` cập nhật cùng commit; thiết kế được rà soát độc lập trước khi viết mã, mã được rà soát sau (D-070); bốn tầng test và `check_docs.py` xanh. (CR-5)

## 4. Approach
- **OPT-A (đề nghị):** một `dataclass` bất biến cho mảnh ảnh; đổi hợp đồng rồi chuyển từng lớp của `fx`, đường cũ và đường mới cùng tồn tại trong task và đường cũ được gỡ trước khi đóng task.
- **OPT-B:** lớp con của ảnh Pillow mang các trường. Vẫn dính chặt Pillow, và `copy()` trả về lớp cha nên vẫn mất thông tin.
- **OPT-C:** giữ thuộc tính riêng, chỉ ghi vào hợp đồng. Rẻ, nhưng lỗi mất thuộc tính lặng lẽ vẫn còn.

Trước khi sửa: chụp khung mỗi giây của `VP-001_en` và dự án mẫu làm mốc so từng điểm ảnh.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/models/`, `core/contracts/`, `core/impl/` | Kiểu mảnh ảnh; hợp đồng và cài đặt dùng nó |
| `tools/vidkit/vidkit/fx/impl/`, `scene/impl/` | Các lớp chuyển sang kiểu mới; bỏ `ink_cache` kiểu cũ |
| `tools/vidkit/tests/contracts.py`, `tests/module/architecture/` | Test hợp đồng mở rộng; test quét thuộc tính riêng |
| `tools/vidkit/docs/CONTRACTS.md`, `modules/core.md`, `modules/fx.md`, `Docs/VOCABULARY/README.md` | Hợp đồng, thiết kế, thuật ngữ |

## 6. Verification
So từng điểm ảnh với mốc đã chụp; chạy test hồi quy ảnh vàng mà không sửa tệp vàng; chạy lệnh đo của EPIC-016A trước và sau; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Resume
- **Last verified result:** Đã hoàn thành tài liệu thiết kế chi tiết tại `tools/vidkit/docs/reviews/design_epic016e.md`. Đang gửi QA độc lập rà soát thiết kế trước khi viết mã theo quy định D-070.
- **Unchecked acceptance criteria:** 1..6
- **Blocker:** none
- **Next action:** Nhận biên bản rà soát thiết kế từ QA độc lập, sau đó bắt đầu triển khai `ImagePatch` và cập nhật các hợp đồng.

## Notes (written when done)
Chưa làm.
