# Style Bible & Quy trình Sản xuất Nhánh Tiếng Việt (`Channel-vi/`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 2.0 (2026-11-29: chuyển từ *Ligne-Claire* thuần sang chuẩn dự án [`CED-01 — Cinematic Editorial 2D`](../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) theo [D-181](../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) và [D-175](../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)) · 1.0 (2026-11-24: [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) |
| Trạng thái | **Baseline cho Pilot §14** trên [`who-controlled-the-village`](../Videos/who-controlled-the-village/long/en/05_SCRIPT.md) ([TASK-019](../../../../Tasks/backlog/TASK-019_ced01-pilot-who-controlled-the-village.md)), chờ pipeline visual Tầng 5 $\rightarrow$ Tầng 6 của Owner |
| Kênh song hành (EN) | [`Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md) (kênh EN thuần tư liệu gốc, **không dùng hình AI**) |

---

## 1. Chuẩn Thị giác & Hoạt hình CED-01

Nhánh `Channel-vi/` không duy trì bộ style vẽ tay rời nữa mà kế thừa toàn bộ chuẩn dự án **[`CED-01 — Cinematic Editorial 2D`](../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md)** (một nguồn sự thật duy nhất; quyết định [D-181](../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)):

- **Định hướng sáng tạo & Ngôn ngữ hình (`CED-01 §1–§2`):** *Cinematic Motion Illustration* phong cách tạp chí lịch sử giữa thế kỷ XX (`40%` Ligne Claire · `30%` Mid-Century Editorial · `20%` Cinematic Illustration · `10%` Archival Print Texture); viền mực `#252C2B`, màu phẳng `2–3` sắc độ, thớ giấy nhẹ; **không** dùng hiệu ứng sơn mài/vàng lá (*no lacquer or gold leaf*) và không dùng hoạt hình khung-nối-khung tốn kém.
- **Bảng màu & Chữ (`CED-01 §3, §9`):** Dùng bộ 9 mã màu `INK #252C2B`..`RADAR_GREEN #91B67B`; phông đề xuất `Barlow Condensed` (tiêu đề), `IBM Plex Sans` (nhãn/thân), `IBM Plex Mono` (mã thời gian/lưu trữ) — bắt buộc kiểm đủ dấu tiếng Việt trước khi khóa và chỉ kết xuất chữ trong `vidkit` / Remotion, **không** để công cụ sinh ảnh vẽ chữ vào tranh.
- **Nguyên tắc chuyển động & Chính sách không khung xương (`CED-MOTION-001`, `CED-01 §0, §8`, `D-175`):** *Animate meaning, attention, atmosphere, and narrative progression* — *"Animate the scene, not the anatomy"*. **Bắt buộc tuân thủ `CED-MOTION-001`:** tuyệt đối cấm skeletal animation, bone rigging, IK, skin weighting và mesh deformation; nhân vật thể hiện qua các tư thế vẽ trọn vẹn và hoán đổi trạng thái hình thái (`L3`). Ưu tiên `L1` parallax & `L2` cutout vật thể/khí tài trên nền sạch `overscan 15–30%` với alpha RGBA thật; `L4` chuỗi khung sprite chỉ dùng rất chọn lọc cho hiệu ứng tự nhiên (sóng, khói, vệt radar), giao nhận mặc định `16:9` (`1920×1080 @ 24 fps`) qua cầu nối Hybrid `vidkit` + Remotion (`VK-91`).
- **Quy tắc Bản đồ & Dữ liệu (`CH-12`, `CED-01 §4, §9`):** Mọi bản đồ Biển Đông thể hiện đầy đủ Hoàng Sa, Trường Sa ([D-147](../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)) và biên giới đất liền ([D-108](../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)); phân biệt mức chắc chắn dữ kiện bằng quy ước nét (`solid` = xác nhận, `dashed` = báo cáo/đề xuất, `dotted`/`hatched` = bất định).
- **Khu vực chữ & Phụ đề an toàn (`CED-01 §9`):** Chừa lề an toàn `5–8%` cho bản `16:9`; riêng bản cắt phân phối `9:16` giữ chủ thể chính và đồ họa ngoài phụ đề nằm trên dải phụ đề dưới (`bottom <= 0.72`) và tránh cột nút tương tác bên phải.

---

## 2. Quy tắc Hybrid 3 Lớp Tư liệu (Chống giả mạo & Sai lịch sử)

Mỗi khung hình của `Channel-vi/` phải thuộc rõ 1 trong 3 nhóm sau để bảo toàn tính xác thực của `AMN-13`:

| Nhóm chất liệu | Nguồn gốc & Quy tắc sử dụng | Ví dụ áp dụng |
| :--- | :--- | :--- |
| **Lớp 1 — Tranh minh họa 2D Comic dựa trên ảnh thật** | Bắt buộc ghép cặp ít nhất 1 ảnh tư liệu thật từ `Videos/<tập>/images/` hoặc nguồn CC0/Public Domain làm mẫu tham khảo về dáng khí tài, quân phục, kiến trúc trước khi sinh tranh. Nhìn vào phải thấy rõ là **tranh vẽ minh họa**, không giả làm ảnh chụp năm 1964. | Phòng trực radio (`VA-05c` → `VA-101`), tàu khu trục DD-731 (`VA-01` → `VA-103`), Phòng Bầu Dục (`VA-16` → `VA-107`) |
| **Lớp 2 — Thẻ bằng chứng tài liệu thật (Polaroid Overlay)** | Mọi văn bản giải mật, trang nghiên cứu, số liệu gốc hoặc chân dung nhân vật lịch sử cần trưng bày làm chứng cứ **không để công cụ vẽ lại**, mà cắt từ ảnh/PDF thật đã duyệt bản quyền và ghim thành thẻ giấy/Polaroid đính băng dính lên trên nền tranh 2D comic kèm dòng chú thích tiếng Việt + mã lưu trữ ở chân thẻ. | Trang Hanyok p. 207–208 (`VA-05b`, `VA-67`, `VA-05d`, `VA-68` → `VA-113a`, `VA-113b`, `VA-115a`, `VA-115b`) |
| **Lớp 3 — Bản đồ & Thẻ tóm tắt đồ họa** | Dùng bản đồ vẽ tay 2D comic dựa trên hải đồ thật (`VA-65`, `VA-27`) hoặc bản đồ `map-journey` của `vidkit`, kèm tem ngày tiếng Việt chuẩn. | Bản đồ sóng vô tuyến Vịnh Bắc Bộ – Luzon (`VA-104`) |

---

## 3. Quy trình Sản xuất Rẽ nhánh Tầng 5–8 cho Kênh VI

Theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md) và [`00_PROJECT_CONSTITUTION.md` §0](../rules/00_PROJECT_CONSTITUTION.md): `02_SOURCE_DOSSIER.md` (`F/I/H/U`, `SF-n`, `sources/`), kho ảnh `images/` (dùng làm `Reference Pack`) và `SFX/BGM` là tài sản lõi dùng chung; còn chiến lược khán giả (`Domestic-VN` — bỏ giải thích thừa kiến thức phổ thông trong nước) và ngữ pháp hình 2D Comic được khóa theo `Track VI`:

