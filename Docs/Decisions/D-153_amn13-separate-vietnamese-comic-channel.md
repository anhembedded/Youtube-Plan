# D-153 — AMN-13 tách làm 2 kênh độc lập: Kênh Tiếng Anh giữ tư liệu gốc (không hình AI) và Kênh Tiếng Việt dùng đồ họa 2D Comic AI (`Channel-vi/`)

**Scope:** Ngách [`AMN-13`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md), áp dụng cho cả quy trình sản xuất 8 tầng ([D-141](D-141_three-process-8-layer-documentary-system.md)) và [EPIC-020](../../Tasks/epics/EPIC-020_vietnamese-comic-visual-spike/README.md)
**Date:** 2026-11-24
**Status:** Accepted (phần tên kênh VI, phong cách bản đồ `OPT-A/B/C` và khai báo `Altered content` chờ Owner chốt trước khi tạo kênh thật và đăng công khai)
**Decided by:** The owner: *"khoan nha, tui vừa tách thành 2 kênh khác nhau đó, 1 kênh tiếng Anh ko AI, 1 kênh tiếng việt đồ họa hoạt hình AI… muốn giữ Kênh VI nằm ngay trong AMN-13 (như một thư mục Channel-vi/ dùng chung kho đề tài Videos/ với kênh EN để tiết kiệm công quản trị). chọn cái này, giờ bạn tạo những thứ cần thiết đi cho kênh mới đi"* (chat, 2026-11-24). Dịch: tách thành hai kênh riêng biệt nhưng giữ chung kho đề tài `Videos/` trong `AMN-13`, lập thư mục hồ sơ kênh riêng `Channel-vi/` cho kênh tiếng Việt đồ họa 2D comic AI.
**Supersedes / superseded by (optional):** Bổ sung và khoanh phạm vi cho [D-089](D-089_amn13-own-channel.md) (kênh EN giữ tại `Channel/`) và [D-097](D-097_amn13-vietnamese-images-risk-accepted.md) (mở ngoại lệ hình minh họa 2D comic riêng cho `Channel-vi/`).
**Answers (optional):** `CH-8`, `D-089`, `D-127`, `EPIC-020`

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🔵 Proposed | phương án chờ owner chọn trước khi tạo kênh / phát hành |

## 1. Context
- ✅ Kênh tiếng Anh (`Where They Stood: Vietnam War`, hồ sơ tại [`Channel/`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/README.md)) định vị là phim tài liệu sử liệu thuần túy, nghiêm cấm dùng công cụ tạo sinh giả dạng ảnh tư liệu (`CH-8`) và đặt `Altered content = No` (`CH-5`).
- ✅ Qua spike `EPIC-020`, Owner xác nhận muốn vận hành song song một **kênh tiếng Việt thứ hai** khai thác lại đề tài đã kiểm chứng của `AMN-13`, nhưng dùng phong cách **đồ họa hoạt hình / 2D comic (*ligne-claire*) do AI sinh dựa trên ảnh và tư liệu thật** kết hợp ghim thẻ bằng chứng gốc.
- ✅ Để tránh lẫn phong cách thị giác và không làm suy giảm độ tin cậy tư liệu của kênh tiếng Anh, cần tách rạch ròi chuẩn mực thương hiệu của hai kênh, đồng thời vẫn dùng chung hồ sơ dữ kiện Tầng 1–4 (`01`..`04`, `02_SOURCE_DOSSIER.md`, `images/`, `SFX/BGM`) nhằm giữ khối lượng việc trong giới hạn `14 giờ/tuần` (`Clarify C3`).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **A. Đặt `Channel-vi/` ngay trong `AMN-13` và dùng chung `Videos/` (Đã chọn)** | Tận dụng 100% nghiên cứu dữ kiện `F-nn`, kho ảnh `images/` và âm thanh `SFX/BGM` của bản EN; rẽ nhánh từ Tầng 5 (`vi/`) sang phong cách 2D comic mà không phải nhân bản quản trị | Cần tách rõ cấu hình `CH-1..CH-12` của `Channel/` (EN) và `Channel-vi/` (VI) để không áp nhầm quy tắc hình ảnh giữa hai kênh | Owner chọn (2026-11-24) |
| **B. Tách thành một ngách mới hoàn toàn ngoài `AMN-13`** | Tách biệt toàn bộ thư mục dự án và danh mục video | Phải sao chép hoặc dẫn chéo toàn bộ hồ sơ nguồn `02_SOURCE_DOSSIER.md` và ảnh tham khảo, tốn công quản trị gấp đôi | Loại |

