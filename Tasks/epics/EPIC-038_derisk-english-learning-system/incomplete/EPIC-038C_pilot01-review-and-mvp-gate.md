# EPIC-038C — Nghiệm thu Pilot 01, test người học thử & quyết định mở MVP 20 cụm (AMN-15)

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** High — Đánh giá phản hồi thực tế về *Active Recall* (`A39`), *Natural English* (`A38`) và cân đối tải `C3` giữa `4` ngách (`R-42`)
**Readiness:** Draft — chờ [EPIC-038B](EPIC-038B_pilot01-production-and-timebox.md)
**Source:** Owner, 2026-12-02 ([D-204](../../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md))
**Risk:** 🟡 — Đảm bảo không mở rộng sang `12–16` video nếu chưa chứng minh `KPI-7` nằm trong phần tải bền vững
**Size:** S — Nghiệm thu, tổng hợp số đo và trình quyết định tiếp theo
**Epic:** [EPIC-038](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-038B](EPIC-038B_pilot01-production-and-timebox.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi Pilot 01 hoàn tất dựng và có số giờ thực tế `KPI-7`, nhiệm vụ này trình owner kiểm tra bản dựng trên điện thoại, thu thập phản hồi nghe thử ban đầu (hoặc số liệu đăng thử nếu owner quyết định tạo kênh), và chốt xem `AMN-15` có đủ điều kiện mở tiếp chuỗi `MVP 20` cụm (`12–16` video) hay cần tạm dừng 1 ngách khác để bảo vệ `C3`.

### 1.2 Core problems (`PRB-3`, `PRB-4`)
Xem [Discover AMN-15 §2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [EPIC-038B](EPIC-038B_pilot01-production-and-timebox.md) | `Results.md` & bản dựng Pilot 01 | Authoritative | Sau `EPIC-038B` |
| [Clarify](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) | §5.1 (`C3`, `C7`), §6.1 (`AC3`, `AC6`) | Authoritative | v2.3+ |

### 1.4 Scope
- **In-scope:** Nghiệm thu `HG-3` Pilot 01 trên điện thoại, tổng hợp kết quả `A38`, `A39`, `A41`, `A43` (và `A42` nếu có dữ liệu chuỗi), trình owner phương án đi tiếp (`mở MVP 20 cụm kèm phân bổ C3` / `chỉnh format` / `tạm dừng`).
- **Out-of-scope:** Tự ý tạo kênh hay đăng công khai khi chưa có phê duyệt của owner (`C7`).
- **Invariants to preserve:** Không hạ tiêu chí chất lượng hoặc bỏ qua kiểm tra tải `C3`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Cập nhật trạng thái giả định | `A38`, `A39`, `A41`, `A43` có kết luận kèm bằng chứng đo (`Holds / False / Open`) | PRB-3, PRB-4 |
| CR-2 | Quyết định rõ ràng cho `MVP 20` cụm | Có lựa chọn có căn cứ số đo về tải `C3` giữa `4` ngách | PRB-4, R-42 |

## 3. Acceptance criteria
- [ ] 1. Owner hoàn tất kiểm tra bản dựng Pilot 01 trên điện thoại (`HG-3`, `A38`, `A39`, `A41`) và ghi kết quả vào `08_FINAL_QC.md`.
- [ ] 2. Cập nhật trạng thái `A38`, `A39`, `A41`, `A43` trong [Docs/README.md §6](../../../../Docs/README.md#6-assumption-log) và đánh giá tải `C3` (`R-42`, `KPI-7`, `AC3`).
- [ ] 3. Trình quyết định cho owner về việc mở `MVP 20` cụm (`12–16` video, `A42`, `R-45`, `AC6`), chỉnh sửa định dạng, hay tạm dừng ngách.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tổng hợp bằng chứng từ `EPIC-038B` và trình owner chốt hướng tiếp theo.
- **Rationale:** Bảo đảm mọi mở rộng quy mô chỉ diễn ra sau khi có bằng chứng thật từ Pilot 01.
- **Decision / authority reference:** [D-204](../../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `08_FINAL_QC.md` & `Results.md` | Ghi nhận kết quả nghe/xem thử của owner trên Pilot 01 | Kết luận `A38`, `A39`, `A41`, `A43` |
| 2 | `Docs/README.md §6` & `Approach §7` | Cập nhật trạng thái giả định & rủi ro theo số đo thật | Đồng bộ sổ dự án |
| 3 | Trình owner | Đưa các phương án mở `MVP 20` cụm hoặc sắp xếp lại `4` ngách trong `C3` | Quyết định tiếp theo của owner |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu owner muốn đăng thử Pilot 01 lên kênh mới để đo `KPI-1..3`, mở câu hỏi tạo tài khoản (`C7`) thành bước riêng trước khi đăng.
- **Stop conditions:** Pilot 01 chưa dựng xong ở `EPIC-038B`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/README.md §6`, `Approach §7` | Cập nhật trạng thái giả định & rủi ro của `AMN-15` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc `08_FINAL_QC.md` của Pilot 01 | Có chữ ký/ghi nhận kiểm tra của owner | Not done | Not done |
| 2 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi cập nhật giả định/rủi ro | Not done | Not done |
| 3 | Kiểm `Docs/README.md §1a` | Có phương án trình owner cho `MVP 20` cụm | Not done | Not done |

- **Independent review:** Chờ sau khi thực hiện (`D-041`).
