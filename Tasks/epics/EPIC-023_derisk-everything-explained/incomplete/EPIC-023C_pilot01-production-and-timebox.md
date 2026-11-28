# EPIC-023C — Quy trình 3 (QG-7 / HG-2 → QG-8 / HG-3): Phản biện, Dựng vidkit & Đo giờ A33

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — Phản biện 5 vai, ghép quay Hybrid + đồ họa `PRO-007` qua `vidkit`, nghiệm thu điện thoại và đo giờ thực tế `A33`
**Readiness:** Draft — Chờ `EPIC-023B` hoàn tất Tầng 6 (`QG-6`) và file giọng/quay Hybrid từ Owner
**Source:** Owner, 2026-11-26 ([D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md))
**Risk:** 🟡 — Cần ghi giờ thực tế trung thực (`KPI-7`) để đánh giá lại ngoại lệ trần 3 ngách (`D-158`)
**Size:** M — Chạy `review-preproduction` (`QG-7`) và `validate-production` (`QG-8`)
**Epic:** [EPIC-023](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-023B](EPIC-023B_pilot01-blueprint-and-mechanism.md)

---

## 1. Context and problem

### 1.1 Context
Quy trình 3 thẩm định toàn bộ gói tiền kỳ (`QG-7`, trình `🔴 HG-2`), sau đó dựng bản `.mp4` từ giọng/quay Hybrid thật của Owner + đồ họa `PRO-007`, kiểm định kỹ thuật (`08_FINAL_QC.md`, trình `🔴 HG-3`), lập `Publish-Pack.md` và đo giờ thực tế (`A33`, `KPI-7`).

### 1.2 Core problems
Xem `PRB-5` tại [Discover AMN-14 §2](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md#2-problems) (`R-40`, `A33`, `C3`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) | §6a (`A33..A36`) | Authoritative | v0.2 |
| [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) | §3 (điều kiện đo `A33` và đánh giá lại WIP) | Authoritative | Accepted |

### 1.4 Scope
- **In-scope:** Tầng 7 (`07_REVIEW_REPORT.md` + `HG-2`), dựng `vidkit` + `PRO-007` cho **Pilot 01 `Level 1 KNOW` (`long/vi`)**, `08_FINAL_QC.md` (`HG-3`), `Publish-Pack.md`, và ghi giờ `KPI-7` vào `Results.md` *(định dạng phân phối `short/vi` là tùy chọn sau khi hoàn tất bản dài Pilot 01 theo `D-170`)*.
- **Out-of-scope:** Tự ý tạo kênh YouTube/Facebook hay bấm đăng công khai (việc của Owner, `C7`).
- **Invariants to preserve:** Không tự kiểm bản dựng thay `HG-3`; mọi tệp lưu trong repo nhỏ hơn 50 MiB (`D-028`) và bản `.mp4` cuối giữ cục bộ theo `D-056`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hoàn tất `QG-7` & `HG-2` trước dựng | `0` lỗi Critical/Major, Owner duyệt `HG-2` | `R-38`, `C5` |
| CR-2 | Hoàn tất `HG-3` & đo `A33` (`KPI-7`) | Có bảng giờ thật từng khâu trong `Results.md` | `A33`, `KPI-7`, `C3`, `R-40` |

## 3. Acceptance criteria
- [ ] 1. Hoàn tất `07_REVIEW_REPORT.md` (`QG-7 PASS`) và nhận phê duyệt `🔴 HG-2` từ Owner (`C7`).
- [ ] 2. Dựng xong **Pilot 01 Cấp 1 (`long/vi` `16:9`)**, hoàn tất `08_FINAL_QC.md` (`🔴 HG-3`), `Publish-Pack.md` và ghi đủ số giờ thực tế `KPI-7` vào `Results.md` (`A33`, `C3`, `R-40`, `D-170`) trước khi nhân rộng sang Cấp 2 & Cấp 3.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chạy `review-preproduction` rồi `validate-production` với `vidkit` + `tools/vidkit/remotion/` (`D-171`).
- **Rationale:** Đảm bảo chất lượng nghe-nhìn trên điện thoại và có số đo thực tế cho `A33`.
- **Decision / authority reference:** [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md) (thay [D-155](../../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md))

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/` | `07_REVIEW_REPORT.md`, `08_FINAL_QC.md`, `Publish-Pack.md`, `Results.md` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm `07_REVIEW_REPORT.md` & trạng thái `HG-2` | `QG-7 PASS` & Owner ký `HG-2` | Not done | Not done |
| 2 | Chạy `python3 .github/scripts/check_docs.py` & kiểm `Results.md` | `0` lỗi, có bảng giờ `KPI-7` đầy đủ | Not done | Not done |

- **Independent review:** Báo cáo `07_REVIEW_REPORT.md` + nghiệm thu điện thoại thật `HG-3` của Owner.
