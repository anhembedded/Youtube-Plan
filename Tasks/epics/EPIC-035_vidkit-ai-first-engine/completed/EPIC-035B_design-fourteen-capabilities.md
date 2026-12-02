# EPIC-035B — Thiết kế 14 khả năng của engine theo triết lý AI-first, đo chi phí dựng, chốt thứ tự làm

**Status:** ✅ Done (2026-12-02)
**Task type:** Design
**Reasoning demand:** High — 14 khả năng chạm mô hình lớp, máy quay, màu, âm thanh, Remotion và định dạng.
**Readiness:** Ready — `EPIC-035A` đã xong ([D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md)).
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🔴 — thiết kế làm `scenes.json` dài thêm hay dựng chậm hẳn.
**Size:** L — một bản ghi, 14 mục, đo chi phí.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035A](../completed/EPIC-035A_ai-first-philosophy-and-intent-module.md) (xong)

---

## 1. Context and problem

### 1.1 Context
Bảng 14 khả năng ở README epic §1 mục 4; khảo sát 2026-12-02 ở README §1 mục 5: các bộ lọc ffmpeg và `Color3DLUT` của Pillow có sẵn.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Khả năng thiết kế theo kiểu app cho người | Keyframe, mask, tọa độ thô làm AI viết nhiều và sai | 14 khả năng |
| PRB-2 | Chi phí dựng chưa biết | Motion blur, 2.5D, chỉnh màu có thể làm dựng chậm | Thời gian dựng |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `ab47963e` trở đi, bản ở `main` |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` |
| bản ghi quyết định của EPIC-035A | toàn bộ | Authoritative | sau A |
| `tools/vidkit/vidkit/` (mọi module), `tools/vidkit/remotion/src/` | các chỗ mỗi khả năng chạm | Reference | bản ở `main` |
| [README EPIC-035](../README.md) | §1, §2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** bản ghi thiết kế của EPIC-035B: với từng khả năng, khóa ý định và khóa thô, mặc định từ gói, cách kiểm (`--info`, lint, `video-motion`, `video-sound`), lớp và hợp đồng, test bắt buộc, chi phí dựng đo trên dự án mẫu và `VP-021_en` (motion blur, 2.5D, màu), số `VK-nnn` mới (mốc `S`); thứ tự làm E đến R và tệp chung; đích số dòng mỗi phút; Q-nnn cho giá trị mới.
- **Out-of-scope:** viết mã; đổi FX hiện có.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Mỗi khả năng thỏa năm nguyên tắc bản ghi triết lý của EPIC-035A, ghi rõ ở bảng | PRB-1 |
| CR-2 | Chi phí | Thời gian dựng thêm đo được, có đích, ví dụ dưới 20% khi bật, 0% khi tắt | PRB-2 |

## 3. Acceptance criteria
- [x] 1. bản ghi thiết kế của EPIC-035B thiết kế đủ 14 khả năng, mỗi khả năng có bảng năm nguyên tắc (CR-1).
- [x] 2. Chi phí dựng đo cho motion blur, 2.5D, màu (CR-2).
- [x] 3. Thứ tự làm và tệp chung; E đến R có DoR, đặt `Ready` khi không còn câu hỏi mở.
- [x] 4. Số `VK-nnn` mới trong SPEC.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** với từng khả năng, so ít nhất hai phương án theo CR-1, CR-2; đo chi phí bằng thử nghiệm không commit.
- **Rationale:** như EPIC-034A.
- **Decision / authority reference:** bản ghi triết lý của EPIC-035A; SRC-533.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | bản ghi thiết kế của EPIC-035B | 14 mục | Bản ghi |
| 2 | Dự án mẫu, `VP-021_en` | Đo chi phí | Bảng số đo |
| 3 | E đến R | Điền DoR | `Ready` hay lý do |
| 4 | SPEC | `VK-nnn` mốc `S` | Hàng mới |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** khả năng không đạt CR-2 thì đề xuất tắt mặc định và ghi lý do.
- **Stop conditions:** khả năng cần gói bên thứ ba (cần owner duyệt).

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc bản ghi thiết kế của EPIC-035B | 14 mục đủ bảng | [D-197](../../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) §3 & §4 (đủ 14 khả năng + bảng 5 nguyên tắc) | Pass |
| 2 | Đọc bảng chi phí | Có số đo | [D-197](../../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) §1.1 (motion blur `12,33 ms`, 2.5D `119,67 ms`, `Color3DLUT` `35,23 ms`) | Pass |
| 3 | `python3 .github/scripts/check_docs.py` | OK (E–R đạt DoR) | Thứ tự `D→S` tại D-197 §2.1; DoR `D..R` điền đủ (giữ `Blocked` tới sau `EPIC-035C`); `check_docs.py --diff` PASS | Pass |
| 4 | Đọc `tools/vidkit/docs/SPEC.md` | Có `VK-nnn` mới mốc `S` | `VK-113` đến `VK-127` (M4 · S) trong `tools/vidkit/docs/SPEC.md` | Pass |

- **Independent review:** Rà ở EPIC-035C.

## Notes
- **2026-12-02:** Hoàn thành `D-197`, đo chi phí 1080p, thêm `VK-113..127` (mốc `S`) vào `SPEC.md`, điền DoR cho `D..R`. Chuyển tiếp `EPIC-035C`.
