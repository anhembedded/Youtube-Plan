# EPIC-012 — De-risk AMN-13: kiểm các giả định có thể làm ngách thất bại trước khi sản xuất nhiều

- **Status:** 🟡 In progress — task đầu (spike nguồn hình) đang làm
- **Origin:** Gate 2 của AMN-13, PASS vào De-risk có điều kiện ([D-092](../../../Docs/Decisions/D-092_amn13-gate2-pass-to-derisk.md))
- **North star:** [Discover AMN-13](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Discover.md); hồ sơ ngách [Niche.md](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md)
- **Phases:** Charter: skipped — D-092 cho phạm vi · De-risk: chỉ lập chi tiết task đầu; các bước sau là hàng thô; output ở thư mục ngách
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** D-087 đến D-092
- **Dependencies:** EPIC-011 (Discover, xong); D-012; D-088 (video dài là chính)

---

## 1. Decisions already made
1. Không bắt đầu bằng sản xuất nhiều video; kiểm giả định có thể giết ngách trước (D-092).
2. Không dùng tư liệu UCI (D-090); mọi chủ đề mở, giọng trung lập, nguồn rõ, không đồ họa (D-091).
3. Video thử đầu là một video dài kèm vài Shorts cắt từ nó (D-088, D-092).

## 2. Goals — measurable
| Metric | Today (2026-11-13) | When the epic is done |
| :--- | :-: | :-: |
| Giả định A25 đến A28 có kết quả đo (Holds, False, hoặc ghi lý do) | 0 / 4 | 4 / 4 |
| Chủ đề thử đầu có đủ nguồn hình và nguồn kiểm chứng có quyền rõ | Chưa | Có, trước kịch bản |
| Ngưỡng KPI và tiêu chí dừng owner duyệt | Chưa | Có, trước video đầu |
| Giờ làm một video dài đạt chuẩn (A28) | Unknown | Có số đo |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-012A](incomplete/EPIC-012A_image-source-spike.md) | Spike nguồn hình và nguồn kiểm chứng (A25): mười chủ đề | None | 🔴 | 🟡 In progress |
| [EPIC-012B](incomplete/EPIC-012B_pilot-brief-and-facts.md) | Bản yêu cầu PB và bảng dữ kiện F-nn (chủ đề đã chọn: D-093) | EPIC-012A | 🔴 | 🟡 In progress |
| [EPIC-012C](incomplete/EPIC-012C_kpi-thresholds-and-stop-criteria.md) | Ngưỡng KPI và tiêu chí dừng cho owner duyệt (một kênh, Shorts và video dài) | EPIC-012A | 🟡 | 🟡 In progress (nháp chờ owner) |
| [EPIC-012E](completed/EPIC-012E_clips-for-gulf-of-tonkin-storyboard.md) | Tìm clip Public Domain hoặc CC0 cho ba shot của storyboard (S06, S07, S24) | None | 🟡 | ✅ Done (2026-11-19) |
| EPIC-012D (hàng thô) | Video thử dài đầu tiên kèm Shorts cắt từ nó; đo giờ (A28) | EPIC-012B, EPIC-012C | 🔴 | 🔵 Planned |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk (Gate 3) | A25 đến A28 có kết quả đo; ngưỡng KPI duyệt; quyết định đầu tư (mở rộng, thu hẹp, đổi định dạng, dừng) | Kết quả từng spike; bản quyết định của owner |

## 5. Out of scope
Tạo kênh, tài khoản, đăng bài, chi tiền (cần duyệt riêng); sản xuất nhiều video trước khi A25 và A28 có số đo.

## Notes (newest first)
- **2026-11-13** — Owner duyệt Gate 2 (D-092); lập epic; bắt đầu spike nguồn hình.
- **2026-11-19** — Mở EPIC-012E (clip cho storyboard) theo ghi chú duyệt của owner; ba cải tiến vidkit đi qua [PRO-006](../../proposal/PRO-006.md).
