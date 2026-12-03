# 01 — Kiểm Tra Trạng Thái `PRO-009`, Remotion & Hợp Đồng `vidkit` cho `SPIKE-01`

- **Ngày kiểm tra:** `2026-11-29`
- **Thuộc task:** [EPIC-027A](../../../../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027A_design-art-bible-and-vidkit-contract.md) (`✅ Done 2026-11-29`)
- **Phạm vi:** Đọc kiểm trực tiếp mã nguồn `tools/vidkit/` và `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json` để khóa hợp đồng chạy `SPIKE-01 — A Village in Motion` (`30s`, `1920×1080`) mà không làm hỏng pipeline `vidkit` hiện hành.

---

## 1. Hạ tầng `PRO-009` & Remotion đang có sẵn (không phải làm lại)

| Thành phần | Tình trạng kiểm chứng thực tế | Vị trí trong repo |
| :--- | :--- | :--- |
| **Động cơ Remotion + WebGL Three.js** | Đã cài đặt (`remotion@4.0.547`, `react@19.3.1`, `three@^0.187.0`, `d3-geo@3.1.2`), biên dịch TypeScript xanh | `tools/vidkit/remotion/package.json`, `components.json` |
| **Cầu nối `PNG Sequence RGBA` (`VK-91`)** | Hỗ trợ `alpha: "opaque"` và `"straight_rgba"`, `render_still`, băm SHA-256 mọi file trong `assets`, HTTP server cục bộ ngoại tuyến `127.0.0.1` | `tools/vidkit/vidkit/project/impl/motion_bridge.py` (`#L18-L208`), `tools/vidkit/remotion/scripts/render_bridge.mjs` |
| **Bộ nhớ đệm & Render lười** | `ContentAddressedMotionCache` + `LazyMotionFootageClip` tự cắt khung theo `first_idx`, hỗ trợ `--quality sample` / `final` | `tools/vidkit/vidkit/media/impl/motion_cache.py`, `remotion_motion_renderer.py` |
| **Style Bible nền của `AMN-13 VI`** | Đã có `Identity-and-Profile.md` (`@HoSoBangTranh`) và `Visual-Style-and-Workflow.md` (*Ligne-Claire* + Hybrid 3 lớp `D-097`) | `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/` |

---

## 2. Hợp đồng `vidkit` cho `24 fps` và cảnh không lời thoại

Qua đọc mã nguồn thực tế của `vidkit`:

1. **`composition.fps = 24` hoạt động nguyên bản (không cần sửa lõi `vidkit`):**
   - `JsonProjectLoader.load` (`json_project_loader.py#L59`) đọc `width`, `height`, `fps` trực tiếp từ `project.json`.
   - `FfmpegCommandBuilder.build` (`ffmpeg_command_builder.py#L42-L50`) truyền `-r {composition.fps}` và `gop = max(1, round(keyframe_seconds * composition.fps))`.
   - `ProbeFactsChecker.check` (`probe_facts_checker.py#L29-L30`) kiểm khớp `abs(f.fps - composition.fps) <= 0.01`.
   - `resolve_project_motions` (`motion_bridge.py#L204`) truyền `"fps": float(project.fps)` và tính `"frames": max(1, int(round(secs * project.fps)))` thẳng xuống Remotion `selectComposition` / `renderFrames`.
   - **Khóa cho `SPIKE-01`:** dùng `"fps": 24` trong `project.json` (`30.0 s × 24 = 720 khung hình`).

2. **Chạy cảnh không lời thoại (thuần Ambience + SFX) mà không phải phá vỡ `WordSceneAligner`:**
   - `ProjectVideoBuilder.build` (`project_video_builder.py#L91-L92`) luôn gọi `WordSceneAligner.align(texts, cues, spec.tail)`. `WordSceneAligner` (`word_scene_aligner.py#L63-L66`) báo lỗi `AudioError` nếu từ cảnh thứ 2 trở đi không có từ khớp `.srt`.
   - `ProjectAudioPlanner.plan_sounds` (`project_audio_planner.py#L30`) lấy `voice_db = spec.voice_mean_db` (nếu khai trong `scenes.json`) thay vì đo trực tiếp file `project.voice`, và `SceneSpec.subtitles` (`scene_file_reader.py#L122`, `project_scene_builder.py#L214`) cho phép tắt vẽ phụ đề qua `"subtitles": false`.
   - **Cấu hình chuẩn không sửa code Python `vidkit` cho dự án `SPIKE-01`:**
     - Tạo file `voice_anchor_30s.wav` im lặng (`pcm_s16le`, `48 kHz`, `30.0 s`).
     - Tạo `spike_script.md` và `spike_subtitles.srt` có 3 nhịp khớp chính xác: `SC-1` (`0.000 -> 8.000 s`), `SC-2` (`8.000 -> 20.000 s`), `SC-3` (`20.000 -> 30.000 s`).
     - Đặt `"subtitles": false` trong từng scene và `"voice_mean_db": -16.0` ở đầu `scenes.json` để `ProjectAudioPlanner` mix ambience + SFX chính xác qua `FfmpegSoundMixer` (`loudnorm -14 LUFS` chuẩn kênh).

3. **Kiểm tra quy tắc `lint` của `AMN-13/pack.json`:**
   - `AMN-13/pack.json` (`#L6-L16`) bật `"source_line": true`, `"text_overlap": false`, `"still_seconds": 7.5`, `"luma_floor": 18.0`, `"footage_fit": "contain"`, và `"sound_max_offset_db": {"SFX-25": -27.0, "AMB-FIELD": -20.0}`.
   - **Hành động bắt buộc trong `scenes.json` của Spike:** mỗi layer `footage-clip` khai `"fit": "contain"`, gắn dòng nguồn minh bạch `"source": "Technical Spike · Ligne-Claire Motion Comic Test (Non-Documentary)"` (`source_y: 0.042`, `source_size: 14`), và giữ trần `SFX-25 <= -27 dB`, `AMB-FIELD <= -20 dB`.
