# EPIC-027D — Lập trình `SPIKE-01` (`30s`) bằng Remotion & Phối âm/Xuất phim qua `vidkit`

**Status:** ✅ Done (2026-11-29 — đã render & kiểm định thành công `30.00 s`, `1920×1080`, `24 fps`)
**Task type:** Execution
**Reasoning demand:** High — Lập trình 100% bằng code các chuyển động có kiểm soát (parallax, `WindMotion`, `WalkCycle` gắn `foot_anchor` chống trượt, `VehicleMotion` quay bánh + bụi, `DynamicLighting` đèn dầu/hoàng hôn chiều tối, seed ngẫu nhiên tất định) trong `tools/vidkit/remotion/`, nối âm thanh môi trường/SFX sẵn có và xuất file tái lập được qua `vidkit`.
**Readiness:** Ready — Đủ `DoR-1..7` sau khi Owner duyệt cổng ghép tĩnh `EPIC-027C` (`2026-11-29`).
**Source:** [EPIC-027](../README.md) (§4–§7 đề xuất `SPIKE-01`).
**Risk:** 🔴 — Đã xử lý trong thực thi (sửa quỹ đạo xe Jeep bám đường đất tránh đè hàng rào ruộng ở `18s` và neo đèn dầu vào hiên nhà sàn trái trong lớp parallax `stiltHuts` ở `25–29s`).
**Size:** L — Đã hoàn tất component `VillageMotionSpike` trong `tools/vidkit/remotion/`, dự án tái lập `produce/VP-901_vi/` và xuất `.mp4` qua `vidkit`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027C](EPIC-027C_static-composite-and-owner-gate.md).

---

## 1. Context and problem

### 1.1 Context
`EPIC-027C` đã được Owner duyệt 3 khung ghép tĩnh (`static_01..03`). `EPIC-027D` đã lập trình hoàn chỉnh chuyển động `30s` (`1920×1080`, `24 fps`, `720` khung) cho `SPIKE-01 — A Village in Motion` trong `tools/vidkit/remotion/`, sử dụng thẳng cầu nối `VK-91` của `vidkit` (`subtitles: false`, `voice_mean_db: -16.0`, `voice_anchor_30s.wav`) và kho âm thanh `Docs/Resources/Audio/`.

### 1.2 Core problems
Chứng minh AI có thể lập trình một cảnh Motion Comic có chiều sâu điện ảnh (`LayeredScene`, `CameraRig`, `WindMotion`, `WalkCycle` chống trượt chân, `VehicleMotion` quay bánh, `ParticleEmitter`, `DynamicLighting` + `ColorGrade`) và xuất qua `vidkit` tái lập được hoàn toàn bằng code, không chỉnh timeline thủ công.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/01_VIDKIT_AND_PRO009_STATUS.md` | Hợp đồng `24 fps` + `subtitles: false` + `voice_mean_db` | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Chia 3 phân đoạn `0–8s`, `8–20s`, `20–30s` | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/normalized/assets_manifest.json` | 17 asset PNG & tọa độ neo/pivot | Authoritative | Hoàn tất ở `EPIC-027B` |
| `tools/vidkit/remotion/src/Root.tsx` & `components.json` | Đăng ký composition & cầu nối `VK-91` (`#L1-L115`) | Reference | Đã đăng ký `VillageMotionSpike 1.0.0` |
| `Docs/Resources/Audio/` (`SFX-44`, `SFX-47`, `SFX-26`, `SFX-15`, `SFX-42`, `BGM-19`) | Âm thanh suối/làng, bước chân, động cơ, gió/đêm, nhạc nền | Reference | Có sẵn |

