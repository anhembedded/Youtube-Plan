# Chỉ mục Hồ sơ Kênh Tiếng Việt (`Channel-vi/`) — Đồ họa 2D Comic AI (`AMN-13`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.1 (2026-11-29: cập nhật phong cách minh họa từ Ligne-Claire thuần sang chuẩn toàn dự án **[`CED-01 — Cinematic Editorial 2D`](../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md)** theo [D-181](../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)) · 1.0 (2026-11-24: khởi tạo theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) |
| Trạng thái | **Chính thức phần cấu trúc kênh**; chuẩn hình ảnh `CED-01` đang chờ kiểm định Pilot §14 trên [`who-controlled-the-village`](../Videos/who-controlled-the-village/long/en/05_SCRIPT.md) ([TASK-019](../../../../Tasks/backlog/TASK-019_ced01-pilot-who-controlled-the-village.md)) |
| Kênh song hành (EN) | [`Channel/README.md`](../Channel/README.md) (*Where They Stood: Vietnam War* — kênh tiếng Anh thuần tư liệu gốc, **không dùng hình AI**) |
| Quyết định cơ sở | [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-175](../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), [D-181](../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md), [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md) |

## At a glance
| | |
| :--- | :--- |
| **Vai trò kênh** | Kênh YouTube tiếng Việt độc lập thuộc ngách `AMN-13`, chuyển thể từ kịch bản và hồ sơ dữ kiện đã kiểm chứng của kênh EN sang định dạng **tranh minh họa 2D Comic (*Ligne-Claire*) dựa trên tư liệu thật** |
| **Cấu trúc thư mục** | 1. [`README.md`](README.md) (Chỉ mục kênh VI)<br>2. [`Identity-and-Profile.md`](Identity-and-Profile.md) (`CH-1`..`CH-3`: Đề xuất tên kênh VI, Handle, Khẩu hiệu, Mô tả chuẩn, Avatar/Banner/Watermark)<br>3. [`Platform-Settings.md`](Platform-Settings.md) (`CH-4`, `CH-5`: Cài đặt YouTube Studio, Ngôn ngữ `Vietnamese`, Từ khóa SEO, Quy tắc `Altered content`)<br>4. [`Visual-Style-and-Workflow.md`](Visual-Style-and-Workflow.md) (`CH-8`..`CH-12`: Style Bible 2D Comic, Quy tắc Hybrid Polaroid, Quy trình rẽ nhánh Tầng 5–8) |

---

## 1. Sổ đăng ký Thông số Kênh Tiếng Việt (`CH-1` đến `CH-12`)

