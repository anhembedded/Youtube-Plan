# EPIC-036A — Thiết kế 13 khả năng kiểu After Effects theo triết lý AI-first, đo trước những chỗ chưa có số, chốt thứ tự làm

**Status:** ✅ Done (2026-12-02)
**Task type:** Design
**Reasoning demand:** High — 13 khả năng chạm mô hình lớp, máy quay, ghép màu, footage, âm thanh và xuất tệp; phải dựng trên module `intent` và khả năng của EPIC-035.
**Readiness:** Ready — phạm vi owner duyệt (SRC-542); EPIC-035 đã đóng; đầu vào đủ.
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🔴 — thiết kế làm dựng chậm hẳn, đổi ảnh vàng không kiểm soát, hay cần gói mới mà chưa hỏi.
**Size:** L — một bản ghi quyết định, 13 mục, ba phép đo trước.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035](../../EPIC-035_vidkit-ai-first-engine/README.md) (đã đóng)

---

## 1. Context and problem

### 1.1 Context
Soát 2026-12-02 (README epic §2): 13 khả năng chưa có. EPIC-035 đã thêm module `intent`, keyframe và kiểu vào ra cho mọi lớp, mask và blend, hình vẽ neo vào hiện vật, 2.5D, mẫu cảnh, `video-motion`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa có 13 khả năng của app dựng | Engine mới có phần EPIC-035 | README epic §2 |
| PRB-2 | Ba điểm chưa có số | Chưa đo banding, độ chính xác bám chuyển động, chi phí dựng | L, J, H, K, M |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/vidkit/` (mọi module, nhất là `intent`, `fx`, `scene`, `core`, `render`, `media`) | các chỗ mỗi khả năng chạm | Reference | bản ở `main` |
| [README EPIC-036](../README.md) | §1, §2 | Authoritative | 2026-12-02 |
| Dự án mẫu `tools/vidkit/examples/sample-video/`, `VP-021_en`, `VP-011_en` | đo | Reference | bản ở `main` |

### 1.4 Scope
- **In-scope:** Một bản ghi quyết định mới: với từng khả năng, khóa ý định và khóa thô, mặc định từ gói, cách kiểm bằng dữ liệu, lớp và hợp đồng, test bắt buộc, số `VK-nnn` mới (mốc `S`). Ba phép đo trước, không commit mã thử: (1) banding trên cảnh tối và chuyển màu của `VP-021_en` (8 bit hiện tại so với ghép 16 bit tuyến tính thử); (2) bám một vùng trên một clip tư liệu bằng OpenCV, sai số vị trí so với vị trí đánh dấu tay; (3) thời gian dựng thêm của particle, puppet warp, DOF. Thứ tự làm C đến O và tệp chung; câu hỏi `Q-nnn` cho owner nếu cần NumPy, gói mới hay danh sách ngoại lệ.
- **Out-of-scope:** viết mã sản phẩm; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Mỗi khả năng thỏa năm nguyên tắc D-196, ghi bảng | PRB-1 |
| CR-2 | Có số trước khi khóa | Ba phép đo có kết quả và đích (ví dụ dựng thêm dưới 20% khi bật, 0% khi tắt) | PRB-2 |
| CR-3 | Không gói mới khi chưa hỏi | Gói nào cần thì có `Q-nnn` | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Bản ghi thiết kế đủ 13 khả năng, mỗi khả năng có bảng năm nguyên tắc (CR-1).
- [x] 2. Ba phép đo trước có số và đích (CR-2).
- [x] 3. Câu hỏi owner ghi ở `Docs/README.md` §5 khi cần (CR-3).
- [x] 4. Thứ tự làm; C đến O có DoR, đặt `Ready` khi không còn câu hỏi mở; số `VK-nnn` trong SPEC.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** soát mã, đo ba điểm, so ít nhất hai phương án cho mỗi khả năng theo CR-1 đến CR-3, viết bản ghi theo `.agents/templates/decision.md`.
- **Rationale:** như EPIC-035B: thiết kế và đo trước khi chia việc.
- **Decision / authority reference:** SRC-542; D-196; D-197.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Mã ở §1.3 | Soát | Bảng hiện trạng |
| 2 | Ba phép đo | Đo, không commit mã thử | Số và đích |
| 3 | Bản ghi | 13 mục, thứ tự | Bản ghi mới |
| 4 | C đến O, SPEC, `Docs/README.md` | DoR, `VK-nnn`, `Q-nnn` | Sổ cập nhật |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** khả năng không đạt đích chi phí thì đề xuất tắt mặc định và ghi lý do.
- **Stop conditions:** khả năng cần gói bên thứ ba (hỏi owner); khả năng buộc `core`, `fx`, `scene` biết kênh.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc bản ghi | 13 mục đủ bảng | [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) §3.1 đến §3.13, mỗi mục 5 dòng nguyên tắc | Pass |
| 2 | Đọc bảng đo | Có số | [Bằng chứng đo](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md): M1 0,52 đến 0,59 mức, M2 1,18 px, M3 ms/khung; đích ở D-199 §3 | Pass |
| 3 | Đọc `Docs/README.md` §5 | Câu hỏi owner có khi cần | Q-047, Q-048, Q-049 (§5) | Pass |
| 4 | Đọc C đến O, SPEC; `python3 .github/scripts/check_docs.py` | DoR đủ, `VK-nnn` có, guard OK | `VK-128..140` ở SPEC; DoR điền ở C đến O (`Readiness: Blocked` vì Q-049, và Q-047 cho J, Q-048 cho L); guard ghi ở Notes | Pass |

- **Independent review:** Rà ở EPIC-036B.

## Notes
- **2026-12-02** — Ba phép đo trước chạy xong trên máy phiên làm việc (mã thử ở thư mục bằng chứng, không vào `tools/vidkit/`). Kết quả đổi hai thiết kế: ghép 16 bit không thêm mức xám nên L bị đề xuất thu hẹp (Q-048); so khớp mẫu bị loại, chọn Lucas-Kanade cho J (1,18 px). D-199 ở trạng thái Proposed, chờ rà EPIC-036B.
- Điểm lệch so với kế hoạch: phép đo bám chuyển động dùng vị trí đúng **tạo bằng chuyển động tổng hợp** thay cho vị trí đánh dấu tay (không có người đánh dấu trong phiên). Ghi rõ ở bằng chứng.
- DoR của C đến O đã điền nhưng **không đặt `Ready`**: còn câu hỏi mở cho owner (Q-049 chặn cả 13; Q-047 chặn J; Q-048 chặn L).
