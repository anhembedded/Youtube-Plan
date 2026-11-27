# Theo dõi Tiến độ Video — Tập 3: Who Controlled the Village?

- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Định dạng khóa:** Bản dài `16:9` (`Profile B: Long 16:9`, thời lượng tự nhiên theo nội dung — [D-163](../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md))
- **Track & Ngôn ngữ chuẩn:** `Track EN (Channel/)` (`International-EN`, bản dài EN làm chuẩn); `Track VI (Channel-vi/)` rẽ ở Tầng 5–8 (`Domestic-VN` — 2D Comic AI Hybrid, [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md))
- **Trạng thái tổng thể:** 🟡 **Đã nạp đủ `15` tệp giọng *Chuck Miller* `Pass F+` (`SC-1..15.mp3` · `497.24 s` lời nói = `141.3 WPM`), nối `voice_en.wav` (`514.291 s` · `43.26 MiB`), căn phụ đề `subtitles_en.srt` (`154 captions`), và tạo & kiểm tra trực quan 3 ảnh thumbnail A/B/C (`photo-set/thumbnail_1..3.jpg`); tiến trình dựng bản cuối `vidkit video-make VP-021_en --quality final` đang chạy nền trước khi nghiệm thu `🔴 HG-3`.**

---

## 1. Tiến độ Cấp Đề tài Dùng chung (`QG-0` đến `QG-2`)

| Cổng | Tên cổng | Hồ sơ đầu ra | Trạng thái | Ghi chú |
| :---: | :--- | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [01_EDITORIAL_DIRECTION.md](01_EDITORIAL_DIRECTION.md) | 🟢 Pass | Tập kết bộ ba *The Strategic Hamlet Program* (`[SCOPE-MAIN]` / `[SCOPE-PRE]` / `[SCOPE-POST]`). |
| **QG-1** | Định hướng Biên tập | [01_EDITORIAL_DIRECTION.md](01_EDITORIAL_DIRECTION.md) | 🟢 Pass | Đủ 7 câu sàng lọc, nghịch lý 3 vế (`219 → ~45` & `77 → 27` ấp bị đánh), Packaging B làm hướng chính (`VD-03`), cập nhật Slot B tránh từ *"vanished"*. |
| **QG-2** | Sổ Bằng chứng & Nguồn | [02_SOURCE_DOSSIER.md](02_SOURCE_DOSSIER.md) | 🟢 Pass | Khóa `LONG-FIT`, cập nhật chuẩn xác mốc lập `11/5/1963` của biểu đồ JCS `VA-35` (`F-02`), đủ 2 nguyên nhân cứu viện (`F-04`), chủ thể Bến Tượng (`I-11`) và 3 lớp kết luận *Pentagon Papers* (`I-14`). |

---

## 2. Ma trận Tiến độ Biến thể (`QG-3` đến `QG-8`)

| Biến thể | `QG-3` / 🔴 `HG-1` | `QG-4` | `QG-5` | `QG-6` | `QG-7` | 🔴 `HG-2` | Dựng `vidkit` | 🔴 `HG-3` / `QG-8` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài EN (`long/en` · `Track EN`)** | 🟢 [PASS HG-1 · `VD-04`](long/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS QG-4 · 16 nhịp](long/04_STORY_ARCHITECTURE.md) | 🟢 [PASS QG-5 · Bản A `Pass F+` (`05_SCRIPT.md`, đối chiếu Bản B tại `05_SCRIPT_D167_ALT.md`)](long/en/05_SCRIPT.md) | 🟢 [Pass (`62/62` khung + `preview_motion_76s.mp4` + `0` cờ HTML)](long/06_VISUAL_STORYBOARD.md) | 🟢 [PASS (QG-7 · 0 lỗi Critical/Major/Minor)](long/07_REVIEW_REPORT.md) | 🟢 Approved (`VD-09`) | 🟡 Đã nạp `SC-1..15.mp3` + `voice_en.wav` + `subtitles_en.srt` + `thumbnail_1..3.jpg`; đang dựng `--quality final` (`VP-021_en`) | 🟡 [Đang chờ hoàn tất dựng cuối (`🔴 HG-3`)](long/en/08_FINAL_QC.md) |
| **Bản dài VI (`long/vi` · `Track VI` D-153)** | ⚪ Dùng lõi `03`–`04` | ⚪ Dùng lõi `04` | ⚪ [Pending](long/vi/05_SCRIPT.md) | ⚪ Pending (`vi/06` 2D Comic) | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ [Pending](long/vi/08_FINAL_QC.md) |

