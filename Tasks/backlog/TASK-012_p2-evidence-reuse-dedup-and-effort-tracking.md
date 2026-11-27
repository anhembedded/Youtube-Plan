# TASK-012 — Mở rộng quản trị bằng chứng Tầng 2 (P2): tái sử dụng nguồn liên tập, theo dõi effort nghiên cứu & kiểm toán truyền siêu dữ liệu hạ nguồn

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** Medium — Thiết kế sổ chỉ mục tái sử dụng nguồn và chỉ số effort gọn, tránh trùng lặp dữ liệu với `Sources.md`
**Readiness:** Draft — Chờ chạy ổn định đợt nâng cấp Ưu tiên 0 + P1 của [D-162](../../Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md) trên các tập thử tiếp theo
**Priority:** P2
**Board:** Mở rộng P2 cho Tầng 2 sau pilot: tái sử dụng/khử trùng lặp nguồn liên tập, theo dõi effort nghiên cứu thực tế và kiểm toán sử dụng siêu dữ liệu Tầng 2 ở hạ nguồn (`D-162`).
**Source:** Đề xuất tách pha `P2` từ kiểm toán `WORKFLOW_02` ([D-162](../../Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md), 2026-11-27) nhằm tránh phình biểu mẫu trước khi có dữ liệu sản xuất nhiều tập.
**Risk:** 🟡 — Gộp sớm các chỉ số effort/re-use vào `02_SOURCE_DOSSIER.md` khi mới ở giai đoạn De-risk sẽ tạo gánh nặng nhập liệu cho các tập đơn lẻ.
**Size:** M — Chạm chỉ mục `Sources.md` / `Evidence/` cấp ngách, trường đo thời lượng nghiên cứu trong `TRACKING.md`, và checklist `QG-7`.
**Gate (optional):** De-risk
**Depends on:** [D-162](../../Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md), [TASK-011](TASK-011_p2-series-ledger-cost-and-analytics-feedback.md), và tối thiểu `2–3` tập chạy thật trên cùng một ngách.

---

## 1. Context and problem

### 1.1 Context
[D-162](../../Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md) triển khai toàn bộ cải tiến cốt lõi (`Ưu tiên 0 + P1`) của Tầng 2 (`Source Entailment`, `Statistical Integrity`, `Source Independence`, `Niche-Adaptive Storytelling Fuel`, `Rights States`, `Visual Coverage`, `QG-2` đa trạng thái). Bốn hạng mục vận hành quy mô nhiều tập (`P2`) được tách sang backlog.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Khi cùng một ngách làm 5–15 tập liên quan (ví dụ nhiều hiện vật cùng bảo tàng hoặc nhiều tập cùng tài liệu `FRUS`), nguồn `SRC-nnn` và tệp `Evidence/` có nguy cơ tải trùng hoặc trích khác phiên bản | Chưa có quy ước chỉ mục tái sử dụng nguồn cấp ngách và cơ chế rà trùng lặp | `C3`, `D-162` |
| PRB-2 | Chưa đo được effort nghiên cứu thực tế (giờ tìm nguồn, tỷ lệ tìm kiếm bị loại bỏ) so với `Research Budget` | Tầng 2 mới khai báo `Research Budget` ở đầu vào, chưa có tổng kết cuối ca trong `TRACKING.md` | `C3`, `KPI-7`, `D-162` |
| PRB-3 | Siêu dữ liệu mới ở `02_SOURCE_DOSSIER.md` (`Evidence Limitation`, `Quantitative Scope`) cần được kiểm chứng thực tế xem Tầng 5/7 có dùng hay bị bỏ qua | Chưa có vòng kiểm toán sử dụng siêu dữ liệu qua nhiều tập | `O4`, `AC5`, `D-162` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md` | §2 & §3 | Authoritative | 2026-11-27 |
| `Docs/Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md` | Full | Reference | 2026-11-27 |

### 1.4 Scope
- **In-scope:** Quy chuẩn chỉ mục nguồn tái sử dụng cấp ngách (`Sources.md` + kiểm trùng tên tệp/ID vĩnh viễn); trường ghi `Research Effort Actuals` gọn; vòng kiểm toán hiệu lực truyền tải `Limitations/Scope` xuống Tầng 5/7; mở rộng bộ ca hồi quy hành vi khi có thêm lỗi mới từ sản xuất thật.
- **Out-of-scope:** Tự động hóa crawl/tìm kiếm nguồn ngoài phạm vi chính thức của kho.
- **Invariants to preserve:** Không nhân bản `Sources.md`; không tạo thêm cột nặng nề cho từng dòng `02_SOURCE_DOSSIER.md`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tái sử dụng nguồn không trùng lặp | Phát hiện được nguồn cùng DOI/NAID/Accession ID trước khi tải trùng vào `Evidence/` | PRB-1 |
| CR-2 | Đo effort nghiên cứu thực tế | Mỗi tập ghi đủ giờ nghiên cứu Tầng 2 so với `Research Budget` và `C3` | PRB-2 |
| CR-3 | Hiệu lực truyền tải siêu dữ liệu | ≥ 1 đợt hậu kiểm đối chiếu `02_SOURCE_DOSSIER.md` → `05_SCRIPT.md` → `07_REVIEW_REPORT.md` trên ≥ 3 tập thật | PRB-3 |

## 3. Acceptance criteria
- [ ] 1. Ban hành hướng dẫn tái sử dụng & chống trùng lặp nguồn trong `GUIDE_EVIDENCE_AUDITING.md` (căn theo DOI / NARA NAID / Museum Accession ID) (`C3`, `D-162`).
- [ ] 2. Bổ sung trường ghi effort nghiên cứu thực tế (giờ / nguồn rà soát) liên kết với `Research Budget` và `TRACKING.md` (`C3`, `KPI-7`, `D-162`).
- [ ] 3. Thực hiện một vòng kiểm toán sử dụng `Evidence Limitation` / `Quantitative Scope` giữa Tầng 2 và Tầng 5/7 trên các tập thử đã sản xuất, kèm bộ ca hồi quy cập nhật (`O4`, `AC5`, `D-162`).
- [ ] 4. Vượt `python3 .github/scripts/check_docs.py` (`0` findings) (`AC3`, `D-162`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Giữ ở `Draft` / `Backlog` cho tới khi hệ thống có ít nhất `2–3` tập mới chạy trọn vẹn trên bộ quy trình `D-161` + `D-162`, sau đó thiết kế dựa trên ma sát thực tế.
- **Rationale:** Đúng tinh thần ưu tiên chất lượng video và tốc độ ra tập thử, không xây lớp quản trị trùng lặp khi chưa có dữ liệu lặp.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/backlog/TASK-012_p2-evidence-reuse-dedup-and-effort-tracking.md` | Theo dõi backlog các hạng mục P2 của nâng cấp `D-162` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà soát `GUIDE_EVIDENCE_AUDITING.md` (khi mở task) | Có mục chống trùng lặp DOI/NAID/Accession | Not done | Not done |
| 2 | Rà soát `TRACKING.md` / `02_SOURCE_DOSSIER.template.md` | Có số đo effort nghiên cứu thực tế | Not done | Not done |
| 3 | Hậu kiểm ≥ 3 tập chạy quy trình mới | Chứng minh truyền tải sạch xuống Tầng 5/7 | Not done | Not done |
| 4 | `python3 .github/scripts/check_docs.py` | 0 findings | Not done | Not done |

- **Independent review:** Pending fresh reviewer context when promoted from Backlog to Ready.
