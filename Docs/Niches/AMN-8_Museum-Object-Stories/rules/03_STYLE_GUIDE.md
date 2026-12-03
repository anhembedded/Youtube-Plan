# Tầng 0 — Quy chuẩn Phong cách Thị giác & Âm thanh (Niche Style Guide)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật đồng bộ hệ thống `V3` & [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) ngày 2026-11-25, theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/Visual-Effects-Checklist.md`](../Channel/Visual-Effects-Checklist.md), [`../Channel/visual-references/README.md`](../Channel/visual-references/README.md), [`../Channel/visual-assets/README.md`](../Channel/visual-assets/README.md), [`../Channel/BGM/README.md`](../Channel/BGM/README.md), [`../Channel/SFX/README.md`](../Channel/SFX/README.md)

---

## 1. Bản sắc Thị giác (Visual Identity & Motion Grammar)

### 1.1. Bảng màu Chủ đạo & Phong cách Cổ vật (Museum Elegance, `AX-12`)
- **Màu nền chủ đạo:** Nền tối bảo tàng `#111215` hoặc xám thẫm `#1A1B1E` để làm nổi bật bề mặt và chất liệu hiện vật.
- **Bảo toàn màu gốc hiện vật (`AX-12`):** Giữ trung thực màu sắc tự nhiên của chất liệu cổ vật (đồng xanh, vàng mạ, ngọc bích, gỗ trầm, vỏ ốc xà cừ, lụa cổ) từ bản scan của bảo tàng; **cấm áp bộ lọc rút màu u tối kiểu trailer phim hành động**.
- **Màu nhấn thương hiệu:** Vàng đồng cổ `#C5A059` hoặc hổ phách `#D4AF37`.
- **Màu chữ chính:** Trắng ngà dịu `#EDEDED` (tương phản cao, không gây chói mắt trên màn hình OLED).
- **Màu chữ phụ & Năm tháng:** Vàng kim nhạt `#E6C280` hoặc xám bạc `#A0A0A0`.

### 1.2. Kiểu chữ, Vùng An toàn Khung hình & Typography (`CH-8`, `CH-15`, [D-029](../../../Decisions/D-029_subtitles-lower-focal-point-higher.md), [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md))
- **Chữ trên màn hình là chữ trơn, nhỏ, không hộp (`CH-15`, [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)):**
  - Mọi nhãn thời gian, địa danh, kích thước và chú thích trên hình (`pan-and-tilt-reveal`, `spotlight`, `question-card`) phải dùng **chữ trơn, nhỏ, thanh lịch, tuyệt đối không đóng khung hộp viền dày** che khuất hiện vật.
  - Chỉ duy nhất **thẻ kết thúc hồ sơ bảo tàng hai lớp ở `3–4 s` cuối (`end-card`)** được phép dùng khung thẻ hồ sơ.
  - **Font chữ chuẩn:** `Be Vietnam Pro` (hỗ trợ đầy đủ dấu tiếng Việt và bảng chữ Latinh thanh lịch, [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md)); có thể kết hợp `Cinzel` / `Playfair Display` cho tiêu đề trưng bày tiếng Anh.
- **Vùng an toàn (`Safe Zone`) & Tọa độ Khung dọc `9:16` (`1080×1920`, `WORKFLOW-06 V3`):**
  - **Safe Box `9:16`:** Mọi chữ trên hình và chi tiết hiện vật quan trọng phải nằm ngoài vùng giao diện của Shorts/Reels: cách lề trên **`top >= 12%`** (`>= 230 px`), cách lề dưới **`bottom >= 28%`** (tránh cụm tên kênh, mô tả và thanh tiến trình), cách lề phải **`right >= 15%`** (tránh cột nút Like/Comment/Share).
  - **Tâm điểm thị giác (`Focal Point`):** Đặt chi tiết chính của hiện vật quanh cao độ **`y = 860`** ([D-029](../../../Decisions/D-029_subtitles-lower-focal-point-higher.md)).
  - **Phụ đề (`Subtitles`):** Cỡ chữ `48 px`, căn giữa tại **`y = 1460`**, tối đa `3–5` từ mỗi nhịp hiển thị; tuyệt đối không đè lên khuôn mặt nhân vật, chữ khắc hoặc chi tiết trung tâm của cổ vật.
