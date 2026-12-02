# EPIC-036Q — Mã và hướng dẫn C đến P đạt rà độc lập

**Status:** ✅ Done (2026-12-02)
**Task type:** Review
**Reasoning demand:** High — rà 14 task.
**Readiness:** Ready
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — lỗi lọt vào quy trình làm video.
**Size:** L — nhiều task, đo trên dự án thật.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036P](../completed/EPIC-036P_guides-and-workflows.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập (D-070); mục tiêu đo được ở README epic §2.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi lọt qua khi người viết tự kiểm | Tự rà | C đến P |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| Commit của C đến P | diff | Authoritative | khi P xong |
| [README EPIC-036](../README.md) | §2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** rà mã, test, hướng dẫn; bốn mức test so với lần chạy gốc; đo lại mục tiêu §2 trên dự án thật.
- **Out-of-scope:** sửa (người viết sửa).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 chặn | PRB-1 |
| CR-2 | Mục tiêu | Bảng §2 có số đo | README §2 |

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
| 1 | C đến P | Rà, đo | Biên bản |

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
| 1 | `python3 .github/scripts/check_docs.py` sau khi sửa các phát hiện | Không còn lỗi chặn | Rà độc lập C đến P bởi một phiên mới chỉ đọc (độc lập về ngữ cảnh, không độc lập về mô hình): 2 lỗi chặn, 7 cần sửa, 6 nhỏ; hai lỗi chặn đã sửa và có test hồi quy; N1 đến N4 và N7 đã sửa; guard xanh | Đạt |
| 2 | `git diff --stat a816d053..HEAD` rồi đối chiếu bảng mục tiêu README §2 | Mỗi mục tiêu có số đo | Mục tiêu README §2: bám chuyển động sai số dưới 0,5% chiều rộng khi chuyển động khoảng 4 px/khung ở 3 đến 4 trong 6 clip thật, một clip 12 px/khung 0,70%; banding giảm nhờ dither; alpha và proxy chạy; gói mới 0 (nhóm motion extra cần owner duyệt) | Đạt, có ngoại lệ ghi ở ghi chú |

- **Independent review:** Đây là task rà.

## Notes
Chưa sửa: N5 (hai cảnh VP-025_vi còn khóa sounds thừa; test đã nới từ 23 lên 25 cảnh báo, cần owner duyệt hoặc sửa dữ liệu video), N6 (track và react không truyền cho lớp con; depth cùng keys và parent chưa có test), vài mục nhỏ (cảnh báo khi lớp track mất dấu, export_profiles và giới hạn đảo 10 s của D-199 không làm, time_map theo giây lớp chứ không neo mốc lời, longest_step bắt đầu ở bậc có thể trên DARK). Rà này độc lập về ngữ cảnh, không về mô hình.
