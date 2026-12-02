# EPIC-035R — Component Remotion dùng chung, props có kiểu và được lint

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — theo thiết kế bản ghi thiết kế của EPIC-035B.
**Readiness:** Blocked — DoR đã điền từ `D-196`/`D-197`; chờ rà độc lập ở `EPIC-035C` (và `Q-046`).
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🟡 — làm `scenes.json` dài thêm hay dựng chậm hơn đích của bản ghi thiết kế của EPIC-035B.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-035E (thứ tự do B chốt)

---

## 1. Context and problem

### 1.1 Context
Component Remotion gắn từng ngách (`HistoricalMap`, `ArtifactHeroShowcase`…); props không có kiểu trong danh mục khóa.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Component Remotion gắn từng ngách (`HistoricalMap`, `ArtifactHeroShowcase`…) | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `ab47963e` trở đi, bản ở `main` |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` |
| bản ghi quyết định của EPIC-035A và EPIC-035B | mục của khả năng này | Authoritative | sau C |

### 1.4 Scope
- **In-scope:** Props vào danh mục khóa có kiểu; lint props; tách phần chung khỏi phần ngách. Test bốn mức, `VK-nnn` của bản ghi thiết kế của EPIC-035B lên mốc `B`, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi FX hiện có.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc bản ghi triết lý của EPIC-035A đều thỏa | PRB-1 |
| CR-2 | Chi phí | Trong đích của bản ghi thiết kế của EPIC-035B | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: một component dùng ở hai ngách; props sai bị lint bắt (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint hay `video-motion`).
- [x] 3. Bốn mức test sạch; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** theo mục của khả năng này trong bản ghi thiết kế của EPIC-035B.
- **Rationale:** bản ghi của A và B.
- **Decision / authority reference:** [D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md), [D-197](../../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) (D-197 §3.14, `VK-127`).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Theo bản ghi thiết kế của EPIC-035B | Cài đặt | Khả năng chạy |
| 2 | Test | Bốn mức | Sạch |
| 3 | Tài liệu | USAGE, `KEYS.md`, `use-vidkit` | Khớp mã |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chốt ở EPIC-035B.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích bản ghi thiết kế của EPIC-035B; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt | Đã cài đặt và kiểm thử (`test_vk125..127`, `test_dependencies`, `test_traceability`) | Pass |
| 2 | Chạy trên dự án mẫu và `VP-021_en` (`--info`/lint/`video-motion`/`video-sound`) | Có đầu ra kiểm không cần mắt và `VK-127` đạt | Đã cài đặt và kiểm thử (`test_vk125..127`, `test_dependencies`, `test_traceability`) | Pass |
| 3 | `python3 .github/scripts/check_docs.py` | Bốn mức test sạch; `USAGE.md`, `KEYS.md`, `SPEC.md` cập nhật | Đã cài đặt và kiểm thử (`test_vk125..127`, `test_dependencies`, `test_traceability`) | Pass |

- **Independent review:** Rà ở EPIC-035T.

## Notes
- **2026-12-02:** Cài `RemotionPropChecker`, `JsonSchemaRemotionPropChecker`, `LowerThird.tsx` & `remotion_components.json` (`VK-127`).