- **Bản đồ lịch sử & Sơ đồ (`map-journey`, `[RULE-06-MAP-SELF-EXPLANATORY]`):**
  - Mọi cảnh bản đồ hoặc sơ đồ đường giao thương phải **tự hiểu khi tắt tiếng** (có tiêu đề/chú giải ngắn trực quan, ghim vị trí rõ ràng) và **bắt buộc có chuyển động** (đường vẽ hành trình, điểm sáng nhịp thở hoặc camera push-in mượt), không dùng ảnh bản đồ tĩnh chết.

### 1.3. Quy chuẩn Nhịp Cắt, Chuyển động Máy & Chống chết hình (`CH-15`, `AX-12`, `WORKFLOW-06 V3`)
- **Nhịp độ cảnh (`Shot Cadence` theo Định dạng):**
  - **Short `9:16` (`60–120 s`):** Cửa mở `0–3 s` cắt nhanh hoặc đẩy cận tức thì (`1.5–3.5 s`); thân bài nhịp `3–6 s` (tổng `~20–35` cảnh); không để bất kỳ khung hình tĩnh nào đứng yên quá `3 giây` (*Anti-Freeze*).
  - **Long `16:9` (`Natural Runtime` — [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)):** Nhịp cảnh điềm tĩnh hơn (`4–10 s/cảnh`, co giãn tự nhiên theo độ dài nội dung, chia theo `SEQ-01..SEQ-n`), xen kẽ các cú lia đại cảnh với góc cận macro để mắt người xem được thở.
- **Ngân sách Chuyển động & Quy tắc Một hướng (`AX-12`):**
  - **Một chuyển động thẳng mỗi cảnh (`move()`):** Mỗi cảnh chỉ dùng một hướng chuyển động mượt mà (`Macro Push-in` đẩy chậm vào chi tiết, hoặc `Slow Pan` lia ngang đều); giữ cận cảnh tại điểm đích $\ge 2.5\text{–}3.0\text{ giây}$ (*Hold time*) để người xem kịp nhìn rõ chi tiết mà lời kể vừa nêu (`AX-6`).
  - **Cấm giật lùi thị giác:** Tuyệt đối cấm vừa zoom-in vào một vật thể rồi ngay cảnh sau lại zoom-out giật ngược trên cùng bức ảnh đó mà không có mục đích thiết lập không gian mới.
  - **Tranh cuộn & Đại cảnh nhiều tấm (`orient_from_wide = True`, `AX-12b`):** Mở bằng khung thiết lập (`cw >= 22%`), lia liên tục trên cùng một mặt phẳng tấm tranh (`img.planes`), hoặc hòa hình `crossfade` (`0.45 s`); cấm cắt nhảy đột ngột giữa hai góc cận rời rạc hoặc lia cận cảnh xuyên qua khe ghép hai tấm tranh.

---

## 2. Bản sắc Âm thanh & Giọng đọc (Audio & Sonic Identity)

### 2.1. Thiết kế Nhạc nền (`BGM`, [D-117](../../../Decisions/D-117_amn8-southern-tour-background-music-required.md), [D-132](../../../Decisions/D-132_amn8-background-music-louder.md), [D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))
- **Bắt buộc có nhạc nền xuyên suốt:** Mọi video của `AMN-8` phải có nhạc nền từ thư viện chuẩn của kênh ([`../Channel/BGM/README.md`](../Channel/BGM/README.md)) phù hợp với vùng văn hóa và tâm trạng của hiện vật.
- **Thể loại:** Nhạc cụ mộc phương Đông và bản địa tĩnh lặng (đàn tranh, sáo trúc, tỳ bà, chuông đồng phối cùng piano/cello ambient nhẹ nhàng), tạo không gian trưng bày cổ vật có chiều sâu.
- **Độ lớn Nhạc nền Chuẩn hóa theo [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md):**
  - Áp dụng cấu hình âm lượng nhạc nền ngang chuẩn `AMN-13` trong `pack.json`: **`bed_default_db: 6.0`** (dải cho phép `[-10.0, 26.0] dB` tương đối theo đường chuẩn của bộ trộn `vidkit`) để nghe rõ lớp nhạc nâng cảm xúc trên loa điện thoại mà không lấn dải tần giọng đọc (bãi bỏ mức cũ `-22..-25 dB` vốn quá nhỏ trên thiết bị di động).
