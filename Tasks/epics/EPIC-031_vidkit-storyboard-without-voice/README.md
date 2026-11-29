# EPIC-031 — Storyboard và ảnh phương án dựng bằng một lệnh, không cần giọng và không chép dự án

- **Status:** 🔵 Planned · 0/4 task hoàn tất (A Ready).
- **Origin:** Owner, 2026-11-29: *"Viêt Epic cho các việc đó cho tui, chia epic như nòa là việc của bạn, thêm fearure thì bạn nên có desin luôn, task chỉ đề AI nhẹ làm thui"* (viết epic cho các việc đó; chia epic là việc của assistant; tính năng mới phải có thiết kế; task để AI nhẹ làm).
- **North star:** [D-180](../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) (`VK-101`), cổng storyboard [D-119](../../../Docs/Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md).
- **Phases:** Charter: bỏ, trong phạm vi D-067 và D-119 · Discover: bỏ, D-180 §1 · De-risk: bỏ, tờ ghi rõ là ước lượng · Decisions: [D-180](../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) (rà thiết kế vòng 1 đã sửa, §6).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-180](../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) — thời gian ước lượng qua cổng `SubtitleReader`, âm thanh im qua cổng `AudioPlanner`, lệnh `video-storyboard`, `--scenes`.
- **Dependencies:** `--json` dùng khung của [EPIC-030A](../EPIC-030_vidkit-json-output/incomplete/EPIC-030A_json-envelope-check-and-new.md) nếu nó xong trước.

---

## 1. Decisions already made
1. Không tệp giọng giả, không dự án chép; cùng mã vẽ khung với bản thật ([D-180](../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) §2).
2. Số của kênh (tốc độ âm tiết, khoảng đầu, khoảng giữa cảnh) nằm ở `pacing` của gói ngách (§3.1).
3. Tờ ghi "ESTIMATED TIMING" khi thời gian là ước lượng; không phải bằng chứng về nhịp (§3.2, §4).

## 2. Goals — measurable
| Metric | Today (2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Bước tay để có storyboard trước khi có giọng (hướng dẫn `use-vidkit` bước 3) | 6 (chép dự án, đường dẫn tuyệt đối, SRT ước lượng, giọng nhiễu, khai `sound_levels`, chạy `video-frame`) | 1 lệnh |
| Bước tay để vẽ phương án (bước 7) | Chép dự án nháp | `--scenes <tệp>` |
| Tệp giả có thể lọt vào repo | Có (giọng nhiễu) | Không |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-031A](incomplete/EPIC-031A_estimated-timing-and-silent-audio.md) | Thời gian ước lượng, âm thanh im, số trong `pacing` (`Execution` · Reasoning: `Medium`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-031B](incomplete/EPIC-031B_storyboard-command-and-sheet.md) | Lệnh `video-storyboard` và tờ khung (`Execution` · Reasoning: `Medium`) | A | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-031C](incomplete/EPIC-031C_scenes-override-and-guide.md) | `--scenes` cho `video-frame`, `video-storyboard`; hướng dẫn bước 3 và 7 (`Execution` · Reasoning: `Low`) | B | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-031D](incomplete/EPIC-031D_review-a-to-c.md) | Rà độc lập `D-070` cho A, B, C (`Review` · Reasoning: `Medium`) | A, B, C | 🟡 | 🔵 Planned (`Blocked`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Triển khai | Dự án mẫu không SRT, không giọng, không tệp tiếng động cho ra tờ storyboard; manifest và đầu vào không đổi byte | Test của B |
| Rà | D không lỗi chặn | Biên bản D |

## 5. Out of scope
Chỉnh tốc độ ước lượng theo giọng thật (cần số đo của owner); tờ có tiếng; thay cổng duyệt storyboard của owner (D-119).

## Notes (newest first)
- **2026-11-29** — Lập epic; thiết kế D-180 rà vòng 1 (FAIL, một lỗi chặn: vẫn chạy lên lịch âm thanh), đã sửa trước khi chia task.
- **2026-11-29** — Owner duyệt Q-038 (SRC-522).
