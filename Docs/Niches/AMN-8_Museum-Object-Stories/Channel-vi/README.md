# Chỉ mục Hồ sơ Kênh Tiếng Việt (`Channel-vi/`) — Đọc Cổ Vật (`AMN-8`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-28: khởi tạo hồ sơ kênh tiếng Việt độc lập ngang hàng `Channel/` theo [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md)) |
| Trạng thái | **Định hướng chính thức theo D-172; nội dung bản địa hóa v1.1 trong hai hồ sơ đang chờ Owner phê duyệt** — chờ Owner tạo tài khoản YouTube/Facebook/TikTok, xác minh trực tiếp handle `@doccovat` và nghe kiểm giọng `Trung` |
| Ngách chủ quản | [`AMN-8 — Museum Object Stories`](../Niche.md) (Nguồn quy chuẩn duy nhất: [`rules/00_PROJECT_CONSTITUTION.md`](../rules/00_PROJECT_CONSTITUTION.md)) |
| Kênh song hành (EN) | [`Channel/README.md`](../Channel/README.md) (*Objects of Asia* — thực thể ngang hàng cùng kế thừa `AMN-8`) |
| Nguồn Research & Quyết định | [Research/Discover](../Research/Discover.md), [Research/Channel-Art](../Research/Channel-Art.md), [Research/YouTube-Channel-Settings](../Research/YouTube-Channel-Settings.md), [Research/Trust-Signals](../Research/Trust-Signals.md); [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) |

## At a glance

| | |
| :--- | :--- |
| **Vai trò kênh** | Kênh nội dung tiếng Việt độc lập của ngách `AMN-8` trên YouTube (Long + Shorts), Facebook Reels và TikTok; kể về các hiện vật bảo tàng toàn châu Á giúp người xem Việt *"học cách đọc cổ vật"* qua những lớp nghĩa bị bỏ qua. |
| **Thứ tự thẩm quyền** | **`rules/` (`00..03`)** $\succ$ **Chuẩn cấp Ngách (`CH-6, CH-7, CH-9..17, AX-1..12`)** $\succ$ **Hồ sơ Kênh VI (`Channel-vi/`: `CH-1..CH-5`, giọng `CH-8`)**. `Channel-vi/` không phụ thuộc vào bản sắc hay thông số của `Objects of Asia`. |
| **Cấu trúc thư mục** | 1. [`README.md`](README.md) (Chỉ mục kênh VI & bảng kế thừa)<br>2. [`Identity-and-Profile.md`](Identity-and-Profile.md) (`CH-1`..`CH-3`: Tên `Đọc Cổ Vật`, Handle `@doccovat`, Tagline, Avatar/Banner/Watermark, Mô tả YouTube, Bio TikTok, Facebook Page)<br>3. [`Platform-Settings.md`](Platform-Settings.md) (`CH-4`, `CH-5`, giọng `CH-8`: Cài đặt YouTube Studio, Mặc định tải lên, Khung mô tả tiếng Việt, Nhãn AI, Bình luận ghim & Cấu hình giọng `Trung`) |

---

## 1. Sổ đăng ký Thông số Kênh Tiếng Việt (`CH-1`..`CH-5`, giọng `CH-8`)

