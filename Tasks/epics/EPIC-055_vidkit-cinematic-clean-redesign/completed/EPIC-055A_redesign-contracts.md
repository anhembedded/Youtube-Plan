# EPIC-055A — Chốt thiết kế `PlateCache`, `CameraState`, `ParticlePipeline` và `AudioTwoPass`

**Status:** ✅ Done (2026-12-25)  
**Task type:** Design  
**Reasoning demand:** High  
**Readiness:** Ready — Đã có đủ bằng chứng code thật từ `EPIC-054` (`9a9f1bb5`).  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** Không có.

## 1. Context and problem

Bốn điểm chắp vá được phát hiện trực tiếp qua 2 lượt rà độc lập trong `EPIC-054`:
1. `ImageSampler.sample()` flatten alpha nên `composite_depth` bypass bằng `warp_in` + `.resolve()` rời.
2. `crop_at`, `depth_phase`, `camera_seconds`, `check_cinematic_continuity`, `continuity_report` tách rời.
3. Hai đường vẽ hạt song song (`_build_foreground_sprite` cũ vs `particle_tile`) và `practical_light()` blur full-frame.
4. `loudnorm` 1-pass động làm stem lệch master và `StandardSoundCommand.run()` chạm trần 40/40 dòng.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-054/Design.md` | Toàn bộ (`VK-183..VK-188`) | Authoritative | `9a9f1bb5` |
| `tools/vidkit/vidkit/fx/impl/cinematic_depth.py` | `composite_depth`, `depth_phase` | Reference | `9a9f1bb5` |
| `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | `CinematicFullbleed`, `_foreground_layer` | Reference | `9a9f1bb5` |
| `tools/vidkit/vidkit/fx/impl/cinematic_particles.py` | `particle_tile`, `particle_frame`, `practical_light` | Reference | `9a9f1bb5` |
| `tools/vidkit/vidkit/project/impl/cinematic_continuity.py` | `check_cinematic_continuity`, `continuity_report` | Reference | `9a9f1bb5` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py` | `FfmpegSoundMixer.command` | Reference | `9a9f1bb5` |

### 1.4 Scope

- **In-scope:** Viết đặc tả kỹ thuật gọn trong `Docs/Evidence/EPIC-055/Contracts.md` định nghĩa dataclass/contract, backward-compat invariants, API public, và lệnh kiểm cho `055B..055E`.
- **Invariants to preserve:** Giữ nguyên tương thích ngược cho `VP-905`/`VP-906`, toàn bộ schema `depth_stack` / `camera.continuity` / `particle_options` / `light_options` / `video-sound --stems`, và giới hạn 40 dòng/hàm (`test_classes.py`).
- **Out-of-scope:** Không sửa code runtime trong task này; không thiết kế GPU backend.

## 3. Acceptance criteria

- [x] 1. `Docs/Evidence/EPIC-055/Contracts.md` khóa đủ 4 contract (`PlateCache`, `CameraState`, `ParticlePipeline`, `AudioTwoPass` + `DialogueQC`), kèm tiêu chí không phá `VP-905`/`VP-906` và ma trận test mở khóa `055B..055E`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu `Contracts.md` với chữ ký hàm hiện hành và `test_classes.py`. | Đủ 4 contract rõ ràng, sẵn sàng chuyển `055B..E` sang `Ready`. | [`Contracts.md`](../../../../Docs/Evidence/EPIC-055/Contracts.md) | Đã vá đủ mọi ràng buộc từ rà độc lập (`PURE fx`, `DATA_ALLOWLIST`, `399/400` dòng, `192 kHz` `alimiter`, `target_lufs - input_i`, `_voice-norm.wav`) |

- **Independent review:** Lượt 1 `REVISE` — đã xử lý toàn bộ 4 mục (`PlateCache`/`RGBA`, `depth_progress` & `DATA_ALLOWLIST`, module-level tuple & 400-line cap, `loudnorm`/`alimiter` & stem naming).
