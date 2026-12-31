# HANDOVER — Bàn giao phiên laptop (`VP-907_vi` *Làm Đĩ* · nâng cấp chuẩn `SC-09 v2`)

- **Ngày bàn giao:** `2026-12-31`
- **Nhánh / commit nền:** `main` @ `da8c767a` (đã push code `vidkit` + bộ rule/skill/template `PASS` 3 cổng review độc lập) + commit chứa handover & `TASK-045` này.
- **Task chính cần làm tiếp:** [`Tasks/backlog/TASK-045_vp907-sc01-09-cinematic-dme-upgrade.md`](../Tasks/backlog/TASK-045_vp907-sc01-09-cinematic-dme-upgrade.md)

## 1. Đã xong & đã push trên `origin/main`

1. **Engine `tools/vidkit/` (`da8c767a`, `PASS` code review `4e73ac55`):**
   - `ZOOM_CAPS` mới (`cinematic_camera.py`): `establishing-push / profile-drift / pan / memory-pull / pull-back ≤ 1.14`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.06`, `macro-push ≤ 1.20`.
   - **Sửa lỗi hard cut ẩn (`timeline_scene_data.py`):** bỏ trống `transition` trong `timeline.json` nay xuất `{"fx": "FX-11", "seconds": 0.0}` → **`Join(0)` cắt cứng thật 1 frame** (trước đây bị fallback ngầm về `pack.join = dissolve 0.5s`). Regression test end-to-end `14/14 OK`.
   - **DM&E thật (`stem_accumulator_mixer.py`, `stem-v2`):** tự bật Pocket EQ (`−3.0 dB @ 2.2 kHz` trên `M`, `−1.5 dB @ 2.4 kHz` trên `E` chỉ khi có `voice`, cache key tách `stem-v2` vs `stem-v2-noeq`, tắt qua `VIDKIT_POCKET_EQ=0`); hỗ trợ **`VIDKIT_EXPORT_STEMS=<thư mục>`** xuất 3 stem pre-loudnorm **`D_dialogue.wav`, `M_music_ducked.wav`, `E_effects.wav`** (tự bypass cache hit để không bao giờ bỏ sót export).
   - `parallel_scene_renderer.py`: đã fix pickling `NullReporter` (`33d42f25`).
2. **Rules, Skills & Docs (`da8c767a`, `PASS` review `af11d1e5`, `check_docs.py` `0` finding mới):**
   - Nguồn gốc duy nhất: `.agents/skills/visual-director/references/cinematic-presentation.md` (`§3`, `§5`, `§7`, `§8.1`).
   - Đã nối vào: `audio-director`, `vidkit-operator`, `video-qa` + `rubric.md` (`AU-9`, `MO-6`, `MO-14`), `release-qc`, `plan-qa`, `visual-director`, `storyboard`, `AMN-16/rules/*`, `08_FINAL_QC.template.md`, `tools/vidkit/docs/USAGE.md`.
3. **Bản mẫu `SC-09 v2` đã `PASS` `video-qa` độc lập (`808512e5`, `sha256_12: 226d7553873a`, `P0=0`, `P1=0`):**
   - Tham chiếu đã lưu trong repo (chỉ text/JSON, không có binary):
     - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-907_vi/reference-sc09-v2/timeline.json`
     - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-907_vi/reference-sc09-v2/build_sc09_dme_demo.py`
   - Số đo chuẩn để đối chiếu: `23` hard cut thật (`33.8%`, MAD spike `40–48`), `40` `dissolve:0.35` (`58.8%`), `3` `dissolve:0.9`, `2` `fade-black:0.8`; `0` micro-move, `0` `pull-back` ngược, `0` `freezedetect`; 3 grade (`wedding-amber / wedding-night / dawn`), `blur_px=6.5, strength=0.50`; `MKV I=-14.1 LUFS, LRA=5.3 LU, TP=-1.3 dBFS`; `M` Banquet `-36.4` → LPF cửa phòng `-42.3` (`>1.2 kHz: -13.2 dB`) → Bedroom `-49.1` → Morning `-70.0`.
4. **`VP-907_vi/timeline.json` (bản chính `SC-01..09`):**
   - Đã commit kèm `36` dòng vá lỗi sạch (`8` file SFX lệch `gain_db` sau merge `SC-09` + sửa `SC09-KF04j` `pan_x=0, pan_y=0`).

## 2. Việc cần làm trên phiên laptop (`TASK-045`)

1. **`git pull` mới nhất**, kiểm tra đủ asset local trong `VP-907_vi/assets/` (`img/`, `voice/`, `bgm/`, `sfx/` — nếu thiếu tải từ Drive).
2. **Nâng cấp `VP-907_vi/timeline.json` cho toàn bộ `SC-01..09` theo `reference-sc09-v2/build_sc09_dme_demo.py`:**
   - **Nhịp cắt & camera:** gom nhóm clip liền kề cùng **đường dẫn file PNG** trước khi chia zoom 1 chiều trong `min(cap_for(move))`; `assert` `bad_micro=[]`, `bad_pull=[]`; bỏ trống `transition` cho hard cut thật; `dissolve:0.35 ≤ 85%`.
   - **Chiều sâu 3 trục:** đổi `grade` theo từng không gian/thời gian (`redlight-teal`, `warm-home`, `rain-teal`, `wedding-amber`, `wedding-night`, `dawn`); `flicker` chỉ bật khi có đèn dầu/nến thật (`0` ở `[NO-HUMOR ZONE]` `SC08-KF08a..09j`); `foreground: "none"` trên `quiet-hold`; **ghi tường minh `particle_options` `blur_px ≥ 6, strength ≤ 0.55`** (vì mặc định `cinematic_options.py` là `blur_px=2, strength=0.6`).
   - **DM&E `stem-v2`:** đặt `"loudness": {"lufs": -14, "true_peak_db": -1.8}` trong `timeline.json` (ghi đè `-1.5` của `AMN-16/pack.json` cho tới khi owner cho nâng pack); tạo file worldized LPF (`~680–720 Hz`) cho các cảnh đóng cửa (`BGM-43_lpf`, `SFX-90_lpf`, v.v.) và đăng ký vào `asset-register.md`; kẹp `fade_in + fade_out ≤ seconds` trên mọi bed `AMB`; bổ sung `SFX-126` (`SC-09`) và kiểm đủ Foley `06b`.
   - **Sửa lỗi minor cũ:** `49.0–49.2 s` black flash sau `FX-29`, letterbox `#0a0a0f` vs `#000000` trên `SC01-KF02_BLK`, `SC01-KF06a` headroom tóc, kiểm cue `#686` (`SC-06` `32:00.56`), tách dòng SRT `>42` ký tự trước final.
3. **Lệnh chạy (Windows PowerShell):**
   ```powershell
   $env:PYTHONPATH = "tools\vidkit"
   $proj = "Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lam-di-vu-trong-phung\long\vi\produce\VP-907_vi"
   python -m vidkit video-build $proj --lint-only
   $env:VIDKIT_EXPORT_STEMS = "$proj\build\stems"
   python -m vidkit video-build $proj --quality preview --workers 2
   ```
4. **Cổng bắt buộc trước khi trình owner:** chạy **Independent `video-qa`** kiểm đủ `MO-6` (MAD hard cut), `MO-14` (`0` micro-move/`freezedetect`, `blur_px ≥ 6`), `3 fps` Hero 2.5D, đo `MKV` (`I = -14 ± 1 LUFS`, `TP ≤ -1.0 dBTP`), đo 3 stem **`D/M/E` theo từng cảnh chính**, `0` `silencedetect`. **`PASS` (`P0=0`, `P1=0`) mới trình owner.**

## 3. Lưu ý an toàn Git & tiến độ còn lại

- **Không bao giờ chạy `git add .`** (repo có nhiều ảnh PNG untracked và file tạm local).
- **Voice đã khóa & push tới `SC-10`** (`788` clips trong `durations.json`; ElevenLabs key mới còn `108,450` credit tính đến `2026-12-30`). Tiếp theo sau khi nâng `SC-01..09` là gen **`SC-11..20`** (chỉ làm khi owner bảo).
- **Lưu ý nhỏ khi sửa `VP-907_vi/timeline.json`:** giữ `indent=1` + `\n` (LF) để diff gọn.
- **Không commit/push** khi owner chưa trực tiếp yêu cầu.
