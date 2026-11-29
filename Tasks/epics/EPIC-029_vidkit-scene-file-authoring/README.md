# EPIC-029 — AI viết `scenes.json` chắc tay: một danh mục khóa có kiểu, giản đồ JSON, lệnh tra khóa và mỗi cảnh một tệp

- **Status:** 🔵 Planned · 0/8 task hoàn tất (A Ready).
- **Origin:** Owner, 2026-11-29: *"Viêt Epic cho các việc đó cho tui, chia epic như nòa là việc của bạn, thêm fearure thì bạn nên có desin luôn, task chỉ đề AI nhẹ làm thui"* (viết epic cho các việc đó; chia epic là việc của assistant; tính năng mới phải có thiết kế; task để AI nhẹ làm).
- **North star:** [D-178](../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) (`VK-98`, `VK-99`).
- **Phases:** Charter: bỏ, trong phạm vi D-067 · Discover: bỏ, D-178 §1 ghi số đo · De-risk: bỏ, mọi thay đổi có test tương đương trên 21 dự án thật · Decisions: [D-178](../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) (rà thiết kế vòng 1 đã sửa, §6).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-178](../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) — danh mục khóa là nguồn duy nhất; `include` cho từng cảnh.
- **Dependencies:** [EPIC-026](../EPIC-026_vidkit-qc-and-handoff/README.md) cũng sửa manifest (029F chỉ đổi cách băm một đầu vào, không đổi giản đồ). `--json` cho lệnh mới dùng khung của [EPIC-030A](../EPIC-030_vidkit-json-output/incomplete/EPIC-030A_json-envelope-check-and-new.md) nếu nó xong trước.

---

## 1. Decisions already made
1. Danh mục khóa Python sinh ra bộ kiểm, giản đồ và `KEYS.md`; không thêm gói ([D-178](../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.1 đến §3.3).
2. Sai kiểu ở khóa được chuyển kiểu là lỗi có `fix`; sai kiểu khác là cảnh báo (§3.2).
3. Mục `{"include": ...}` trong `scenes`; tệp cũ và manifest cũ giữ nguyên (§3.4).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Cảnh báo "unknown key" sai trên 21 dự án | 474 | 0 (còn đúng 23 cảnh báo thật FX-01 `focus`) |
| Nơi ghi khóa của một hiệu ứng | 3 trở lên, lệch nhau | 1 (danh mục), test hai chiều |
| Giản đồ JSON cho `scenes.json` | Không | Có, sinh ra, được test |
| Giá trị sai kiểu | Traceback `ValueError` | `VidkitError` có `fix` |
| Đọc một cảnh của `VP-013_en` | Mở tệp 7.221 dòng | Mở một tệp cảnh (sau khi tách) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-029A](incomplete/EPIC-029A_key-catalogue-core.md) | Danh mục khóa: cấp tệp, cảnh, âm thanh, FX-01 đến FX-07 (`Execution` · Reasoning: `Medium`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-029B](incomplete/EPIC-029B_key-catalogue-rich-effects.md) | Danh mục khóa FX-08 đến FX-29 (`Execution` · Reasoning: `Medium`) | A | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-029C](incomplete/EPIC-029C_reader-uses-catalogue.md) | Bộ đọc kiểm khóa và kiểu theo danh mục (`Execution` · Reasoning: `Medium`) | A, B | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-029D](incomplete/EPIC-029D_review-a-to-c.md) | Rà độc lập `D-070` cho A, B, C (`Review` · Reasoning: `Medium`) | A, B, C | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-029F](incomplete/EPIC-029F_scene-include-files.md) | Mỗi cảnh một tệp qua `include`; băm manifest (`Execution` · Reasoning: `Medium`) | D | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-029E](incomplete/EPIC-029E_schema-and-describe.md) | Giản đồ JSON, `KEYS.md`, `video-describe` (`Execution` · Reasoning: `Medium`) | D | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-029G](incomplete/EPIC-029G_scenes-split-command.md) | Lệnh `video-scenes-split` (`Execution` · Reasoning: `Low`) | F | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-029H](incomplete/EPIC-029H_review-e-to-g.md) | Rà độc lập `D-070` cho E, F, G (`Review` · Reasoning: `Medium`) | E, F, G | 🟡 | 🔵 Planned (`Blocked`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Danh mục và bộ đọc | A, B, C xong; 21 dự án chỉ còn 23 cảnh báo thật; `SceneFileSpec` không đổi | Test của C; biên bản D |
| Giản đồ và tách tệp | E, F, G xong; manifest của 21 dự án không đổi trạng thái | Test của E, F, G; biên bản H |

## 5. Out of scope
- Sửa `scenes.json` của các video (kể cả 23 FX-01 `focus`, chờ owner: Q-037).
- Tách các dự án thật bằng `video-scenes-split` (người làm video quyết khi nào).
- Kiểm bằng thư viện `jsonschema` (không thêm gói).

## Notes (newest first)
- **2026-11-29** — Lập epic; thiết kế D-178 rà vòng 1 (FAIL, không lỗi chặn), đã sửa 9 điểm cần sửa trước khi chia task.
- **2026-11-29** — Owner duyệt Q-038 (SRC-522); `EPIC-029A` Ready.
