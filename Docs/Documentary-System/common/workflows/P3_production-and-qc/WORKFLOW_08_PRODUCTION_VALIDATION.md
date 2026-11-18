# WORKFLOW-08 — Hiện thực hóa Sản xuất & Kiểm định Bản dựng Cuối (Production Realization & Final QC)

- **Tầng:** Tầng 8 (Quy trình 3: Sản xuất & Kiểm định)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Nghiệm thu Xuất bản)**
- **Sản phẩm bàn giao:**
  - Bản dựng video hoàn chỉnh: `[format]/[lang]/produce/final_render.mp4`
  - Báo cáo kiểm định: `[format]/[lang]/08_FINAL_QC.md`
  - Gói xuất bản: `[format]/[lang]/publish/Publish-Pack.md`
- **Mẫu hồ sơ:** [08_FINAL_QC.template.md](../../artifact-templates/08_FINAL_QC.template.md), [Publish-Pack.template.md](../../artifact-templates/Publish-Pack.template.md)
- **Căn cứ kiến trúc:** [D-141](../../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)

---

## 1. Role (Vai trò Sở hữu)
- **Quản đốc Sản xuất & Kỹ thuật Dựng (Production Supervisor & Vidkit Engineer) / Chuyên viên Kiểm định Độc lập (QA Reviewer).**
- Vai trò này chịu trách nhiệm biến toàn bộ bản thiết kế, kịch bản và storyboard trên giấy thành một tác phẩm điện ảnh hoàn chỉnh, đạt chuẩn kỹ thuật phát sóng quốc tế và sẵn sàng ra mắt công chúng.

---

## 2. Objective (Mục tiêu Cốt lõi)
- Hiện thực hóa trọn vẹn ý đồ nghệ thuật của Đạo diễn mà không làm suy giảm chất lượng:
  - Thu thập, làm sạch và cấp phép đầy đủ tư liệu hình ảnh/video vào `assets/images/`, cập nhật bảng kiểm soát bản quyền tại Phần 3 của `02_SOURCE_DOSSIER.md` và mã cảnh trong `06_VISUAL_STORYBOARD.md`.
  - Thu âm giọng đọc chuẩn theo hồ sơ `05b_VOICE_PRODUCTION.md`, xử lý khoảng lặng, đồng bộ thời lượng và xuất phụ đề `.srt`.
  - Cấu hình và lập trình bản dựng trên bộ công cụ `vidkit`, kết hợp hoàn hảo giữa hình ảnh chuyển động và thiết kế âm thanh 4 lớp.
  - Render bản xuất bản chất lượng cao `.mp4`.
- Soạn thảo Gói Xuất bản đầy đủ (`publish/Publish-Pack.md`): Tiêu đề chuẩn SEO, mô tả video có trích dẫn nguồn, bình luận ghim bảo vệ quyền tác giả (D-053), thẻ hashtag và ảnh đại diện (Thumbnail).
- Tiến hành kiểm định thực tế theo Checklist 9 câu hỏi trên thiết bị di động thật và trình Owner nghiệm thu tại Cổng cứng **🔴 HUMAN GATE 3**.

---

## 3. Inputs (Đầu vào Bắt buộc)
1. Gói Tiền kỳ đã đạt Cổng cứng **🔴 HUMAN GATE 2** (Owner đã ký duyệt tại `07_REVIEW_REPORT.md`):
   - `03_DIRECTOR_BLUEPRINT.md` (Tầm nhìn đạo diễn).
   - `04_STORY_ARCHITECTURE.md` (Cấu trúc phân đoạn).
   - `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` (Kịch bản và chỉ dẫn giọng đọc).
   - `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md` (Bảng phân cảnh và thiết kế âm thanh).
2. Sổ bằng chứng `02_SOURCE_DOSSIER.md` và tài liệu trong `evidence/`.
3. Bộ công cụ dựng video `vidkit` và kho tài nguyên dùng chung (BGM, SFX).

---

## 4. Non-negotiable rules (Nguyên tắc Bất biến)
1. **Phòng Sản xuất phục vụ Ý đồ Đạo diễn:** Kỹ sư dựng và sản xuất tuyệt đối không được tự ý lược bớt chi tiết, cắt xén cỡ cảnh hay làm nghèo ngôn ngữ điện ảnh của Đạo diễn chỉ vì "công cụ chưa có sẵn tính năng". Khi gặp thách thức kỹ thuật, khâu sản xuất có trách nhiệm nâng cấp `vidkit`, lập trình module mới hoặc tìm giải pháp tương đương về mặt cảm xúc.
2. **Kiểm tra trên Thiết bị Di động Thật (Real Phone Check Rule):** Tuyệt đối không chỉ xem video trên màn hình máy tính biên tập. Bắt buộc phải chuyển tệp `.mp4` sang điện thoại thật của người phụ trách để kiểm tra trực tiếp: khoảng cách cầm tay 30-40cm, loa ngoài điện thoại thông thường, giao diện che khuất của ứng dụng TikTok/Reels/Shorts.
3. **Tuân thủ Tuyệt đối Quy chuẩn Âm thanh Quốc tế:**
   - Âm lượng tích hợp (Integrated Loudness): Chuẩn **-14 LUFS (±1.0 LUFS)** cho YouTube và các nền tảng video ngắn.
   - Đỉnh âm thực tế (True Peak): Không bao giờ vượt quá **-1.0 dBFS** để tránh méo hài khi các nền tảng nén lại (Re-encoding distortion).
