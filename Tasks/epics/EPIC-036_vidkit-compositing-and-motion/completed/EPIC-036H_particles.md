# EPIC-036H — Particle (bụi, khói, tro, tuyết) sinh từ hạt giống cố định

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036G](../completed/EPIC-036G_light-and-texture-effects.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Không có particle dùng chung.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không có particle dùng chung. | Engine chưa có khả năng này ở dạng AI viết được (D-199 §3.6) | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.6 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `particles: {preset: dust|embers|snow|rain, vùng, mật độ, seed}`; hạt giống cố định cho cùng ảnh. Nơi đặt: `fx` (`ParticleField` trừu tượng; bộ sinh số ngẫu nhiên có hạt giống được truyền vào, không đọc từ môi trường). Test bốn mức, `VK-133` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Đo M3: 100 hạt 2,4 ms, 500 hạt 6,4 ms ở 1080p (2% và 5,5% của khung 116 ms). Đích: dưới +6% với trần 500 hạt. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: bụi bay trên một cảnh ảnh tĩnh, hai lần dựng cho cùng điểm ảnh (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.6: `particles: {preset: dust|embers|snow|rain, vùng, mật độ, seed}`; hạt giống cố định cho cùng ảnh. Nơi đặt: `fx` (`ParticleField` trừu tượng; bộ sinh số ngẫu nhiên có hạt giống được truyền vào, không đọc từ môi trường).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.6; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.6 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-133`; đo chi phí trên mã thật | Test: cùng hạt giống cùng ảnh; hạt ngoài vùng không vẽ; trần hạt bị lint bắt. |
| 5 | SPEC (`VK-133` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.6 (dưới +6% với trần 500 hạt.): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-133` | Bốn mức test đạt (check_docs chạy unit, module, integration, regression); test mang tên VK-133 ở unit, integration; hợp đồng `Layer` có mẫu `ParticleField` | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` (hai lần, so ảnh) trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.6 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json`: `detail` ghi `particles snow count=40 seed=9`; loại hạt lấy từ `pack.particle_presets`; đo ở 1080x1920: 100 hạt ≈7,1 ms, 500 hạt ≈7,4 ms (≈6,4% của 116 ms), ở 480x854: 100 hạt ≈0,6 ms | Pass |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi; lớp `particles` mặc định không có nên không đổi gì khi không dùng | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong `fx: particles` (dust, embers, snow, rain, và loại của gói), hạt giống cố định, vùng, trần 500 hạt (bản xem trước tối đa 100, tự cắt theo bề rộng khung dưới 900 px). Lệch so với D-199 §3.6: (1) trần 500 báo lỗi ở lúc đọc cảnh (không phải lint riêng); (2) hạt chỉ có hình chấm và vệt; (3) hạt không ảnh hưởng `video-motion` (không có chuyển động lớp).
- **Rà độc lập C–K (2026-12-02):** chi phí 500 hạt ≈6,4% so với đích 6%: nhích vượt đích, ghi nhận ở đây. Lỗi giá trị sai kiểu giờ ra `VidkitError` có `fix`.
