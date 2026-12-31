# AMN-16 — `release-qc` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho khâu dựng bản cuối, kiểm tra chất lượng phát hành (`QG-8`, `HG-3`) và bàn giao kiểm tra điện thoại của `AMN-16`.

- **Hiến chương & chính sách kênh:** [00_PROJECT_CONSTITUTION.md](00_PROJECT_CONSTITUTION.md) · [04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md](04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md).
- **Chuẩn hình, trần camera, chiều sâu & nhịp chuyển cảnh (`2026-12-31`):** [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md) (bắt buộc kiểm `MO-14` chống micro-move/`pull-back` ngược/`freezedetect`/`LINT-CAM-CONT`, đổi `grade` theo không gian + hạt mềm `blur_px ≥ 6`, `MO-6` **hard cut thật 1 frame** xác minh bằng MAD + `dissolve 0.35s ≤ 85%`) · **bản ngắn `9:16` kiểm thêm:** [07_RULE_PHU_DE_PHIA_TREN_TRANH_CHE_UI.md](07_RULE_PHU_DE_PHIA_TREN_TRANH_CHE_UI.md).
- **Chuẩn âm lượng & đồng bộ (`stem-v2` DM&E):** xuất & đo `D/M/E` stems **theo từng đoạn không gian** (`VIDKIT_EXPORT_STEMS`, Pocket EQ, worldized LPF sau cửa kín, `0` thiếu Foley `06b`), tổng thể mục tiêu `−14 LUFS ± 1.0`, **WAV limiter `true_peak_db = −1.8`** để AAC sau encode đạt `≤ −1.0 dBTP`; không còn `SFX`/`BGM` mất file hoặc trỏ sai địa điểm; `0` metadata `c2pa`.
- **Kiểm tra tài nguyên thay thế:** mọi ảnh/âm thanh thay mới phải giữ đúng tên file, khớp MD5 trên Drive/manifest trước khi render bản `1080p` cuối.
- **Chốt con người cuối cùng:** kiểm tra tiếng trên loa điện thoại, vùng an toàn màn hình thật và quyết định đăng bài luôn thuộc chủ kênh (`HG-3`).
