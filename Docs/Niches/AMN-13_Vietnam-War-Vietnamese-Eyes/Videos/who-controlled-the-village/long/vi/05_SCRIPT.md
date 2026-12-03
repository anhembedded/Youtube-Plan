# 05 — Kịch bản Hoàn chỉnh (Full Script · Tiếng Việt — `Track VI` `Channel-vi/`)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Ai thực sự kiểm soát ngôi làng?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` (thời lượng tự nhiên theo nội dung, `D-163`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` Click-Promise + cầu nối series `≤ 45 s` · `80%` Conversational Tension / `20%` Climax · `Re-hook` mở câu hỏi mới ở mỗi điểm chuyển `SEQ` · tương phản câu `S/M/L` trần `≤ 25` từ · thoát nhanh `SEQ-05 ≤ 35–50 s` · tốc độ VI tham chiếu `120–145 WPM` hoặc mốc ngách `140–150 WPM`)
- **Track & Giọng điệu (`00_PROJECT_CONSTITUTION.md` §0 & [D-153](../../../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)):** `Track VI (Channel-vi/)` · `Domestic-VN` (chuyển thể tiếng Việt tự nhiên cho khán giả trong nước, **bỏ giải thích thừa kiến thức văn hóa/địa danh Việt Nam phổ thông**, đồ họa 2D Comic AI Hybrid) · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Ngôn ngữ:** Tiếng Việt (Vietnamese) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ chuyển thể theo D-127 <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Chuyển thể & Sàng lọc Nhịp câu (`Pass Log & check_vi.py / check_narration.py`)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Chuyển thể theo D-127 & adapt-video-vietnamese (cấm dịch word-by-word từ EN): Pass A (Khớp Beat & Loop State + F/I/H/U) -> Pass B (Khẩu ngữ Việt Conversational Tension + Spoken Alias ≤5 từ + bỏ giải thích thừa Domestic-VN) -> Pass C (Nén chữ S/M/L, check_vi.py + check_narration.py). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp Beat Sheet (`04`) & `[F/I/H/U]` từ bản EN gốc (`../en/05_SCRIPT.md`), lập bảng tên riêng/thuật ngữ | [số từ] | — | [YYYY-MM-DD] | [ghi chú] |
| **Pass B: Conversational Tension (`Domestic-VN`)** | Kể bằng khẩu ngữ Việt tự nhiên, dùng `Spoken Alias ≤ 5 từ`, lược giải thích thừa cho khán giả Việt | [số từ] | — | [YYYY-MM-DD] | [ghi chú] |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén câu `≤ 25` từ, trộn câu ngắn `S (≤7 từ)` ngắt chuỗi `M/L`, chạy `check_vi.py` & `check_narration.py` | [số từ] | [140–150 WPM] | [YYYY-MM-DD] | [ghi chú] |

