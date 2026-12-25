# EPIC-054A — Baseline, nguồn kiểm thử và bảng disposition

## 1. Bảng nguồn & SHA-256

| Nguồn | Đường dẫn / Ref | Git commit | SHA-256 | Vai trò |
| :--- | :--- | :--- | :--- | :--- |
| Timeline VP-906 | `.../lam-di-vu-trong-phung/long/vi/produce/VP-906_vi/timeline.json` | `0b39aae2` | `ec780e1be7c6179255884d4f2faa8a5523f90e287f65b9aec5c1b05768a09c6c` | Mẫu bố cục, camera, ending `60 s` (`END-B01..B10`) |
| README VP-906 | `.../lam-di-vu-trong-phung/long/vi/produce/VP-906_vi/README-CINEMATIC-VP906.md` | `0b39aae2` | Ghi nhận văn bản | Xác nhận `2.926,875 s` (`48:46,875`), `575` beat `SC01–64` + ending `60 s` |
| Production map 348T | `.../lam-di-vu-trong-phung/long/vi/production-map/PRODUCTION-MAP-348T.json` | `0b39aae2` | `fae26242379f24f69af9acd08c4288940f1a761218d47e0d5673f1f64bfb3ac0` | Bản đồ nội dung `348` dòng, `22` cảnh, `12.636` từ |
| Script trỏ bởi 348T | `SCRIPT-REVISION-2026-12-24.md` (ghi trong `baseline` của map 348T) | — | `e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15` | `runtime_150wpm: "88:12"` (chênh `70:20` nêu ở SRC-692) |
| Script repo hiện hành | `.../lam-di-vu-trong-phung/long/vi/05_SCRIPT.md` | `0b39aae2` | `7582e3882aa2479308789be72a60eefb6e1fbfb66881b9a978f3384721f2d4dc` | File kịch bản hiện có trên `main` |
| Driver native cũ | `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | `1fa3c008` | Git blob | Nền native cinematic trước EPIC-054 |
| Checkpoint EPIC-054 | Branch `main` | `f67990eb` | Git commit | 64 file WIP (đã sửa lỗi refactor dở + thêm regression `BUG-25D-01`) |
| SRC-692 | [`Docs/Evidence/SRC-692.txt`](../SRC-692.txt) | `f67990eb` | — | Spec §0–§10 + bug report §11 (`BUG-25D-01`..`BUG-QC-01`) |

### Phân biệt số đo lặp lại được vs số liệu do spec báo

| Chỉ số | Nguồn | Trạng thái xác minh |
| :--- | :--- | :--- |
| `VP-906`: `2.926,875 s`, `575` beat + `60 s` ending (`END-B01..B10`, `BGM-39`, `SFX-75..85`) | `README-CINEMATIC-VP906.md` | **Verified** từ hồ sơ repo |
| `348T`: `22` cảnh, `348` dòng, `pause_seconds: 237.85`, `runtime_150wpm: "88:12"` | `PRODUCTION-MAP-348T.json` | **Verified** từ file JSON |
| `36` đảo hướng zoom, `47` nhảy biên cùng tranh (pilot `14:16`) | SRC-692 §0, §11 (`BUG-CAM-01`) | **Reported by spec — unverified** (thiếu file pilot/report gốc) |
| Integrated `−14,9 LUFS`, true peak `+0,1 dBFS` (storyboard excerpt) | SRC-692 §0, §11 (`BUG-AUD-01`) | **Reported by spec — unverified** (thiếu file excerpt gốc) |
| `70:20` runtime 348T | SRC-692 §0 | **Reported by spec — differs** từ `88:12` của `PRODUCTION-MAP-348T.json` |
| Render `854×480@10 fps` ≈ `8–9 fps` trên VM `4 vCPU / 6 GB` | SRC-692 §6 | **Reported by spec**; máy hiện tại dựng synthetic `1500` frame (`h264_nvenc`) trong `63,4 s` (`23,6 fps`) |

## 2. Media repo vs tài sản thiếu cục bộ

- **Có sẵn trong repo (đã khóa git):** `348` WAV giọng 348T (commit `14ed9f94`), `BGM-39` và `BGM-43..45`, `SFX-75..112` (commit `0b39aae2`).
- **Không có cục bộ (cần cấp lại nếu muốn chạy phim thật):** `IMG-*` và `END-*` trên Drive; file `DIAGNOSIS-AND-FIX-TEST150.md`; diff local tiền-checkpoint của `cinematic_fullbleed.py`/`cinematic_factory.py`; video `TEST150` gốc bị đen khung tại `t=5s, 79s, 110s`.

## 3. Map đoạn Test150 & lượng tử hóa 15 fps

| Phân đoạn | Thời lượng spec (s) | Frame lý tưởng `@15 fps` | Frame nguyên đề xuất | Sai số (s) | Ghi chú đối chiếu |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Hook | `37,1` | `556,5` | `557` | `+0,033` | Cặp cảnh hero mở đầu |
| Mưa | `53,6` | `804,0` | `804` | `0,000` | Cảnh mưa `rain` + depth |
| Cưới | `39,0` | `585,0` | `585` | `0,000` | Cảnh cưới `wedding-amber` / `candle-bokeh` |
| Epilogue | `20,4` | `306,0` | `306` | `0,000` | Trích đoạn từ ending `60 s` (`END-B01..B10`, `BGM-39`, `SFX-75..85`) của VP-906 |
| **Tổng** | **`150,1`** | **`2.251,5`** | **`2.252`** | **`+0,033`** | Lệch `< 1` frame ở `15 fps` |

> **Phạm vi kiểm thử theo chỉ đạo owner:** Do thiếu patch `TEST150` và media Drive gốc, việc phát triển và xác minh công cụ Vidkit được **mở chặn (unblocked)** bằng fixture tượng trưng (`tools/vidkit/examples/epic054/make_layers.py`, `VP-901_fixture-*`, `VP-902_synthetic-test150`). Riêng cổng đối chiếu phim thật *Làm Đĩ* vẫn **bị chặn** cho tới khi owner cung cấp đúng media và file `DIAGNOSIS-AND-FIX-TEST150.md`.

## 4. Bảng disposition các module / patch trong checkpoint `f67990eb`

| File / module | Thay đổi từ `1fa3c008` → `f67990eb` | Trạng thái disposition | Ảnh hưởng downstream |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | Thêm `camera.easing: linear`, `camera.continuity`, `depth_stack`, `particle_options`, `light_options`; đã sửa lỗi refactor `_setup_camera` | **Keep (verified 114 tests)** | Unblocked cho `054C/D/F` |
| `tools/vidkit/vidkit/fx/impl/cinematic_depth.py` | Compositor `depth_stack` dùng `warp_in` trực tiếp trên RGBA (bypass `ImageSampler.sample()` đục — fix gốc `BUG-25D-01`) | **Keep (verified regression)** | Unblocked cho `054D/I` |
| `tools/vidkit/vidkit/project/impl/cinematic_factory.py` | Validate `depth_stack` (role, RGBA, opaque bg, blur `0..24`, parallax `≤24`), `particle_between` | **Keep (verified)** | Unblocked cho `054D/E` |
| `tools/vidkit/vidkit/project/impl/cinematic_continuity.py` | Validator continuity giữa các clip kề nhau cùng `master_id` (scale/focal/velocity/depth offset) | **Keep — mở rộng plot & report ở `054C`** | Cần bổ sung plot & kiểm trên `Test150` |
| `tools/vidkit/vidkit/fx/impl/cinematic_particles.py` | Particle tile tuần hoàn 3×3, dịch subpixel, `practical_light` | **Keep — calibrate sau encode ở `054F`** | Cần contact sheet 480p/720p + metric |
| `tools/vidkit/vidkit/assets/impl/{aligned_cutout,background_fill}.py` | Pipeline cutout `--manual-mask` & `--background-fill` (`blur-fill`/`opencv-inpaint`/`clone-mirror`) | **Keep (verified unit tests)** | Unblocked cho `054E` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py` | Multi-cue sidechain ducking đệm im lặng tới hết bản mix | **Keep (verified 7 integration tests)** | Unblocked cho `054G` |
| `tools/vidkit/vidkit/project/impl/video_sound_cli.py` | Xuất stem (`--stems`), đo cửa sổ thoại `-45 dB / 0.25 s` | **Keep — bổ sung kiểm true peak/mono ở `054G`** | Cần báo cáo đầy đủ theo AC4 |
| Patch `DIAGNOSIS-AND-FIX-TEST150.md` gốc | Không tồn tại trong workspace hay worktree Codex/Claude cục bộ | **Missing — blocked cho parity phim thật** | Owner cấp lại đường dẫn/commit nếu cần đối chiếu |

## 5. Git worktree đã kiểm

`git log -n 6 --oneline -- tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py`:
- `f67990eb wip(vidkit,epic-054): checkpoint 2.5D depth, camera continuity, particles, audio stems and bug report §11`
- `1fa3c008 vidkit cinematic native + VP-906 skin-safe mix: build bang vidkit, bo Python renderer (#74)`