4. **Cổng cứng Xuất bản Bắt buộc (Human Gate 3):** Toàn bộ quy trình tải video lên nền tảng ở chế độ Công khai (Public), tiêu tiền hoặc khởi chạy chiến dịch thuộc quyền quyết định tối cao của Owner (`Tier C`). Cấm mọi hành vi xuất bản tự động khi chưa có phê duyệt `HG-3`.

---

## 5. Tasks / Steps (Các Bước Thực hiện)

### Bước 1: Thu thập Tài sản Thị giác & Rà soát Bản quyền (`assets/`)
- Tải về toàn bộ hình ảnh, bản đồ, tài liệu lưu trữ ở độ phân giải cao nhất vào `assets/images/`.
- Đối chiếu và cập nhật đầy đủ thông tin vào Phần 3 của `02_SOURCE_DOSSIER.md` (Rights & Licensing Review) và `06_VISUAL_STORYBOARD.md`: Mã định danh ảnh, nguồn cung cấp, kích thước pixel, giấy phép bản quyền (Public Domain / CC0 / Fair Use).
- Kiểm tra tính toàn vẹn của tệp và tạo các biến thể đồ họa cần thiết (crop, làm sạch nền, tạo bản đồ lộ trình).

### Bước 2: Thu âm & Xử lý Giọng đọc (`clips/`)
- Tiến hành thu âm giọng đọc theo đúng từ điển phát âm và nhịp thở quy định trong `05b_VOICE_PRODUCTION.md`.
- Cắt và đặt tên các đoạn âm thanh theo cảnh: `SC-01.mp3`, `SC-02.mp3`...
- Dùng công cụ phân tích (ví dụ: `ffmpeg silencedetect`) để kiểm tra khoảng lặng đầu/cuối của từng câu thoại; loại bỏ Dead Air nhưng giữ khoảng thở tự nhiên (0.2 - 0.4s).
- Tạo tệp phụ đề chính xác `.srt`.

### Bước 3: Cấu hình Dự án Dựng (`project.json`, `scenes.json`)
- Khởi tạo thư mục dự án dựng tại `[format]/[lang]/produce/`.
- Khai báo cấu hình `project.json`: Định dạng (16:9 1920x1080 hoặc 9:16 1080x1920), tốc độ khung hình (30 fps), đường dẫn tệp âm thanh và phụ đề.
- Chuyển hóa toàn bộ Storyboard `06` và Thiết kế âm thanh `06b` vào `scenes.json`: Lớp hình ảnh, chuyển động máy (pan/zoom/ease), phụ đề, lớp nhạc nền BGM (ducking theo voice), lớp tiếng động môi trường Ambience và hiệu ứng âm thanh SFX.

### Bước 4: Biên dịch & Render Video Hoàn chỉnh (`final_render.mp4`)
- Chạy lệnh kiểm tra cấu trúc dựng (`vidkit video-build --lint-only`).
- Khắc phục triệt để các cảnh báo kỹ thuật (thiếu tệp ảnh, đường dẫn âm thanh sai, keyframe vượt quá thời lượng).
- Tiến hành render bản hoàn chỉnh: `vidkit video-make` để xuất ra `produce/final_render.mp4`.

### Bước 5: Soạn thảo Gói Xuất bản (`publish/Publish-Pack.md`)
- Điền đầy đủ thông tin vào mẫu `Publish-Pack.template.md`:
  - Tiêu đề video (gợi tò mò, chứa từ khóa, không giật gân rẻ tiền).
  - Phần mô tả (Description): Tóm tắt nội dung, mốc thời gian (Timestamps), danh mục trích dẫn nguồn học thuật đầy đủ (`SRC-xx`).
  - Bình luận ghim (Pinned Comment): Lời cảm ơn, dẫn link tài liệu lưu trữ phục vụ khán giả tra cứu (theo quy định D-053).
  - Thẻ tags / hashtags và ảnh đại diện (Thumbnail) đã qua thiết kế.

