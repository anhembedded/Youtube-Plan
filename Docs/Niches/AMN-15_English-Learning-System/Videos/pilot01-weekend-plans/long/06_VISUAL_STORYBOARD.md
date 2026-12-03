# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`1920×1080 @ 24 fps`, `vidkit.comic` *Comic-first / Master-Frame-First* `D-207`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.0` (`04 v1.1`, `05 v2.0`)
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟢 Pass (`QG-6` — sẵn sàng cho `QG-7` & Owner gen ảnh `MF-01..MF-10`)

---

## 1. Quy ước *Comic-first* & Chống *Split-Attention* (`BP-20`, `D-207`)
- Dùng **`10` Master Frames `1920×1080`** (`MF-01..MF-10`) khớp chuẩn nhân vật `BP-20` (Gemma `23t`, `164cm`, `7.25H`; Cap `26t`, `182cm`, `7.75H`), **không skeletal animation**, **không chữ Việt cứng trên hình**.
- Đính kèm `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg` và `ref-09_corner-cafe-morning-open.jpg` khi Owner gen ảnh theo `.agents/rules/image-generation.md`.
- **Ràng buộc `LINT-COMIC-SPLIT-ATTENTION`:** Mọi `ImpactFrameLayer` / `SpeedLinesLayer` / `ComicSfxTextLayer` phải đặt **trước hoặc ngoài** khoảng phát âm `CK-01..CK-05`.

---

## 2. Bảng Phân cảnh Shot (`S01..S10`) & Prompt *Master Frame* (`MF-01..MF-10`)

| Shot ID | Beat & Window | Nguồn (`VA` / `T5`) | Cơ chế `vidkit.comic` & Mục đích thị giác | Prompt sinh Master Frame (`16:9`, `1920×1080`) + Ref |
| :--- | :--- | :--- | :--- | :--- |
| `S01` | `B01` (`0:00-0:06`) | `MF-01` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`breath`) + UI đồng hồ `17:55` | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Gemma (adult woman, pink-streaked dark wavy hair, purple jacket, star earrings) in cozy apartment hallway smiling excitedly holding holographic bag, checking wristwatch 17:55. Warm indoor lamp, crisp ink outlines, cel-shaded.* |
| `S02` | `B01` (`0:06-0:12`) | `MF-02` (`VA-02`, `T5`) | `DiagonalSplitLayer` (`MF-01` \| `MF-02`) + `ImpactFrameLayer` trước lời thoại | **Ref:** `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Cap (adult man, brown tweed blazer, dark turtleneck, rectangular glasses) at cluttered home desk at dusk, leaning toward silver laptop glowing with red error alerts, stressed apologetic face.* |
| `S03` | `B02` (`0:12-0:35`) | `MF-03` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`push`) + `ManpuOverlayLayer` + UI lịch `Fri 6PM → Sat 10AM` (**không mưa**) | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 split-screen phone call (dry evening sky outside window, no rain). Left: Gemma in hallway softening into warm smile with phone. Right: Cap rubbing forehead beside laptop. Clean comic gutter, no baked text.* |
| `S04` | `B03` (`0:35-0:55`) | `MF-04` (`VA-02`, `T5`) | *Match cut* đồ đi chơi → đồ ngủ (`DiagonalSplit`: mưa ngoài cửa sổ \| sofa) | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 diagonal panel. Top-left: heavy Friday night rain on city window. Bottom-right: Gemma in cozy purple pajamas (still wearing fancy party bun) eating noodles on sofa watching glowing TV, laughing warmly.* |
| `S05` | `B04` (`0:55-1:20`) | `MF-05` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`breath`) + inset tái dùng `MF-04` | **Ref:** `ref-09_corner-cafe-morning-open.jpg`, `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Sunny Saturday 10AM inside "The Corner Café". Gemma and Cap across warm wooden table with ceramic coffee cups and pastries; Gemma smiling brightly, Cap warm and relaxed.* |
| `S06` | `B05` (`1:20-1:55`) | `MF-06` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`still`) + `DeadpanHoldLayer` (`1.0s`) | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 café two-shot. Gemma eagerly holding out a long color-coded checklist on her phone; Cap looking at it with a calm 1.0s deadpan raised-eyebrow expression over his coffee cup.* |
| `S07` | `B06` (`1:55-2:15`) | `MF-07` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`push`) + biển `CLOSED FOR MAINTENANCE` | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9. Gemma and Cap standing outside an art gallery entrance with a clear hanging sign "CLOSED FOR MAINTENANCE". Gemma deflated holding her phone; Cap noticing bright banners across the sunlit street.* |
| `S08` | `B06` (`2:15-2:45`) | `MF-08` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`pan`) — khám phá chợ nghệ thuật | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 lively outdoor weekend street art market. Colorful poster booths, string flags, sunny trees; Gemma holding an art print beaming with excitement, Cap smiling holding a paper coffee cup and small craft item.* |
| `S09` | `B07` (`2:45-3:05`) | `MF-09` (`VA-02`, `T5`) | `MasterFrameMotionLayer` (`breath`) + full-bleed kết truyện | **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 warm sunlit street leaving the market. Gemma holding a rolled poster, slipping her phone happily into her bag without checking it; Cap walking beside her with a warm amused smile.* |
| `S10` | `B08` (`3:05-3:40`) | `MF-10` (`VA-02`, `T5`) | `DeadpanHoldLayer` (`7.0s` Free Response) + `VectorSpeechBubbleLayer` (`"What would you say?"` → `"One natural reply:"`) | **Ref:** `chr-01_gemma-dossier.jpg`. *Zodiac Urban Pop comic style, 16:9 first-person POV from behind a busy office desk with stacked folders and an urgent laptop alert. In the open doorway, Gemma waves cheerfully inviting to lunch. Clean lower third space for 7.0s prompt and sample Cap reply bubble.* |
