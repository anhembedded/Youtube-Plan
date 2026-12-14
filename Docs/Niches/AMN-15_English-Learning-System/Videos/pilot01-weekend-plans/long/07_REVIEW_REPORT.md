# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Long 16:9)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`~220s = 3m40s`)
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9` (đối chiếu `01 v1.0`, `02 v1.0`, `03 v1.0 + Addendum HG-1`, `04 v1.1`, `Channel/README.md` `CH-1..CH-6`, `AX-1..AX-7`, `Series-28-Day-Evaluation.md`, `Zodiac-Universe_Character-Bible.md`, `Comic-Visual-Language-System_CVLS.md`).
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` — bộ ảnh `Master Frames MF-01..MF-10` chưa sinh (`chờ ảnh Owner`) và tệp giọng ElevenLabs chưa tạo (`chờ giọng`). Mọi thông số phụ thuộc tệp giọng/khung hình thật được ghi `chờ giọng` / `chờ ảnh Owner` / `chờ dựng`, không bịa đặt kết quả soi ảnh hay WPM thực tế.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phản biện chạy trong subagent riêng biệt, độc lập về ngữ cảnh với phiên soạn thảo `01–06b` (độc lập về ngữ cảnh, **không** độc lập về model). Không chỉnh sửa bất kỳ tệp `01–06b` nào trong quá trình kiểm định.
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0 + Addendum (HG-1), 04 v1.1, 05 v2.0, 05b v2.0, 06 v2.0, 06b v2.0` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-7` (tái kiểm định sau backtrack `04 v1.1`, trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 REVISE *(đã đóng `ERR-L02`, `ERR-L03`; còn duy nhất `ERR-L01` mức `Major` về khóa tệp `VA-04` SFX/BGM `CC0` trước `HG-2`)*

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`long/en/05_SCRIPT.md`, `122` câu) | `6 REVIEW` / `5 PASS` (đã giải trình) | `NR-1` (`-…` x3) & `NR-8` (`- visual` x8, `- audio` x8, `- hội` x8, `gemma jessica` x10, `cap mark` x7) phát sinh do định dạng đầu dòng markdown và tên nhân vật, không phải lời thoại lặp — **JUSTIFIED**. `NR-2` (câu `<= 5` từ) do tiêu đề/nhãn và câu đáp sitcom tự nhiên (*"Huh?"*, *"A text?"*) — **JUSTIFIED** (`CH-6`). `NR-5` (`10` câu `27–64` từ) & `NR-11` (`M x4`, `L x4`) rơi vào các dòng mô tả `- **Visual:**` / `- **Audio:**` và dòng kèm `[tag]`/`[F-0x]`; câu thoại nói thực tế dài `3–16` từ, phù hợp `A2→B1` (`chờ giọng`). `NR-7` (`12` câu hỏi): tự nhiên trong hội thoại 2 người + câu hỏi `POV` (`"What would you say?"`). |
| `strip_voice_tags.py --check` (`long/en/05_SCRIPT.md`) | `removed 0 tag(s)` (exit `0`) | Kịch bản `05 v2.0` dùng đúng cú pháp `[tag cảm xúc]` cho ElevenLabs Text-to-Dialogue, tên giọng đặt ngoài khung ở `05b`. |
| `craft_signals.py` (`--format long --lang en`) | Exit `1`: `no shot rows in .../long` | `06_VISUAL_STORYBOARD.md v2.0` đã bổ sung đủ `Shot ID` (`S01..S10`), `Beat & Window`, và `VA-02 / T5`; script `craft_signals.py` báo `no shot rows` do cú pháp backtick/tiêu đề cột. Đã thực hiện kiểm định thủ công `M-1..M-6` bên dưới. |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | `chờ ảnh Owner` (`0` ảnh `MF-01..MF-10` đã sinh) | Theo `[RULE-07-IDEA-LEVEL]`, chưa thể kiểm định `F-1..F-4` trên ảnh thật (`chờ ảnh Owner`); chỉ kiểm tra prompt, `Ref:` và cấu trúc `S01..S10`. |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
- **Đối chiếu `05 v2.0` & `06 v2.0` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):**
  - Toàn bộ `5/5` cụm mục tiêu (`CK-01..CK-05`) được gắn nhãn khớp 100% với `02_SOURCE_DOSSIER.md` (`SRC-556` *Cambridge Dictionary*): `F-03` (*Something came up* — `B01`, `B02`, `B08`), `F-01` & `I-01` (*Can we take a rain check?* — `B02`, `B08`), `F-04` (*I ended up...* — `B04`, `B06`), `F-05` (*It was pretty chill.* — `B04`), `F-02` (*Let's play it by ear.* — `B05`, `B07`), `U-01` (khoảng trống thực nghiệm `A38` tại pha `Transfer` — `B08`).
  - Không thổi phồng độ chắc chắn, không có lỗi `RED-03` (`Gemma` & `Cap` là nhân vật hư cấu trong `Character Bible`).
- **Kiểm tra `No Vietnamese Narration` (`CH-2`):** `0` lời dẫn tiếng Việt trong `long/en/05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` (`100%` tiếng Anh tự nhiên).

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
- **Độ khớp `04 v1.1` (Phương án B — `8` beats, `~220s`):**
  - `SEQ-01` (`B01–B02`, `0:00–0:35`) mở thẳng vào `17:55` thứ Sáu (`AX-1`), khớp **Phương án A** (`When Weekend Plans Fall Through`), xử lý `Mandatory Counter-Evidence` (`SF-02`) bằng lịch nhảy `Fri 6:00 PM → Sat 10:00 AM` và **không có mưa ở `B02`**.
  - `SEQ-02` (`B03–B04`, `0:35–1:20`) có *match cut* đồ đi chơi → đồ ngủ ăn mì trong mưa (`B03`) và gặp lại tại *The Corner Café* (`B04`).
  - `SEQ-03` (`B05–B06`, `1:20–2:45`) triển khai đúng tình tiết mới của `04 v1.1`: lịch trình dài → `1.0s` *deadpan* → triển lãm `CLOSED FOR MAINTENANCE` → khám phá chợ nghệ thuật ngoài trời (`Selective Reinforcement` tự nhiên `CK-01` ở `B06`, không nhồi cả 5 cụm).
  - `SEQ-04` (`B07`, `2:45–3:05`) là *callback* `CK-05` (*"No schedule. Let's play it by ear."*) bằng hành động cất điện thoại, không lời giảng đạo đức.
  - `PHASE-05` (`B08`, `3:05–3:40`) tách rõ lời mời của `Gemma (Jessica)` → **`7.0s`** im lặng chờ *Free Response* → câu đáp mẫu của `Cap (Mark)`.
- **Kiểm tra `05b_VOICE_PRODUCTION.md` (`AA-22`, `AA-23`):**
  - Đối chiếu từng dòng giữa `05_SCRIPT.md v2.0` và `05b_VOICE_PRODUCTION.md`: **khớp 100% nguyên văn** (`AA-22 PASS`).
  - Tổng lời thoại `205` từ nói nằm gọn trong trần `293w` và sát dự toán `203w` của `04 v1.1` (`AA-23 PASS`; WPM thật `chờ giọng`).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
- **Độ khớp `03_DIRECTOR_BLUEPRINT.md` (`HG-1` + Addendum `04 v1.1`):**
  - Đủ `3` điểm *Silence Map* trong `05 v2.0`, `05b` và `06b v2.0`: `0.6s` (`0:12.0–0:12.6`, `B02`), `1.0s` *deadpan* (`1:29.0–1:30.0`, `B05`), và `7.0s` *Free Response* (`3:12.0–3:19.0`, `B08`).
  - **Xác minh `ERR-L03` (`🟢 Đã sửa`):** `B08` (`POV`) đã giao câu đáp mẫu cho giọng `Cap (Mark)` để tách biệt với `Gemma (Jessica)`, đồng thời `MF-10` (`S10`) ghi rõ nhãn `"One natural reply:"` / `"sample Cap reply bubble"` trên khung cảnh văn phòng `POV`.
- **Kiểm tra Thủ công Ngôn ngữ Điện ảnh (`M-1..M-6`):**
  - `M-1` (Motif xuyên suốt): Motif điện thoại/lịch trình xuyên suốt từ `B01–B02` (tin nhắn + lịch nhảy) → `B05` (danh sách dài) → `B07` (cất điện thoại vào túi, *callback* chuyển biến tâm lý của `Gemma`).
  - `M-2` (Cắt cảnh & bố cục): `S01..S10` khớp chặt `B01..B08` (`12s + 23s + 20s + 25s + 35s + 50s + 20s + 35s = 220s`), kết hợp `DiagonalSplitLayer`, `DeadpanHoldLayer`, `MasterFrameMotionLayer`.
  - `M-3` (Nối nhịp âm–hình): `06b v2.0` nối cảnh bằng Foley đặc trưng từng không gian (khóa cửa/tin nhắn → mưa `B03` → quán café `B04–B05` → phố/chợ `B06–B07` → gõ cửa văn phòng `B08`).
  - `M-4` (Mở – Đỉnh – Kết): Mở trực tiếp `17:55` (`S01`), nút thắt thứ hai ở `S07–S08` (triển lãm đóng cửa → chợ nghệ thuật), kết truyện ấm áp ở `S09` trước khi sang `POV` `S10`.
  - `M-5` (Hiểu `S01` không cần tiếng): `S01` cho thấy `Gemma` ăn mặc rực rỡ, cầm túi xách và nhìn đồng hồ `17:55` — đủ hiểu tâm trạng háo hức sắp đi chơi không cần lời thoại.
  - `M-6` (Ánh sáng & bảng màu): Tách rõ ánh đèn ấm trong nhà / màn hình lỗi lạnh (`B01–B02`), mưa tối ấm (`B03`), và nắng sáng café/phố chợ (`B04–B07`).

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
- **Xác minh `ERR-L02` (`🟢 Đã sửa`):** `06_VISUAL_STORYBOARD.md v2.0` đã có đủ `Shot ID` (`S01..S10`), `Beat & Window` cộng khớp `220s`, cột `Nguồn (VA / T5)` (`MF-01..MF-10`, `VA-02`, `T5`), và toàn bộ `10/10` *Master Frame* đều gắn `Ref:` từ `samples/` (`chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`, `ref-09_corner-cafe-morning-open.jpg`) kèm khóa người lớn `adult woman / adult man` (`R-47`).
- **Kiểm tra khung hình `MF-01..MF-10`:** Hiện ở `Idea Stage` — `chờ ảnh Owner` sinh theo prompt `06 v2.0`; kiểm định `F-1..F-4` thực hiện ở Tầng 8 (`chờ dựng`).
- **Hạng mục `chờ giọng` / `chờ dựng`:** Đo WPM thật của `Jessica` & `Mark`, kiểm tra `0.6s / 1.0s / 7.0s` trên timeline, tọa độ `VectorSpeechBubbleLayer` và `Motion Budget`.

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
- **Phân loại `T1–T8` & Pháp lý Bản quyền:**
  - `VA-01`, `VA-02` (`T5`) và `VA-03` (`T4`) đều `🟢 CLEARED` (`100%` tự tạo `C1`, `0` tư liệu bên thứ ba, `0` `T7`).
  - **LỖI CHẶN CỔNG VẪN MỞ (`ERR-L01` — Major):** Dù `long/06b_AUDIO_DESIGN.md` đã nâng cấp lên `v2.0` khớp `8` beats (`SFX-01..SFX-07`, `BGM-01`), toàn bộ các mục này vẫn ở trạng thái `⚪ Cần tải & ghi URL` và `02_SOURCE_DOSSIER.md` (`VA-04`) vẫn ở `🔴 UNVERIFIED`. Theo phán quyết `QG-2` và `[RULE-07-RED-LINES]`, **CẤM qua `HG-2` khi chưa khóa tệp SFX/BGM `CC0` kèm URL, tên tác giả và giấy phép xác thực**.
- **Minh bạch AI & Anti-Slideshow (`CH-4`, `CH-5`):** Có khai báo `"Narration: AI voice"` (`05b` §1), dùng `Master-Frame-First` + tách lớp `2.5D` (`D-207`), tuân thủ `LINT-COMIC-SPLIT-ATTENTION`.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-L01` | `long/06b_AUDIO_DESIGN.md v2.0` (`SFX-01..07`, `BGM-01`) & `02_SOURCE_DOSSIER.md` (`VA-04`) | Vai 5 | **Major** | Điều kiện mở từ `QG-2` yêu cầu khóa tệp Foley SFX & BGM `CC0` (URL, tác giả, giấy phép) trước `HG-2`, nhưng `06b v2.0` vẫn ở trạng thái `⚪ Cần tải & ghi URL` và `VA-04` vẫn `🔴 UNVERIFIED`. | Vi phạm `[RULE-07-RED-LINES]` / `D-113`; không đủ điều kiện trình Owner ký `HG-2` và có nguy cơ khiếu nại bản quyền âm thanh khi dựng. | Tải `SFX-01..07` & `BGM-01` từ Freesound `CC0` / YouTube Audio Library vào `assets/audio/`, ghi đủ URL + tác giả + giấy phép vào `06b` và cập nhật `VA-04` thành `🟢 CLEARED` trong `02`. | Tốn thêm `~0.5–1.0h` rà và lưu tệp âm thanh trước `HG-2`. | `Open` |
| `ERR-L02` | `long/06_VISUAL_STORYBOARD.md v2.0` (§2) | Vai 4 | **Minor** | Đã bổ sung đủ `Shot ID` (`S01..S10`), `Beat & Window`, cột `Nguồn (VA / T5)` và `Ref:` cho cả `MF-01..MF-10`. *(Ghi chú nhỏ: `craft_signals.py` vẫn báo `no shot rows` do cú pháp backtick; đã kiểm thủ công `M-1..M-6`.)* | Đã khắc phục lệch chuẩn dữ liệu Tầng 6. | Không cần sửa thêm ở `Idea Stage`; có thể chuẩn hóa header bảng nếu muốn chạy `craft_signals.py` tự động. | Không. | `🟢 Đã sửa` |
| `ERR-L03` | `long/en/05_SCRIPT.md v2.0` (`B08`) & `long/06_VISUAL_STORYBOARD.md v2.0` (`S10 / MF-10`) | Vai 3 / Vai 4 | **Minor** | Cảnh `POV` (`B08`) đã chuyển câu đáp mẫu sang giọng `Cap (Mark)` tách khỏi lời mời của `Gemma (Jessica)`, và `MF-10` đã ghi rõ `Ref:` + nhãn `"One natural reply:"` / `"sample Cap reply bubble"`. | Không còn nguy cơ nhầm lẫn vai nói trong cảnh `POV`. | Không cần sửa thêm. | Không. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

- [ ] Không cần quay lui hệ thống.
- [x] **Hoàn thiện tại Tầng 6 (`long/06b_AUDIO_DESIGN.md` & `02_SOURCE_DOSSIER.md`):** Đã đóng `ERR-L02` và `ERR-L03` sau chu kỳ `04 v1.1 → 05 v2.0 → 06 v2.0`. Chỉ còn duy nhất **`ERR-L01`** (khóa tệp `VA-04` `CC0` kèm URL/tác giả) cần đóng trước khi chuyển `QG-7` sang `🟢 PASS` và trình Owner `HG-2`.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Kiểm định trong ngữ cảnh độc lập ở `Idea Stage` (tách rõ `chờ giọng` / `chờ ảnh Owner` / `chờ dựng`); dẫn chứng đủ `B01..B08`, `S01..S10`, `MF-01..MF-10`, `F-01..F-05`, `I-01`, `U-01`, `VA-01..04` và kết quả `check_narration.py` / `strip_voice_tags.py`.
- [x] `[QG7-CRIT-2]`: Kịch bản `05 v2.0` & storyboard `06 v2.0` khớp `01`, `03 + Addendum`, `04 v1.1`, `CH-1..CH-6`, `AX-1..AX-7` (`0` lời dẫn Việt, `0` mưa ở `B02`); `AA-22` (100% khớp `05b`), `AA-23` (`205w` vs `293w`) đạt; `AA-07` `chờ ảnh Owner`.
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Còn `1` lỗi `Major` đang mở (`ERR-L01`: `VA-04` chưa khóa file `CC0`), chưa thể cấp `PASS`.
- [ ] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `F/I/H/U`, `0` `T7`, `0` nội dung trẻ em (`R-47`), nhưng `VA-04` (`SFX/BGM`) còn `🔴 UNVERIFIED`.
- [x] `[QG7-CRIT-5]`: `LINT-COMIC-SPLIT-ATTENTION` đạt ở cấp thiết kế (`ImpactFrameLayer` đặt trước thoại); khai báo `"Narration: AI voice"` đầy đủ.
- [x] `[QG7-CRIT-6]`: `N/A` (đối chiếu qua `02_SOURCE_DOSSIER.md` `SRC-553..557`).
- [ ] `[QG7-CRIT-7]` (`Long Moving Preview`): `chờ dựng` / `chờ ảnh Owner` (`MF-01..MF-10` chưa sinh tại Idea Stage).
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chưa trình Owner ký `HG-2` cho tới khi đóng `ERR-L01`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** `🟡 REVISE`
- **Ngày ra quyết định:** 2026-12-03

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối). *(Chưa mở — chờ xử lý `ERR-L01` và tái kiểm `QG-7`.)*
- **Ý kiến chỉ đạo của Owner:** —
- **Ngày duyệt:** —
- **Người duyệt:** Nathan Tran