| Mã | Hạng mục | Cấu hình áp dụng cho `Đọc Cổ Vật` (`Channel-vi/`) | Tài liệu chi tiết | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **CH-1** | **Tên kênh & Handle** | **Đọc Cổ Vật** · Handle mục tiêu: **`@doccovat`** *(dự phòng `@doccovat.vn`)* · Phạm vi: hiện vật bảo tàng toàn châu Á kể cho khán giả Việt | [Identity-and-Profile §1](Identity-and-Profile.md#1-ch-1--nhận-diện-định-vị-và-cá-tính-thương-hiệu) | 🟡 Chờ Owner tạo kênh & xác minh trực tiếp handle |
| **CH-2** | **Hình ảnh nhận diện** | Dùng chung **Avatar tượng gấu đồng Tây Hán (CC0)**; bản địa hóa **Banner (`2560×1440`)** và **Watermark (`150×150`)** với wordmark `"ĐỌC CỔ VẬT"` và tagline `"Mỗi cổ vật, một điều ít ai thấy."` | [Identity-and-Profile §2](Identity-and-Profile.md#2-ch-2--hệ-thống-nhận-diện-thị-giác) | 🟡 Avatar sẵn · Chờ xuất Banner/Watermark VI |
| **CH-3** | **Mô tả kênh, Bio & Liên kết** | Description YouTube tiếng Việt (đủ 5 dấu hiệu tin cậy `CH-9` & tuyên bố độc lập bảo tàng), Bio TikTok (`≤ 80` ký tự), hồ sơ Facebook Page `Đọc Cổ Vật`, quy tắc bảo mật `C7` | [Identity-and-Profile §3](Identity-and-Profile.md#3-ch-3--hồ-sơ-công-khai-và-thiết-lập-nền-tảng) | ✅ Đã soạn sẵn |
| **CH-4** | **Cài đặt YouTube Studio** | `Country = Vietnam` (`C8`), `Not made for kids`, tắt `Automatic dubbing`, giữ quảng cáo cá nhân hóa, bộ từ khóa SEO tiếng Việt | [Platform-Settings §1](Platform-Settings.md#1-ch-4--cài-đặt-kỹ-thuật-youtube-studio) | 🟡 Chờ Owner cấu hình khi lập kênh |
| **CH-5** | **Mặc định tải lên & Nhãn AI** | `Private`, `Standard YouTube License`, `Education`, ngôn ngữ `Vietnamese`, khung mô tả minh bạch `D-033`/`D-127`, quy tắc bật/tắt nhãn AI theo nền tảng & bình luận ghim nguồn | [Platform-Settings §2](Platform-Settings.md#2-ch-5--upload-defaults-và-cấu-hình-xuất-bản) | ✅ Đã khóa quy chuẩn · `Q-036` mở kiểm trước bật kiếm tiền |
| **CH-8 (Giọng VI)** | **Giọng đọc & Nhịp nói VI** | Giọng AI **`Trung - Soft, Smooth and Narrative`** (ElevenLabs v4) làm baseline thử nghiệm; `-14 LUFS`, `bed_default_db: 6.0`, thẻ kết `end-card` **không SFX** ([D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)) | [Platform-Settings §3](Platform-Settings.md#3-ch-8--giọng-đọc-và-hệ-thống-âm-thanh-tiếng-việt) | 🟡 Chờ thử nghiệm trên tập đầu tiên |

---

## 2. Kế thừa Chuẩn cấp Ngách `AMN-8` và Chính sách Sản xuất (`D-172`)

### 2.1. Quy chuẩn cấp Ngách dùng chung cho cả `Objects of Asia` và `Đọc Cổ Vật`

Các hạng mục dưới đây thuộc tầng **Ngách `AMN-8`** (không thuộc sở hữu riêng của kênh tiếng Anh), áp dụng bắt buộc cho `Đọc Cổ Vật`:

| Nhóm chuẩn | Mã / Tài liệu quy định | Nội dung kế thừa chính |
| :--- | :--- | :--- |
| **Hiến pháp & Luật Tầng 0** | [`rules/00_PROJECT_CONSTITUTION.md`](../rules/00_PROJECT_CONSTITUTION.md)..[`03_STYLE_GUIDE.md`](../rules/03_STYLE_GUIDE.md) | 6 Lằn ranh Đỏ `[RED-01]..[RED-06]`, phân loại `F/I/H/U`, bản quyền 5 trạng thái, bảng màu `#111215` / `#C5A059`, font `Be Vietnam Pro` + `Source Serif 4`, chữ trơn không hộp (`D-121`), vùng an toàn `9:16` & `16:9`, chuẩn nhịp đọc VI (`≤ 22–25` âm tiết/câu Short, `≤ 30–35` âm tiết/câu Long). |
| **Định vị & Bộ lọc hiện vật** | `CH-6` ([Editorial-and-Trust §1](../Channel/Editorial-and-Trust.md#1-ch-6--định-vị-kênh-và-bộ-lọc-chọn-hiện-vật-đầu-vào)) | *"A new way of seeing"*; 5 điều kiện lọc hiện vật (CC0/PD, mốc trước 1970, tôn trọng tín ngưỡng, ≥ 2 nguồn, có Insight); quy chuẩn tư liệu 3 tầng & hàng rào đỏ bản quyền (`D-113`). |
| **Biên tập, Văn phong & Tuyên ngôn** | `CH-7`, `CH-12`, `CH-13`, `CH-14`, `CH-16`, `CH-17` ([Editorial-and-Trust](../Channel/Editorial-and-Trust.md)) | Cấu trúc `Surface / Context / Insight`, Lưỡi dao biên tập, 6 nguyên tắc không đánh đổi, tuyên ngôn *"thà để ngỏ một câu hỏi..."*, cấm thêm dữ kiện ngoài nguồn (`CH-16`), 1 ý tưởng triết học trung tâm (`CH-17`), chống văn dịch ở Hook `0–3 s` (`CH-17b`) và đặc thù CTA khán giả Việt (`01_EDITORIAL_RULES.md` §4). |
| **Tin cậy, Hiệu ứng, Âm thanh & AX** | `CH-9`, `CH-10` (`AX-1..AX-12`), `CH-11` (`SFX-01..08`), `CH-15` (``micro-push`..10`) | 5 dấu hiệu tin cậy (Việt hóa phần chữ hiển thị), `c2pa = 0`, 12 nguyên tắc `AX`, thư viện `BGM/` (`bed_default_db: 6.0`) & `SFX/` dùng chung, thẻ kết `end-card` im lặng không SFX (`D-156`). |
| **Gói cấu hình dựng** | [`pack.json`](../pack.json) | Toàn bộ thông số render/lint của `vidkit`. Quy tắc tên `Hoàng Sa / Trường Sa` trong `pack.json` giữ nguyên ở Phase 1, xử lý bằng quyết định riêng khi có video bản đồ Biển Đông. |

### 2.2. Chính sách chia sẻ sản xuất (`Shared by default, override when necessary`)

Mỗi đề tài dưới `Videos/<slug>/` khai báo chế độ thị trường (**`Dual-market`**, **`Vietnamese-first`**, hoặc **`International-first`**). Với video có bản `Đọc Cổ Vật`:
- **Dùng chung:** `02_SOURCE_DOSSIER.md`, kho ảnh `assets/`, `BGM/`, `SFX/`.
- **Dùng chung mặc định, cho phép override có lý do:** `01_EDITORIAL_DIRECTION.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md` (khi đổi hook hoặc nhịp cho khán giả Việt, chỉ ghi phần khác biệt kèm lý do biên tập).
- **Dùng riêng cho `vi/`:** `05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `07_REVIEW_REPORT.md` (phần kiểm biến thể VI), `produce/VP-nnn_vi/` (`scenes.json` theo giọng VI), `08_FINAL_QC.md`, `publish/Publish-Pack.md`, và `Results.md` (`KPI-7`).