| Giai đoạn | Tệp nguồn dùng chung (EN / Lõi `AMN-13`) | Đầu ra của `Track VI` (`Videos/<tập>/<format>/vi/`) | Người duyệt / Thực hiện |
| :--- | :--- | :--- | :--- |
| **Tầng 1–4 (Lõi đề tài / Rẽ Track khi cần)** | `01_EDITORIAL_DIRECTION.md`, `02_SOURCE_DOSSIER.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, `images/` | Giữ nguyên 100% mã `F-n`, `Loop State`, `Storytelling Fuel` (`SF-n`) và bản quyền ảnh thật (`images/` dùng làm `Reference Pack` cho Tầng 6); nếu làm đề tài riêng cho `Channel-vi/` thì khóa `Track VI` (`Domestic-VN`) ngay từ Tầng 1 & Tầng 3. | Khóa ở `02_SOURCE_DOSSIER.md` / `01`–`04` |
| **Tầng 5 — Chuyển thể lời & Giọng (`WORKFLOW_05` V3)** | `<format>/en/05_SCRIPT.md` + `02_SOURCE_DOSSIER.md` | `<format>/vi/05_SCRIPT.md` (chuyển thể sang `Domestic-VN`, bỏ giải thích thừa văn hóa/địa danh VN, dùng **Conversational Tension**, `<= 5-word` Spoken Alias tiếng Việt, tương phản câu `S/M/L`, `check_vi.py` + `check_narration.py`) + `05b_VOICE_PRODUCTION.md` (`strip_voice_tags.py` sạch, tách `video-retime` đúng Silence Cap) + `produce/VP-xxx_vi/voice/*.mp3` | Owner kiểm tra gỡ giả định chưa có nguồn & tự sinh giọng AI tiếng Việt |
| **Tầng 6 — Storyboard Comic & Reference Pack (`WORKFLOW_06` V3)** | `images/` + `<format>/en/06_VISUAL_STORYBOARD.md` | `<format>/vi/06_VISUAL_STORYBOARD.md` (10 cột có `Beat & Anchor Cue` để retime `en ↔ vi`, `Visual Purpose` tag, bảng ghép cặp ảnh thật tham khảo + danh sách thẻ Polaroid `T1`) + `preview/Sxx_preview.jpg` + `06_VISUAL_STORYBOARD_review.html` | Trình Owner duyệt qua `QG-7` & trang xem HTML (`HG-2`) |
| **Tầng 8 — Ghép thẻ, Âm thanh & Dựng `vidkit` (`WORKFLOW_08` V3)** | `produce/VP-xxx_en/sound/` (`SFX` & `BGM`) | Chạy `comic_compositor.py` đóng thẻ Polaroid & tem ngày → cấu hình `produce/VP-xxx_vi/scenes.json` (tái sử dụng `SFX`/`BGM` của bản EN; `-14 LUFS ±1.0`, `True Peak <= -1.0 dBFS`) → `video-check` → `video-make` → `08_FINAL_QC.md` V3 (tách AI Probe QC vs Owner Phone QC) | Owner kiểm tra bản `.mp4` trên điện thoại (`HG-3`) |
