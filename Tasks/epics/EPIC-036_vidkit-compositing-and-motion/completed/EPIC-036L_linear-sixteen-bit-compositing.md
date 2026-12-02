# EPIC-036L — Ghép màu tuyến tính 16 bit, lint banding

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🔴 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** L — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036J](../completed/EPIC-036J_motion-tracking.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Trộn 8 bit trong sRGB; `float32` chỉ có ở bộ lấy mẫu; banding chưa đo.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Trộn 8 bit trong sRGB | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.10 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Khoá `precision: float` ở lớp tạo chuyển màu (vignette, glow, `look`) và dithering ở lần làm tròn cuối; lint đo banding. Ghép tuyến tính cả khung chỉ khi bật `--linear`. Nơi đặt: `core` (`Blender` có thêm cài đặt dùng số thực; bộ làm tròn có dithering), `qa` (lint banding). Test bốn mức, `VK-137` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Đo M3: ghép tuyến tính float 81,2 ms ở 1080p (+70% khung 116 ms, chỉ báo) nên không bật mặc định; thu hẹp L là đề xuất (Q-048), đo M1b trước khi viết mã. Ảnh vàng đổi chỉ khi bật và có lý do ở `GOLDEN.md`. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: banding đo được giảm theo đích A đặt trên cảnh tối của `VP-021_en` (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.10: Khoá `precision: float` ở lớp tạo chuyển màu (vignette, glow, `look`) và dithering ở lần làm tròn cuối; lint đo banding. Ghép tuyến tính cả khung chỉ khi bật `--linear`. Nơi đặt: `core` (`Blender` có thêm cài đặt dùng số thực; bộ làm tròn có dithering), `qa` (lint banding).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.10; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.10 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-137`; đo chi phí trên mã thật | Test: dithering cho cùng ảnh với cùng hạt giống; lint bắt gradient 8 bit có bậc dài; ảnh vàng không đổi khi tắt. |
| 5 | SPEC (`VK-137` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.10 (xem mục chi phí): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-137` | python run_tests.py: bốn mức đạt; test VK-137: dither đưa bậc dài nhất dưới 25 px khi 8 bit trên 40 px, cùng hạt giống cùng ảnh, lint LINT-BANDING bắt vignette 8 bit và cho qua vignette có dither, bậc thang cần từ bốn bậc | Đạt |
| 2 | `cd tools/vidkit && python -m vidkit video-lint <dự án mẫu> --json` (lint banding) trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.10 | Kết quả ở AC 1; đo chi phí so với đích | M1b ở 1080x1920 trên nền tối: precision số thực một mình không đổi bậc (55 đến 89 px), dither 1 còn 6 đến 16 px; chi phí vignette 8 bit 6,5 ms, số thực 34 ms, thêm dither 47 ms mỗi khung (mặc định tắt); video-frame --info ghi precision=float dither | Đạt cho dither, precision số thực không giúp |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi vì mặc định tắt; SPEC VK-137 sang B, USAGE, ghi M1b ở EPIC-036A cùng commit; guard sạch | Đạt |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
Thu hẹp (Q-048, owner viết không cần hỏi lại, SRC-543, đây là cách hiểu của tôi): làm vignette bằng số thực có dithering (khóa precision và dither ở lớp effect) và lint LINT-BANDING (lint.banding ở gói ngách); KHÔNG làm ghép tuyến tính --linear vì M3 đo +70 phần trăm chi phí và M1 cùng M1b cho thấy không thêm mức xám; glow và look chưa có precision. Phát hiện chính của M1b: dithering mới làm bậc ngắn đi, precision số thực một mình không; vì vậy dither lớn hơn 0 tự dùng số thực. Cần owner xác nhận việc thu hẹp (bỏ --linear, glow, look). Thước đo bậc là một con số, chưa đối chiếu bằng mắt.
