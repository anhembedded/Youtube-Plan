# Artifact Templates — Bản đồ dùng chung (`Docs/Documentary-System/common/artifact-templates/`)

Bộ mẫu **trung tính ngách** (không gắn nhân vật, niên đại hay bối cảnh riêng của một truyện nào). Mọi đặc thù thẩm mỹ/biên tập lấy từ `Docs/Niches/<niche>/rules/<vai-trò>.md`; mọi khóa nhân vật/trang phục/đạo cụ lấy từ `Docs/Niches/<niche>/Videos/<video>/`.

| Tầng / Mốc | Template | Vai trò phụ trách | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Quản lý tập** | [TRACKING.template.md](TRACKING.template.md) | `pm`, `epic-planner` | Theo dõi tiến độ & reset khi đổi nội dung trọng yếu |
| **Quản lý tập** | [DECISIONS.template.md](DECISIONS.template.md) | `pm` | Nhật ký quyết định cấp tập |
| **Tầng 1 (`QG-1`)** | [01_EDITORIAL_DIRECTION.template.md](01_EDITORIAL_DIRECTION.template.md) | `editorial-angle` | Góc nhìn, đối tượng, chứng cứ sơ bộ |
| **Tầng 2 (`QG-2`)** | [02_SOURCE_DOSSIER.template.md](02_SOURCE_DOSSIER.template.md) | `fact-ledger` | Hồ sơ nguồn `F/I/H/U` & bản quyền |
| **Tầng 3 (`QG-3`)** | [03_DIRECTOR_BLUEPRINT.template.md](03_DIRECTOR_BLUEPRINT.template.md) | `blueprint` | 6 module định hướng đạo diễn |
| **Tầng 4 (`QG-4`)** | [04_STORY_ARCHITECTURE.template.md](04_STORY_ARCHITECTURE.template.md) | `beat-sheet` | Sequence Map & Beat Sheet |
| **Tầng 5 (`QG-5`)** | [05_SCRIPT.template.md](05_SCRIPT.template.md) | `script-writer`, `script-polisher` | Kịch bản đọc tai & neo `[HÌNH/ÂM]` |
| **Tầng 5 (Giọng)** | [05b_VOICE_PRODUCTION.template.md](05b_VOICE_PRODUCTION.template.md) | `voice-director` | *Riêng `AMN-16` có bản `05b_VOICE_PRODUCTION.amn16.template.md` tại `Workflow/templates/`* |
| **Tầng 6 (Đạo diễn hình)** | [06_COMIC_PAGE_DIRECTION.template.md](06_COMIC_PAGE_DIRECTION.template.md) | `visual-director` | Mặc định `Cinematic Full-Bleed`; tùy chọn `Comic Page` |
| **Tầng 6 (Tách lô `SUB`)** | [SUBFRAMES_BATCH.template.md](SUBFRAMES_BATCH.template.md) | `visual-director`, `image-producer` | Bảng `11` cột (`cinematic-presentation.md §2.1`) khi tập dài tách `subframes/<lô>.md` ngoài `06` |
| **Tầng 6 (Mỹ thuật riêng)** | [06_EPISODE_ART_DIRECTION.template.md](06_EPISODE_ART_DIRECTION.template.md) | `visual-director` | Ghi lựa chọn mỹ thuật khác biệt của tập |
| **Tầng 6 (Anchor tập)** | [ANCHORS_README.template.md](ANCHORS_README.template.md) | `visual-director`, `image-producer`, `image-qa` | Mẫu `Videos/<video>/assets/anchors/README.md` (tách `STYLE`/`DO-DON'T`/`IDENTITY`) |
| **Tầng 6 (Storyboard)** | [06_VISUAL_STORYBOARD.template.md](06_VISUAL_STORYBOARD.template.md) | `storyboard` | Khớp `1:1` với `06` & `06b` |
| **Tầng 6 (Âm thanh)** | [06b_AUDIO_DESIGN.template.md](06b_AUDIO_DESIGN.template.md) | `audio-director` | Voice/BGM/AMB/Foley/Silence |
| **Tầng 6 (Chấm ảnh AI)** | [IMAGE_QA_LOG.template.md](IMAGE_QA_LOG.template.md) | `image-qa`, `image-producer` | `DEF-1..DEF-8`, `Intent-Lock Diff` (`v2+`), `BRIEF_FIX` |
| **Tầng 7 (`QG-7`)** | [07_REVIEW_REPORT.template.md](07_REVIEW_REPORT.template.md) | `plan-qa` | Review 5 vai trò trước khi dựng |
| **Tầng 8 (`QG-8`)** | [08_FINAL_QC.template.md](08_FINAL_QC.template.md) | `release-qc`, `video-qa` | Final QC bản dựng cuối |
| **Xuất bản** | [Publish-Pack.template.md](Publish-Pack.template.md) | `publisher` | Đóng gói tiêu đề/mô tả/tag/thumbnail |
| **Đo lường** | [Results.template.md](Results.template.md) | `analytics` | Ghi nhận snapshot số liệu |
