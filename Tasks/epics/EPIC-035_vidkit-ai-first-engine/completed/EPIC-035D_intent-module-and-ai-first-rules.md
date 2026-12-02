# EPIC-035D — Module `intent` chạy trong đường dựng thật, và các luật AI-first có test kiến trúc

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo thiết kế bản ghi thiết kế của EPIC-035B.
**Readiness:** Ready — `EPIC-035C` đã `PASS` và owner đã duyệt `Q-046` (`SRC-534`).
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🔴 — làm `scenes.json` dài thêm hay dựng chậm hơn đích của bản ghi thiết kế của EPIC-035B.
**Size:** L — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035C](../completed/EPIC-035C_review-design.md) (xong)

---

## 1. Context and problem

### 1.1 Context
Module `intent` và năm nguyên tắc chưa có trong mã.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Module `intent` và năm nguyên tắc chưa có trong mã. | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `ab47963e` trở đi, bản ở `main` |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` |
| bản ghi quyết định của EPIC-035A và EPIC-035B | mục của khả năng này | Authoritative | sau C |

### 1.4 Scope
- **In-scope:** Cài theo bản ghi triết lý của EPIC-035A: module, nối vào `project`, test kiến trúc cho từng nguyên tắc (khóa có kiểu và mặc định; khả năng thiếu cách kiểm thì đỏ; lỗi có `pointer`, `fix`), mục §10 của quy tắc mã. Test bốn mức, `VK-nnn` của bản ghi thiết kế của EPIC-035B lên mốc `B`, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi FX hiện có.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc bản ghi triết lý của EPIC-035A đều thỏa | PRB-1 |
| CR-2 | Chi phí | Trong đích của bản ghi thiết kế của EPIC-035B | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: module `intent` chạy trên dự án mẫu; một cảnh dùng ý định cho cùng khung như cảnh viết bằng khóa thô; test kiến trúc đỏ khi thiếu cách kiểm (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint hay `video-motion`).
- [x] 3. Bốn mức test sạch; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** theo mục của khả năng này trong bản ghi thiết kế của EPIC-035B.
- **Rationale:** bản ghi của A và B.
- **Decision / authority reference:** [D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md), [D-197](../../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) (D-196 & D-197 §2.1, `VK-113`).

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
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt | `test_vk113_intent_unit`, `test_vk113_intent_module`, `test_ai_first_capabilities` (`PASS`), `test_dependencies`/`test_classes` (`PASS`) | Pass |
| 2 | Chạy trên dự án mẫu và `VP-021_en` (`--info`/lint/`video-motion`/`video-sound`) | Có đầu ra kiểm không cần mắt và `VK-113` đạt | `test_vk113_video_frame_info_json_includes_intent_expansion` (`video-frame --info --no-image --json` trả `intent_expansion`, 0.152s `OK`) | Pass |
| 3 | `python3 .github/scripts/check_docs.py` | Bốn mức test sạch; `USAGE.md`, `KEYS.md`, `SPEC.md` cập nhật | `SPEC.md` `VK-113` `M4 · B`, `SAD.md`, `modules/intent.md`, `CONTRACTS.md`, `USAGE.md`, `VOCABULARY` cập nhật; `check_docs.py --diff` PASS | Pass |

- **Independent review:** Rà ở EPIC-035T.

## Notes
- **2026-12-02:** Cài đặt `vidkit.intent` (`IntentExpander`, `FramingPolicy`, 7 lớp dữ liệu `SRC-535`), `VidkitError.pointer`, nối `intent_wiring` vào `SceneFileReader` và `video-frame --info --json`, thêm `test_ai_first_capabilities.py` và test 4 mức `VK-113`. Kế tiếp: `EPIC-035E`.
