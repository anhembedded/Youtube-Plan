# EPIC-030 — AI đọc kết quả mọi lệnh `vidkit` bằng JSON, không phải bóc chữ

- **Status:** 🔵 Planned · 0/4 task hoàn tất (A Ready).
- **Origin:** Owner, 2026-11-29: *"Viêt Epic cho các việc đó cho tui, chia epic như nòa là việc của bạn, thêm fearure thì bạn nên có desin luôn, task chỉ đề AI nhẹ làm thui"*; trước đó owner hỏi *"tool này chuyên cho AI dùng, có cần thiết kế like-MCP hay gì đó ko?"*.
- **North star:** [D-179 — khung JSON chung](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) (`VK-100`).
- **Phases:** Charter: bỏ, trong phạm vi D-067 · Discover: bỏ, D-179 §1 ghi bằng chứng · De-risk: bỏ, tùy chọn mới không phá đường cũ · Decisions: [D-179](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-179](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) — `--json` in một khung chung; không làm máy chủ MCP.
- **Dependencies:** [EPIC-026E](../EPIC-026_vidkit-qc-and-handoff/incomplete/EPIC-026E_machine-readable-next.md) làm `video-next --json` và dùng khung của task `A`. Lệnh mới của [EPIC-029](../EPIC-029_vidkit-scene-file-authoring/README.md) và [EPIC-031](../EPIC-031_vidkit-storyboard-without-voice/README.md) có `--json` nếu `A` xong trước, không thì task cuối của epic đó thêm.

---

## 1. Decisions already made
1. Không làm máy chủ MCP; CLI có JSON ổn định ([D-179](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) §2).
2. Khung giản đồ 1, mã thoát không đổi, chữ cho người không đổi từng byte (D-179 §3.1, §3.4).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Lệnh có đầu ra JSON | 1/15 (`video-bench`, dạng riêng) | 11 lệnh theo D-179 §3.3 (cộng `video-next` ở EPIC-026E) |
| stdout của `--json` là đúng một đối tượng JSON | — | Có test cho từng lệnh |
| Chữ không `--json` đổi | — | 0 byte (so trước và sau trên dự án mẫu) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-030A](incomplete/EPIC-030A_json-envelope-check-and-new.md) | Khung JSON, `JsonReporter`, `--json` cho `video-check`, `video-new` (`Execution` · Reasoning: `Medium`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-030B](incomplete/EPIC-030B_json-build-scene-make.md) | `--json` cho `video-build`, `video-scene`, `video-make` (`Execution` · Reasoning: `Medium`) | A | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-030C](incomplete/EPIC-030C_json-review-frame-pacing-cutout-subtitles.md) | `--json` cho `video-review`, `video-frame`, `video-pacing`, `video-cutout`, `video-subtitles`; hướng dẫn dùng `--json` (`Execution` · Reasoning: `Medium`) | A | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-030D](incomplete/EPIC-030D_review-a-to-c.md) | Rà độc lập `D-070` cho A, B, C (`Review` · Reasoning: `Medium`) | A, B, C | 🟡 | 🔵 Planned (`Blocked`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Triển khai | 11 lệnh có `--json`; test khung xanh | Kết quả test trong A, B, C |
| Rà | D không còn lỗi chặn | Biên bản trong D |

## 5. Out of scope
Máy chủ MCP; `--json` cho `fx-demos`, `video-join-voice`, `video-retime` (D-179 §3.3); `video-next` (EPIC-026E); đổi mã thoát.

## Notes (newest first)
- **2026-11-29** — Lập epic và thiết kế D-179.
