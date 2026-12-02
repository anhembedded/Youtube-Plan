# EPIC-036B — Tổng hợp DA-10, chấm Niche-Criteria, đối chiếu Clarify và đề xuất Gate 2 (AMN-15)

**Status:** ✅ Done (2026-12-02)
**Task type:** Research
**Reasoning demand:** High — Tổng hợp phản chứng hệ thống (`DA-10`), đánh giá rủi ro tải `4` ngách trong `C3` và trình khuyến nghị Gate 2 cho owner
**Readiness:** Ready — Đã xong [EPIC-036A](../completed/EPIC-036A_research-areas.md) (`SRC-544.tsv` và `DA-1..DA-9`)
**Source:** Owner, 2026-12-02 ([D-199](../../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md), [SRC-542](../../../../Docs/README.md#7-source-register))
**Risk:** 🟡 — Cần phản chứng thẳng thắn xem `AMN-15` có gây quá tải `35 giờ/tuần` (`C3`) hoặc vi phạm `R-17` nếu vào De-risk hay không
**Size:** S — Tổng hợp và đồng bộ chỉ mục từ kết quả `EPIC-036A`
**Epic:** [EPIC-036](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-036A](../completed/EPIC-036A_research-areas.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-036A` thu thập xong bằng chứng `DA-1..DA-9`, nhiệm vụ này hoàn tất phản chứng (`DA-10`), chấm 4 lớp [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md), truy vết toàn bộ mã hiệu lực của `Clarify.md`, ghi nhận rủi ro `R-n` vào `Approach §7` và giả định `A-n` vào `Docs/README.md §6`, đồng thời trình khuyến nghị Gate 2 (kèm đánh giá phân bổ công suất `C3` giữa `4` ngách).

### 1.2 Core problems (`PRB-1..PRB-6`)
Xem [Discover AMN-15 §2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Discover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) | §4 (`DA-1..DA-9` sau `EPIC-036A`) | Authoritative | Sau `EPIC-036A` |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §1 (4 lớp & phản chứng), §5 (truy vết Clarify) | Authoritative | v1.4 |
| [Clarify](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) | Toàn bộ mã hiệu lực | Authoritative | v2.10+ (`C3 = 35 giờ/tuần`) |
| [Approach](../../../../Docs/Project-Management/Initiation-phase/Approach.md) | §7 (Risk Register) | Authoritative | v0.6 |

### 1.4 Scope
- **In-scope:** Hoàn tất `DA-10`, khóa phân tách giả thuyết kiểm chứng được ở Discover (`H1`, `H2`, `H6`) vs chuyển De-risk (`H3`, `H4`, `H5`), hoàn tất §5–§8 của `Discover.md`, cập nhật `Niche.md`, `Approach §7`, `Docs/README.md`, `Docs/Niches/README.md`, `Candidate-Comparison-2026-11.md`, `Discover.md §3` và `Tasks/README.md`.
- **Out-of-scope:** Mọi công việc De-risk (lập `Channel/`, kịch bản thử, giọng AI, quay/dựng video, xây `Vocabulary Database`, kế hoạch `30` video) trước khi owner duyệt Gate 2.
- **Invariants to preserve:** Không có ô `✅` nào thiếu bằng chứng từ mảng `DA` tương ứng; mỗi rủi ro mới có mã `R-n` ở `Approach §7`; đề xuất Gate 2 nêu rõ phương án phân bổ tải `C3 = 35 giờ/tuần` cho `4` ngách.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ 4 lớp chấm & truy vết Clarify | 100% tiêu chí `Niche-Criteria` và mọi nhóm mã `Clarify §5` có trạng thái rõ | PRB-1..6 |
| CR-2 | Nhất quán toàn bộ chỉ mục | `status_page.py` và `check_docs.py --diff` đạt `0` lỗi | — |

## 3. Acceptance criteria
- [x] 1. `DA-10` (3 câu hỏi bác bỏ, 3 bẫy hệ thống, `TR-1..TR-5`), bảng 4 lớp `Niche-Criteria` và bảng `Đối chiếu Clarify` hoàn chỉnh trong [Discover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md).
- [x] 2. Các giả định rủi ro nhất và rủi ro mới được ghi đầy đủ vào `Docs/README.md §6` và `Approach §7`.
- [x] 3. Cập nhật đồng bộ [Niche.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Niche.md), [Docs/Niches/README.md](../../../../Docs/Niches/README.md), [Candidate-Comparison](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/Candidate-Comparison-2026-11.md), `Discover.md §3` và trình đề xuất Gate 2 cho owner.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tổng hợp và phản chứng từ kết quả `EPIC-036A`, sau đó đồng bộ chỉ mục dự án.
- **Rationale:** Bảo đảm quyết định Gate 2 của owner dựa trên bằng chứng đo thực tế và đánh giá công suất thực cho 4 ngách.
- **Decision / authority reference:** [D-199](../../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md` & `Niche.md` | Hoàn thiện §4 (`DA-10`), §5–§8 và tóm tắt ngách |
| `Approach.md`, `Docs/README.md`, `Docs/Niches/README.md`, `Discover.md`, `Candidate-Comparison-2026-11.md`, `Tasks/README.md` | Đồng bộ rủi ro, giả định, bảng so sánh, trạng thái ngách và bảng công việc |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc `Discover.md` §4 (`DA-10`), §5, §6 | Đủ 3 phần bác bỏ, 4 lớp và mọi mã Clarify | [Discover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) (`v1.0`) | Pass |
| 2 | Đối chiếu `Docs/README.md §6` và `Approach §7` | Mọi mã `A-n` và `R-n` khớp hai chiều | `A38..A43`, `R-42..R-47` | Pass |
| 3 | Chạy `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py --diff --skip-tests` | Exit code `0`, `0` lỗi trên các tệp thay đổi | Kiểm tra cuối phiên (`2026-12-02`) | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md) cho tới khi owner chỉ định.

## Notes (written when done)
Hoàn tất 2026-12-02: tổng hợp `DA-10`, chấm 4 lớp `Niche-Criteria`, đối chiếu toàn bộ mã Clarify, ghi `R-42..R-47`, `A38..A43`, `DS-25`, cập nhật `Candidate-Comparison` và trình owner **Gate 2 PASS có điều kiện** cho góc `SL-04` (phạm vi De-risk bước 1 chỉ `1` spike giọng AI + `1` Pilot đo `KPI-7`, chưa mở `MVP 20` cụm nếu chưa rà `C3`).
