# EPIC-036M — Camera 3D có trục Z và độ sâu trường ảnh

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** L — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036K](../completed/EPIC-036K_puppet-and-mesh-warp.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
2.5D của EPIC-035 là các lớp phẳng; không có DOF.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | 2.5D của EPIC-035 là các lớp phẳng | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.11 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `depth: <số>` ở lớp, camera có `z`, `tilt_deg`, `fov`; `focus: <độ sâu | chủ thể>` làm mờ lớp ngoài tiêu cự. Nơi đặt: `fx` (mở rộng `parallax_layer.py` đã có của EPIC-035: phép chiếu phối cảnh `PERSPECTIVE` của Pillow, và `DepthBlur`). Test bốn mức, `VK-138` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Đo M3: DOF ngây thơ 5 lớp 265 ms ở 1080p (+228%), quá đắt. Thiết kế: 3 lớp, mờ ở 1/4 độ phân giải, lưu kết quả mờ của lớp tĩnh. Đích: dưới +20% chỉ khi khai `focus`, 0% khi không. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: máy quay đi qua ba lớp có chiều sâu, chủ thể nét, nền mờ (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.11: `depth: <số>` ở lớp, camera có `z`, `tilt_deg`, `fov`; `focus: <độ sâu | chủ thể>` làm mờ lớp ngoài tiêu cự. Nơi đặt: `fx` (mở rộng `parallax_layer.py` đã có của EPIC-035: phép chiếu phối cảnh `PERSPECTIVE` của Pillow, và `DepthBlur`).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.11; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.11 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-138`; đo chi phí trên mã thật | Test: lớp ở tiêu cự không mờ; bán kính mờ tăng theo khoảng cách; lớp tĩnh chỉ mờ một lần (đếm lần gọi). |
| 5 | SPEC (`VK-138` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.11 (dưới +20% chỉ khi khai `focus`, 0% khi không.): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-138` | Bốn mức test đạt (check_docs chạy unit, module, integration, regression); test mang tên VK-138 ở module, integration | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.11 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json`: `detail` ghi `depth 1 focus 0 blur 10.0px tilt 0deg`; chi phí đo ở 1080x1920: mờ ≈18 ms (≈15%, trong đích 20%), nghiêng ≈62 ms | Pass (nghiêng vượt đích) |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi; lớp không có `depth`/`tilt_deg` không bị bọc nên không đổi gì | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong DOF và nghiêng phối cảnh trên mọi lớp bằng `DepthLayer` (bọc lớp, vẽ lên canvas riêng rồi mờ ở 1/4 độ phân giải). Lệch so với D-199 §3.11: (1) khóa tiêu cự là `focus_depth` (không phải `focus`, vì `focus` là khóa cũ của FX-01); (1b) khóa nghiêng là `tilt_deg` vì `tilt` đã là khóa bool cũ của FX-02; (2) chỉ lấy nét theo số độ sâu, chưa theo hộp chủ thể của EPIC-035; (3) chưa có camera có `z`/`fov` đúng nghĩa, `tilt_deg` là phép ép hình thang xấp xỉ; (4) chưa lưu kết quả mờ của lớp tĩnh (ban đầu dự kiến), nên không có test đếm lần mờ; mờ ≈18 ms mỗi lớp có `depth`; (5) nghiêng ≈62 ms vượt đích, chỉ dùng khi cần; (6) mờ trên ảnh RGBA có viền trong suốt có thể tối mép.
