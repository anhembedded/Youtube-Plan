# EPIC-034D — Dải khung, gọi theo cảnh, thu nhỏ, tờ ghép và dải chuyển động trong `video-frame`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — thêm cờ cho lệnh đã có và nối tờ lưới của `video-review`.
**Readiness:** Draft — chờ thiết kế (EPIC-034A, EPIC-034B).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — dùng mã vẽ khung đã có; ảnh vàng không đổi.
**Size:** M — nhiều cờ, một đầu ra tờ ghép.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
`video-frame --at` nhận danh sách giây gõ tay và ghi mỗi khung một PNG đủ khổ. Xem 10 giây, cứ 0,5 giây một khung, cần gõ 20 số và mở 20 tệp. `GridSheetMaker` của `video-review` đã ghép được tờ lưới.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem một đoạn hay một chuyển động tốn nhiều ảnh lớn | Không có bước thời gian, gọi theo cảnh, thu nhỏ hay tờ ghép | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `add_frame_arguments`, `StandardFrameCommand.run` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | `GridSheetMaker` | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/models/options.py` | `FrameOptions` | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** cờ theo thiết kế (khoảng thời gian, bước, cảnh, thu nhỏ, tờ ghép, dải chuyển động); test; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** so trước sau (EPIC-034G); dữ liệu của khung (EPIC-034E).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit; `video-frame --at` cũ chạy như trước.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một lệnh, một ảnh cho một đoạn | 10 giây bước 0,5 ra 1 tờ có in giây trên từng ô; thời gian trong ngưỡng của thiết kế | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Một lệnh vẽ dải khung theo khoảng và bước, hoặc theo cảnh, ra một tờ ghép có in giây trên từng ô (CR-1).
- [ ] 2. Cờ thu nhỏ và dải chuyển động chạy được trên một dự án dọc và một dự án ngang thật; số đo thời gian ghi trong Notes.
- [ ] 3. Trần số khung của thiết kế được giữ; vượt trần là lỗi có `fix`.
- [ ] 4. Lệnh hay cờ mới có hàng trong `tools/vidkit/docs/USAGE.md` §2 và được nêu trong hướng dẫn `.agents/skills/use-vidkit/SKILL.md`, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** chưa khóa; EPIC-034A chọn phương án và điền mục này, §4.2 và §4.3 trước khi đặt `Ready`.
- **Rationale:** thiết kế trước, rồi mới viết mã (EPIC-034 §1).
- **Decision / authority reference:** SRC-530; `D-nnn` của EPIC-034A.

### 4.2 Execution plan
EPIC-034A điền khi khóa thiết kế.

### 4.3 Conditional handling and stop conditions
EPIC-034A điền khi khóa thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Cờ mới của `video-frame`, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |
| 4 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 4 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
