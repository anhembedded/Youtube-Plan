# EPIC-048 — Discover ngách Cổ tích và thần thoại thế giới kể lại bằng tiếng Việt (AMN-16)

- **Status:** 🟡 In progress (2026-12-15) — 2/2 task xong; owner duyệt Gate 2 PASS ([D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md))
- **Origin:** [PRO-022](../../proposal/PRO-022.md), owner duyệt phương án B ([D-220](../../../Docs/Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md)); mở Discover theo ngoại lệ trần ngách ([D-221](../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md))
- **North star:** [Niche.md](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Niche.md) · [Discover của ngách](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) · [Niche-Criteria](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md)
- **Phases:** Charter: skipped — [PRO-022](../../proposal/PRO-022.md) là hiến chương · Discover: written (đang làm) — [Discover của ngách](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) · De-risk: ngoài phạm vi epic (chỉ mở sau khi owner duyệt Gate 2 và có chỗ trong trần 4 ngách)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-220](../../../Docs/Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md) · [D-221](../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md)
- **Dependencies:** [D-015](../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md) (Discover mỏng)

---

## 1. Decisions already made
1. Mở AMN-16 ở Discover mỏng; De-risk vẫn tính vào trần 4 ngách và AMN-16 chưa được vào ([D-221](../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md)).
2. Khán giả là người lớn, không phải nội dung 18+ ([D-222](../../../Docs/Decisions/D-222_amn16-adult-audience.md)); U-3 kiểm cách định vị này với chính sách nhãn trẻ em.
3. Lời hứa dự kiến để kiểm: truyện cổ và thần thoại thế giới kể lại bằng tiếng Việt cho người lớn, giọng chậm, ghi nguồn, nguồn là bản cổ miền công cộng ([PRO-022 §2](../../proposal/PRO-022.md)).

## 2. Goals — measurable
| Metric | Today (2026-12-15) | When the epic is done |
| :--- | :-: | :-: |
| Mảng `DA-1` đến `DA-10` có kết luận từ nguồn đã đọc hoặc đo, hoặc lý do chuyển De-risk | 10 / 10 (2026-12-15) | 10 / 10 |
| Bốn câu hỏi U-1 đến U-4 của PRO-022 | U-1 đến U-4 đã làm xong (2026-12-15) | 4 / 4 |
| Dòng `Niche-Criteria §5` có câu trả lời, phase hoặc mâu thuẫn | Đủ mọi dòng (2026-12-15) | Đủ mọi dòng |
| Quyết định Gate 2 của owner | Đã trình (Discover §8) | Owner đã quyết |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-048A](completed/EPIC-048A_research-areas.md) | Đo và đọc `DA-1` đến `DA-9`: U-2 (RPM), U-3 (nhãn trẻ em và chính sách), U-4 (nguồn miền công cộng) và hoàn tất U-1 (`Research` · Reasoning: `High`) | `D-221` | 🔴 | ✅ Done |
| [EPIC-048B](completed/EPIC-048B_synthesis.md) | Tổng hợp `DA-10`, chấm 4 lớp `Niche-Criteria`, đối chiếu Clarify, ghi `R-n` và `A-n`, đề xuất Gate 2 (`Research` · Reasoning: `High`) | `EPIC-048A` | 🟡 | ✅ Done |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Discover (Gate 2 của `AMN-16`) | 10 mảng `DA-1..DA-10` có nguồn đã đọc hoặc đo lưu ở `Docs/Evidence/`; 4 lớp chấm; đối chiếu Clarify; rủi ro và giả định vào sổ; trình Gate 2 | [Discover của ngách](../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) `v1.0`; chờ quyết định Gate 2 của owner |

## 5. Out of scope
- Kịch bản, giọng đọc, dựng video thử, lập kênh, chi tiền, và dùng bất kỳ tư liệu bên thứ ba nào chưa xác minh CC0 hoặc miền công cộng, trước khi owner duyệt Gate 2 và có chỗ trong trần 4 ngách.
- Hướng "truyện cổ Việt Nam lồng tiếng Anh" ([D-220](../../../Docs/Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md)).

## Notes (newest first)
- **2026-12-15** — Tổng hợp xong: không ❌ ở lớp 0; tiền yếu (RPM Việt $0,136); đề xuất Gate 2 PASS có điều kiện cho De-risk hẹp; thêm `A45..A50`, `R-48..R-53`.
- **2026-12-15** — U-4 và U-2 xong: bảng nguồn miền công cộng (`SRC-562..570`), RPM Việt Nam $0,136 mỗi 1.000 lượt xem (`SRC-571..573`); ghi `DS-7..DS-9`.
- **2026-12-15** — U-3 xong: đọc và lưu `SRC-559..561`; D-222 đúng hướng nhưng chưa bảo đảm, ghi `DS-5`, `DS-6` và bổ sung hai biện pháp vào D-222.
- **2026-12-15** — Khởi tạo epic và khung `AMN-16`; đo U-1 (`SRC-558`, 12 truy vấn); ghi `DS-1..DS-4`.
