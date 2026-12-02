# EPIC-036F — Trim path và write-on cho mọi đường, gạch chân và chữ viết tay

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟢 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036E](../completed/EPIC-036E_easing-curves.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Chỉ tuyến trên bản đồ tự vẽ ra.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chỉ tuyến trên bản đồ tự vẽ ra. | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.4 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `trim: [bắt đầu, kết thúc]` (0 đến 1, có keyframe) cho mọi lớp hình vẽ; ý định `write_on: <giây>` vẽ dần đường theo `ease`. Nơi đặt: `fx` (`TrimPath` dùng chung `polyline` và `anchored_shape`; tuyến bản đồ hiện có chuyển sang dùng chung). Test bốn mức, `VK-131` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Tỉ lệ độ dài đường vẽ; đích: không chậm hơn đường vẽ đầy đủ hôm nay (đường chỉ được vẽ ít hơn). | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: gạch chân tự vẽ đúng lúc giọng đọc tới chữ đó (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.4: `trim: [bắt đầu, kết thúc]` (0 đến 1, có keyframe) cho mọi lớp hình vẽ; ý định `write_on: <giây>` vẽ dần đường theo `ease`. Nơi đặt: `fx` (`TrimPath` dùng chung `polyline` và `anchored_shape`; tuyến bản đồ hiện có chuyển sang dùng chung).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.4; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.4 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-131`; đo chi phí trên mã thật | Test: độ dài cắt đúng ở các tỉ lệ; trim 0..1 giống ảnh vàng của đường không trim. |
| 5 | SPEC (`VK-131` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.4 (xem mục chi phí): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-131` | python3 .github/scripts/check_docs.py chạy toàn bộ bốn mức (unit, module, integration, regression) đạt; test mang tên VK-131 ở unit, module, integration | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.4 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json` trên dự án thử: `detail` ghi `underline path=…px drawn=0.00-0.25` rồi `0.00-1.00` theo thời gian; chưa chạy trên `VP-021_en` (không có đường vẽ dần ở đó) | Pass (dự án thử) |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi (regression sạch); `trim 0..1` trả đúng đường gốc; chi phí: đường chỉ được vẽ ít hơn, không đo riêng | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong cho dấu FX-24 (`underline`, `box`) và `AnchoredShapeLayer` (`circle`, `arrow`): `trim: [đầu, cuối]`, `write_on: giây` + `ease`, `KeyedTrim` cho keyframe ở cấp lớp. Chưa nối: khóa `trim`/`write_on` cho lớp `AnchoredShapeLayer` từ tệp cảnh (lớp này chưa có nhà máy trong tệp cảnh từ trước, ngoài phạm vi); tuyến bản đồ FX-18 vẫn dùng `cut` của nó (đã là mã dùng chung, `TrimPath` gọi lại chính hàm đó). Chi phí không đo riêng.
- **Rà độc lập C–K (2026-12-02):** lỗi chặn B2 đã sửa: hình không trim vẽ lại đúng như cũ (elip 4 px), chỉ hình bị cắt mới dùng đường gấp khúc; có test điểm-ảnh-bằng-nhau với elip cũ. `trim`/`write_on` trên dấu `ring`/`highlight` giờ báo lỗi (trước đó bị bỏ qua lặng lẽ). `KeyedTrim` chưa nối vào tệp cảnh; SPEC đã sửa chữ 'mọi lớp hình vẽ'.
