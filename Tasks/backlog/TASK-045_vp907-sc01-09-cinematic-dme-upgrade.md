# TASK-045 — Áp chuẩn `SC-09 v2` (Nhịp cắt thật, Chiều sâu 3 trục, DM&E `stem-v2`) lên toàn bộ `VP-907_vi` (`SC-01..09`)

- **Status:** 🟡 Ready (bàn giao phiên laptop sau khi `da8c767a` và demo `SC-09 v2` đã `PASS` độc lập)
- **Priority:** P1
- **Video:** *Làm Đĩ* — Vũ Trọng Phụng (`AMN-16`, Long `16:9`, `VP-907_vi`, hiện dựng tới `SC-09`, ~`56:58`)
- **Commit nền:** `da8c767a` (`tools/vidkit/` + bộ rule/hướng dẫn/template đã `PASS` 3 cổng review độc lập và đã push lên `origin/main`)
- **Bản mẫu tham chiếu đã `PASS` trong repo:**
  - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-907_vi/reference-sc09-v2/timeline.json`
  - `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-907_vi/reference-sc09-v2/build_sc09_dme_demo.py`
- **Nguồn quy chuẩn duy nhất:** `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/rules/15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md` (và tài liệu chuẩn điện ảnh nội bộ `cinematic-presentation.md` `§3, §5, §7, §8.1`).

## Mục tiêu

Nâng cấp toàn bộ `VP-907_vi/timeline.json` (`SC-01..09`) đạt cùng chất lượng đã duyệt ở demo `SC-09 v2` (`sha256_12: 226d7553873a`, `0` lỗi chặn / `0` lỗi cao, `I=-14.1 LUFS`, `TP=-1.3 dBFS`).

## Danh sách hạng mục nâng cấp trên `VP-907_vi`

- [ ] **1. Camera & nhóm cùng đường dẫn file PNG (`SC-01..09`):**
  - Áp thuật toán trong `reference-sc09-v2/build_sc09_dme_demo.py`: gom các clip liền kề dùng **chung file PNG** (không chỉ cùng `VA-*` ID), chia đều dải zoom **một chiều** bên trong `min(cap_for(move))` (`establishing/profile-drift/pan/pull ≤ 1.14`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.06`, `macro ≤ 1.20`).
  - Xóa sạch micro-move (`|pan_x| < 0.015` và `|Δzoom| < 0.02` ngoài `quiet-hold`/`ending-hold`), xóa `pull-back` bị đảo thành push-in.
  - Pan luôn **rời cạnh gần hơn** theo `focal_x` (`|pan_x| ≤ 0.028`); giữ `0` lỗi `LINT-CAM-CONT` và `0` `freezedetect (d=1.5s)`.
  - Kiểm `SC01-KF06a` (nâng `focal_y` nếu tóc sát mép letterbox trên).
- [ ] **2. Nhịp cắt & chuyển cảnh (`MO-6`):**
  - Bỏ trống `transition` tại các cú cắt đối thoại nhanh / `macro-push` / reaction punch để `vidkit` xuất **hard cut thật 1 frame (`Join(0)`)** (đã sửa trong `timeline_scene_data.py`).
  - Phối thêm `dissolve 0.35s` (≤ `85%` số cut — mục tiêu `~55–65%`), `dissolve 0.8–1.0s` (nhảy thời gian / hồi ức), và `fade-black 0.8s` (đổi hồi / chương lớn / màn đen tựa).
  - Xác minh bằng **MAD pixel từng frame** sau render (không bị dissolve ẩn).
- [ ] **3. Chiều sâu thị giác 3 trục (`SC-01..09`):**
  - Đổi `grade` đúng từng không gian/thời gian trong mỗi cảnh (theo `06_COMIC_PAGE_DIRECTION.md` & `subframes/`), vd: `redlight-teal`, `warm-home`, `rain-teal`, `wedding-amber`, `wedding-night`, `dawn`.
  - Bật `flicker: true` **chỉ** nơi thấy nguồn đèn dầu/nến thật (`0` ở ban ngày/`dawn`/`quiet-hold`/`[NO-HUMOR ZONE]` `SC08-KF08a..09j`).
  - Đặt `foreground: "none"` trên các nhịp `quiet-hold` / vùng lặng; ghi tường minh `particle_options` với **`blur_px ≥ 6`, `strength ≤ 0.55` (mục tiêu `0.50–0.55`), tiết chế `count`** (đè mặc định sắc của `cinematic_options.py`).
  - Giữ các `Hero 2.5D` (`SC01-KF01a/06a`, `SC02-KF01a`, `SC03-KF01a`, `SC05-KF01a`, `SC07-KF01a`, `SC08-KF12a`, `SC09-KF01a`) mượt và soi dải `3 fps` không halo.
