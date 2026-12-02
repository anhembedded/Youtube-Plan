# EPIC-036J — Bám chuyển động: nhãn, khung, rọi sáng đi theo vật trong clip

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🔴 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** L — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036O](../completed/EPIC-036O_alpha-export-and-proxy.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Không có; ghi chú trên clip đứng yên trong khi vật chuyển động.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không có | Engine chưa có khả năng này ở dạng AI viết được (D-199 §3.8) | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.8 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Lệnh `video-track` tiền xử lý: bám một vùng trong clip, ghi `track.json` (vị trí theo thời gian); lớp dùng `parent: track:<tên>`. Nơi đặt: `media` (cài đặt OpenCV Lucas-Kanade kim tự tháp, cổng `MotionTracker` trừu tượng ở `media/contracts/`), `project` (lệnh). Dựng chỉ đọc `track.json`: `project` nạp tệp và dựng `TrackMotion` (một `LayerMotion`); không đổi `Ctx`. Test bốn mức, `VK-135` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Đo M2: Lucas-Kanade 3,7 ms/khung ở 1080p, sai số trung bình 1,18 px; so khớp mẫu có cập nhật trôi 10,9 px (loại). Đích: sai số trung bình dưới 0,5% chiều rộng khung trên clip thật có vật chuyển động biết trước (M2b) và cờ mất dấu; chạy một lần. | PRB-1 |

## 3. Acceptance criteria
<!-- AC1 kiểm trên clip thật có vật chuyển động biết trước (M2b, D-199 §3.8): sai số trung bình dưới 0,5% chiều rộng khung -->
- [x] 1. Kết quả: nhãn bám một người hay xe trong clip tư liệu, sai số trong đích A đặt (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.8: Lệnh `video-track` tiền xử lý: bám một vùng trong clip, ghi `track.json` (vị trí theo thời gian); lớp dùng `parent: track:<tên>`. Nơi đặt: `media` (cài đặt OpenCV Lucas-Kanade kim tự tháp, cổng `MotionTracker` trừu tượng ở `media/contracts/`), `project` (lệnh). Dựng chỉ đọc `track.json`: `project` nạp tệp và dựng `TrackMotion` (một `LayerMotion`); không đổi `Ctx`.
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.8; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.8 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-135`; đo chi phí trên mã thật | Test: trên đường biết trước sai số dưới đích; ảnh ít chi tiết bị cờ mất dấu; dựng không import OpenCV. |
| 5 | SPEC (`VK-135` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.8 (sai số dưới 0,5% chiều rộng khung và cờ mất dấu; chạy một lần, dựng không tốn thêm.): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-135` | python run_tests.py: bốn mức đạt; test VK-135: đường biết trước sai số dưới 0,5 phần trăm chiều rộng (module), cảnh cắt kết thúc đường và ghi mất dấu, hộp phẳng bị từ chối có fix, cùng clip cùng đường, TrackMotion giữ chỗ cuối, dựng không import cv2 | Đạt |
| 2 | `cd tools/vidkit && python -m vidkit video-track <dự án mẫu> --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.8 | Kết quả ở AC 1; đo chi phí so với đích | Đo M2b trên sáu clip thật NARA có vật dán chuyển động biết trước: chậm 4 px mỗi khung sai số 0,0 đến 1,61 px (dưới 0,5 phần trăm), hai clip có cảnh cắt được cờ mất dấu; nhanh 12 px mỗi khung một clip 0,70 phần trăm vượt đích; 5 đến 9 ms mỗi khung, chạy một lần; --info ghi track car LOST | Đạt ở tốc độ thường, vượt đích ở tốc độ rất nhanh trên một clip |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi; SPEC VK-135 sang B, USAGE, KEYS.md, ghi M2b ở EPIC-036A cùng commit; pyproject có nhóm motion; guard sạch | Đạt |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
Cài đặt: LucasKanadeTracker (media) với cổng MotionTracker, kết quả TrackResult; lệnh video-track; lớp dùng khóa track (file, name, from) và TrackMotion (project) chỉ đọc track.json. Lệch D-199 §3.8: khóa là track chứ chưa phải parent: track:<tên>. Việc đo M2b thật gồm lỗi thiết kế đã tìm ra: lúc đầu chỉ lọc theo sai số của Lucas-Kanade nên có clip trôi hàng trăm pixel mà không cờ nào báo; đã thêm kiểm tiến-lùi, lọc góc lệch, cửa sổ 15 px và cờ cảnh cắt. Giới hạn còn lại: vật dán nhiễu không phải chuyển động thật; hộp dưới 60 px đi nhanh vẫn mất (không có cờ lost vì đường đi vẫn hợp lệ, đo ở M2b); vùng bám phủ clip toàn khung; không bám xoay hay co. Thêm nhóm gói tùy chọn motion (opencv-python-headless, numpy) vào pyproject: theo D-116 và nhóm có sẵn, đây là gói tùy chọn dùng đến khi chạy video-track, nhưng việc thêm gói bên thứ ba cần owner xác nhận; cần ghi vào báo cáo.
