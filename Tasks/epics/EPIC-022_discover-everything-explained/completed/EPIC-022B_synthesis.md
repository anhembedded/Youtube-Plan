# EPIC-022B — Tổng hợp DA-10, chấm Niche-Criteria, đối chiếu Clarify và đề xuất Gate 2 (AMN-14)

**Status:** ✅ Done (2026-11-26)
**Task type:** Research
**Reasoning demand:** High — Tổng hợp phản chứng hệ thống, rủi ro và khuyến nghị Gate 2 cho owner
**Readiness:** Ready — Đủ dữ liệu từ `EPIC-022A`
**Source:** Owner, 2026-11-26 ([D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [SRC-478](../../../../Docs/README.md#7-source-register))
**Risk:** 🟡 — Đảm bảo đối chiếu trung thực với trần `C3` và giới hạn 2 ngách đang hoạt động
**Size:** S — Tổng hợp và đồng bộ chỉ mục từ kết quả `EPIC-022A`
**Epic:** [EPIC-022](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-022A](../completed/EPIC-022A_research-areas.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-022A` thu thập xong bằng chứng cho `DA-1..DA-9`, nhiệm vụ này thực hiện lớp phản chứng (`DA-10`), chấm 4 lớp của `Niche-Criteria`, truy vết ngược về toàn bộ mã hiệu lực của `Clarify.md`, đăng ký rủi ro `R-37..R-41` và giả định `A33..A37`, và lập đề xuất Gate 2 trình Owner.

### 1.2 Core problems (`PRB-1..PRB-5`)
Xem [Discover AMN-14 §2](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) | §4 (`DA-1..DA-9` sau `EPIC-022A`) | Authoritative | v0.2 (2026-11-26) |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §1 (4 lớp & phản chứng), §5 (truy vết Clarify) | Authoritative | v1.4 |
| [Clarify](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) | §1.2, §2.2, §3, §4, §5, §6 | Authoritative | v2.10 |
| [Approach](../../../../Docs/Project-Management/Initiation-phase/Approach.md) | §7 (Risk Register) | Authoritative | v0.6 |

### 1.4 Scope
- **In-scope:** Hoàn tất `DA-10` và §5–§8 của `Discover.md`, cập nhật `Niche.md`, `Approach §7` (`R-37..R-41`), `Docs/README.md` (`A33..A37`, `§1a`, `§2`), `Docs/Niches/README.md`, `Candidate-Comparison-2026-11.md`, `Discover.md §3` (cấp dự án) và `Tasks/README.md`.
- **Out-of-scope:** Mọi công việc De-risk (lập `Channel/`, kịch bản thử, quay video, tạo tài khoản) trước khi owner duyệt Gate 2 và xử lý giới hạn 2 ngách.
- **Invariants to preserve:** Không có ô `✅` nào thiếu bằng chứng từ mảng `DA` tương ứng; mỗi rủi ro mới có mã `R-n` ở `Approach §7`; đề xuất Gate 2 nêu rõ điều kiện xử lý trần 2 ngách theo [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ 4 lớp chấm & truy vết Clarify | 100% tiêu chí `Niche-Criteria` và mọi nhóm mã Clarify §5 có trạng thái rõ | PRB-1..5 |
| CR-2 | Nhất quán toàn bộ chỉ mục | `status_page.py` và `check_docs.py --diff` đạt `0` lỗi | — |

## 3. Acceptance criteria
- [x] 1. `DA-10` (3 câu hỏi bác bỏ, 3 bẫy hệ thống, `TR-1..TR-5`), bảng 4 lớp `Niche-Criteria`, và bảng `Đối chiếu Clarify` hoàn chỉnh trong [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md).
- [x] 2. Các giả định rủi ro nhất (`A33..A37`) và rủi ro (`R-37..R-41`) được ghi đầy đủ vào `Docs/README.md §6` và `Approach §7`.
- [x] 3. Cập nhật đồng bộ [Niche.md](../../../../Docs/Niches/AMN-14_Everything-Explained/Niche.md), [Docs/Niches/README.md](../../../../Docs/Niches/README.md), [Candidate-Comparison](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/Candidate-Comparison-2026-11.md) và trình đề xuất Gate 2 cho owner.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tổng hợp từ kết quả `EPIC-022A` theo `.agents/skills/discover-niche/SKILL.md` bước 6–10.
- **Rationale:** Bảo đảm chỉ trình Gate 2 sau khi đã phản chứng và truy vết đầy đủ về `Clarify` và `Approach`.
- **Decision / authority reference:** [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md` & `Niche.md` | Hoàn thiện §4 (`DA-10`), §5–§8 và tóm tắt ngách |
| `Docs/Project-Management/Initiation-phase/Approach.md`, `Docs/README.md`, `Docs/Niches/README.md`, `Tasks/README.md` | Đồng bộ `R-37..R-41`, `A33..A37`, trạng thái ngách và bảng công việc |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc `Discover.md` §4 (`DA-10`), §5, §6 | Đủ 3 phần bác bỏ, 4 lớp và mọi mã Clarify | [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) | Pass |
| 2 | Đối chiếu `Docs/README.md §6` và `Approach §7` | `A33..A37` và `R-37..R-41` khớp hai chiều | [Docs/README.md §6](../../../../Docs/README.md#6-assumption-log), [Approach §7](../../../../Docs/Project-Management/Initiation-phase/Approach.md#7-risk-register) | Pass |
| 3 | Chạy `python3 .github/scripts/status_page.py` và `python3 .github/scripts/check_docs.py --diff` | Exit code `0`, `0` lỗi | Kết quả kiểm tra cuối phiên | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md); đã tự rà soát theo chuẩn chất lượng dữ liệu trước khi trình Gate 2.

## Notes (written when done)
Hoàn tất 2026-11-26: đề nghị **Gate 2 PASS có điều kiện** cho `AMN-14` (`ConMeoBietBoi`, `PIL-01 + PIL-02`, `16:9` + Shorts phễu, Hybrid), chỉ mở De-risk sau khi owner chọn tạm dừng `AMN-8` hoặc `AMN-13` để giữ trần 2 ngách.
