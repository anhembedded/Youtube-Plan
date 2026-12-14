# EPIC-041 — `vidkit` dựng video từ một `timeline.json` đọc và sửa tay được

- **Status:** ✅ Done (2026-12-05): A..G xong; việc dọn còn lại ở [TASK-026](../../backlog/TASK-026_vidkit-orphan-sweep-after-scenes-json.md)
- **Origin:** [PRO-013](../../proposal/PRO-013.md), chấp nhận ở [D-213](../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md)
- **North star:** [PRO-013](../../proposal/PRO-013.md) §2 (kết quả, tiêu chí CR-1..CR-5, hình dạng tệp) và [SPEC của vidkit](../../../tools/vidkit/docs/SPEC.md) (các `VK-nn` mới do task A viết)
- **Phases:** Charter: skipped — PRO-013 là charter · Discover: skipped — PRO-013 §1 và task A (đếm tệp phải đổi) đủ · De-risk: skipped — rủi ro chính (dựng lại bản dài khớp bản cũ) được đo ở task E · Decisions: [D-211](../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-212](../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-213](../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** D-211 (timeline là gốc thời gian, một hệ), D-212 (mỗi câu một tệp, mọi ngách), D-213 (OPT-B, gỡ `scenes.json` sau Pilot 01, bản dài EN trước)
- **Dependencies:** Âm thanh và hình của Pilot 01 `AMN-15` ([EPIC-038B](../EPIC-038_derisk-english-learning-system/incomplete/EPIC-038B_pilot01-production-and-timebox.md)); không chặn việc owner xem bản dài đã dựng.

---

## 1. Decisions already made
1. Thời gian của video mới chỉ đến từ timeline; video cũ không chuyển ([D-211](../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md)).
2. Mỗi câu lời dẫn hoặc thoại là một tệp, một clip trên track `voice`; khoảng nghỉ theo storyboard ([D-212](../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md)).
3. Tệp riêng của kênh biên dịch xuống bộ vẽ hiện có; gỡ `scenes.json` sau Pilot 01; dựng lại bản dài EN trước ([D-213](../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md)).

## 2. Goals — measurable
| Metric | Today (measured 2026-12-04) | When the epic is done |
| :--- | :-: | :-: |
| Tọa độ pixel trong tệp dựng của video mới | Có (camera cũ, ví dụ `VP-025_vi`) | `0` (PRO-013 CR-3) |
| Tệp phải mở để biết giây N có hình, thoại, tiếng nào | `scenes.json` + `.srt` + tệp giọng | `1` (`timeline.json`, PRO-013 CR-1) |
| Chỗ phải sửa để dời một clip hoặc đổi khung | Nhiều (mốc `say`, giây của cảnh) | `1` (PRO-013 CR-2) |
| Bản dài EN Pilot 01 dựng từ timeline | Chưa (dựng ngoài `produce/`) | Dựng được, độ dài và `LUFS` khớp bản `pilot01_long_4phase_v1.mkv` (e.g. ±0,1 s, ±0,5 LU, chốt ở task A) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-041A](completed/EPIC-041A_design-timeline-json.md) | Thiết kế: `VK-nn`, thiết kế mô-đun, giản đồ `timeline.schema.json`, danh sách tệp phải đổi, rà soát độc lập (`Design` · Reasoning: `High`) | None | 🔴 | ✅ Done (2026-12-04) |
| [EPIC-041B](completed/EPIC-041B_read-and-compile-timeline.md) | Mô-đun thuần `timeline`: kiểu, đọc tệp, giải giây, khung tỷ lệ, biên dịch (`Execution` · Reasoning: `High`) | EPIC-041A | 🔴 | ✅ Done (2026-12-04) |
| [EPIC-041C](completed/EPIC-041C_place-audio-and-subtitles.md) | Nối vào `project`: dựng từ timeline, giọng ghép, phụ đề sinh ra, SFX và nền, chuyển cảnh từng cặp, lệnh `video-timeline` (`Execution` · Reasoning: `High`) | EPIC-041B, EPIC-041D | 🔴 | ✅ Done (2026-12-04) |
| [EPIC-041E](completed/EPIC-041E_rebuild-pilot01-long-en.md) | Dựng lại bản dài EN Pilot 01 từ timeline, so với bản cũ, đo CR-1..CR-3 (`Execution` · Reasoning: `Medium`) | EPIC-041B..D | 🔴 | ✅ Done (2026-12-04) |
| [EPIC-041D](completed/EPIC-041D_timeline-lint-and-report.md) | Luật `TL-01..TL-14` và bảng timeline đã tính ra (`Execution` · Reasoning: `Medium`) | EPIC-041B | 🟡 | ✅ Done (2026-12-04) |
| [EPIC-041F](completed/EPIC-041F_docs-and-code-review.md) | Tài liệu, kỹ năng (mỗi câu một tệp, khoảng nghỉ), rà soát độc lập mã (`Review` · Reasoning: `Medium`) | EPIC-041B..E | 🟡 | ✅ Done (2026-12-04) |
| [EPIC-041G](completed/EPIC-041G_remove-scenes-json-path.md) | Gỡ đường `scenes.json` khỏi các lệnh dựng; mẫu, test, SPEC và tài liệu theo timeline (`Execution` · Reasoning: `Medium`) | EPIC-041E, EPIC-041F | 🟡 | ✅ Done (2026-12-05) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | SPEC, thiết kế, giản đồ, danh sách tệp phải đổi; rà soát độc lập không còn lỗi chặn | Task A Notes, nhật ký rà soát; Not done until verified |
| Xây dựng | B, C, D xong; bốn mức test và kiểm kiến trúc xanh | Kết quả `run_tests.py --full` có ngày |
| Kiểm trên video thật | Bản dài EN Pilot 01 dựng từ timeline, khớp bản cũ, CR-1..CR-3 đạt | Task E Notes, số đo; owner xem |
| Dọn | Đường `scenes.json` gỡ khỏi lệnh dựng của `main`; commit `f1d9635` là bản cuối còn dựng đường cũ (nhãn git không đẩy lên được) | Task G Notes |