- **Thay đổi nhịp nhạc theo định dạng (`WORKFLOW-06 V3`):**
  - **Short `9:16`:** Có **Sonic Hook ở `0–2 s` đầu** (tiếng động chất liệu thật hoặc nốt nhạc vào ngay từ khung hình đầu, cấm để `0.5 s` đầu câm lặng) và đổi sắc thái nhạc tại cú Twist (`~80–88%`).
  - **Long `16:9`:** Bắt buộc đổi hoặc làm mới lớp nhạc nền (**`BGM Cue Reset`**) sau mỗi **`2–3 phút`** (tương ứng các điểm chuyển `SEQ-01..05`) để chống hiện tượng tê liệt thính giác (*auditory habituation*).

### 2.2. Thư viện Tiếng động (`SFX-01` đến `SFX-08`, `CH-11`, [D-039](../../../Decisions/D-039_sound-effects-synthesised.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))
- Sử dụng đúng danh mục tiếng động chuẩn hóa tại [`../Channel/SFX/README.md`](../Channel/SFX/README.md):
  - `SFX-01_whoosh-soft`: Chuyển cảnh hoặc đẩy cận nhẹ nhàng.
  - `SFX-02_chime`: Điểm nhấn tinh tế khi mở khóa chi tiết đặc biệt hoặc xuất hiện nhãn dữ kiện trong thân bài.
  - `SFX-07_linger`: Ngân vang sâu lắng khi mở khóa câu hỏi triết học hoặc đỉnh Twist trong thân bài.
  - `SFX-08_bowl`: Tiếng chuông đồng thiền ngân sâu cho các hiện vật tâm linh/Phật giáo.
- **Luật Cấm SFX ở Thẻ kết Hồ sơ Bảo tàng (`end-card`, [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)):**
  - **Tuyệt đối không gắn `SFX-05`, `SFX-07` hay bất kỳ hiệu ứng tiếng động nào vào cảnh thẻ kết `end-card` ở `3–4 s` cuối video.** Cảnh thẻ kết chỉ giữ nhạc nền hạ êm và tiếng nền phòng (`SFX-25` room tone).

### 2.3. Giọng đọc, Tốc độ Phát ngôn & Khoảng nghỉ theo Định dạng (`CH-8`, [D-025](../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md), [D-114](../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md), `WORKFLOW-05 V3`)
- **Giọng mẫu chuẩn:** `Nichalia Schwartz` (ElevenLabs `eleven_v3` / v4, giọng kể chuyện ấm áp, điềm đạm, tự tin).
- **Thông số Nhịp đọc & Khoảng nghỉ Tách biệt theo Định dạng (`FORMAT VOICE & PACING PROFILES`):**

| Thông số Giọng & Nhịp | Short-form `9:16` (`60–120 giây`) | Long-form `16:9` (`Natural Runtime` — [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) |
| :--- | :--- | :--- |
| **Trần độ dài câu (`Sentence Ceiling`)** | Tiếng Anh: **$\le 15\text{–}18$ từ/câu**; Tiếng Việt: **$\le 22\text{–}25$ âm tiết/câu** (kiểm tự động bằng `check_narration.py`). | Tiếng Anh: **$\le 22\text{–}25$ từ/câu**; Tiếng Việt: **$\le 30\text{–}35$ âm tiết/câu** (nhịp lượn sóng đa dạng `S/M/L`). |
| **Tốc độ đọc mục tiêu (`Target WPM`)** | Tiếng Anh: **`140–155 WPM`**; Tiếng Việt: **`150–165 âm tiết/phút`** (nhịp nhanh vừa, sắc gọn, giữ áp lực tò mò trên feed dọc). | Tiếng Anh: **`130–145 WPM`**; Tiếng Việt: **`140–155 âm tiết/phút`** (nhịp thư thái, có độ ngân giữa các phân đoạn). |
| **Ngân sách Khoảng nghỉ (`Silence Budget`)** | **Tối đa 1 khoảng nghỉ có chủ đích (`0.8–1.5 s`)** ngay tại cú lật Twist / Insight cuối bài; các nhịp nối khác giữ liền mạch (`0.25–0.5 s`) để tránh người xem tưởng video bị đơ và vuốt bỏ. | Cho phép các khoảng thở đạo diễn **`1.5–3.0 s`** tại ranh giới chuyển phân đoạn hoặc sau khoảnh khắc kinh ngạc (`AX-4`) để âm nhạc và hình ảnh tự kể chuyện. |

- **Chuẩn âm lượng xuất xưởng (`Mastering Standard`):** Tích hợp đạt chuẩn **`−14 LUFS`** (`±1.0 LU`, True Peak `≤ −1.0 dBTP`).
