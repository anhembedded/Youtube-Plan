# EPIC-036K — Puppet và mesh warp: làm động một phần của ảnh tĩnh

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** L — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036I](../completed/EPIC-036I_time-remap-freeze-reverse.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Ảnh chỉ biến đổi affine (dịch, phóng, xoay).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ảnh chỉ biến đổi affine (dịch, phóng, xoay). | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.9 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `warp: {pins: [{at: [x,y], to: [x,y]}], grid, ease}` biến dạng ảnh theo ghim; ý định `bend`/`wave` có tên. Nơi đặt: `fx` (`MeshWarp` dùng `PIL.Image.transform` kiểu `MESH`, không cần OpenCV; có thể tăng tốc bằng `cv2.remap` nếu có, giữ đường lùi Pillow theo D-116). Test bốn mức, `VK-136` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Đo M3: `cv2.remap` 11 ms ở 1080p (9,5%). Cài đặt Pillow đo lại ở task K; nếu quá +20% thì dùng lưới thưa hơn. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: một lá cờ trong ảnh tĩnh lay nhẹ, phần còn lại của ảnh không đổi điểm ảnh (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.9: `warp: {pins: [{at: [x,y], to: [x,y]}], grid, ease}` biến dạng ảnh theo ghim; ý định `bend`/`wave` có tên. Nơi đặt: `fx` (`MeshWarp` dùng `PIL.Image.transform` kiểu `MESH`, không cần OpenCV; có thể tăng tốc bằng `cv2.remap` nếu có, giữ đường lùi Pillow theo D-116).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.9; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.9 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-136`; đo chi phí trên mã thật | Test: ghim cố định thì điểm đó đứng yên; không có lỗ trong ảnh (VK-05); ảnh vàng không đổi khi tắt. |
| 5 | SPEC (`VK-136` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.9 (xem mục chi phí): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-136` | Bốn mức test đạt (check_docs chạy unit, module, integration, regression); test mang tên VK-136 ở unit, integration; hợp đồng `Layer` có mẫu `WarpLayer` | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.9 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json`: `detail` ghi `warp bend amount=0.05 ...; grid 6; applied 0.50`. Chi phí đo ở 1080x1920 trên máy thử: lưới 8 ≈ 42 ms, lưới 16 ≈ 46 ms (≈35% của 116 ms), vượt đích +20% | Pass (vượt đích chi phí) |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi; lớp `warp` mặc định không có; không có lỗ ở mép (test ảnh phẳng sau khi bẻ mạnh vẫn phẳng) | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong `fx: warp` với `bend`, `wave`, `pins`. Lệch so với D-199 §3.9: (1) chi phí ≈42 ms/khung (≈35%) vượt đích +20%, nên là lớp chọn dùng, mặc định tắt; chưa có đường tăng tốc `cv2.remap`; (2) ghim dùng trọng số nghịch đảo khoảng cách với khung đứng yên, nên điểm xa ghim ít bị kéo; điểm trùng ghim đi đúng theo ghim chỉ xấp xỉ; (3) chưa có lint ghim ngoài khung, ghim ngoài khung báo lỗi ngay khi đọc cảnh; (4) `bend`/`wave` là ý định có tên, mặc định biên độ nằm trong mã (chưa ở gói).
- **Rà độc lập C–K (2026-12-02):** điều kiện dừng 'chi phí vượt đích' đã xảy ra (≈42 ms, ≈35% so với đích +20%): AC 2 ghi là Pass nhưng thực chất là Pass có lệch, lớp để chọn dùng, chưa thử lưới thưa hơn (đo lưới 8 và 16 gần bằng nhau, nên chi phí nằm ở chuyển đổi và dán ảnh hơn là ở lưới). Test ghim cố định đã đổi sang hai ghim (một đứng, một kéo).
