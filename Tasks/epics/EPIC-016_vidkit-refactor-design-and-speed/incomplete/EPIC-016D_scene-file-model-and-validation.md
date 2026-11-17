# EPIC-016D — Tệp cảnh có mô hình có kiểu, được kiểm một lần và báo mọi lỗi cùng lúc

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — mọi dự án đi qua chỗ này; rủi ro là một tệp cảnh đang chạy bị từ chối, hoặc một mặc định đổi lặng lẽ
**Size:** L — bộ đọc tệp cảnh, hơn 20 nhà máy hiệu ứng, tách `ProjectVideoBuilder`
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016C](EPIC-016C_commands-with-one-wiring-place.md) (cùng sửa `project`; làm sau để không giẫm nhau)

---

## 1. Context and problem

### 1.1 Context
`scenes.json` là thứ người làm video viết nhiều nhất, nhưng bộ công cụ đọc nó như `dict` thô: 136 chỗ `spec.get(...)` trong bộ dựng và các nhà máy hiệu ứng, mỗi chỗ tự có mặc định. Một khóa gõ sai không bị báo; lỗi hiện từng cái sau mỗi lần chạy; `scene_file_guard.py` đổi cả lỗi lập trình thành "giá trị trong tệp cảnh không dùng được". Lỗi `PRB-3` (mức nhạc 28 dB) sinh ra từ chính kiểu mặc định rải rác này.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-7`; `USAGE.md` phần `scenes.json`; `modules/project.md`.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-7 | Tệp cảnh không có mô hình; lỗi của người viết và lỗi của bộ công cụ lẫn vào nhau; bộ dựng 261 dòng lo cả hình lẫn tiếng | Không có bước đọc và kiểm riêng; khóa và mặc định nằm ở nơi dùng | O2, AC3, C3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-2 | Dự án đã có vẫn chạy | Bảy dự án thật và dự án mẫu đọc được mà không sửa; danh sách lớp và danh sách tiếng dựng ra bằng hệt trước | PRB-7 |
| CR-1 | Hình không đổi | 0 điểm ảnh khác trên ảnh vàng và trên khung mỗi giây của `VP-001_en` | PRB-7 |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Chỗ đọc `dict` thô trong nhà máy hiệu ứng: từ 136 về 0; mỗi mặc định có một chỗ | PRB-7 |

## 3. Acceptance criteria
- [ ] 1. Một bộ đọc biến `scenes.json` thành các kiểu giá trị bất biến (tệp cảnh, cảnh, mục lớp, máy quay, tiếng động, nhạc); nhà máy hiệu ứng nhận mục có kiểu. (CR-5; O2)
- [ ] 2. Một lần chạy báo mọi lỗi của tệp, mỗi lỗi có tệp, cảnh, số thứ tự mục, khóa và cách sửa (VK-42); khóa không biết được báo thành cảnh báo có tên khóa gần đúng, không lặng lẽ bỏ qua. (CR-5; AC3)
- [ ] 3. Tệp cảnh có số phiên bản giản đồ tùy chọn; tệp không ghi được hiểu là bản 1, nên tệp hiện có vẫn hợp lệ. (CR-2)
- [ ] 4. Mỗi mặc định của một hiệu ứng nằm ở một chỗ; mặc định thuộc về kênh đến từ gói ngách (D-076). (CR-5)
- [ ] 5. Chỉ lỗi của bộ đọc được đổi thành lỗi "tệp cảnh"; một `KeyError` hay `TypeError` sinh trong lớp hiệu ứng hiện nguyên dạng; có test hồi quy dùng một nhà máy giả cố ý hỏng. (CR-5)
- [ ] 6. `ProjectVideoBuilder` được tách: dựng hình và máy quay một lớp, lập danh sách tiếng và nhạc một lớp; bộ lập tiếng có test mô-đun không cần ảnh. (CR-5; AC3)
- [ ] 7. Hành vi không đổi: khung và danh sách tiếng (`BuiltVideo.cues`) của mọi dự án dựng được bằng hệt trước và sau; bốn tầng test và `check_docs.py` xanh; `USAGE.md`, `modules/project.md` cập nhật; rà soát độc lập (D-070). (CR-1, CR-2; O2)

## 4. Approach
- **OPT-A (đề nghị):** bộ đọc viết tay ra `dataclass` bất biến, mỗi hiệu ứng khai báo các trường của mình; không thêm gói.
- **OPT-B:** tệp JSON Schema và một thư viện kiểm. Cần gói mới, là việc owner quyết: không chọn.
- **OPT-C:** giữ `dict`, chỉ thêm phép kiểm danh sách khóa hợp lệ. Bắt được khóa gõ sai, nhưng mặc định vẫn rải rác.

Trước khi sửa, ghi lại danh sách lớp và danh sách tiếng của mọi dự án làm mốc so sánh.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/models/`, `impl/` | Mô hình tệp cảnh, bộ đọc, hai lớp thay `ProjectVideoBuilder` |
| `tools/vidkit/vidkit/project/impl/layer_factories.py`, `caption_factories.py`, `factory_helpers.py`, `scene_file_guard.py` | Nhà máy nhận mục có kiểu; phạm vi bắt lỗi hẹp lại |
| `tools/vidkit/tests/` | Test bộ đọc, test hồi quy, phép so trước và sau |
| `tools/vidkit/docs/USAGE.md`, `modules/project.md` | Giản đồ tệp cảnh và thiết kế |

## 6. Verification
So danh sách lớp, danh sách tiếng và khung trước và sau cho mọi dự án dựng được; cố ý gõ sai ba khóa trong dự án mẫu và xem cả ba được báo trong một lần chạy; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Chưa làm.