## 5. Out of scope
Giao diện kéo thả và trình xem HTML; chuyển video cũ (D-211); thay bộ vẽ, hiệu ứng, lint hiện có, mix (dùng lại); tải hay chọn công cụ mới.

## Notes (newest first)
- **2026-12-05** — G xong: mẫu và test chuyển sang timeline, gỡ 7 lệnh và đường dựng cũ, SPEC có bảng "Gỡ đường `scenes.json`"; mô-đun mồ côi còn lại chuyển sang TASK-026; `run_tests.py --full` và `check_docs.py` sạch.
- **2026-12-04** — D xong: `GeometryEditChecker` (TL-01..TL-14) và `EditTable`; `VK-165` ở mức `B`; nháp Pilot 01 đạt `0` lỗi với độ dài đo thật; chi tiết ở Notes của task D.
- **2026-12-04** — B xong: mô-đun thuần `timeline` (đọc, giải giây, khung tỷ lệ, biên dịch), `VK-162/163/164/166` ở mức `B`; chi tiết ở Notes của task B.
- **2026-12-04** — Owner: *"Neu epic da OK thi tui bao AI khac lam, ban chi viet task vs desing thui"* (nếu epic đã ổn thì owner giao AI khác làm; trợ lý này chỉ viết task và thiết kế). B, D, C giao cho người làm khác; Owner duyệt 11 mục `DATA_ALLOWLIST` của B (D-072): *"Duyet. ban update luon cho nay"* (2026-12-04); ghi trong hợp đồng B §4.3.
- **2026-12-04** — A xong: thiết kế `timeline.md` v0.3 sau hai vòng rà độc lập (7 lỗi chặn đã sửa); hợp đồng B, D, C `Ready` (thứ tự B → D → C: B, D thuần, C nối `project`); nháp `timeline.json` Pilot 01 hợp lệ.
- **2026-12-04** — Mở epic từ PRO-013 (D-213); task A bắt đầu.
