# EPIC-022 — Discover ngách giải thích cơ chế Everything Explained / ConMeoBietBoi (AMN-14)

- **Status:** ✅ Done (2026-11-26) — Discover mỏng xong; chờ owner quyết Gate 2 ([Discover AMN-14 §8](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md#8-conclusion-and-gate-2))
- **Origin:** Owner, 2026-11-26: *"1C, 2B, 3b, 4B. ten kenh la, Ky su choi ghita..."* & *"dong y de xuat, ten kenh la ConMeoBietBoi thay sao..."* ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [SRC-478](../../../Docs/README.md#7-source-register))
- **North star:** [Niche.md](../../../Docs/Niches/AMN-14_Everything-Explained/Niche.md) · [Discover của ngách](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) · [Niche-Criteria](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md)
- **Phases:** Charter: skipped — [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) và [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) đã đặt phạm vi · Discover: written — [Discover của ngách](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) · De-risk: ngoài phạm vi epic (chỉ mở sau Gate 2 và khi thu xếp xong trần 2 ngách)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)
- **Dependencies:** [D-015](../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md) (Discover mỏng), [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) (ngoại lệ tạm thời cho phép Discover ngách thứ 3), [Q-035](../../../Docs/README.md#5-open-question-register) (đã đóng 2026-11-26)

---

## 1. Decisions already made
1. Mở Discover mỏng cho `AMN-14` dưới ngoại lệ WIP tạm thời (`1C`), tiếng Việt (`2B`), trục chính `16:9` 8–12 phút + Shorts phễu (`3B`), khoanh 1–2 trụ cột mũi nhọn (`4B`) ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)).
2. Chốt `Q-035`: 2 trụ cột mũi nhọn `PIL-01` + `PIL-02`, tên kênh đề xuất `ConMeoBietBoi`, mức độ lộ mặt Hybrid.
3. Khung Tầng 0 của ngách (`rules/00..03`) đã tích hợp 5 trụ cột, 5 định dạng, chiến lược cụm nội dung, cổng Topic Qualification và bắt buộc Mechanism Modeling trước Tầng 5.

## 2. Goals — measurable
| Metric | Today (2026-11-26) | When the epic is done |
| :--- | :-: | :-: |
| Mảng `DA-1` đến `DA-10` có kết luận có nguồn hoặc chuyển De-risk có lý do | 10 / 10 | 10 / 10 |
| Dòng `Niche-Criteria §5` (`Đối chiếu Clarify`) có câu trả lời, phase hoặc mâu thuẫn | Đủ mọi nhóm mã | Đủ mọi dòng |
| Rủi ro riêng của ngách có mã `R-n` ở `Approach §7` | 5 (`R-37..R-41`) | Đủ mọi rủi ro phát hiện |
| Quyết định Gate 2 của owner (vào De-risk kèm thu xếp WIP, hay giữ/bỏ) | Đã trình | Owner đã quyết |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-022A](completed/EPIC-022A_research-areas.md) | Khảo sát 9 mảng bằng chứng `DA-1` đến `DA-9` (`Research` · Reasoning: `High`) | `Q-035` | 🔴 | ✅ Done (2026-11-26) |
| [EPIC-022B](completed/EPIC-022B_synthesis.md) | Tổng hợp `DA-10`, chấm 4 lớp, đối chiếu Clarify, rủi ro `R-n`, giả định `A-n` và đề xuất Gate 2 (`Research` · Reasoning: `High`) | `EPIC-022A` | 🟡 | ✅ Done (2026-11-26) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Discover (Gate 2 của `AMN-14`) | 10 mảng `DA-1..DA-10` có nguồn đã đọc/đo (`SRC-479` lưu tại `Docs/Evidence/`); 4 lớp `Niche-Criteria` đã chấm; đối chiếu Clarify, `R-37..R-41`, `A33..A37` đầy đủ; trình Gate 2 cho owner | [Discover của ngách](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) v0.2; chờ quyết định Gate 2 của owner |

## 5. Out of scope
- Tạo kênh YouTube/Facebook, quay/dựng video thử, thu giọng, chi tiền mua thiết bị, hoặc mở De-risk khi chưa có quyết định Gate 2 và chưa giải tỏa giới hạn 2 ngách đang hoạt động ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)).

## Notes (newest first)
- **2026-11-26** — Hoàn tất `EPIC-022A` (`SRC-479` đo YouTube VN 12 truy vấn) và `EPIC-022B` (`Discover.md` v0.2, `Niche.md` v0.2, `R-37..R-41`, `A33..A37`); trình Gate 2 có điều kiện chờ owner duyệt & thu xếp trần 2 ngách.
- **2026-11-26** — Khởi tạo `EPIC-022` và khung Tầng 0 `AMN-14` theo [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md).