### 1.4 Scope
- **In-scope:** Tạo component Remotion `VillageMotionSpike.tsx`, đăng ký trong `components.json` + `Root.tsx` + `schema.ts`; khởi tạo dự án `vidkit` tái lập được tại `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/produce/VP-901_vi/` (`project.json`, `scenes.json`, `spike_script.md`, `spike_subtitles.srt`, `voice_anchor_30s.wav`, `images/VA-01..14_*.png`), chạy `vidkit video-build --quality final` xuất `spike-01-village-in-motion.mp4` (`30.00s`, `11.38 MiB`), trích ảnh mẫu `frame_03s..29s.png` để kiểm mắt và chạy `vidkit video-review`, `typecheck`, `run_tests.py`.
- **Out-of-scope:** Cài Godot/Blender, sửa code lõi Python của `vidkit`, hoặc viết vào video chính thức trong `Videos/`.
- **Invariants to preserve:** Tái lập 100% từ code + `assets_manifest.json` (`deterministic seed`); `npm.cmd run typecheck` và `python tools/vidkit/run_tests.py` PASS; giữ trần `sound_max_offset_db` của `AMN-13/pack.json`; gắn dòng nguồn minh bạch `"Technical Spike · Ligne-Claire Motion Comic Test (Non-Documentary)"`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Xuất được `.mp4` `30s` (`1920×1080`, `24 fps`) có tiếng bằng `vidkit video-build` | `ProbeFactsChecker` 0 lỗi, `30.00 s`, `11.38 MiB` (`< 50 MiB`), `video-review` 0 `FLAG` | *Integration*, *Reproducibility* |
| CR-2 | Chuyển động tự nhiên, âm khớp nhịp, code sạch | 6 ảnh trích `03, 10, 14, 18, 25, 29 s` đạt mắt sau 2 vòng tinh chỉnh vị trí Jeep/đèn dầu; `typecheck` & `run_tests.py` PASS | *Motion quality*, *Foot contact* |

