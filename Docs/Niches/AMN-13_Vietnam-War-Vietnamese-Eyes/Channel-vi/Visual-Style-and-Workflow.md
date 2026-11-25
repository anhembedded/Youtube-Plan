# Style Bible 2D Comic & Quy trình Sản xuất Nhánh Tiếng Việt (`Channel-vi/`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-24: khởi tạo theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) |
| Trạng thái | **Chính thức phần cấu trúc rẽ nhánh**; lựa chọn phương án bản đồ (`OPT-A/B/C`) chờ Owner chốt từ [EPIC-020](../../../../Tasks/epics/EPIC-020_vietnamese-comic-visual-spike/README.md) |
| Kênh song hành (EN) | [`Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md) (kênh EN thuần tư liệu gốc, **không dùng hình AI**) |

---

## 1. Style Bible 2D Comic (*Ligne-Claire*)

### 1.1. Nguyên tắc thị giác cốt lõi (`CH-8` của `Channel-vi/`)
- **Nét vẽ thống nhất:** Tranh minh họa lịch sử 2D phong cách *ligne-claire* (viền mực đen đều và sắc nét, mảng màu phẳng kết hợp đổ bóng cel-shading hai sắc độ, bảng màu dịu mang không khí thập niên 1955–1975: xanh rêu quân sự, cát vàng, xanh xám hải quân và gỗ trầm).
- **Khung hình kế thừa bản EN gốc:** Video tiếng Việt làm lại từ bản `short/en` sử dụng đúng khổ dọc `9:16` (`1080×1920`, `30 fps`); bản `long/en` sử dụng đúng khổ ngang `16:9` (`1920×1080`, `30 fps`).
- **Tranh nền sạch không chứa chữ sinh tự động:** Toàn bộ chữ viết tiếng Việt, ngày tháng, trích dẫn và nhãn nguồn **không để công cụ vẽ ảnh tự viết vào tranh**, mà được đóng bằng công cụ hậu kỳ chuẩn hóa (`comic_compositor.py` / `vidkit`) để bảo đảm không sai dấu tiếng Việt.
- **Vùng thoáng an toàn (đồng bộ V3 Format Profile):**
  - Khổ `9:16`: Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/tem/thẻ ngoài phụ đề trong vùng an toàn **`top >= 12%` (`y >= 230`), `bottom >= 28%` (`y <= 1382`), `right >= 15%` (`x <= 918`)** để tránh bị thanh tiêu đề, phụ đề tiếng Việt và cột nút Like/Share của Shorts/Reels che khuất; phần đỉnh (`y = 0..230`) chỉ đặt tem ngày/nguồn khi đã kiểm không chạm UI trên thiết bị thật.
  - Nhịp đổi trạng thái & đứng hình: Bản ngắn `9:16` đổi trạng thái hình mỗi `1.5–3.5 s` (hook) / `3–5 s` (body); bản dài `16:9` đứng hình tối đa `7,5 giây` (`lint.still_seconds`), dùng chuyển động camera chậm (`FX-01` `dz: 0.03..0.06`).

### 1.2. Đặc tả phong cách chuẩn cho công cụ sinh ảnh
Mỗi khung tranh nền dùng chung một mô tả phong cách cố định:
- **Khóa phong cách (`OPT-A` — Khuyên dùng):** `2D ligne-claire historical editorial comic book illustration, clean bold uniform black ink linework, flat muted cel-shaded colors, warm olive drab, sandstone, slate blue and warm wood palette, clear historical architectural and military detail, European bande dessinée history style, no speech bubbles, no text, no watermark.`

### 1.3. Quy tắc Tem ngày tháng & Bản đồ (`CH-12`)
- Mọi bản đồ bao gồm khu vực Biển Đông phải thể hiện rõ quần đảo Hoàng Sa, Trường Sa ([D-147](../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)), đường biên giới đất liền ([D-108](../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)) và gắn chú giải phạm vi/nguồn rõ ràng.
- Tem ngày tháng tiếng Việt kiểu sticker comic (`ĐÊM 4/8/1964`, `NGÀY 5/8/1964`) được đóng tự động bằng `comic_compositor.py date-stamp` (chữ đậm trên nền sticker trắng ngà kèm nét gạch chân bút đỏ). Phương án phối hợp bản đồ (`OPT-A` 100% Comic, `OPT-B` `FX-08` Dark, hoặc `OPT-C` `FX-08` Paper) thực hiện theo lựa chọn của Owner tại `Q-034`.

---

## 2. Quy tắc Hybrid 3 Lớp Tư liệu (Chống giả mạo & Sai lịch sử)

Mỗi khung hình của `Channel-vi/` phải thuộc rõ 1 trong 3 nhóm sau để bảo toàn tính xác thực của `AMN-13`:

| Nhóm chất liệu | Nguồn gốc & Quy tắc sử dụng | Ví dụ áp dụng |
| :--- | :--- | :--- |
| **Lớp 1 — Tranh minh họa 2D Comic dựa trên ảnh thật** | Bắt buộc ghép cặp ít nhất 1 ảnh tư liệu thật từ `Videos/<tập>/images/` hoặc nguồn CC0/Public Domain làm mẫu tham khảo về dáng khí tài, quân phục, kiến trúc trước khi sinh tranh. Nhìn vào phải thấy rõ là **tranh vẽ minh họa**, không giả làm ảnh chụp năm 1964. | Phòng trực radio (`VA-05c` → `VA-101`), tàu khu trục DD-731 (`VA-01` → `VA-103`), Phòng Bầu Dục (`VA-16` → `VA-107`) |
| **Lớp 2 — Thẻ bằng chứng tài liệu thật (Polaroid Overlay)** | Mọi văn bản giải mật, trang nghiên cứu, số liệu gốc hoặc chân dung nhân vật lịch sử cần trưng bày làm chứng cứ **không để công cụ vẽ lại**, mà cắt từ ảnh/PDF thật đã duyệt bản quyền và ghim thành thẻ giấy/Polaroid đính băng dính lên trên nền tranh 2D comic kèm dòng chú thích tiếng Việt + mã lưu trữ ở chân thẻ. | Trang Hanyok p. 207–208 (`VA-05b`, `VA-67`, `VA-05d`, `VA-68` → `VA-113a`, `VA-113b`, `VA-115a`, `VA-115b`) |
| **Lớp 3 — Bản đồ & Thẻ tóm tắt đồ họa** | Dùng bản đồ vẽ tay 2D comic dựa trên hải đồ thật (`VA-65`, `VA-27`) hoặc bản đồ `FX-08` của `vidkit`, kèm tem ngày tiếng Việt chuẩn. | Bản đồ sóng vô tuyến Vịnh Bắc Bộ – Luzon (`VA-104`) |

---

## 3. Quy trình Sản xuất Rẽ nhánh Tầng 5–8 cho Kênh VI

Theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md) và [`00_PROJECT_CONSTITUTION.md` §0](../rules/00_PROJECT_CONSTITUTION.md): `02_SOURCE_DOSSIER.md` (`F/I/H/U`, `SF-n`, `sources/`), kho ảnh `images/` (dùng làm `Reference Pack`) và `SFX/BGM` là tài sản lõi dùng chung; còn chiến lược khán giả (`Domestic-VN` — bỏ giải thích thừa kiến thức phổ thông trong nước) và ngữ pháp hình 2D Comic được khóa theo `Track VI`:

| Giai đoạn | Tệp nguồn dùng chung (EN / Lõi `AMN-13`) | Đầu ra của `Track VI` (`Videos/<tập>/<format>/vi/`) | Người duyệt / Thực hiện |
| :--- | :--- | :--- | :--- |
| **Tầng 1–4 (Lõi đề tài / Rẽ Track khi cần)** | `01_EDITORIAL_DIRECTION.md`, `02_SOURCE_DOSSIER.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, `images/` | Giữ nguyên 100% mã `F-n`, `Loop State`, `Storytelling Fuel` (`SF-n`) và bản quyền ảnh thật (`images/` dùng làm `Reference Pack` cho Tầng 6); nếu làm đề tài riêng cho `Channel-vi/` thì khóa `Track VI` (`Domestic-VN`) ngay từ Tầng 1 & Tầng 3. | Khóa ở `02_SOURCE_DOSSIER.md` / `01`–`04` |
| **Tầng 5 — Chuyển thể lời & Giọng (`WORKFLOW_05` V3)** | `<format>/en/05_SCRIPT.md` + `02_SOURCE_DOSSIER.md` | `<format>/vi/05_SCRIPT.md` (chuyển thể sang `Domestic-VN`, bỏ giải thích thừa văn hóa/địa danh VN, dùng **Conversational Tension**, `<= 5-word` Spoken Alias tiếng Việt, tương phản câu `S/M/L`, `check_vi.py` + `check_narration.py`) + `05b_VOICE_PRODUCTION.md` (`strip_voice_tags.py` sạch, tách `video-retime` đúng Silence Cap) + `produce/VP-xxx_vi/voice/*.mp3` | Owner kiểm tra gỡ giả định chưa có nguồn & tự sinh giọng AI tiếng Việt |
| **Tầng 6 — Storyboard Comic & Reference Pack (`WORKFLOW_06` V3)** | `images/` + `<format>/en/06_VISUAL_STORYBOARD.md` | `<format>/vi/06_VISUAL_STORYBOARD.md` (10 cột có `Beat & Anchor Cue` để retime `en ↔ vi`, `Visual Purpose` tag, bảng ghép cặp ảnh thật tham khảo + danh sách thẻ Polaroid `T1`) + `preview/Sxx_preview.jpg` + `06_VISUAL_STORYBOARD_review.html` | Trình Owner duyệt qua `QG-7` & trang xem HTML (`HG-2`) |
| **Tầng 8 — Ghép thẻ, Âm thanh & Dựng `vidkit` (`WORKFLOW_08` V3)** | `produce/VP-xxx_en/sound/` (`SFX` & `BGM`) | Chạy `comic_compositor.py` đóng thẻ Polaroid & tem ngày → cấu hình `produce/VP-xxx_vi/scenes.json` (tái sử dụng `SFX`/`BGM` của bản EN; `-14 LUFS ±1.0`, `True Peak <= -1.0 dBFS`) → `video-check` → `video-make` → `08_FINAL_QC.md` V3 (tách AI Probe QC vs Owner Phone QC) | Owner kiểm tra bản `.mp4` trên điện thoại (`HG-3`) |
