# EPIC-033 — Mỗi beat một thư mục có ảnh xem trước; sửa beat nào thì lần dựng sau chỉ vẽ lại beat đó

- **Status:** ✅ Done (2026-11-29) · phần 1 xong (A, B); phần 2 (C đến H) đã hủy vì cổng D-188 §3.6 không đạt.
- **Origin:** Owner, 2026-11-29: muốn chia dự án theo beat, *"build những beat nào cần thay đổi thôi, khi nào full mới gộp các beat"*, rồi *"Bạn tao epic luôn đi, ko cần propossal"* (lập epic luôn, không qua proposal; [SRC-526](../../../Docs/README.md#7-source-register)).
- **North star:** [D-188](../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) (`VK-102`, `VK-103`).
- **Phases:** Charter: bỏ, owner duyệt thẳng phạm vi (SRC-526) · Discover: bỏ, D-188 §1 · De-risk: viết, là task đo `EPIC-033A` với cổng D-188 §3.6 · Decisions: [D-188](../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) (rà thiết kế vòng 1 đã sửa).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-188](../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) — thư mục theo beat; đệm khung thuần của beat ở dạng không suy hao; chuyển cảnh, âm thanh và mã hóa vẫn làm cho cả video.
- **Dependencies:** Dùng `include` của [EPIC-029](../EPIC-029_vidkit-scene-file-authoring/README.md). Giao MKV ([D-186](../../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md), TASK-021) đổi bộ mã hóa; đệm đứng trước bộ mã hóa nên không xung đột, và đoạn đệm dùng đuôi `.nut` để không lẫn với tệp `.mkv` giao.

---

## 1. Decisions already made
1. Không nối các MP4 của từng beat (hỏng chuyển cảnh, nhạc, LUFS); đệm khung trước bộ mã hóa ([D-188](../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §2).
2. Giữ `produce/VP-nnn_<ngôn ngữ>/`; thư mục beat nằm trong đó, tên theo cảnh của kịch bản (`SC-n`) (§3.1).
3. Phần 2 (đệm khung, C đến H) chỉ làm khi số đo ở A đạt cổng §3.6.

## 2. Goals — measurable
| Metric | Today (2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Tệp của một beat | Một tệp trong `scenes/` (dạng phẳng) hay cả `scenes.json` | `scenes/SC-n/scene.json` + `preview.png` |
| Dựng lại sau khi sửa một beat của `VP-022_en` final | Vẽ lại mọi khung (thời gian chưa đo) | Chỉ beat đó và hai vùng chuyển cảnh kề; thời gian đo ở G |
| Byte vào bộ mã hóa khi có đệm | — | Giống hệt khi không đệm |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-033A](completed/EPIC-033A_measure-final-render-and-segment-cache.md) | Đo bản final và một đoạn đệm không suy hao; quyết cổng §3.6 (`Execution` · Reasoning: `Low`) | None | 🟢 | ✅ Done (`Ready`) |
| [EPIC-033B](completed/EPIC-033B_per-beat-folders-and-previews.md) | Mỗi beat một thư mục, `preview.png`, `--only` (`Execution` · Reasoning: `Low`) | None | 🟢 | ✅ Done (`Ready`) |
| [EPIC-033D](cancelled/EPIC-033D_beat-keys.md) | Khóa nội dung của từng beat (`Execution` · Reasoning: `Medium`) | A, C | 🔴 | ❌ Cancelled (`Blocked`) |
| [EPIC-033C](cancelled/EPIC-033C_lossless-segment-cache.md) | Đệm đoạn khung không suy hao (`Execution` · Reasoning: `Medium`) | A | 🟡 | ❌ Cancelled (`Blocked`) |
| [EPIC-033E](cancelled/EPIC-033E_review-b-to-d.md) | Rà độc lập `D-070` cho B, C, D (`Review` · Reasoning: `Medium`) | B, C, D | 🟡 | ❌ Cancelled (`Blocked`) |
| [EPIC-033F](cancelled/EPIC-033F_cached-segment-renderer.md) | Bộ dựng dùng đệm, một nhóm tiến trình (`Execution` · Reasoning: `Medium`) | E | 🟡 | ❌ Cancelled (`Blocked`) |
| [EPIC-033G](cancelled/EPIC-033G_video-build-uses-frame-cache.md) | `video-build` dùng đệm; đo thật trên `VP-022_en` (`Execution` · Reasoning: `Medium`) | F | 🟡 | ❌ Cancelled (`Blocked`) |
| [EPIC-033H](cancelled/EPIC-033H_review-f-to-g.md) | Rà độc lập `D-070` cho F, G (`Review` · Reasoning: `Medium`) | F, G | 🟡 | ❌ Cancelled (`Blocked`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Phần 1 | B xong; A ghi số và kết luận cổng | Test của B; tệp đo của A |
| Phần 2 (nếu cổng đạt) | C, D, F, G xong; byte vào bộ mã hóa giống hệt; sửa một beat nhanh hơn có số đo | Test của F, G; tệp đo của G; biên bản E, H |
| Cổng không đạt | Dừng sau phần 1; C đến H chuyển `cancelled/` có lý do; báo owner | Tệp đo của A |

## 5. Out of scope
Nối MP4 theo beat; đổi thư mục tài liệu 05 đến 10 của quy trình 8 tầng; tên `S001`; đệm âm thanh; dùng đệm ở `video-scene`.

## Notes (newest first)
- **2026-11-29** — Lập epic theo lời owner (SRC-526); D-188 rà vòng 1 (FAIL, 4 lỗi chặn), đã sửa trước khi chia task.
- **2026-11-29** — Owner duyệt Q-043 (SRC-527); `EPIC-033C` chỉ còn chờ cổng của A.
- **2026-11-29** — Cổng §3.6: **không đạt** (tiết kiệm ước lượng 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 %; vẽ khung 353 s, đệm ước lượng 10 đến 12,5 GiB, đọc lại đúng byte) — [số đo](../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md). C đến H chuyển `cancelled/`. Hướng khác (giải mã đoạn đệm song song) cần thiết kế mới và owner quyết.
