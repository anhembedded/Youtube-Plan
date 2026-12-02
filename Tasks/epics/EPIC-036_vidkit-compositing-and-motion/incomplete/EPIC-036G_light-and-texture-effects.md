# EPIC-036G — Bộ hiệu ứng ánh sáng và chất liệu dùng chung

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Blocked — chờ bản ghi thiết kế của EPIC-036A đạt rà (EPIC-036B); DoR điền ở EPIC-036A.
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-036D (thứ tự do A chốt)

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
| Bản ghi thiết kế của EPIC-036A | mục của khả năng này | Authoritative | sau B |

### 1.4 Scope
- **In-scope:** Hiệu ứng có tên (`glow`, `light_leak`, `film_burn`, `chromatic`, ví dụ do A chốt) gắn vào lớp hay adjustment layer; cường độ từ gói; lint báo hiệu ứng che chữ. Test bốn mức, `VK-nnn` lên mốc `B`, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Trong đích của bản ghi A | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Kết quả: một ảnh tư liệu có glow và light leak, chữ phía trên đọc được (CR-1).
- [ ] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [ ] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** theo mục của khả năng này trong bản ghi của EPIC-036A.
- **Rationale:** D-196 và bản ghi của A.
- **Decision / authority reference:** bản ghi của EPIC-036A (chờ).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Theo bản ghi A | Cài đặt | Khả năng chạy |
| 2 | Test | Bốn mức | Sạch |
| 3 | Tài liệu | USAGE, `KEYS.md`, `use-vidkit` | Khớp mã |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chốt ở EPIC-036A.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt | Not done | Not done |
| 2 | Chạy trên dự án mẫu và một dự án thật | Kết quả ở AC 1 | Not done | Not done |

- **Independent review:** Rà ở EPIC-036Q.
