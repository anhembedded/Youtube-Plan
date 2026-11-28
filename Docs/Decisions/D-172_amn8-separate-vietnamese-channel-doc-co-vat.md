# D-172 — AMN-8: Tách kênh tiếng Việt độc lập (Đọc Cổ Vật) ngang hàng kênh tiếng Anh (Objects of Asia)

**Scope:** Ngách [`AMN-8`](../Niches/AMN-8_Museum-Object-Stories/Niche.md) (`Objects of Asia` & `Đọc Cổ Vật`), cấu trúc kế thừa quy tắc Tầng 0, quy trình sản xuất 8 tầng và [PRO-010](../../Tasks/proposal/PRO-010.md)
**Date:** 2026-11-28
**Status:** Accepted (Method: [PRO-010](../../Tasks/proposal/PRO-010.md) Phương án C nâng cấp theo kiến trúc 3 lớp; còn [`Q-036`](../README.md#5-open-question-register) cần kiểm tra chính sách trước khi đăng công khai/bật kiếm tiền trên YouTube)
**Decided by:** The owner, trong chat 2026-11-28: *"Duyệt"* — phê duyệt cả 4 quyết định thuộc thẩm quyền owner và kiến trúc 3 lớp cho kênh tiếng Việt `Đọc Cổ Vật` ([`SRC-514`](../README.md#7-source-register)).
**Supersedes / amends:** Mở rộng và nâng cấp [D-048](D-048_amn8-vietnamese-track-tiktok.md) (từ một nhánh phụ chỉ đăng TikTok thành kênh tiếng Việt độc lập ngang hàng trên YouTube Long + Shorts, Facebook Reels và TikTok); giữ nguyên [D-024](D-024_amn8-channel-name-and-avatar.md) cho kênh tiếng Anh `Objects of Asia` và chia sẻ nhận diện tượng gấu đồng cho `Đọc Cổ Vật`.
**Related:** [D-018](D-018_pilot01-script-font-and-q009.md), [D-031](D-031_ai-label-and-reels-pilot.md), [D-033](D-033_trust-signals-and-c2pa.md), [D-053](D-053_amn8-script-stage-vi-review-facts-comment.md), [D-127](D-127_harmonize-video-production-process-rules.md), [D-141](D-141_three-process-8-layer-documentary-system.md), [D-153](D-153_amn13-separate-vietnamese-comic-channel.md), [D-156](D-156_amn8-silent-end-card-and-amn13-music-level.md), [D-159](D-159_amn8-borders-allowed-in-english-cut.md).

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ tài liệu trong kho hoặc nguồn kiểm tra kèm ngày ([`SRC-514`](../README.md#7-source-register), [`SRC-515`](../README.md#7-source-register)) |
| 🟢 Owner decision | do owner phê duyệt trực tiếp |
| 🔵 Proposed / Deferred | chi tiết chờ kiểm chứng thực địa (kiểm handle trực tiếp khi tạo kênh, đo giọng `Trung`, `Q-036`) |

---

## 1. Context

- ✅ Từ [D-048](D-048_amn8-vietnamese-track-tiktok.md) (2026-11-10), `AMN-8` mới định nghĩa bản tiếng Việt như một luồng phụ của `Objects of Asia` để đăng TikTok. Tuy nhiên thực tế vận hành (`VP-002`, `VP-006`, `VP-015`, `VP-019`, `VP-020`) cho thấy kênh tiếng Việt cần thương hiệu, giọng đọc, góc tiếp cận khán giả và hệ thống nền tảng riêng.
- ✅ Ngày 2026-11-28, sau khi đối chiếu mô hình [D-153](D-153_amn13-separate-vietnamese-comic-channel.md) (`AMN-13`) và hiện trạng `AMN-8`, Owner lựa chọn **tách ngay một kênh tiếng Việt độc lập (`Channel-vi/`) ngang hàng với kênh tiếng Anh (`Channel/`)** (Phương án C của [PRO-010](../../Tasks/proposal/PRO-010.md)), đồng thời giữ nguyên kho sản xuất hiện có để không gây nợ refactor sớm.

---

## 2. Kiến trúc 3 lớp và Thứ tự Thẩm quyền (Niche – Channel – Production)

1. **Ba thực thể tách biệt trách nhiệm:**
   - **Lớp Ngách (`AMN-8 · Museum Object Stories` — Single Source of Truth):** Nắm giữ tôn chỉ biên tập, quy chuẩn bằng chứng, bản sắc thị giác, thư viện `BGM/` + `SFX/` và cấu hình `pack.json` tại [`rules/`](../Niches/AMN-8_Museum-Object-Stories/rules/00_PROJECT_CONSTITUTION.md).
   - **Lớp Kênh (`Channel/` EN & `Channel-vi/` VI — Hai thực thể ngang hàng):**
     - **Kênh Tiếng Anh (`Objects of Asia`):** [`Channel/`](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md) — nắm giữ thương hiệu, đối tượng quốc tế, giọng đọc EN (`Nichalia Schwartz`) và thông số nền tảng EN.
     - **Kênh Tiếng Việt (`Đọc Cổ Vật`):** [`Channel-vi/`](../Niches/AMN-8_Museum-Object-Stories/Channel-vi/README.md) — nắm giữ thương hiệu, đối tượng khán giả Việt, giọng đọc VI (`Trung`) và thông số nền tảng VI.
     - Tiếng Anh không mặc nhiên là bản gốc và tiếng Việt không mặc nhiên là bản phụ; `Channel-vi/` không phụ thuộc vào bản sắc riêng của `Objects of Asia`.
   - **Lớp Sản xuất Video (`Videos/<slug>/`):** Dùng chung phần nghiên cứu, dữ liệu và tài sản gốc; tách riêng sản xuất lời, giọng, timeline `produce/VP-nnn_<lang>/`, QC và xuất bản theo từng ngôn ngữ.

2. **Thứ tự Thẩm quyền Quy tắc (Precedence):**
   $$\text{Niche Layer 0 (`rules/ 00..03`)} \;\succ\; \text{Chuẩn cấp Ngách (`CH-6, CH-7, CH-9..CH-17, AX-1..AX-12`)} \;\succ\; \text{Hồ sơ từng Kênh (`Channel/` hoặc `Channel-vi/`: `CH-1..CH-5`, giọng `CH-8`)}$$
   *(Ghi chú chuyển tiếp: Các mã cấp ngách `CH-6, CH-7, CH-9..17, AX-1..12` hiện tiếp tục lưu tại [`Channel/Editorial-and-Trust.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md) và [`Channel/README.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md) để tránh phá vỡ liên kết cũ, nhưng mang thẩm quyền cấp Ngách cho cả hai kênh.)*

3. **Nguyên tắc `Shared by default, override when necessary` & Ba chế độ đề tài:**
   - **Phân loại tài liệu theo đề tài:** Mỗi video trong `Videos/<slug>/` được gắn một phạm vi thị trường ngay từ Tầng 1:
     - `Dual-market`: khai thác cho cả `Objects of Asia` (EN) và `Đọc Cổ Vật` (VI).
     - `Vietnamese-first`: ưu tiên/chỉ làm cho `Đọc Cổ Vật` (VI).
     - `International-first`: ưu tiên/chỉ làm cho `Objects of Asia` (EN).
     *(Không bắt buộc mọi video EN phải có bản VI và ngược lại; mỗi kênh có backlog và lịch xuất bản riêng.)*
   - **Chính sách chia sẻ tầng sản xuất:**
     - **Dùng chung:** `02_SOURCE_DOSSIER.md`, sổ bằng chứng `F/I/H/U`, kho ảnh `assets/`, `BGM/`, `SFX/`.
     - **Dùng chung mặc định, cho phép override:** `01_EDITORIAL_DIRECTION.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`. Khi cần điều chỉnh hook hoặc nhịp dẫn cho một kênh, chỉ ghi mục override kèm **lý do biên tập & phạm vi ảnh hưởng** thay vì nhân bản toàn bộ tài liệu.
     - **Dùng riêng bắt buộc:** `05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `07_REVIEW_REPORT.md` (phần kiểm kịch bản/biến thể), `produce/VP-nnn_<lang>/` (timeline `scenes.json`), `08_FINAL_QC.md`, `publish/Publish-Pack.md`, và `Results.md`.

---

## 3. Bốn Quyết định Thuộc thẩm quyền Owner đã được Phê duyệt

🟢 Owner phê duyệt (`"Duyệt"`, chat 2026-11-28, [`SRC-514`](../README.md#7-source-register)):

1. **Nền tảng của Kênh VI (`Đọc Cổ Vật`):** Vận hành đầy đủ trên **YouTube (Long `16:9` + Shorts `9:16`), Facebook Reels và TikTok** (điều chỉnh từ phạm vi chỉ TikTok ở [D-048](D-048_amn8-vietnamese-track-tiktok.md)).
2. **Thương hiệu & Định vị (`CH-1`..`CH-3`):**
   - **Tên kênh:** **`Đọc Cổ Vật`** · **Handle mục tiêu:** **`@doccovat`** *(dự phòng `@doccovat.vn`; kết quả tìm kiếm chỉ mục công khai trên YouTube, TikTok và Facebook ngày 2026-11-28 không ghi nhận tài khoản trùng khớp, [`SRC-515`](../README.md#7-source-register); Owner kiểm tra trực tiếp trên giao diện tạo kênh trước khi khóa cuối)*.
   - **Tagline:** **`Mỗi cổ vật, một điều ít ai thấy.`**
   - **Định vị & Phạm vi:** Giúp khán giả Việt học cách quan sát, giải mã và hiểu những hiện vật bảo tàng **toàn châu Á** (không chỉ riêng cổ vật Việt Nam). Giữ chung bộ nhận diện thị giác lõi với `Objects of Asia` (tượng gấu đồng Tây Hán CC0, bảng màu bảo tàng, font `Be Vietnam Pro` / `Source Serif 4`, ngữ pháp chuyển động `AX-12`); chỉ bản địa hóa wordmark, tagline, giọng đọc và cách giao tiếp.
3. **Giọng đọc chuẩn (`CH-8`):** Chọn giọng AI tiếng Việt **`Trung - Soft, Smooth and Narrative`** (ElevenLabs v4) làm **baseline thử nghiệm** (nghe kiểm thực tế trên video đầu tiên trước khi khóa vĩnh viễn); **thẻ kết `FX-21` giữ im lặng hoàn toàn về SFX** theo [D-156](D-156_amn8-silent-end-card-and-amn13-music-level.md) (ngừng dùng `SFX-07` ở đoạn kết cũ `OUTRO-01`).
4. **Quy tắc bản đồ `Hoàng Sa / Trường Sa` (`pack.json`):** Giữ nguyên cấu hình `pack.json` hiện tại trong phạm vi khởi tạo `Channel-vi/`; việc cho phép hiển thị tên hai quần đảo trên bản đồ tiếng Việt sẽ được xử lý bằng một quyết định riêng khi sản xuất video có bản đồ Biển Đông.

---

## 4. Phạm vi Phase 1 & Các hạng mục Ngoài phạm vi

- **Thuộc Phase 1 (Thực hiện ngay):**
  1. Lập bộ hồ sơ [`Channel-vi/`](../Niches/AMN-8_Museum-Object-Stories/Channel-vi/README.md) (`README.md`, `Identity-and-Profile.md`, `Platform-Settings.md`).
  2. Cập nhật thứ tự thẩm quyền & phân tách kênh trong [`rules/00_PROJECT_CONSTITUTION.md`](../Niches/AMN-8_Museum-Object-Stories/rules/00_PROJECT_CONSTITUTION.md), [`Channel/README.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md), [`Channel/Outro/README.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/Outro/README.md), [PRO-010](../../Tasks/proposal/PRO-010.md) và [`Docs/README.md`](../README.md).
  3. Chọn 1 video hiện vật châu Á để xuất bản thực tế lên `Đọc Cổ Vật` và **đo giờ làm thật (`KPI-7`)** trước khi đề xuất nâng cấp công cụ.
- **Ngoài phạm vi Phase 1 (Chưa làm):** Không viết `Timeline Compiler` trong `vidkit`; không refactor dời tệp khỏi `Channel/`; không chuyển đổi hàng loạt video cũ; không nhân bản `rules/`; chưa sửa validator bản đồ.

---

## 5. Consequences & Open Checks

- Đóng [`Q-019`](../README.md#5-open-question-register) (mục đích bản tiếng Việt đã được xác định thành kênh `Đọc Cổ Vật` độc lập phục vụ khán giả Việt và lộ trình kiếm tiền YouTube tại Việt Nam `C8`).
- Giữ mở [`Q-036`](../README.md#5-open-question-register): trước khi đăng công khai hàng loạt hoặc xét duyệt YPP cho `Đọc Cổ Vật` trên YouTube, cần đối chiếu chính sách *Inauthentic / Reused Content* ([`SRC-341`](../README.md#7-source-register)) đối với hai kênh cùng chủ dùng chung ảnh bảo tàng CC0 nhưng khác ngôn ngữ, khác kịch bản và khác giọng đọc.
- Mọi ước tính tốc độ đọc tiếng Việt (`140–165 âm tiết/phút`) và thời gian sản xuất bản VI đều được coi là giá trị tham chiếu cho đến khi có số đo `KPI-7` từ tập xuất bản thật đầu tiên.