### Bước 6: Kiểm định Thực tế theo Checklist 9 Mục (Final QC)
Người kiểm định tiến hành đo đạc và kiểm tra thực tế:
1. *Độ phân giải và tỷ lệ khung hình có đúng chuẩn không?*
2. *Chuyển động khung hình có mượt mà, không bị khựng, xé hình hay drop frame không?*
3. *Độ to tích hợp có nằm trong ngưỡng -14 LUFS (±1.0 LUFS) không?*
4. *True Peak có đảm bảo $\le$ -1.0 dBFS không?*
5. *Phụ đề có khớp khẩu hình/giọng đọc từng từ không? Có sai chính tả không?*
6. *Phụ đề và thông tin chữ có nằm gọn trong Safe Zone (không bị nút giao diện đè) không?*
7. *Âm lượng giọng đọc có nghe rõ ràng trên loa ngoài điện thoại không?*
8. *Bản đồ khoảng lặng (Silence Mapping) có giữ được Room Tone khẽ, không bị ngắt cụt gây cảm giác đứt kết nối không?*
9. *Toàn bộ tư liệu sử dụng đã có ghi nhận nguồn và giấy phép minh bạch chưa?*

### Bước 7: Lập Hồ sơ `08_FINAL_QC.md` & Trình Owner Nghiệm thu (🔴 HG-3)
- Ghi nhận toàn bộ số liệu đo đạc thực tế vào `08_FINAL_QC.md`.
- Gửi bản dựng và gói xuất bản cho Owner để xem xét trên điện thoại thật.
- Owner ký duyệt nghiệm thu Cổng cứng **🔴 HUMAN GATE 3**.

---

## 6. Output format (Định dạng Sản phẩm Bàn giao)
Sản phẩm hoàn chỉnh nằm tại cây thư mục ngôn ngữ và tài sản:
- `produce/final_render.mp4`: Tệp video xuất bản chất lượng cao.
- `08_FINAL_QC.md`: Báo cáo kiểm định kỹ thuật và chữ ký nghiệm thu của Owner.
- `publish/Publish-Pack.md`: Bộ tài liệu đăng tải và siêu dữ liệu (Metadata).
- `assets/images/`: Kho tài nguyên hình ảnh được ghi nhận bản quyền tại `02_SOURCE_DOSSIER.md`.

---

## 7. Acceptance criteria (Tiêu chí Nghiệm thu Cổng QG-8 & HG-3)
- [ ] Tệp video `produce/final_render.mp4` render thành công, độ phân giải 1080p+, tốc độ 30 fps, codec H.264/AAC.
- [ ] Âm thanh đạt chuẩn phát sóng: Integrated Loudness -14 LUFS (±1.0 LUFS), True Peak $\le$ -1.0 dBFS, cân bằng hoàn hảo giữa Voice, BGM, Ambience và SFX.
- [ ] Phụ đề chính xác 100% từng chữ, nằm trọn trong vùng an toàn Safe Zone.
- [ ] Đã hoàn thành bước kiểm tra thực tế trên điện thoại thật (nghe loa ngoài và xem ở khoảng cách cầm tay).
- [ ] Gói xuất bản `Publish-Pack.md` đầy đủ tiêu đề, mô tả có nguồn học thuật, bình luận ghim và ảnh đại diện.
- [ ] **Owner đã trực tiếp ký duyệt nghiệm thu bản dựng cuối (PASS 🔴 HUMAN GATE 3).**

---

## 8. Self-critique / Pre-gate checklist (Tự kiểm tra Trước cổng)
1. *Đã thực sự mở tệp trên điện thoại thật để nghe thử chưa, hay chỉ xem trên máy tính?*
2. *Có chữ phụ đề nào bị các nút Like/Share của TikTok/Reels đè lên không?*
3. *Đoạn cao trào âm thanh có bị rè hoặc vỡ tiếng khi mở loa ngoài điện thoại không?*
4. *Mô tả video đã ghi rõ các nguồn tư liệu theo đúng cam kết học thuật của kênh chưa?*

---

## 9. Handoff / Next layer & Backtrack (Chuyển giao Thuận & Cơ chế Quay lui)
- **Chuyển giao thuận (Forward):** Khi Owner ký duyệt PASS 🔴 **HG-3**, video chuyển sang giai đoạn **Xuất bản & Đăng tải (Publishing)** theo hướng dẫn của Owner; sau khi đăng tải, theo dõi số liệu và ghi nhận vào `Results.md`.
- **Cơ chế quay lui (Backtrack):**
  - Nếu bản dựng bị lỗi lệch âm hình hoặc phụ đề sai $\rightarrow$ Sửa trực tiếp trong `scenes.json` và render lại (Tầng 8).
  - Nếu bản dựng để lộ khuyết tật về nhịp điệu hoặc cảm xúc không chạm $\rightarrow$ Quay lui về **Tầng 6 (`QG-6`)** hoặc **Tầng 5 (`QG-5`)** để điều chỉnh kịch bản/storyboard trước khi dựng lại.