| Mã | Hạng mục | Cấu hình áp dụng cho `Channel-vi/` | Tài liệu chi tiết | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **CH-1** | **Tên kênh & Handle (VI)** | **`Hồ Sơ Bằng Tranh: Chiến Tranh Việt Nam`** (`@HoSoBangTranh` · dự phòng `@HoSoBangTranhVN`); đã kiểm tra không trùng kênh lớn trên YouTube ngày 2026-11-24 | [Identity-and-Profile §1](Identity-and-Profile.md#1-ch-1--tên-kênh-handle--khẩu-hiệu-đã-chọn) | ✅ Đã chọn tên & SEO (`Q-034` còn mở mục tạo kênh) |
| **CH-2** | **Hình ảnh nhận diện (VI)** | Avatar, Banner (`2560×1440`), Watermark (`150×150`) vẽ theo cùng phong cách 2D *Ligne-Claire* Comic | [Identity-and-Profile §2](Identity-and-Profile.md#2-ch-2--đặc-tả-hình-ảnh-nhận-diện-kênh-2d-comic) | 🔵 Chờ tạo art |
| **CH-3** | **Mô tả kênh (Bio)** | Bản Description tiếng Việt tối ưu vượt duyệt YPP (*Inauthentic Content*) & nhấn mạnh đối chiếu hồ sơ gốc + minh họa 2D | [Identity-and-Profile §3](Identity-and-Profile.md#3-ch-3--mô-tả-kênh-chuẩn-about-description--tối-ưu-ypp--niềm-tin) | ✅ Đã soạn sẵn |
| **CH-4** | **Cài đặt YouTube Studio** | Quốc gia: `Vietnam` (`C8`) · Đối tượng: `Không dành cho trẻ em` · Không ẩn từ nhạy cảm trong phụ đề tự động | [Platform-Settings §1](Platform-Settings.md#1-ch-4--cài-đặt-kênh-youtube-studio-settings--channel) | 🟡 Khuyến nghị chuẩn |
| **CH-5** | **Mặc định tải lên** | Danh mục: `Education` · Chế độ: `Private` · Ngôn ngữ video & mô tả: `Vietnamese` · `Altered content`: kiểm tra theo hướng dẫn mục 2.2 | [Platform-Settings §2](Platform-Settings.md#2-ch-5--mặc-định-tải-lên-settings--upload-defaults) | 🟡 Chờ Owner chốt `Altered content` |
| **CH-6** | **Nguồn dữ kiện & Trung lập** | Kế thừa 100% hồ sơ `02_SOURCE_DOSSIER.md` (`F/I/H/U`), hai trục nội dung `D-142` và góc nhìn từ chỗ người Việt đứng (`D-095`) từ `AMN-13` | [Channel/Editorial-and-Trust §1.1](../Channel/Editorial-and-Trust.md) | ✅ Dùng chung Tầng 1–4 |
| **CH-7** | **Giọng văn & Lời đọc VI** | Chuyển thể từ `en/05_SCRIPT.md` theo [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md); giữ nguyên từ rào chắn mức độ chắc chắn; Owner tự chỉnh sửa câu chữ & tự sinh giọng AI tiếng Việt | [Visual-Style-and-Workflow §3](Visual-Style-and-Workflow.md#3-quy-trình-sản-xuất-rẽ-nhánh-tầng-58-cho-kênh-vi) | ✅ Đã chốt với Owner |
| **CH-8** | **Style Bible & Động cơ Dựng (`CED-01` + `D-175`)** | Áp dụng chuẩn toàn dự án [`CED-01 — Cinematic Editorial 2D`](../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) (40% Ligne Claire · 30% Mid-Century Editorial · 20% Cinematic Illustration · 10% Archival Print Texture; `1920×1080 @ 24 fps`; limited animation `L0–L4`; bảng 9 màu `#252C2B..#91B67B`; *no lacquer/gold leaf*) kết hợp thẻ chứng cứ tài liệu thật trên động cơ Hybrid `vidkit` + Remotion (`VK-91`, [D-175](../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)) | [Visual-Style-and-Workflow §1](Visual-Style-and-Workflow.md#1-chuẩn-thị-giác--hoạt-hình-ced-01) | 🟡 Chờ Pilot §14 (`TASK-019`) & pipeline Tầng 5 $\rightarrow$ 6 |
| **CH-9** | **Dấu hiệu Tin cậy** | Chú thích nguồn lưu trữ bằng tiếng Việt ngay dưới chân thẻ Polaroid và thẻ nguồn; công khai phương pháp đối chiếu trong mô tả video | [Visual-Style-and-Workflow §2](Visual-Style-and-Workflow.md#2-quy-tắc-hybrid-3-lớp-tư-liệu-chống-giả-mạo--sai-lịch-sử) | ✅ Áp dụng |
| **CH-10** | **Trải nghiệm Khán giả** | Áp dụng bộ `AX-1`..`AX-10` của `AMN-13`; thời gian đứng hình tối đa `7,5 giây` | [Channel/Editorial-and-Trust §1.5](../Channel/Editorial-and-Trust.md) | ✅ Dùng chung |
| **CH-11** | **Âm thanh (Sound)** | Tái sử dụng 100% bộ `SFX` và `BGM` đã thiết kế của bản EN (`../VP-xxx_en/sound/`) | [Visual-Style-and-Workflow §3](Visual-Style-and-Workflow.md#3-quy-trình-sản-xuất-rẽ-nhánh-tầng-58-cho-kênh-vi) | ✅ Áp dụng |
| **CH-12** | **Bản đồ & Nhãn dữ kiện (`CED-01`)** | Bản đồ thể hiện đầy đủ Hoàng Sa, Trường Sa (`D-147`) và biên giới đất liền (`D-108`); chữ, mốc ngày và mức chắc chắn dữ kiện kết xuất qua `vidkit` / Remotion (`solid`/`dashed`/`dotted`) | [Visual-Style-and-Workflow §1](Visual-Style-and-Workflow.md#1-chuẩn-thị-giác--hoạt-hình-ced-01) | 🟡 Chờ Pilot §14 (`TASK-019`) |
