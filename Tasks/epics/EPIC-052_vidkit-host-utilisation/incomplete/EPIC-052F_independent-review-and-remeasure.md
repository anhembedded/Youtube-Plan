# EPIC-052F — Rà soát độc lập và đo lại hai video

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** High — phải tìm lỗi vòng đời bộ nhớ và lệch hình mà test không bắt
**Readiness:** Draft — chờ các task cài đặt xong
**Source:** Owner, chat 2026-12-16: *"tạo epic push, tui sẽ làm sau"*, sau khi đọc bản soát hiệu năng
**Risk:** 🟢 — chỉ đọc và đo
**Size:** S — một lượt rà, hai video đo lại
**Epic:** [EPIC-052](../README.md)
**Gate:** Validate
**Depends on:** [EPIC-052A](EPIC-052A_map-and-still-layer-waste.md), [EPIC-052C](EPIC-052C_implement-frame-transport-and-ram.md), [EPIC-052D](EPIC-052D_implement-review-passes-and-scene-cache.md), [EPIC-052E](EPIC-052E_gpu-sampler-and-warper.md) (bỏ `E` nếu `Q-055` bị từ chối)

---

## 1. Context and problem

### 1.1 Context
[D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md) yêu cầu người rà khác người viết. Các mục tiêu của epic suy từ bản vá thử, nên phải đo lại trên mã thật.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết mã thật có đạt số của bản thử không | Bản thử không đi qua dòng lệnh, không xử lý lỗi, và mỗi cấu hình chỉ đo một lần | C3, AC3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Epic README](../README.md) | §2 | Authoritative | Mục tiêu |
| [Bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) | §1, §2 | Authoritative | Mốc 2026-12-16, `eb76d33e` |
| `tools/vidkit/docs/reviews/design_epic052.md` | Cả tệp | Authoritative | Do `EPIC-052B` tạo |

### 1.4 Scope
- **In-scope:** rà mã của `A`, `C`, `D`, `E`; đo lại `VP-040_en` và cả video `VP-039_en`; cập nhật bản soát.
- **Out-of-scope:** sửa mã.
- **Invariants to preserve:** đo trên cùng máy, lúc máy yên, không có việc Git chạy nền.

## 2. Evaluation criteria (CR-1, CR-2...)
Các mục tiêu ở [Epic README](../README.md) §2.

## 3. Acceptance criteria
- [ ] 1. Mỗi mục tiêu của epic có số đo mới, mỗi cấu hình ít nhất ba lần, ghi trung vị (C3).
- [ ] 2. Phát hiện được xếp loại chặn, cần sửa, nhỏ; không còn lỗi chặn (AC3).
- [ ] 3. Người rà đã xem trực tiếp tờ ảnh theo thời gian của cảnh bản đồ và một cảnh có lớp phủ (AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** một người rà có ngữ cảnh mới, chỉ đọc đầu vào ở mục 1.3 và phần mã đã đổi.
- **Rationale:** độc lập với người viết.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Mã đã đổi | Rà theo thiết kế: vòng đời bộ nhớ, khóa đệm, đường lùi | Danh sách phát hiện |
| 2 | Hai video | Đo lại theo bảng §1 của bản soát | Trung vị ba lần |
| 3 | `tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md` | Thêm mục kết quả sau epic | Bảng trước và sau |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** mục tiêu hụt dưới 10 % thì ghi lại và hỏi owner có nhận không.
- **Stop conditions:** hình lệch ở task không được phép lệch.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md` | Mục kết quả sau epic |
| Notes của task này | Bản ghi rà soát |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m vidkit video-make <dự án> --quality final --accept` với các lựa chọn của từng mục tiêu, ba lần | Đạt mục tiêu §2 của epic | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py --full` và đọc mã | Xanh, không còn lỗi chặn | Not done | Not done |
| 3 | Mở tờ ảnh đã dựng | Không có lỗi nhìn thấy | Not done | Not done |

- **Independent review:** chính là task này.

## Notes (written when done)
Not done.
