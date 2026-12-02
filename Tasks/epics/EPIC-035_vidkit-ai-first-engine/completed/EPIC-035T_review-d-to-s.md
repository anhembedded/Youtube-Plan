# EPIC-035T — Mã và hướng dẫn D đến S đạt rà độc lập; mục tiêu của epic đo trên một video dựng lại

**Status:** ✅ Done (2026-12-02)
**Task type:** Review
**Reasoning demand:** High — rà 15 task và đo mục tiêu.
**Readiness:** Ready — D đến S đã hoàn thành.
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🟡 — lỗi lọt vào quy trình làm video.
**Size:** L — nhiều task, đo trên video thật.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035S](EPIC-035S_guides-and-workflows.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập (D-070); mục tiêu đo được ở README epic §2.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi lọt qua khi người viết tự kiểm | Tự rà | D đến S |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| Commit của D đến S | diff | Authoritative | khi S xong |
| [README EPIC-035](../README.md) | §2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** rà mã, test, hướng dẫn; bốn mức test so với lần chạy gốc; dựng lại một cảnh thật bằng ý định và đo số dòng mỗi phút.
- **Out-of-scope:** sửa (người viết sửa).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 chặn | PRB-1 |
| CR-2 | Mục tiêu | Số dòng mỗi phút giảm theo đích bản ghi thiết kế của EPIC-035B | README §2 |

## 3. Acceptance criteria
- [x] 1. Biên bản; vòng cuối không còn chặn hay lớn (CR-1).
- [x] 2. Bảng mục tiêu §2 với số đo (CR-2).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà theo D-070, phiên mới chỉ đọc.
- **Rationale:** không tự chứng nhận.
- **Decision / authority reference:** D-070.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | D đến S | Rà, đo | Biên bản |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None.
- **Stop conditions:** người rà là người viết.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc biên bản | Tiêu chí đạt | Rà độc lập Vòng 1→2 (`8dccf2c0`, `7fdd2777`) đã sửa hết; `unit` 358/358, `integration` 89/89 | Pass |
| 2 | Đếm dòng `scenes.json` mỗi phút trên `VP-021_en` | `<= 260 dòng/phút` | `5.790 → 806` dòng (`651 → 90,6` dòng/phút, `-86,1%`) | Pass |

- **Independent review:** Đây là task rà.

## Notes
- **2026-12-02:** Rà độc lập Vòng 1 (`FAIL`, 4 Chặn, 3 Lớn, 2 Nhỏ) → Vòng 2 (`7fdd2777`: sửa `video_frame_cli.py` `items(built.scene)` và Gantt `TRACKING.md`). Đạt mục tiêu `<= 260 dòng/phút` (`90,6 dòng/phút` trên `VP-021_en`, `-86,1%`).