- **Tổng số từ bản hoàn thiện:** `[số từ]`
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng`):** `[phút:giây]`
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `[Chờ chạy sau khi hoàn thiện en/05_SCRIPT.md]`

### Bảng Tên riêng & Thuật ngữ (`adapt-video-vietnamese` §3a)
| Thuật ngữ / Tên riêng gốc | Dạng tiếng Việt chuẩn | Căn cứ |
| :--- | :--- | :--- |
| Strategic Hamlet Program | Chương trình Ấp chiến lược | Thuật ngữ lịch sử VN chuẩn |
| Earl Young | Earl Young (quan chức viện trợ Mỹ tại Long An) | Tên riêng giữ nguyên; alias `<= 5` từ |
| Pentagon Papers | Hồ sơ Lầu Năm Góc *(Pentagon Papers)* | Tên tài liệu lịch sử VN quen dùng |
| Joint Chiefs of Staff | Hội đồng Tham mưu trưởng Liên quân Mỹ | Thuật ngữ quân sự chuẩn |
| Overrun | Bị tràn ngập | Thuật ngữ quân sự trong `VA-35` |

---

## 2. Kịch bản Chi tiết từng Nhịp (`Scene-by-Scene Script`)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Giữ nguyên mọi mã [F-n], [I-n], [H-n], [U-n] và mức chắc chắn từ bản EN gốc (D-127). -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. -->

### `SEQ-01` · Mở đầu, Cầu nối Series & Nghịch lý (`0:00 - ~0:38`)

#### Beat `B01` (0:00 - 0:20) — [Chờ chuyển thể toàn tập; Pilot `EPIC-032I` chuyển thể đoạn rủi ro cao `B05–B06` bên dưới]
- **Tín hiệu hình ảnh 2D Comic (`Channel-vi/`):** [Tham khảo `images/` làm mẫu vẽ `CED-01` + `T8-ILLUSTRATIVE-RECONSTRUCTION` / `T1-ARCHIVE`]
- **Tín hiệu âm thanh (`Audio Cue`):** [Tái sử dụng `SFX`/`BGM` từ bản EN]
- **Lời dẫn (`Narration`):**
  > [Chờ chuyển thể toàn tập theo D-127 & `adapt-video-vietnamese`]

---

### `SEQ-02` · Điều tra & Bước ngoặt Đầu tiên — Đoạn Chuyển thể Pilot `EPIC-032I` (`B05–B06`, `1:35.3 - 2:43.3` · `68.0 s`)

#### Beat `B05` (1:35.3 - 2:10.3 · `35.0 s`) — Ít bị đánh hơn không có nghĩa là an toàn hơn
- **Tín hiệu hình ảnh (`CED-01` Pilot `B05`):** `SC-1` (`T8-ILLUSTRATIVE-RECONSTRUCTION` · `VA-24b` cổng ấp Long An 2 lớp `L1/L2`, nhãn gọn `"Minh họa tái hiện"`) → `SC-2` (`T8-ILLUSTRATIVE-RECONSTRUCTION` · `S03` cận cảnh người dân bên hàng rào ấp lúc chạng vạng, nhãn gọn `"Minh họa tái hiện"`) → `SC-3` (`T4-EXPLANATORY` · `map-journey` bản đồ Long An & hành lang ĐBSCL) → `SC-4` (`T4-EXPLANATORY` · bảng số liệu đối chiếu **`77` ấp bị đánh tháng `6/1963` → `27` ấp tháng `11/1963`**).
- **Tín hiệu âm thanh (`Audio Cue`):** `BGM-19` (`-22 dB`), nhịp điều tra rành mạch.
- **Lời dẫn (`Narration`):**
  > Các nghiên cứu lịch sử Việt Nam cho thấy lực lượng cộng sản kết hợp đánh bên ngoài với vận động chính trị bên trong và binh vận dân vệ. [I-08]
  > Có nơi ban ngày chính quyền vẫn giữ cổng, nhưng ban đêm du kích nắm ảnh hưởng. [I-08]
  > Ở nhiều ấp khác, người dân cùng cán bộ tự tháo rào hoặc chiếm lại công sự. [I-08]
  > Tại Long An, số ấp bị tấn công giảm từ bảy mươi bảy hồi tháng Sáu xuống còn hai mươi bảy vào tháng Mười Một. [F-03]
  > Theo lập luận của Earl Young, nhiều ấp thực ra đã mất khả năng tự vệ từ trước. [I-01]
  > Ít bị đánh hơn không đồng nghĩa với an ninh vững hơn. [I-01][SF-01]

#### Beat `B06` (2:10.3 - 2:43.3 · `33.0 s` · gồm `1.8 s` Khoảng lặng 2) — Washington đã nhìn thấy gì? *(Re-Hook #1)*
- **Tín hiệu hình ảnh (`CED-01` Pilot `B06`):** `SC-5` (`T1-ARCHIVE` · `VA-35` biểu đồ `TABLE 2` ngày `11/5/1963` trong *Pentagon Papers* tr. 47: zoom đường liền `~6.000` ấp tháng `4/1963` → đường nét đứt `8.500` tháng `7/1963` + thẻ `< 0.2%` bị tràn ngập, giữ `1.8 s` khoảng lặng).
- **Tín hiệu âm thanh (`Audio Cue`):** `SFX-04` lật thẻ/tài liệu khi mở `VA-35`; `BGM-19` rút hết nhường **`1.8 s` Khoảng lặng 2 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (`Narration`):**
  > Đầu năm đó, Washington vẫn nhận được những báo cáo đầy lạc quan. [F-02]
  > Biểu đồ này — về sau được in lại trong Hồ sơ Lầu Năm Góc — ghi nhận khoảng sáu nghìn ấp hoàn thành tính đến tháng Tư. [F-02][SF-05]
  > Đường nét đứt còn phóng lên tám nghìn năm trăm ấp vào tháng Bảy. [F-02][SF-05]
  > Các tướng lĩnh Mỹ dẫn báo cáo rằng chưa tới hai phần nghìn số ấp bị tràn ngập. [F-02]
  > Nhưng đếm số hàng rào xây xong không cho họ biết ai mới thực sự nắm lòng người bên trong. [F-02][H-01]
- **Ghi chú dựng (`video-retime`):** Giữ `1.8 s` khoảng lặng `-36 dB` trên trang biểu đồ `VA-35` trước khi sang `SEQ-03`.

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (`Evaluation Matrix`)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log records all 3 passes with dates, word counts, and `check_vi.py` / `check_narration.py` notes.
- [ ] `[QG5-CRIT-2]` (`Format Runtime Fit`): Estimated runtime matches natural story & evidence depth (`D-163`) with `SEQ-05` exit tail `<= 50 s`.
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% `[F/I/H/U]` tags & qualifiers preserved verbatim from `en/05_SCRIPT.md`; Vietnamese `<= 5-word` Spoken Attribution Aliases used for `[I-n]`.
- [ ] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Zero psychological fabrication `[RED-03]`.
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): `05b_VOICE_PRODUCTION.md` covers 100% of foreign names, terms, and ambiguous Sino-Vietnamese words.
- [ ] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Opening variants verified cleanly (adapted from approved `en/05_SCRIPT.md`).
- [ ] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Clean Eleven v4/v3 cues (`strip_voice_tags.py` clean), `[F-n]` stripped from `05b` TTS copy, and `1.0–2.5 s` silences isolated as `video-retime` notes.
- [ ] `[QG5-CRIT-8]` (`Domestic-VN Track VI Calibration`): Unnecessary domestic explanations stripped for Vietnamese viewers; `Channel-vi/` CTA & source transparency handoff aligned.
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & `Profile B` Retention Check): `check_vi.py` & `check_narration.py` passed (`0` runs `> 3` same-bucket `M/L` sentences, ceiling `<= 25` words).
