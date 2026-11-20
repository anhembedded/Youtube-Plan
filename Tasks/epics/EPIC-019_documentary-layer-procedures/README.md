# EPIC-019 — Mỗi tầng của hệ thống phim tài liệu có một kỹ năng riêng

- **Status:** ✅ Done (2026-11-20)
- **Origin:** Owner, chat 2026-11-20: *"Mình có 8 tầng đúng ko, tui muốn mỗi tầng có 1 kỹ năng"* (dịch: có 8 tầng đúng không, tôi muốn mỗi tầng một kỹ năng), *"produce-video sẽ ko còn nữa"* (dịch: `produce-video` sẽ không còn), *"tui sẽ review từ kỹ năng rồi mới qua kỹ năng khác"* (dịch: tôi xem từng kỹ năng, xong mới qua kỹ năng khác).
- **North star:** [Hệ thống phim tài liệu 3 quy trình × 8 tầng](../../../Docs/Documentary-System/README.md) ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)); epic cha [EPIC-017](../EPIC-017_8-layer-documentary-directing-system/README.md)
- **Phases:** Charter: skipped — Owner yêu cầu trực tiếp, nguồn ghi ở `Origin:` · Discover: skipped — đã kiểm 2026-11-20 (xem `D-150`) · De-risk: skipped — không có giả định tốn kém; rủi ro xóa `produce-video` xử lý bằng bước Owner duyệt ở EPIC-019I
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-150](../../../Docs/Decisions/D-150_one-procedure-per-documentary-layer.md) — bỏ `produce-video`, mỗi tầng một kỹ năng
- **Dependencies:** các system prompt tầng ở `Docs/Documentary-System/common/workflows/` (xong 2026-11-20)

---

## 1. Decisions already made
1. Mỗi trong 8 tầng có một kỹ năng; `produce-video` bỏ ([D-150](../../../Docs/Decisions/D-150_one-procedure-per-documentary-layer.md)).
2. Owner xem từng kỹ năng, duyệt xong mới làm kỹ năng kế tiếp; các task xếp theo thứ tự tầng và phụ thuộc nhau.
3. Hai kỹ năng đã có (`write-storyboard` tầng 6, `review-preproduction` tầng 7) được rà soát, không viết lại từ đầu.

## 2. Goals — measurable
| Metric | Today (measured 2026-11-20) | When the epic is done |
| :--- | :-: | :-: |
| Số tầng có kỹ năng riêng | 2 trên 8 (tầng 6 và 7) | 8 trên 8 (đạt 2026-11-20) |
| Kỹ năng dùng chung cho cả quy trình làm video | 1 (`produce-video`, 116 dòng) | 0 |
| Kỹ năng được Owner duyệt từng cái | 0 | 8 |
| Tham chiếu sống tới `produce-video` | khoảng 61 file nhắc tên | 0 trong file hướng dẫn đang dùng |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-019A](completed/EPIC-019A_set-editorial-direction.md) | Kỹ năng tầng 1 `set-editorial-direction` viết xong và Owner duyệt | None | 🟢 | ✅ Done |
| [EPIC-019B](completed/EPIC-019B_build-evidence-ledger.md) | Kỹ năng tầng 2 `build-evidence-ledger` viết xong và Owner duyệt | EPIC-019A | 🟡 | ✅ Done |
| [EPIC-019C](completed/EPIC-019C_design-director-blueprint.md) | Kỹ năng tầng 3 `design-director-blueprint` viết xong và Owner duyệt | EPIC-019B | 🟢 | ✅ Done |
| [EPIC-019D](completed/EPIC-019D_architect-story.md) | Kỹ năng tầng 4 `architect-story` viết xong và Owner duyệt | EPIC-019C | 🟢 | ✅ Done |
| [EPIC-019E](completed/EPIC-019E_write-script.md) | Kỹ năng tầng 5 `write-script` viết xong và Owner duyệt | EPIC-019D | 🟡 | ✅ Done |
| [EPIC-019F](completed/EPIC-019F_review-write-storyboard.md) | Rà soát kỹ năng tầng 6 `write-storyboard` và Owner duyệt | EPIC-019E | 🟡 | ✅ Done |
| [EPIC-019G](completed/EPIC-019G_review-layer-7.md) | Rà soát kỹ năng tầng 7 `review-preproduction` và Owner duyệt | EPIC-019F | 🟡 | ✅ Done |
| [EPIC-019H](completed/EPIC-019H_validate-production.md) | Kỹ năng tầng 8 `validate-production` viết xong và Owner duyệt | EPIC-019G | 🟡 | ✅ Done |
| [EPIC-019I](completed/EPIC-019I_retire-produce-video.md) | Bỏ kỹ năng `produce-video`: dời script còn lại, giữ phần cũ AMN-8 còn được gọi, sửa mọi tham chiếu, xóa thư mục | EPIC-019H | 🔴 | ✅ Done |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Implement | 8 tầng, 8 kỹ năng, mỗi cái Owner duyệt; `produce-video` đã xóa | 8 câu duyệt của Owner trong Notes của các task; `check_docs.py` đầy đủ xanh; test tích hợp dự án xanh |

## 5. Out of scope
- Sửa nội dung system prompt các tầng (đã xong 2026-11-20 ở `Docs/Documentary-System/common/workflows/`).
- Viết lại storyboard dài của `gulf-of-tonkin-1964` theo 27 beat của bản EN ([D-149](../../../Docs/Decisions/D-149_amn13-tonkin-long-english-is-the-baseline.md)): việc của video, không thuộc epic này.
- Thay đổi mã vidkit.

## Notes (newest first)
- **2026-11-20** — EPIC-019I xong: `produce-video` đã xóa (Owner: xóa hết legacy). Epic xong, tám tầng có tám kỹ năng.
- **2026-11-20** — EPIC-019H xong, Owner duyệt; EPIC-019I bắt đầu (bảng đối chiếu trước, chưa xóa gì).
- **2026-11-20** — EPIC-019G xong, Owner duyệt; EPIC-019H bắt đầu.
- **2026-11-20** — EPIC-019F xong, Owner duyệt; EPIC-019G bắt đầu.
- **2026-11-20** — EPIC-019E xong, Owner duyệt; EPIC-019F bắt đầu.
- **2026-11-20** — EPIC-019D xong, Owner duyệt; EPIC-019E bắt đầu. D-152 đổi cách viết luật nghề của các tầng 3 đến 6.
- **2026-11-20** — EPIC-019C xong, Owner duyệt; EPIC-019D bắt đầu.
- **2026-11-20** — EPIC-019B xong, Owner duyệt; EPIC-019C bắt đầu.
- **2026-11-20** — EPIC-019A xong, Owner duyệt; EPIC-019B bắt đầu, kèm quyết định chuyển `evidence/` về `Evidence/` của ngách.
- **2026-11-20** — Tạo epic từ yêu cầu của Owner; chưa task nào bắt đầu.
