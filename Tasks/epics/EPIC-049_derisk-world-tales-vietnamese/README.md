# EPIC-049 — De-risk hẹp ngách Cổ tích và thần thoại thế giới kể lại bằng tiếng Việt (AMN-16)

- **Status:** 🟡 In progress (2026-12-15) — 049A, 049B xong; 049C đang chờ quyết định của owner về giọng, nhạc, chữ
- **Origin:** [D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md) (Gate 2 PASS có điều kiện), từ [Discover §8](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) và [EPIC-048](../EPIC-048_discover-world-tales-vietnamese/README.md)
- **North star:** [Niche.md](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Niche.md) · [Validation-Strategy](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)
- **Phases:** Charter: skipped — [D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md) đặt phạm vi · Discover: written — [Discover của ngách](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) · De-risk: đây là epic De-risk; việc đo nằm ở các task con
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md) · [D-222](../../../Docs/Decisions/D-222_amn16-adult-audience.md)
- **Dependencies:** [D-012](../../../Docs/Decisions/D-012_validate-niche-with-short-video-first.md) (video ngắn trước)

---

## 1. Decisions already made
1. Góc `SL-01` (nguồn gốc và so sánh các bản), video dọc 1 đến 3 phút, một cụm nhỏ; chủ đề đầu đề xuất: Aladdin và Hanna Diyab ([Discover DA-6](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md)).
2. Bản tiếng Anh vào phạm vi, làm sau bản tiếng Việt, chỉ để so RPM thật.
3. Mỗi video có bản ghi lý do khai nhãn "không dành cho trẻ em" ([D-222](../../../Docs/Decisions/D-222_amn16-adult-audience.md)).
4. Thử trước; nếu không ổn thì chỉnh hình thức trước khi bỏ ngách; không hạ ngưỡng KPI.

## 2. Goals — measurable
| Metric | Today (2026-12-15) | When the epic is done |
| :--- | :-: | :-: |
| Giả định `A45..A50` đã kiểm hoặc đã bác | 0 / 6 | 6 / 6 |
| Video thử SL-01 tiếng Việt đã đăng và có số đo `KPI-1..KPI-6` | 0 | một cụm nhỏ (số video do owner chốt ở 049A) |
| Giờ mỗi video đã bấm (`KPI-7`) | chưa có | ≥ 1 số đo thật |
| RPM thật của khán giả Việt | chưa có (chỉ báo $0,136) | số từ YouTube Studio, hoặc ghi "chưa đủ ngưỡng" |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-049A](completed/EPIC-049A_sources-and-rights.md) | Chọn bản số hóa và kiểm giấy phép hình cho chủ đề đầu (`A49`) (`Research` · Reasoning: `High`) | `D-223` | 🔴 | ✅ Done |
| [EPIC-049B](completed/EPIC-049B_pilot-brief-and-script.md) | Brief và kịch bản video thử đầu, kèm bản ghi lý do khai nhãn (`Design` · Reasoning: `High`) | `EPIC-049A` | 🟡 | ✅ Done |
| [EPIC-049C](incomplete/EPIC-049C_produce-and-measure.md) | Dựng, đăng sau khi owner duyệt, đo `KPI-1..KPI-7`, RPM và trạng thái nhãn (`Execution` · Reasoning: `Medium`) | `EPIC-049B`, duyệt của owner | 🔴 | 🟡 In progress |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk (Gate 3 của `AMN-16`) | `A45..A50` kiểm hoặc bác bằng số đo thật; quyết định đi tiếp, chỉnh hình thức hoặc dừng | Số đo ở YouTube Studio và Facebook; bản ghi nhãn từng video; owner quyết |

## 5. Out of scope
- Truyện ngủ nhiều giờ (SL-02), kênh bản dài, bản tiếng Anh trước khi có số đo tiếng Việt.
- Tạo kênh, chi tiền, đăng công khai, tư liệu bên thứ ba chưa xác minh CC0 hoặc miền công cộng: mỗi việc cần owner duyệt riêng.

## Notes (newest first)
- **2026-12-15** — Lập epic sau [D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md).
