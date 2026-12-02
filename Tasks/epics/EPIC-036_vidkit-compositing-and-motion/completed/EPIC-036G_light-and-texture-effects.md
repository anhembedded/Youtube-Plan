# EPIC-036G — Bộ hiệu ứng ánh sáng và chất liệu dùng chung

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036F](../completed/EPIC-036F_trim-path-and-write-on.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Glow, chớp sáng chỉ nằm trong vài FX riêng (bản đồ, chớp pháo).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Glow, chớp sáng chỉ nằm trong vài FX riêng (bản đồ, chớp pháo). | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.5 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Hiệu ứng có tên gắn được vào mọi lớp: `glow`, `film-grain`, `vignette`, `light-sweep`, `chromatic-offset`; khoá `fx: [{name, ...}]` hay `look` của gói. Nơi đặt: `fx` (mỗi hiệu ứng một lớp trong `impl/`, đăng ký thành `FX-nn` mới, cùng bảng `fx/README.md`). Test bốn mức, `VK-132` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Glow dựng ở nửa độ phân giải; grain từ bảng nhiễu sinh sẵn theo hạt giống. Đích: dưới +15% mỗi hiệu ứng khi bật, 0% khi tắt. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: một ảnh tư liệu có glow và light leak, chữ phía trên đọc được (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.5: Hiệu ứng có tên gắn được vào mọi lớp: `glow`, `film-grain`, `vignette`, `light-sweep`, `chromatic-offset`; khoá `fx: [{name, ...}]` hay `look` của gói. Nơi đặt: `fx` (mỗi hiệu ứng một lớp trong `impl/`, đăng ký thành `FX-nn` mới, cùng bảng `fx/README.md`).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.5; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.5 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-132`; đo chi phí trên mã thật | Test: mỗi hiệu ứng có ảnh vàng; hạt giống cố định cho ảnh y hệt; hợp đồng `Layer` chạy tự động cho hiệu ứng mới (VK-47). |
| 5 | SPEC (`VK-132` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.5 (dưới +15% mỗi hiệu ứng khi bật, 0% khi tắt.): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-132` | Bốn mức test đạt (check_docs chạy unit, module, integration, regression); test mang tên VK-132 ở unit, integration; ảnh vàng FX-17 không đổi sau khi tách grain và vignette sang `surface_texture.py` | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.5 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json`: `detail` ghi `effects: vignette amount=0.4 ; glow radius=10 …`. Chi phí đo trên khung ngẫu nhiên 1080x1920 trên máy thử: glow ≈28 ms, grain ≈12, vignette ≈6, light-sweep ≈13, chromatic ≈7 (so với 116 ms của EPIC-036A, chỉ mang tính chỉ báo) | Pass (glow vượt đích 15%) |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi (regression sạch); lớp `effect` mặc định không có nên không đổi gì khi không dùng | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong 5 hiệu ứng ở lớp `fx: effect` (không phải `fx: [...]`, vì `fx` đã là khóa loại lớp). Lệch so với D-199 §3.5: (1) không đăng ký thành `FX-nn` mới trong `fx/README.md` (lớp `effect` đứng như `adjust` và `null`); (2) mặc định theo ngách (`pack`) chưa nối, số mặc định nằm ở bảng của `StandardLightEffects` và ghi rõ nguồn; (3) glow ≈28 ms/khung (≈24% so với 116 ms), vượt đích 15%, nên để mặc định tắt và dựng ở 1/16 điểm ảnh. Grain và vignette đã tách khỏi FX-17 vào `surface_texture.py`, FX-17 gọi lại, ảnh vàng không đổi.
- **Rà độc lập C–K (2026-12-02):** chữ 'guard chạy integration' ở Notes đúng từ commit task H trở đi (trước đó thư mục `tests/integration/project/` thiếu `__init__.py`). Đã thêm kiểm số ngoài khoảng cho `strength` và số đo độ sáng trung bình mỗi hiệu ứng (`golden/epic036_effect_means.json`). Glow dựng ở 1/16 điểm ảnh, không phải 1/2 như D-199 viết.