## 3. Decision
🟢 Tách kênh tiếng Việt thành một kênh YouTube độc lập nằm trong cấu trúc quản trị của `AMN-13`:
1. **Hai hồ sơ kênh tách biệt:**
   - [`Channel/`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/README.md) chỉ áp dụng cho **Kênh Tiếng Anh (`Where They Stood: Vietnam War`)**: giữ nguyên chuẩn tư liệu gốc, **không dùng đồ họa AI** thay cho ảnh/phim lịch sử.
   - [`Channel-vi/`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/README.md) áp dụng cho **Kênh Tiếng Việt (2D Comic AI)**: dùng tranh minh họa 2D *ligne-claire* sinh từ ảnh tư liệu thật (`Reference Pack`) kết hợp ghim thẻ tài liệu/ảnh thật (Hybrid Polaroid) cho các nhịp bằng chứng gốc.
2. **Ranh giới minh bạch và chống sai lịch sử cho `Channel-vi/`:**
   - Tranh vẽ AI phải giữ rõ tính chất **minh họa hoạt hình 2D** (không giả dạng ảnh chụp tư liệu lịch sử 1955–1975); mọi cảnh trước khi sinh phải đối chiếu ảnh thật trong `Videos/<tập>/images/` hoặc ảnh CC0/Public Domain đã kiểm quyền.
   - Mọi văn bản/trang hồ sơ giải mật dùng làm bằng chứng gốc (ví dụ báo cáo San Miguel, trang NSA Hanyok) **không để AI vẽ lại chữ**, mà dùng ảnh chụp/crop tài liệu thật ghim lên nền tranh comic (hoặc hộp trích dẫn chuẩn).
3. **Chia sẻ Tầng 1–4, rẽ nhánh Tầng 5–8:**
   - Hai kênh dùng chung `01_EDITORIAL_DIRECTION.md`, `02_SOURCE_DOSSIER.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, kho ảnh `images/` và `SFX/BGM`.
   - Kênh VI rẽ nhánh từ Tầng 5 (`vi/05_SCRIPT.md` chuyển thể từ bản EN theo [D-127](D-127_harmonize-video-production-process-rules.md), Owner tự duyệt câu chữ và tự sinh giọng đọc AI tiếng Việt), Tầng 6 (`vi/06_VISUAL_STORYBOARD.md` theo Style Bible `Channel-vi/`), và Tầng 8 (`produce/VP-xxx_vi`).

## 4. Consequences
- Cập nhật [`Channel/README.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/README.md), [`Niche.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md) và [`Docs/README.md`](../README.md) để ghi nhận bộ hồ sơ song song `Channel/` (EN) và `Channel-vi/` (VI).
- Việc tạo tài khoản kênh YouTube mới và chọn khai báo `Altered content` khi đăng công khai vẫn là điểm dừng chờ Owner duyệt trực tiếp.

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-034 | (AMN-13 Channel-vi) Chốt tên kênh tiếng Việt, handle, phương án bản đồ (`OPT-A/B/C` từ `EPIC-020`) và quy tắc bật nhãn `Altered content` của YouTube cho tranh hoạt hình AI trước khi mở kênh | Tạo kênh YouTube VI & đăng công khai video đầu | 2026-11-24 |