---

- **Phạm vi đối chiếu hai bản `Pass F+` ([D-167](../../../../Decisions/D-167_amn13-investigative-cinematic-identity.md) · [TASK-016](../../../../../Tasks/backlog/TASK-016_amn13-cinematic-refinement-and-credibility.md)):** Bản A ([`05_SCRIPT.md`](long/en/05_SCRIPT.md)) là bản hoàn chỉnh theo chỉ dẫn trực tiếp *FINAL TARGETED POLISH* (`B01, B06 < 0.2%, B08, B09, B10, B11, B13, B14`, giữ nguyên `B15`); Bản B ([`05_SCRIPT_D167_ALT.md`](long/en/05_SCRIPT_D167_ALT.md)) lưu nguyên văn dự thảo `fe5a772b` cho `B01–B02, B06, B15` để Owner đối chiếu trực tiếp trước khi chạy `QG-7`.

## 3. Quy tắc Quay lui (`Backtrack Reset Rule`)
- Khi phát hiện lỗi hệ thống từ bất kỳ cổng nào (`QG-7`, `QG-8` hoặc hậu nghiệm), quay lui về tầng gốc phát sinh lỗi, chuyển toàn bộ cổng sau đó về `🟡 Re-verify` và ghi vào §4 trước khi trình lại Owner.

## 4. Nhật ký Quay lui (`Backtrack Log`)

| Ngày | Điểm phát hiện | Quay lui về tầng | Mã lỗi & Lý do | Hành động khắc phục & Phúc kiểm | Trạng thái |
| :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-26 | `QG-7` (`07_REVIEW_REPORT.md`) | **Tầng 5 (`QG-5`)** & **Tầng 6 (`QG-6`)** | `ERR-05` (`B12`, `B13` thiếu `Spoken Alias`), `ERR-01..04, 06..07` (phân loại `T2-ILLUSTRATIVE`, bảng lồng nền `#0F1216`, clip sạch, gỡ `SRC-nnn`) | Đã vá `05`/`05b`, dựng `5` bảng lồng nền `#0F1216`, cập nhật `62/62` khung preview + `preview_motion_76s.mp4`, được `layer7_review_board` phúc kiểm cấp `🟢 PASS (QG-7)`. | 🟢 Đã đóng vòng 1 |
| 2026-11-27 | Hậu kiểm độc lập kịch bản trước `HG-3` & vòng chỉnh trực tiếp (`VD-07` → `VD-08`) + Tách đối chiếu `D-167` (`fe5a772b`) | **Tầng 2 (`QG-2`) → Tầng 6 (`QG-6`)** *(reset `QG-7..QG-8` về `🟡 Re-verify`)* | Vòng `Pass F` sửa 8 lỗi chứng cứ/nhóm con/biểu đồ `11/5/1963`; vòng **`Pass F+`** (`VD-08`) khóa Bản A (`1,171` từ · `91` câu, `< 0.2%`, tách diễn giải `25%` im lặng ở `B11`, thu gọn phạm vi Long An trên Thumbnail, giữ nguyên `B15`, *audio dry-run* `9:03.1` vs `144.0 WPM` `8:35.2` & `@140 WPM` `9:33.5`); đồng thời tách riêng Bản B từ `fe5a772b` (`D-167`, `B01–B02, B06, B15`) | Owner chốt **Bản A**; đồng bộ `01`–`06b`, `scenes.json`, `62/62` khung preview, `preview_motion_76s.mp4`, và `06_VISUAL_STORYBOARD_review.html`. Đã khắc phục xong `DEF-01` (`EP03_gfx08` bỏ `Phước Ngươn B`), `DEF-02` (`S38` map / `S36 & S40 ->`), `DEF-03` (`EP03_gfx07`, `EP03_end-screen`, `S54`) và `DEF-04`; Hội đồng Tầng 7 phúc kiểm đạt **`🟢 PASS (QG-7)`** (`0` lỗi Critical/Major/Minor). **Sẵn sàng trình Owner duyệt `HG-2` & thu `SC-1..15` mới.** | 🟢 Đã đóng vòng 2 (`QG-7 PASS`) |
