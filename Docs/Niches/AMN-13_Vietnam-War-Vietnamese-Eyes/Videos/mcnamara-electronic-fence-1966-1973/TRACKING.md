# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Track EN`)
- **Chế độ:** **Fast-Track Reverse-Fill Pilot** *(Ngoại lệ `[PREC-02]` do Owner phê duyệt trực tiếp `2026-12-20`: lấy cấu trúc & dữ kiện từ transcript `.m4a` tiếng Việt qua `ElevenLabs Scribe v2`, tạm bỏ kiểm chứng độc lập Tầng 2 ở vòng test lấy view trước; `02_SOURCE_DOSSIER.md` chỉ làm sổ tạm sửa lỗi STT + chuẩn bị tư liệu hình ảnh sạch bản quyền cho Tầng 6).*
- **Phong cách tham chiếu:** [`tanks-and-armored-vehicles-of-vietnam-war`](../tanks-and-armored-vehicles-of-vietnam-war/) (`EP-06` — *Observation-led Discovery × Natural Amused Storyteller*, `D-218`, `D-217` Dark Cinematic, `Chuck Miller · eleven_v4`).
- **Ngày khởi tạo:** 2026-12-20
- **Trạng thái tổng thể:** 🟡 In progress (`Fast-Track 01..05b` hoàn tất bản nháp gốc; chờ Owner rà đọc `05_SCRIPT.md` + duyệt tạo TTS / tìm tư liệu hình Tầng 6)

---

## 1. Tiến độ Cấp Đề tài & Cổng (`QG-0` đến `QG-8`)

| Cổng | Hồ sơ | Trạng thái | Ngày | Ghi chú |
| :---: | :--- | :---: | :---: | :--- |
| **QG-1** *(Fast-Track)* | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | 🟡 Reverse-Filled (`Fast-Track`) | 2026-12-20 | Nội suy ngược từ transcript `.m4a` + văn phong `EP-06` |
| **QG-2** *(Exception `[PREC-02]`)* | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | ⏸️ Exception Logged (`Fast-Track`) | 2026-12-20 | Owner chốt tạm bỏ kiểm chứng sâu để đo view trước; **không** giả mạo mã `F-n`/`SRC-n` sơ cấp |
| **QG-3 / HG-1** *(Fast-Track)* | [`long/03_DIRECTOR_BLUEPRINT.md`](long/03_DIRECTOR_BLUEPRINT.md) | 🟡 Reverse-Filled (`Draft`) | 2026-12-20 | Chờ Owner xác nhận tiêu đề/thumbnail chính |
| **QG-4** *(Fast-Track)* | [`long/04_STORY_ARCHITECTURE.md`](long/04_STORY_ARCHITECTURE.md) | 🟡 Reverse-Filled (`Draft`) | 2026-12-20 | Bóc tách `SEQ-01..07`, `B01..B20`, `[NO-HUMOR ZONE]` |
| **QG-5** *(Full Script)* | [`long/en/05_SCRIPT.md`](long/en/05_SCRIPT.md) & [`long/en/05b_VOICE_PRODUCTION.md`](long/en/05b_VOICE_PRODUCTION.md) | 🟡 Draft `v1.8` Synced (`2,619` từ · `239` clip · `~18:00.7` VO) | 2026-12-20 | Đồng bộ `1:1` **`v1.8`** (*Entertainment-First / Preserve Creative Value Pass*, `check_voice_sync.py` PASS: `§3b=239, §4=239, §4b=239, tagged=52`); đủ **`2` CTA** (`B02` Early Soft + `B22` Closing); `Michael Tran` chính (`Viet Doan` dự phòng); chờ Owner duyệt `v1.8`, audition Việt ngữ & duyệt chi phí TTS (QG-5/HG OPEN) |
| **QG-6** *(Storyboard & Assets)* | [`long/en/06_VISUAL_STORYBOARD.md`](long/en/06_VISUAL_STORYBOARD.md) & [`long/en/06b_AUDIO_DESIGN.md`](long/en/06b_AUDIO_DESIGN.md) | ⏸️ Needs Re-time vs. `v1.8` (assets `VF-01..07` + `23` ảnh giữ nguyên) | 2026-12-20 | Bản `06/06b v1.2` đang neo `T01..T273` / `SIL-01..35` cũ của `v1.6.2` (**đã thu hồi hiệu lực**); cần căn lại scene/silence/timecode theo `239` clip `T01..T239` của `v1.8` sau khi có take thật `Michael Tran` (QG-6 OPEN) |
| **QG-7..8** | Pre-prod Review, Full TTS, `vidkit`, Publish | ⚪ Chưa mở | — | Chờ Owner duyệt `v1.8`, duyệt gen batch **`239` clip TTS** (`Michael Tran · eleven_v4`) và commit mốc sạch |
