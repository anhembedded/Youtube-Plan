# Theo dõi Tiến độ Video — Tập 3: Who Controlled the Village?

- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Định dạng khóa:** Bản dài `16:9` (`Profile B: Long 16:9`, thời lượng tự nhiên theo nội dung — [D-163](../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md))
- **Track & Ngôn ngữ chuẩn:** `Track EN (Channel/)` (`International-EN`, bản dài EN làm chuẩn); `Track VI (Channel-vi/)` rẽ ở Tầng 5–8 (`Domestic-VN` — 2D Comic AI Hybrid, [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md))
- **Trạng thái tổng thể:** 🟡 [Pass F+ dự thảo EN](long/en/05_SCRIPT.md). Chờ Owner đọc và phúc kiểm B01–B02, B06, B15. Timecode, preview và bản dựng cũ chưa xác minh theo lời mới.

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
| **Bản dài EN (`long/en` · `Track EN`)** | 🟢 [PASS HG-1 · `VD-04`](long/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS QG-4 · 16 nhịp](long/04_STORY_ARCHITECTURE.md) | 🟡 [Pass F+ · kiểm lại QG-5 trong phạm vi sửa](long/en/05_SCRIPT.md) | 🟡 [Re-verify (đã đồng bộ chữ & `EP03_gfx*`, chờ chốt `05` để render lại preview)](long/06_VISUAL_STORYBOARD.md) | 🟡 [Re-verify (chờ sau `QG-6`)](long/07_REVIEW_REPORT.md) | 🟡 Re-verify (`VD-07`) | 🟡 Chờ thu lại voice & dựng lại `VP-021_en` | 🟡 [Chờ bản dựng mới (`🔴 HG-3`)](long/en/08_FINAL_QC.md) |
| **Bản dài VI (`long/vi` · `Track VI` D-153)** | ⚪ Dùng lõi `03`–`04` | ⚪ Dùng lõi `04` | ⚪ [Pending](long/vi/05_SCRIPT.md) | ⚪ Pending (`vi/06` 2D Comic) | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ [Pending](long/vi/08_FINAL_QC.md) |

---

**Phạm vi F+:** Bản EN B01–B02, B06 và B15, các cue phụ thuộc, đối chiếu thời lượng và các cổng downstream đã chờ phúc kiểm từ VD-07. Blueprint, hồ sơ nguồn, mục tiêu tập và phụ đề của bản cũ được giữ làm đối chiếu.

## 3. Quy tắc Quay lui (`Backtrack Reset Rule`)
- Khi phát hiện lỗi hệ thống từ bất kỳ cổng nào (`QG-7`, `QG-8` hoặc hậu nghiệm), quay lui về tầng gốc phát sinh lỗi, chuyển toàn bộ cổng sau đó về `🟡 Re-verify` và ghi vào §4 trước khi trình lại Owner.

## 4. Nhật ký Quay lui (`Backtrack Log`)

| Ngày | Điểm phát hiện | Quay lui về tầng | Mã lỗi & Lý do | Hành động khắc phục & Phúc kiểm | Trạng thái |
| :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-26 | `QG-7` (`07_REVIEW_REPORT.md`) | **Tầng 5 (`QG-5`)** & **Tầng 6 (`QG-6`)** | `ERR-05` (`B12`, `B13` thiếu `Spoken Alias`), `ERR-01..04, 06..07` (phân loại `T2-ILLUSTRATIVE`, bảng lồng nền `#0F1216`, clip sạch, gỡ `SRC-nnn`) | Đã vá `05`/`05b`, dựng `5` bảng lồng nền `#0F1216`, cập nhật `62/62` khung preview + `preview_motion_76s.mp4`, được `layer7_review_board` phúc kiểm cấp `🟢 PASS (QG-7)`. | 🟢 Đã đóng vòng 1 |
| 2026-11-27 | Hậu kiểm độc lập kịch bản trước `HG-3` (`VD-07`) | **Tầng 2 (`QG-2`) → Tầng 5 (`QG-5`)** *(reset `QG-6..QG-8` về `🟡 Re-verify`)* | 8 lỗi bảo toàn bằng chứng gốc & nhận thức khán giả quốc tế (`D-160` §2b.4): suy diễn lưới trống biểu đồ JCS `11/5/1963` (`VA-35`), ghép sự kiện *"rechecked after dark"* (`B01`), gộp `77 → 27` (`hamlets attacked`, `6–11/1963`) vào Hook làm `SEQ-01` phình `52 s`, thiếu nguyên nhân thiếu quân ở `B03`, trượt phạm vi nhóm con `75%` khảo sát USIA (`B11`, `B15`), đảo ngược ngày `9/3` vs `14/3/1964` (`B12`), số nhiều `generals` ở Bến Tượng (`B13`), thiếu `"fatally flawed"` ở `B14`, và thiếu *First-Mention Context* / câu tiếng Anh dễ nghe lần đầu | Đã cập nhật `D-160` (`GUIDE_VOICEOVER_WRITING.md §2b.4`, `WORKFLOW_05`, `WORKFLOW_07`), chuẩn hóa `01`–`04`, hoàn tất `Pass F` trong `05_SCRIPT.md` (`1,239` từ, `88` câu, `SEQ-01 = 79` từ, `check_narration.py` `0 REVIEW`, bảng `§2b AA-01..12` đầy đủ) & `05b_VOICE_PRODUCTION.md`, đồng bộ trước văn bản `06`/`06b` và bộ thẻ `EP03_gfx*`. **Đang dừng tại cuối Tầng 5 theo yêu cầu của Owner để duyệt kịch bản trước khi chạy lại Tầng 6–8.** | 🟡 Chờ Owner duyệt `05_SCRIPT.md` (`Pass F`) |
