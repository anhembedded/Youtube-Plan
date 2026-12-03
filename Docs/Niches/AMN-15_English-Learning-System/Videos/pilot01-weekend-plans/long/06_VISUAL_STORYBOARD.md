# 06 — Storyboard Thị giác & Đạo diễn Master Frame (Visual Storyboard — Long 16:9)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`1920×1080 @ 24 fps`, `vidkit.comic` Master-Frame-First `D-207`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟢 Pass (QG-6 — sẵn sàng cho Layer 7 `QG-7` & Owner gen ảnh `MF-01..MF-10`)

---

## 1. Quy ước *Master-Frame-First* & Chống *Split-Attention* (`BP-20`, `D-207`)
- Dùng **`10` Master Frames `1920×1080`** (`MF-01..MF-10`) để giữ tải giờ dưới `C3` (`F-06`) và đồng nhất ánh sáng/nét mực *Zodiac Urban Pop*.
- Đính kèm `Channel/characters/gemma/ref_plates/gemma_panic_closeup.png`, `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg` và `ref-09_corner-cafe-morning-open.jpg` khi Owner sinh ảnh theo `.agents/rules/image-generation.md`.
- **Ràng buộc `LINT-COMIC-SPLIT-ATTENTION`:** Mọi `SpeedLinesLayer` / `ImpactFrameLayer` / `ComicSfxTextLayer` phải **kết thúc trước hoặc đặt ngoài khoảng phát âm cụm mục tiêu `CK-01..CK-05`**.

---

## 2. Bảng Phân cảnh & Prompt *Master Frame* (`MF-01..MF-10`)

| Beat | Thời gian | Master Frame | Cơ chế `vidkit.comic` & Chuyển động `2.5D` | Prompt sinh Master Frame (`16:9`, `1920×1080`) + Ảnh tham chiếu |
| :---: | :---: | :--- | :--- | :--- |
| `B01a` | `0:00 - 0:12` | **`MF-01`** | `MasterFrameMotionLayer` (`breath`) + `VectorSpeechBubbleLayer` | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Gemma (adult woman, pink-streaked dark wavy hair, purple jacket, star earrings) in a cozy evening apartment hallway checking a wristwatch showing 17:55, smiling excitedly holding a holographic crossbody bag. Warm indoor lamp light, crisp ink outlines, cel-shaded.* |
| `B01b` | `0:12 - 0:20` | **`MF-02`** | `DiagonalSplitLayer` (`MF-01` \| `MF-02`) + `ImpactFrameLayer` (`12.0–12.12s`, trước lời Cap) | **Ref:** `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Cap (adult man, brown tweed blazer, dark turtleneck, glasses) at a cluttered home desk at dusk, leaning toward a silver laptop glowing with red error alerts, stressed apologetic expression, cool blue screen light contrasting warm room.* |
| `B02` | `0:20 - 0:50` | **`MF-03`** | `MasterFrameMotionLayer` (`push`) + `ManpuOverlayLayer` (`sweat`) | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 split-screen phone call. Left panel: Gemma in hallway lowering her bag, disappointed slump. Right panel: Cap rubbing his forehead beside the error laptop. Clean comic gutter, expressive faces, no speech bubbles.* |
| `B03` | `0:50 - 1:15` | **`MF-04`** | `MasterFrameMotionLayer` (`still`) + `VectorSpeechBubbleLayer` (`Sat 10AM` calendar icon) | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Close-up of Gemma's hands holding her smartphone showing a friendly chat bubble with a small coffee cup & calendar badge "SAT 10:00 AM" (crossing out "FRI 6:00 PM"), Gemma smiling warmly in soft rain-lit window reflection.* |
| `B04` | `1:15 - 1:55` | **`MF-05`** | `DiagonalSplitLayer` (`rain window` \| `cozy sofa`) + `ColorShiftLayer` (warm amber) | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 diagonal comic panel. Top-left: heavy Friday night rain streaking a city window. Bottom-right: Gemma in cozy purple pajamas wrapped in a blanket on a sofa eating noodles and watching a glowing TV, relaxed happy smile.* |
| `B05a` | `1:55 - 2:25` | **`MF-06`** | `MasterFrameMotionLayer` (`breath`) + `VectorSpeechBubbleLayer` | **Ref:** `ref-09_corner-cafe-morning-open.jpg`, `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Sunny Saturday morning inside "The Corner Café". Gemma and Cap sit across a warm wooden table with two ceramic coffee cups and pastries; Gemma laughing warmly, Cap calm with subtle tired eyes.* |
| `B05b` | `2:25 - 2:45` | **`MF-07`** | `MasterFrameMotionLayer` (`still`) + `DeadpanHoldLayer` (`1.0s` trước câu cuối) | **Ref:** `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 medium close-up of Cap at the sunny café table, holding his coffee cup with an effortlessly calm deadpan expression, soft morning sunlight through brick-and-plant café window, no text.* |
| `B06a` | `2:45 - 3:15` | **`MF-08`** | `MasterFrameMotionLayer` (`pan`) | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Gemma and Cap walking outside on a sunlit Saturday street past "The Corner Café" awning toward a colorful outdoor weekend art market banner, relaxed friendly body language.* |
| `B06b` | `3:15 - 3:40` | **`MF-09`** | `MasterFrameMotionLayer` (`breath`) + `ManpuOverlayLayer` (`sparkle`) | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Medium two-shot of Gemma teasingly pointing a finger at Cap while laughing, and Cap giving a dry half-smile holding a paper coffee cup, warm sunlit street background.* |
| `B07` | `3:40 - 4:15` | **`MF-10`** | `MasterFrameMotionLayer` (`still`) + `DeadpanHoldLayer` (`4.0s` Transfer) + `VectorSpeechBubbleLayer` | *Zodiac Urban Pop comic style, 16:9 first-person POV shot from behind an office desk stacked with folders and an open laptop. In the doorway, a friendly adult coworker in smart-casual attire waves invitingly toward lunch. Clean framing, space at bottom for 4.0s timer and sample reply bubble.* |