- [ ] **4. Đạo diễn âm thanh `DM&E` `stem-v2` (`SC-01..09`):**
  - Đặt tường minh `"loudness": {"lufs": -14, "true_peak_db": -1.8}` trong `VP-907_vi/timeline.json` (và cân nhắc nâng luôn `AMN-16/pack.json` sau khi chủ kênh đồng ý).
  - Giữ `VIDKIT_POCKET_EQ=1` (mặc định của `stem-v2`); bật **`VIDKIT_EXPORT_STEMS=<build/stems>`** khi build preview/QC để xuất đủ `D_dialogue.wav`, `M_music_ducked.wav`, `E_effects.wav`.
  - Tạo bản **worldized LPF (`~680–720 Hz`)** cho mọi đoạn nhạc diegetic / tiếng tiệc lùi sau cửa phòng kín (như `BGM-43_lpf` + `SFX-90_lpf` của `SC-09`, và `BGM-44` nếu có cửa đóng ở `SC-06`); đăng ký đủ `BGM-*` phát sinh vào `asset-register.md`.
  - Kiểm `fade_in + fade_out ≤ seconds` trên toàn bộ bed `AMB`; bổ sung cue `06b` còn thiếu (như `SFX-126` chuông đồng hồ ở `SC-09`); đo `D/M/E` LUFS/TP **theo từng cảnh/đoạn không gian** (không chỉ trung bình toàn phim).
- [ ] **5. Dọn lỗi minor đã biết từ QA `SC-01..09` trước:**
  - Sửa `0.2 s` black flash sau `FX-29` (`49.0–49.2 s`) và nền `#0a0a0f` vs `#000000` trên `SC01-KF02_BLK`.
  - Kiểm lại cue `#686` (`SC-06` `32:00.56` — *"ham muốn muốn đi"* trong `05_SCRIPT.md:605`).
  - Lên kế hoạch tách dòng SRT `> 42` ký tự (`19` dòng ở `SC-09`, `186` dòng ở `SC-01..09`) trước bản `final 1080p`.
- [ ] **6. Kiểm chứng & QC độc lập:**
  - `video-build --lint-only` → `0` lỗi, `0` `LINT-CAM-CONT`.
  - Build `--quality preview --workers 2` kèm `VIDKIT_EXPORT_STEMS`.
  - Chạy **Independent `video-qa`** (`MO-6` MAD hard cut, `MO-14` `0` micro-move/`freezedetect`, `blur_px ≥ 6`, `3 fps` Hero 2.5D, đo `MKV` `I = -14 ± 1 LUFS`, `TP ≤ -1.0 dBTP`, đo `D/M/E` theo từng cảnh, `0` `silencedetect`).
  - **`PASS` (`0` lỗi chặn / `0` lỗi cao) mới trình chủ kênh xem/nghe trên điện thoại.**

## Acceptance Criteria

- [ ] `VP-907_vi/timeline.json` qua `video-build --lint-only` với `0` error và `0` `LINT-CAM-CONT`.
- [ ] `0` micro-move ngoài hold, `0` `pull-back` ngược hướng, `0` `freezedetect (d=1.5s)`, `dissolve 0.35s ≤ 85%`, hard cut thật 1 frame xác minh bằng MAD pixel.
- [ ] `MKV` đạt `I = -14.0 ± 1.0 LUFS`, `TP ≤ -1.0 dBTP`, `0` `silencedetect (-40 dB, d=0.8s)`, `D/M/E` stems đo đạt theo từng cảnh chính.
- [ ] Independent `video-qa` trả verdict `PASS` (`0` lỗi chặn / `0` lỗi cao).

## Resume

- **Last verified result:** Demo `SC-09 v2` (`reference-sc09-v2/`) đạt `PASS` độc lập cả 3 cổng (code `4e73ac55`, video-qa `808512e5` `sha256_12: 226d7553873a`, rules `af11d1e5`); `VP-907_vi/timeline.json` đã đồng nhất `8` SFX `gain_db` và sửa `SC09-KF04j` `pan_x=0, pan_y=0`.
- **Unchecked criteria:** toàn bộ 6 hạng mục nâng cấp `SC-01..09` ở trên chưa chạy trên laptop.
- **Blocker:** Không có. *(Lưu ý: máy laptop cần `git pull` và có đủ media local `VP-907_vi/assets/` từ Drive nếu chưa sync.)*
- **Next action:** Đọc `.agents/HANDOVER.md`, chạy `python -m vidkit video-build <VP-907_vi> --lint-only`, áp thuật toán từ `reference-sc09-v2/build_sc09_dme_demo.py` lên toàn bộ `SC-01..09`, render preview với `VIDKIT_EXPORT_STEMS`, rồi chạy `video-qa` độc lập.
