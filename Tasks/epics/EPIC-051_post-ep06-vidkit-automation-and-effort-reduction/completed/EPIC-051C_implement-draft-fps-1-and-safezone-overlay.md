# EPIC-051C — Cài đặt cờ `--draft-fps 1` (`1080p`) và lưới `safezone` trong `tools/vidkit/`

**Status:** ✅ Done (2026-12-16)
**Task type:** Execution
**Reasoning demand:** Medium — extending `vidkit` render & inspect pipeline for 1-fps 1080p draft builds and platform UI safe-zone visualization
**Readiness:** Ready — thiết kế khóa ở v0.3 sau hai vòng rà soát độc lập (`2026-12-16`)
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟡 — frame-rate resampling mismatch could desynchronize audio/subtitle cues if filter graph timestamps drift
**Size:** M — CLI flag, render adapter update, safe-zone overlay helper, and unit tests
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-051A](../completed/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md)

---

## 1. Context and problem

### 1.1 Context
Triển khai cơ chế dựng nhanh `1080p @ 1 fps` (`--draft-fps 1`) và ảnh/frame kiểm lưới vùng an toàn YouTube/Reels (`safezone`) theo thiết kế của `EPIC-051A`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-3 | Xem `EPIC-051A` `PRB-3` (thiếu `1080p @ 1 fps` nhanh và lưới `safezone` trực quan) | `render_adapters` chưa hỗ trợ cờ `--draft-fps 1` và vẽ khung vùng che nền tảng | O3, C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md` | §1, §4, §5, §7 (`VK-179`, `VK-182`), §8 | Authoritative | v0.3 (2 vòng rà soát độc lập, `2026-12-16`) |
| `.agents/rules/vidkit-code-rules.md` | §1–§4, §6, §7, §9, §10 | Authoritative | HEAD |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | Thêm hàng `VK-nn`; hướng nhập (SAD §4) | Authoritative | HEAD |
| `render_adapters.py`, `options.py`, `video_make_cli.py`, `video_scene_cli.py`, `encoder_choice.py`, `media/impl/ffmpeg_command_builder.py`, `ffprobe_probe.py`, `qa/impl/safe_area_rule.py` | Đã đọc trong thiết kế | Reference | HEAD |

### 1.4 Scope
- **In-scope:** `VK-179` (`--draft-fps N`, kể cả đầu dò `avg_frame_rate` cho `.mkv`) và `VK-182` (`--safe-zone`, `lint.safe_zone`, `SafeStrips`, `ZoneProvider`, `zones` qua `make_encoder`); khóa `lint.safe_zone` `portrait` của `AMN-13` (`top 512`, `bottom 887` điểm ảnh khung tham chiếu `1920`); `USAGE.md`, `use-vidkit` và `validate-production` (hiện nói chưa có cờ `1 fps`); đo thật trên `VP-041_en`.
- **Out-of-scope:** luật lint `BP-08` (`EPIC-051B`); số `16:9` của góc nhãn thời lượng (**Unknown — cần hỏi Owner**, cơ chế vẫn cài, thiếu số thì `VidkitError` có `fix`); đổi mặc định của `--quality final`/`preview`.
- **Invariants to preserve:** `--quality final` và `preview` không đổi; `D-185`; `CommandBuilder.build` không đổi chữ ký; chuỗi `-vf` cũ nguyên văn khi không có `zones`; mọi bản có hậu tố khác rỗng có `delivers = False`; tệp ≤ `400` dòng, hàm ≤ `40` dòng.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-2 | Tốc độ và độ nét | `--quality sample --draft-fps 1` giữ `1080x1920`; pha vẽ khung + mã hóa nhanh `>= 10x` bản `30 fps` cùng cỡ (đo `VP-041_en`, ghi từng pha và tổng thời gian) | PRB-3 |
| CR-4 | Đồng bộ | Thời lượng tệp ra lệch `<= 0,5 s` so với bản `30 fps`; `FACT-FPS` không báo sai ở `.mkv` | PRB-3 |
| CR-5 | Vùng an toàn đúng số | Test khẳng định `512/887` ở khung tham chiếu `1920` thành `288/499` điểm ảnh ở `1080x1920` và khung ra có điểm đỏ đúng trong dải | PRB-3 |

## 3. Acceptance criteria
- [x] 1. `--draft-fps N` ở `video-build`, `video-make`, `video-scene` dựng `1080p` ở `N` fps, `N > fps` là lỗi có `fix`, kết hợp với `preview`/`final` là lỗi; thời lượng, phụ đề và âm thanh khớp (`O3, C3`).
- [x] 2. `--safe-zone` vẽ dải đỏ theo `lint.safe_zone` trên bản nháp (hậu tố `_zones`, không phải bản giao), kèm `USAGE.md`, `use-vidkit`, `validate-production` và test xanh 100% (`O2, AC3`); phần `16:9` làm cơ chế, chờ số của Owner.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §4–§5: `render_profile(quality, draft_scale, draft_fps, safe_zone)`; `scaled_project(..., draft_fps)` ném lỗi khi `N > fps`; `drawbox` trước `scale` qua `FfmpegCommandBuilder(codec, subtitle, zones=())`; `ZoneProvider` ở `project`.
- **Rationale:** [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §2, §4, §5, hai vòng rà soát độc lập.
- **Decision / authority reference:** [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md), [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), `vidkit-code-rules` §2, §7 mục 3a (có render contact sheet cho thay đổi hình).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `ffprobe_probe.py` | Ưu tiên `avg_frame_rate` hợp lệ; thêm `test_regression_probe_fps_mkv_1fps` | `.mkv` `1 fps` qua `FACT-FPS` |
| 2 | `render_adapters.py`, `options.py`, `video_make_cli.py`, `video_scene_cli.py`, `video_build_cli.py` | Thêm `--draft-fps`, `--safe-zone`, `render_profile`, `scaled_project` | Hậu tố `_draft{N}fps`, `_zones`; `delivers=False` |
| 3 | `qa` | `SafeStrips(ABC)` + `ReferenceSafeStrips`; `SafeAreaRule` dùng chung, test cũ giữ nguyên | Quy đổi một chỗ |
| 4 | `project`, `media/impl/ffmpeg_command_builder.py`, `encoder_choice.py` | `ZoneProvider`, `zones` qua hàm tạo và `make_encoder`, `_render_or_remux` | `-vf` có `drawbox` trước `scale` |
| 5 | AMN-13 `pack.json` | `lint.safe_zone.portrait = {top 512, bottom 887}` | `--safe-zone` chạy trên Short |
| 6 | Đo thật `VP-041_en` | Dựng `30 fps` và `--draft-fps 1` cùng khổ, ghi từng pha; thử lint, `DL-1..3`, cảnh ngắn ở `1 fps` | Số đo vào Notes |
| 7 | Contact sheet | Render khung có dải, đọc ảnh (quy tắc §7 mục 3a) | Ảnh đính ở Notes |
| 8 | `SPEC.md`, `media.md`, `project.md`, `USAGE.md`, `use-vidkit`, `validate-production` | Hàng `VK-179`, `VK-182`; bỏ câu "chưa có cờ 1 fps" | `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu ở `1 fps` một cảnh ngắn không dựng được, in `fix` nêu cảnh đó, không nâng fps lặng lẽ; nếu `DL-*` báo sai vì fps thì bản nháp bỏ dòng đó và ghi lý do.
- **Stop conditions:** dừng, báo Owner nếu `ffmpeg` hiện có không dựng `1 fps` kèm âm thanh đúng thời lượng; thời lượng hoặc phụ đề lệch `> 0,5 s`; quy tắc `avg_frame_rate` làm sai một tệp đã phát hành; hoặc `video_build_cli.py` vượt `400` dòng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/` | Mã `VK-179`, `VK-182` |
| `tools/vidkit/tests/` | Đơn vị, mô-đun, tích hợp (ffmpeg thật), hồi quy `.mkv` |
| `tools/vidkit/docs/`, `.agents/skills/use-vidkit`, `validate-production` | Tài liệu, từ vựng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `run_tests.py --module project --module media`, `tests/integration/test_draft_fps.py` | PASS; `4` khung ở `1 fps`, âm `4 s` | `tests/integration/test_draft_fps_safe_zone.py`, [thiết kế §4a](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) | `PASS`: `run_tests.py --module project media qa` xanh; `tests/integration/test_draft_fps_safe_zone.py` (`10` test) xanh, `1 fps` đúng độ dài |
| 1 | Đo `VP-041_en`: `30 fps` và `--draft-fps 1` | Pha khung + mã hóa `>= 10x`; lệch thời lượng `<= 0,5 s` | [thiết kế §4a](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) | Vẽ khung + mã hóa `24,8x`, độ dài lệch `0,2 s` |
| 2 | `tests/integration/test_safe_zone.py` + contact sheet đã đọc | Điểm đỏ đúng trong dải | `tools/vidkit/docs/evidence/EPIC-051C_safe-zone_VP-041_en.png` | `tests/integration/test_draft_fps_safe_zone.py` và contact sheet đã đọc (hai lần, tác nhân rà soát) |
| 1, 2 | `python3 tools/vidkit/run_tests.py --full --jobs 4` và `check_docs.py` | Toàn bộ PASS; `0` findings | rà soát `EPIC-051E` | `--full --jobs 4` xanh (integration `143`, regression `70`; chạy lại bởi rà soát `EPIC-051E`), `check_docs.py` `0` findings |

- **Independent review:** một tác nhân ngữ cảnh mới rà riêng task này, đọc cả contact sheet (D-070, §7 mục 3a), trước khi đóng; `EPIC-051E` rà tổng thể sau cùng.

## Notes
- **Đã làm:** `VK-179` (`--draft-fps`, đầu dò `avg_frame_rate`) và `VK-182` (`--safe-zone`, `lint.safe_zone`, `SafeStrips`, `ZoneProvider`, `zones` vào `drawbox`); khóa `lint.safe_zone.portrait` `512/887` của `AMN-13`; hàng SPEC, tài liệu, hai quy trình của tác nhân. Số đo thật ở [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §4a: vẽ khung + mã hóa `24,8x`, tổng `12,3x` (nóng) / `7,5x` (nguội); độ dài lệch `0,2 s`. Contact sheet: `tools/vidkit/docs/evidence/EPIC-051C_safe-zone_VP-041_en.png`.
- **Kiểm:** `run_tests.py --full --jobs 4` xanh (unit, module, integration `139`, regression `70`) ở commit đầu; sau sửa theo rà soát chạy lại project, media, qa, architecture `26` và `test_draft_fps_safe_zone` (`10`) đều xanh; `check_docs.py` OK. Chưa chạy lại `--full` sau các sửa nhỏ này (Assumption: các sửa chỉ chạm `pack_zone_provider`, loader, `video_make_cli`, test).
- **Giới hạn đã biết:** số `16:9` của góc nhãn thời lượng **Unknown, cần hỏi Owner** (cơ chế có, thiếu số thì lỗi có `fix`); `drawbox` hai dải chồng ở góc đậm gấp đôi; ở `1 fps` nối là cắt cứng, `MO-8/9` sai lệch.
- **Independent review:** Completed (D-070, [thiết kế §4a](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md), 2026-12-16, tác nhân ngữ cảnh mới, đọc contact sheet và tự cắt khung ở `3` thời điểm): *PASS WITH FIXES*, `0` chặn, `5` cần sửa, `6` nhỏ. Đã sửa NF-1 (`video-make` ở `--draft-fps` không thoát `1` vì `VI-1..3`, `_review_exit` + test + tài liệu), NF-2 (bảng §4a ghi nóng/nguội), NF-3 (loader: kiểu số, `bool`, `None` thành `VidkitError`), NF-4 (cắt dải theo khung, bỏ dải mỏng), NF-5 (bốn test tích hợp: `--draft-scale` cùng `--draft-fps`, `--audio-only`, `--safe-zone` ở `final`, `video-make`), M-1, M-3, M-4 (kiểm hai đầu bề rộng), M-5 ghi ở `media.md`. M-2, M-6 giữ (hằng màu là của công cụ, `PackZoneProvider` ở gốc dựng dây).