## 3. Acceptance criteria
- [x] 1. Xuất hoàn chỉnh `SPIKE-01` `30s` (`1920×1080`, `24 fps`) trực tiếp bằng code Remotion + phối âm & đóng gói qua `vidkit video-build` (`O2`, `AC3`, `D-171`).
- [x] 2. Thể hiện đủ 3 lớp năng lực (`0–8s` parallax + gió + khói; `8–20s` đi bộ + xe quay bánh + che khuất + bụi; `20–30s` đèn dầu + chuyển màu chiều tối) với số đo render và lệnh chạy lại (`C3`, `R-14`, `R-40`).
- [x] 3. Bộ test `typecheck` (Node/TS) và kiểm thử `vidkit` hiện hành đều xanh (`AC3`, `D-069`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Component Remotion `VillageMotionSpike.tsx` (1.0.0) nhận toàn bộ 14 asset từ `produce/VP-901_vi/images/` qua `VK-91` (`FX-17`, `VA-901`), chạy liên tục `720` khung (`30.0 s @ 24 fps`) qua 3 cảnh `SC-1` (`0–8s`), `SC-2` (`8–20s`), `SC-3` (`20–30s`) nối mượt (`join: 0.0 s`) trong `scenes.json`.
- **Rationale:** Tận dụng nguyên trạng cầu nối `PRO-009` (`render_bridge.mjs`, `ContentAddressedMotionCache`), `FfmpegSoundMixer` và `ProbeFactsChecker` của `vidkit` mà không sửa một dòng code Python lõi nào.
- **Decision / authority reference:** [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md), `01_VIDKIT_AND_PRO009_STATUS.md`, `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`.
- **Lệnh tái lập (`reproducible CLI`):**
  ```powershell
  .\vidkit.cmd video-check Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Research\Spike-01_Village-in-Motion\produce\VP-901_vi
  .\vidkit.cmd video-build Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Research\Spike-01_Village-in-Motion\produce\VP-901_vi --quality final
  ```

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/remotion/src/components/VillageMotionSpike.tsx`, `core/schema.ts`, `Root.tsx`, `components.json` | Cài component `VillageMotionSpike` & chạy `npm.cmd run typecheck` | TypeScript biên dịch 0 lỗi |
| 2 | `Research/Spike-01_Village-in-Motion/produce/VP-901_vi/` | Tạo `voice_anchor_30s.wav`, `spike_script.md`, `spike_subtitles.srt`, `project.json` & `scenes.json` | `vidkit video-check` & `--lint-only` PASS |
| 3 | `vidkit video-build ... --quality final` + `run_tests.py` | Render `30s` `.mp4`, trích 6 ảnh kiểm & chạy test | Video `.mp4` đạt chuẩn & test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Đã copy 14 PNG đã chuẩn hóa (`VA-01..14_*`) vào `produce/VP-901_vi/images/` theo quy ước `VK-52`.
- **Stop conditions:** Dừng báo Owner nếu `vidkit video-build` phát hiện bất tương thích `24 fps` hoặc `ProbeFactsChecker`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/remotion/src/components/VillageMotionSpike.tsx`, `core/schema.ts`, `Root.tsx`, `components.json` | Component `VillageMotionSpike 1.0.0` (đã đăng ký cầu nối `VK-91`) |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/produce/VP-901_vi/` | Dự án `vidkit` hoàn chỉnh (`project.json`, `scenes.json`, `spike_script.md`, `spike_subtitles.srt`, `voice_anchor_30s.wav`, `images/VA-01..14_*.png`) và bản xuất cục bộ `build/spike-01-village-in-motion.mp4` (git-ignored) |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/out/render_frames/` | 6 ảnh kiểm mắt trích từ `.mp4` (`frame_03s.png`, `10s`, `14s`, `18s`, `25s`, `29s`) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `.\vidkit.cmd video-check` & `video-build ... --quality final` + `ffprobe` + `video-review` | Thoát 0, `.mp4` `30.00s`, `1920×1080`, `24 fps`, `AU/VI/MO` PASS | `VP-901: complete`; `BUILD_EXIT=0` (`162.32 s`, `h264_nvenc`, `11.38 MiB`); `AU-1=-14.0 LUFS`, `AU-2=-1.8 dBTP`, `VI-1..3 PASS`, `MO-10=0s` | Passed |
| 2 | Trích 6 khung (`3, 10, 14, 18, 25, 29 s`) bằng `ffmpeg` & đọc bằng `read_file` (đã sửa quỹ đạo Jeep + vị trí đèn hiên nhà ở vòng 2) | Bám đường đất không đè rào, bánh quay khớp, đi bộ tự nhiên, đèn dầu sáng ấm hiên nhà sàn | `out/render_frames/frame_{03,10,14,18,25,29}s.png` | Passed |
| 3 | `npm.cmd run typecheck` (sau `npm.cmd install` cài đủ `three`/`@types/three` theo `package.json`), `VIDKIT_SKIP_REGRESSION=1 python tools/vidkit/run_tests.py`, `check_docs.py` | 0 lỗi | `TYPECHECK_EXIT=0`; `unit=296 (3.8s), module=644 (106.9s), integration=44 (201.8s), VIDKIT_TEST_EXIT=0`; `check_docs.py` PASS | Passed |

- **Independent review:** Chuyển sang [EPIC-027E](../incomplete/EPIC-027E_evaluate-spike-and-godot-comparison.md) (Owner xem `.mp4`, chấm 11 tiêu chí + quyết định có đối chứng Godot cảnh `8–20s` hay không).

## Notes (written when done)
- **Thời gian render thực đo (`2026-11-29`, `--quality final`, `h264_nvenc`, 720 frames @ `1920×1080` `24 fps`):** `0.70 s` scene build, `0.00 s` lint, `1.22 s` audio mix (`SFX-44/42/47/26/15` + `BGM-19`), `159.7 s` Remotion PNG render (`222 ms/frame`, `~4.4 fps`), tổng `162.32 s` (`11,933,676 bytes` / `11.38 MiB`).
- **2 lỗi thị giác phát hiện khi đọc ảnh trích & đã sửa ngay trước khi đóng:** (Vòng 1) Xe Jeep đi quá sang trái tới `x=860` khiến mũi xe đè lên hàng rào ruộng lúa ở `18s`, và đèn dầu đặt ở cửa chòi phải bị chóp lá chuối tiền cảnh cắt ngang ở `25s`. (Vòng 2) Đã chỉnh quỹ đạo xe Jeep bám dải đường đất (`1375 -> 1085`, `y 542 -> 658`, scale `0.22 -> 0.295`) và neo đèn dầu trực tiếp trong lớp parallax nhà sàn trái `(274, 582)` kèm quầng sáng màn hình dịu mắt.
