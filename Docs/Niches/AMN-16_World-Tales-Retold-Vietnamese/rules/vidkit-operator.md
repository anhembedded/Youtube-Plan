# AMN-16 — `vidkit-operator` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho cấu hình dựng `tools/vidkit/` của ngách `AMN-16`.

- **Hệ dựng bắt buộc (`VP-906`):** dùng lớp `cinematic-fullbleed` gốc của `vidkit` + `title-typography` / `chapter-typography` + chuyển cảnh `dissolve` / `fade-black` + mixer tự hạ nhạc dưới lời. Không dùng script dựng ngoài làm bản phát hành.
- **Thông số khóa trần:** zoom mặt/cảnh thường `≤ 1.06`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.05`, `macro` vật chứng `≤ 1.12`; pan `±0.03` (`quiet ±0.02`); grain `≤ 0.015` (mặc định `~0.01`); cấm sharpen/clarity/local-contrast; `0` hạt mưa nhân tạo.
- **Chế độ màu địa điểm:** gần trung tính (`amber-teal` mặc định, hoặc `warm-home`, `redlight-teal`, `rain-teal`, `wedding-amber`, `wedding-night`, `dawn`).
- **Tài nguyên & âm thanh:** ảnh/video nguồn đăng ký đủ trong `asset-register.md` + manifest MD5; nhạc chung lấy từ `Docs/Resources/Audio/BGM/`; hiệu ứng lấy từ `Docs/Resources/Audio/SFX/`; chuẩn hóa mức âm các vai theo median của người dẫn (giữ `~50%` biên độ từng câu).
- **Chi tiết thẩm mỹ đối chiếu:** [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md).
