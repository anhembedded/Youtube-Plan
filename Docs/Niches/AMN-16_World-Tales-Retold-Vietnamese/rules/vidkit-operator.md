# AMN-16 — `vidkit-operator` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho cấu hình dựng `tools/vidkit/` của ngách `AMN-16`.

- **Hệ dựng bắt buộc (`VP-906`):** dùng lớp `cinematic-fullbleed` gốc của `vidkit` + `title-typography` / `chapter-typography` + chuyển cảnh `dissolve` / `fade-black` + mixer tự hạ nhạc dưới lời. Không dùng script dựng ngoài làm bản phát hành.
- **Thông số khóa trần, chiều sâu & nhịp điện ảnh (`2026-12-31`):** tuân thủ [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md) (`establishing/profile-drift/pan/pull ≤ 1.14`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.06`, `macro ≤ 1.20`; gom nhóm cùng file PNG chia dải zoom 1 chiều, `0` micro-move/`pull-back` ngược/`freezedetect`, pan rời cạnh gần hơn `|pan_x| ≤ 0.028`; **hard cut thật 1 frame `Join(0)`**, phối nhịp `dissolve 0.35s ≤ 85%`; **đổi `grade` theo không gian** + `flicker` nguồn thật + hạt mềm `blur_px ≥ 6, strength ≤ 0.55`; grain `≤ 0.015`; `0` mưa nhân tạo; **`stem-v2` Pocket EQ + `VIDKIT_EXPORT_STEMS` + worldized LPF sau cửa kín + WAV limiter `true_peak_db = -1.8`**).
- **Chế độ màu địa điểm:** gần trung tính (`amber-teal` mặc định, hoặc `warm-home`, `redlight-teal`, `rain-teal`, `wedding-amber`, `wedding-night`, `dawn`).
- **Tài nguyên & âm thanh:** ảnh/video nguồn đăng ký đủ trong `asset-register.md` + manifest MD5; nhạc chung lấy từ `Docs/Resources/Audio/BGM/`; hiệu ứng lấy từ `Docs/Resources/Audio/SFX/`; chuẩn hóa mức âm các vai theo median của người dẫn (giữ `~50%` biên độ từng câu).
- **Chi tiết thẩm mỹ đối chiếu:** [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md).
