# EPIC-007 — Discover ngách Tư duy kỹ sư phần mềm thời AI (AMN-11)

- **Status:** ✅ Done — Gate 2 của AMN-11 PASS vào De-risk có điều kiện (D-041, 2026-11-10); De-risk ở [EPIC-008](../EPIC-008_derisk-software-engineering-thinking/README.md)
- **Origin:** Owner, 2026-11-10: ý tưởng bài luận về hiểu lầm khi dùng AI để làm phần mềm, hoặc câu hỏi phỏng vấn, Việt Nam trước; *"hãy discover giúp toi"* (SRC-256, [D-040](../../../Docs/Decisions/D-040_discover-amn11-software-engineering-thinking.md))
- **North star:** hồ sơ ngách [Niche.md](../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Niche.md); [Discover của ngách](../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md); tiêu chí [Niche-Criteria](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md)
- **Phases:** Charter: skipped — Clarify 2.2 và D-040 cho phạm vi · Discover: written — output ở thư mục ngách; epic folder chỉ lập kế hoạch và theo dõi
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-041](../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md), [D-040](../../../Docs/Decisions/D-040_discover-amn11-software-engineering-thinking.md)
- **Dependencies:** D-012, D-015 (Discover mỏng), Strategy §1 (tối đa hai ngách). AMN-9 chờ (D-040).

---

## 1. Decisions already made
1. Discover mỏng (D-015): mỗi mảng DA-1 đến DA-10 trả lời "có gì loại ngách này không?" với ít nhất một nguồn đã đọc.
2. Định dạng đánh giá là video dọc 1 đến 3 phút (D-012); khán giả Việt Nam trước theo ý owner (SRC-256), ngôn ngữ do owner quyết ở Gate 2 (G2).

## 2. Goals — measurable
| Metric | Today (2026-11-10) | When the epic is done |
| :--- | :-: | :-: |
| Mảng DA-1 đến DA-10 có kết luận có nguồn hoặc chuyển De-risk có lý do | 0 / 10 | 10 / 10 |
| Dòng Niche-Criteria §5 có câu trả lời, phase hoặc mâu thuẫn | 0 | Mọi dòng |
| Rủi ro của ngách có mã R ở Approach §7 | 0 | Mọi rủi ro |
| Kiểm độc lập bản Discover | Xong (5 lỗi chặn đã sửa) | Xong, lỗi chặn đã sửa |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-007A](completed/EPIC-007A_audience-and-market.md) | Định vị, tâm lý, xã hội, hành vi, thị trường (DA-1 đến DA-5) | None | 🔴 | ✅ Done (2026-11-10) |
| [EPIC-007B](completed/EPIC-007B_sources-competitors-policy-production.md) | Nguồn và quyền, đối thủ, chính sách, sản xuất (DA-6 đến DA-9) | None | 🟡 | ✅ Done (2026-11-10) |
| [EPIC-007C](completed/EPIC-007C_synthesis.md) | Tổng hợp: hệ thống và phản chứng (DA-10), chấm, đối chiếu Clarify, R, A, DS, Niche.md, kiểm độc lập, đề xuất Gate 2 | EPIC-007A, EPIC-007B | 🟡 | ✅ Done (2026-11-10) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Discover (Gate 2 của AMN-11) | Mười mảng có kết luận có nguồn hoặc chuyển De-risk có lý do; bốn lớp chấm; kiểm độc lập xong; owner quyết Gate 2 | [Discover của ngách](../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md); quyết định của owner ở `Docs/README.md` §3 |

## 5. Out of scope
Kịch bản, video thử, tài khoản, đăng bài, đo giờ thật (De-risk, sau Gate 2); AMN-9; ý tưởng AMN-10 Visual STEM.

## Notes (newest first)
- **2026-11-10** — Owner duyệt Gate 2 theo bản review bên ngoài (D-041); Discover 0.5 sửa FIX-01 đến FIX-14; epic xong.
- **2026-11-10** — Kiểm độc lập: 5 lỗi chặn (chấm quá tay ở CR-31, CR-23, CR-35, CR-36; CR-32 dẫn video AI nói chung; thiếu giả định về thỏa thuận bảo mật và chính sách); đã sửa ở bản 0.2.
- **2026-11-10** — Lập epic theo yêu cầu owner; viết Discover mỏng với 6 nguồn mới (SRC-250 đến SRC-255) và số đo YouTube Việt Nam.
