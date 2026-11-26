# EPIC-023A — Quy trình 1 (QG-1, QG-2): Định hướng biên tập & Sổ bằng chứng cho TOPIC-09

**Status:** 🟡 In progress
**Task type:** Research
**Reasoning demand:** High — Cần khóa nghịch lý khám phá không học thuật, kiểm chứng nguồn chính hãng và tách bạch cơ chế khỏi lời khuyên bảo hành
**Readiness:** Ready — Đã có [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) và thư mục video khởi tạo qua `init_video.py`
**Source:** Owner, 2026-11-26 ([D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), [SRC-483](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Khuyên sai kỹ thuật chạy rô-đai hoặc thiếu nguồn chính hãng sẽ phạm `[RED-06]` và `R-38`
**Size:** M — Hoàn tất `01_EDITORIAL_DIRECTION.md` (`QG-1`) và `02_SOURCE_DOSSIER.md` (`QG-2`)
**Epic:** [EPIC-023](../README.md)
**Gate:** De-risk
**Depends on:** [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)

---

## 1. Context and problem

### 1.1 Context
`AMN-14` đã qua Gate 2 vào De-risk ([D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)) với tập thử đầu tiên `TOPIC-09` (*Tại sao xe mới mua lại cần chạy rô-đai? Người lái phải làm gì, tránh làm gì?*). Trước khi thiết kế mô hình cơ chế (`QG-3`) và viết kịch bản (`QG-5`), tập phim cần chốt `QG-1` (`01_EDITORIAL_DIRECTION.md`) và khóa nguồn `Confirmed / Inferred / Unknown` tại `QG-2` (`02_SOURCE_DOSSIER.md`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chủ đề cơ khí quen thuộc dễ biến thành bài giảng giáo trình khô khan hoặc mẹo truyền miệng thiếu nguồn | Chưa neo vào nghịch lý tò mò mức lớp 9 và chưa tách khuyến nghị chính hãng với tranh luận "hard break-in" | `ED-03`, `ED-04`, `R-38`, `A37` |
| PRB-2 | Đưa lời khuyên vận hành xe sai lệch có thể gây rủi ro an toàn hoặc mất bảo hành của người xem | Thiếu đối chiếu trực tiếp sổ tay nhà sản xuất (`Toyota`, `Honda`, `Yamaha`) | `[RED-06]`, `C5`, `A36` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [rules/00..02 AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/rules/00_PROJECT_CONSTITUTION.md) | Toàn bộ Tầng 0 (`PIL-02`, chuẩn lớp 9, tông khám phá, `[RED-01..09]`) | Authoritative | 2026-11-26 |
| [WORKFLOW_01](../../../../Docs/Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_01_EDITORIAL_DIRECTION.md) | Toàn bộ `HARD RULES` & `ACCEPTANCE (QG-1)` | Authoritative | V3 |
| [WORKFLOW_02](../../../../Docs/Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md) | Quy chuẩn `F/I/H/U` & bàn giao nguồn | Authoritative | V3 |
| [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) | §4.2a (`AX-1..AX-8`) & §6a (`A33..A37`) | Authoritative | v0.2 |

### 1.4 Scope
- **In-scope:** Hoàn thiện `01_EDITORIAL_DIRECTION.md` (`QG-1`), thu thập & lưu nguồn chính hãng + cơ khí vào `Evidence/` / `sources/`, và hoàn thiện `02_SOURCE_DOSSIER.md` (`QG-2`).
- **Out-of-scope:** Thiết kế đạo diễn & Mechanism Modeling (`EPIC-023B`), viết kịch bản, quay hay dựng video (`EPIC-023C`).
- **Invariants to preserve:** Không viết lời thoại hay danh sách shot ở Tầng 1; mọi dữ kiện trong `02_SOURCE_DOSSIER.md` phải đọc từ nguồn đã lưu và phân loại `Confirmed` / `Inferred` / `Unknown`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đạt đủ 6 tiêu chí `QG1-CRIT-1..6` | Nghịch lý 3 vế mức lớp 9, 2 phương án đóng gói `≤ 55` ký tự, bảng so sánh `>= 2` góc, `AX-1..AX-8`, `Truy vết mục tiêu` | `O4`, `AC5`, `ED-03`, `ED-04` |
| CR-2 | Sổ bằng chứng `QG-2` có nguồn chính hãng đọc trực tiếp | Ít nhất 2 sổ tay nhà sản xuất + tài liệu cơ chế xéc-măng/xi-lanh lưu cục bộ, tách rõ `F/I/H/U` | `R-38`, `[RED-06]`, `A37` |

## 3. Acceptance criteria
- [x] 1. Khởi tạo thư mục [chay-ro-dai-xe-moi-2026](../../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md) bằng `init_video.py` và hoàn tất `01_EDITORIAL_DIRECTION.md` đạt `QG-1` (gồm `AX-1..AX-8`, `Insight`, `Truy vết mục tiêu` của `Clarify` và `O4`, `AC5`).
- [ ] 2. Thu thập, lưu cục bộ và hoàn tất `02_SOURCE_DOSSIER.md` (`QG-2`) với nguồn chính hãng & kỹ thuật động cơ, tuân thủ `R-38` và `A37`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chạy tuần tự `set-editorial-direction` (`QG-1`) rồi `build-evidence-ledger` (`QG-2`) theo [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md).
- **Rationale:** Bảo đảm nghịch lý và phạm vi rõ ràng trước khi tốn giờ nghiên cứu sâu (`C3`).
- **Decision / authority reference:** [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md` | Định hướng biên tập `QG-1` |
| `Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/02_SOURCE_DOSSIER.md` & `sources/` | Sổ bằng chứng `QG-2` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc `01_EDITORIAL_DIRECTION.md` & chạy `python3 .github/scripts/check_docs.py --diff` | Đủ `QG1-CRIT-1..6`, `AX-1..AX-8`, `Truy vết mục tiêu`, `0` lỗi | [01_EDITORIAL_DIRECTION.md](../../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md) | Pass |
| 2 | Đọc `02_SOURCE_DOSSIER.md` & kiểm tệp nguồn đã lưu | Đủ nguồn cấp 1–3, nhãn `F/I/H/U`, `QG-2 PASS` | Not done | Not done |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md); đối chiếu chéo lại ở Tầng 7 (`EPIC-023C`).

## Resume
- **Last verified (2026-11-26):** Đã cập nhật `01_EDITORIAL_DIRECTION.md` lên `v0.3` theo review [SRC-484](../../../../Docs/README.md#7-source-register) & [SRC-485](../../../../Docs/README.md#7-source-register) — thêm §0 bối cảnh 2 trục xe máy (`20–30 s` montage, tách kiểu dáng vs động cơ xăng/điện), khóa trọng tâm 3 nhóm xe máy xăng (xe số, tay ga CVT, côn tay), giữ cấu trúc 6 nhịp & tỷ trọng `70/15/15`, nâng bước định vị đối tượng–biến thể thành bước `0` trong `AMN-14/rules/01_EDITORIAL_RULES.md §5`, và ghi `VD-03` vào `DECISIONS.md`.
- **Unchecked:** Tiêu chí 2 (`02_SOURCE_DOSSIER.md` — `QG-2`).
- **Blocker:** Không có blocker từ owner; cần tải, đọc trực tiếp và lưu cục bộ sổ tay đại diện cả 3 nhóm xe máy xăng tại Việt Nam (xe số, tay ga CVT, côn tay — ví dụ Honda VN / Yamaha VN) + tài liệu ranh giới xe máy điện & kỹ thuật bề mặt xi-lanh `crosshatch` (FAA Maintenance Handbook) trước khi sang Tầng 3.
- **Next action:** Chạy `build-evidence-ledger` để thu thập, lưu nguồn vào `sources/` / `Evidence/` và hoàn tất `02_SOURCE_DOSSIER.md` (`QG-2`).
