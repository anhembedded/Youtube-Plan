# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Long 16:9)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9` (đối chiếu Blueprint `03`, `Channel/README.md` `CH-1..CH-6`, `AX-1..AX-7`, `Series-28-Day-Evaluation.md`, `Zodiac-Universe_Character-Bible.md`, `Comic-Visual-Language-System_CVLS.md`).
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` — bộ ảnh `Master Frames MF-01..MF-10` chưa sinh (`chờ ảnh Owner`) và tệp giọng ElevenLabs chưa tạo (`chờ giọng`). Toàn bộ thông số phụ thuộc tệp giọng/khung hình thật được ghi `chờ giọng` / `chờ dựng`, không bịa đặt kết quả soi ảnh hay WPM thực tế.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phản biện chạy trong subagent riêng biệt, độc lập về ngữ cảnh với phiên soạn thảo `01–06b` (độc lập về ngữ cảnh, **không** độc lập về model). Không chỉnh sửa bất kỳ tệp `01–06b` nào trong quá trình kiểm định.
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0 (HG-1), 04 v1.0, 05 v1.0, 06 v1.0` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 REVISE

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`long/en/05_SCRIPT.md`, `123` câu) | `5 REVIEW` / `6 PASS` (đã giải trình) | `NR-1` & `NR-8` phát sinh do dấu `-` đầu dòng markdown (`- **Gemma...**`, `- **Tín hiệu...**`). `NR-2` (câu ngắn `<= 5` từ) phản ánh câu đáp sitcom tự nhiên (*"Huh?"*, *"Nope."*, *"Cold cereal?!"*, *"Right?"*) — **JUSTIFIED** (`CH-6`). `NR-5` (`4` câu `26–29` từ gồm cả `[tag]`): độ dài lời thoại nói thực tế `12–22` từ, phù hợp `A2→B1` (`chờ giọng` để đo WPM thật). `NR-7` (`5` câu hỏi): tự nhiên trong hội thoại 2 người. `Sentence lengths: 7 4 11 8 18 17 13 24 3 8 25 ...` (`NR-11 PASS`, không quá 3 câu nhóm M/L liên tiếp). |
| `craft_signals.py` (`--format long --lang en`) | Exit `1`: `no shot rows in .../long` | `06_VISUAL_STORYBOARD.md` dùng bảng `Master Frame` (`MF-01..MF-10`) theo beat thay vì bảng shot `S01..Snn` chuẩn `craft_signals.py` (ghi nhận `ERR-L02` mức `Minor`). |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | `chờ ảnh Owner` (`0` ảnh `MF-01..MF-10` đã sinh) | Theo `[RULE-07-IDEA-LEVEL]`, chưa kiểm tra thị giác trực tiếp trên `MF-01..MF-10` (`chờ ảnh Owner`); chỉ kiểm tra prompt & ảnh tham chiếu gốc trong `Channel/visual-references/samples/`. |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
- **Đối chiếu `05_SCRIPT.md` & `06_VISUAL_STORYBOARD.md` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):**
  - Toàn bộ `5/5` cụm mục tiêu (`CK-01..CK-05`) được gắn nhãn khớp 100% với `02_SOURCE_DOSSIER.md`: `F-03` (*Something came up* — `B01`, `B02`, `B06`, `B07`), `F-01` (*Can we take a rain check?* — `B02`, `B06`, `B07`), `I-01` (chuỗi dời hẹn giữ hòa khí — `B03`), `F-04` (*I ended up...* — `B04`, `B05`), `F-05` (*It was pretty chill.* — `B04`, `B06`), `F-02` (*Let's play it by ear.* — `B05`, `B06`), `U-01` (khoảng trống thực nghiệm `A38` tại pha `Transfer` — `B07`).
  - Không có lỗi thổi phồng độ chắc chắn (`F-01..F-05` bám nghĩa *Cambridge Dictionary* `SRC-556`), không có lỗi `RED-03` (nhân vật hư cấu `Gemma` & `Cap` nằm trong `Character Bible`, không gán nội tâm cho nhân vật lịch sử thật).
- **Kiểm tra `Spoken Attribution Alias` & `No Vietnamese Narration` (`CH-2`):** `0` lời dẫn tiếng Việt trong `long/en/05_SCRIPT.md` (`100%` tiếng Anh tự nhiên); không có câu gán nguồn kiểu học thuật.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
- **Cầu nối Packaging → Mở đầu:** `B01` (`0:00–0:20`) mở trực tiếp lúc `17:55` với `Gemma` sẵn sàng đi chơi và tin nhắn `Cap` báo sự cố (`AX-1`), khớp **Phương án A** (`When Weekend Plans Fall Through`).
- **Tiến triển & Payoff:** Mạch `3` hồi (`SEQ-01` vỡ kèo → `SEQ-02` tối mưa & sáng café → `SEQ-03` củng cố ngoài phố) + `PHASE-04` (`B07` `POV Transfer` với `4.0s` chờ) phủ đủ `5` chức năng *Experience → Discover → Reinforce → Participate → Transfer* (`CH-3`).
- **Giọng kể & Nhịp (`CH-6`, `05b_VOICE_PRODUCTION.md`):** Đối chiếu `100%` khớp văn bản giữa `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` (`AA-22 PASS`). Tag diễn xuất (`[upbeat, excited]`, `[matter-of-fact, deadpan]`, `[warm, natural]`) đặt ngay trước cụm chịu tác động, tên giọng để ngoài khung code (`CH-4`).
- **Phúc kiểm `AA-01`..`AA-24` (`D-160`) & `Mandatory Counter-Evidence` (`01` §5):**
  - `Mandatory Counter-Evidence` về bẫy hiểu nhầm *"take a rain check"* được xử lý bằng `SF-02` tại `B03` (`MF-04`: lịch nhảy `FRI 6:00 PM` → `SAT 10:00 AM` + câu *"How about tomorrow morning at ten? My treat."*).
  - `AA-23` khớp ngân sách `04_STORY_ARCHITECTURE.md` (`328` từ thực tế vs `344` từ dự toán; thời lượng thật `chờ giọng`).
  - `AA-07` (khả năng đọc hình): `chờ ảnh Owner` (`MF-01..MF-10`).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
- **Độ khớp `03_DIRECTOR_BLUEPRINT.md` (`HG-1`):**
  - Đủ `3` điểm *Silence Map* (`0.6s` tại `B01b`, `1.0s deadpan` tại `B05b`, `4.0s Transfer` tại `B07`) trong `05_SCRIPT.md`, `05b` và `06b_AUDIO_DESIGN.md`.
  - Nhân vật `Gemma` (`23t`, Y2K Maximalist) & `Cap` (`26t`, Dark Academia) giữ đúng tính cách tương phản và tỷ lệ người lớn `7.25–7.75H` (`R-47`).
  - Tuân thủ `LINT-COMIC-SPLIT-ATTENTION`: `ImpactFrameLayer` (`12.0–12.12s` tại `B01b`) kết thúc trước lời `Cap`, không nổ hiệu ứng đè lên cụm `CK-01..CK-05`.
- **Điểm cần lưu ý nhỏ (`ERR-L03`):** Trong `B07` (`PHASE-04` `POV`), người xem đóng vai nhân vật chính tại bàn làm việc nhưng giọng đọc câu gợi ý mẫu lại gán cho `Gemma (Jessica)` — cần hiển thị nhãn thị giác rõ `"Sample reply"` trên bong bóng thoại để không gây nhầm là `Gemma` đứng tại bàn làm việc.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
- **Kiểm tra khung hình `MF-01..MF-10`:** Hiện ở giai đoạn `Idea Stage` — `MF-01..MF-10` đang `chờ ảnh Owner` sinh từ prompt trong `06_VISUAL_STORYBOARD.md`, nên chưa thể thực hiện kiểm định `F-1..F-4` trên ảnh thật.
- **Độ đầy đủ prompt & tham chiếu (`06_VISUAL_STORYBOARD.md`):** `MF-01..MF-09` đều gắn `Ref:` đúng bộ `samples/` (`chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`, `ref-09_corner-cafe-morning-open.jpg`) và khóa `adult woman / adult man` (`R-47`). Riêng `MF-10` (`B07`, đồng nghiệp `POV`) chưa ghi `Ref:` phong cách cụ thể (chỉ mô tả chữ).
- **Hạng mục bàn giao `chờ giọng` / `chờ dựng` sang Tầng 8:**
  - `chờ giọng`: đo tổng thời lượng thật của `Jessica` & `Mark`, kiểm tra `WPM` thực tế, độ tự nhiên nối âm (`AX-5`) và khoảng lặng timeline `0.6s / 1.0s / 4.0s`.
  - `chờ dựng`: kiểm tra `F-1..F-4` trên `MF-01..MF-10` sau khi Owner sinh ảnh, tọa độ `VectorSpeechBubbleLayer` / đồng hồ `4.0s`, hiệu ứng `DiagonalSplitLayer`, và `Motion Budget`.

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
- **Phân loại tư liệu (`T1–T8`) & Pháp lý Bản quyền:**
  - Hình ảnh & nhân vật (`VA-01`, `VA-02`) và giọng AI (`VA-03`) đều `🟢 CLEARED` (`100%` tự tạo `C1`, `0` tư liệu bên thứ ba `BBC/VOA/Global Success`, `0` `T7`).
  - **LỖI CHẶN CỔNG (`ERR-L01` — Major):** `VA-04` (toàn bộ `SFX-01..SFX-07` và `BGM-01` trong `long/06b_AUDIO_DESIGN.md`) hiện vẫn ở trạng thái `⚪ Cần tải & ghi URL` / `🔴 UNVERIFIED` trong `02_SOURCE_DOSSIER.md`. Theo phán quyết `QG-2`, **CẤM qua `HG-2` khi chưa khóa tệp SFX/BGM `CC0` kèm URL, tên tác giả và giấy phép xác thực**.
- **Minh bạch AI & Anti-Slideshow (`CH-4`, `CH-5`):** Có khai báo `"Narration: AI voice"` (`05b` §1), dùng `Master-Frame-First` + tách lớp `2.5D` (`D-207`) thay vì slide chữ tĩnh.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-L01` | `long/06b_AUDIO_DESIGN.md` (`SFX-01..07`, `BGM-01`) & `02_SOURCE_DOSSIER.md` (`VA-04`) | Vai 5 | **Major** | Điều kiện mở từ `QG-2` yêu cầu khóa tệp Foley SFX & BGM `CC0` (URL, tác giả, giấy phép) trước `HG-2`, nhưng `06b` mới liệt kê từ khóa tìm kiếm (`⚪ Cần tải & ghi URL`), `VA-04` vẫn `🔴 UNVERIFIED`. | Vi phạm `[RULE-07-RED-LINES]` / `D-113`; không đủ điều kiện trình Owner ký `HG-2` và có nguy cơ dính khiếu nại bản quyền âm thanh khi dựng. | Tải `SFX-01..07` & `BGM-01` từ Freesound `CC0` / YouTube Audio Library vào `assets/audio/`, ghi đủ URL + tác giả + giấy phép vào `06b` và cập nhật `VA-04` thành `🟢 CLEARED` trong `02`. | Tốn thêm `~0.5–1.0h` rà và lưu tệp âm thanh trước `HG-2`. | `Open` |
| `ERR-L02` | `long/06_VISUAL_STORYBOARD.md` (toàn bảng §2) | Vai 4 | **Minor** | Bảng §2 dùng cấu trúc `Master Frame` theo beat (`MF-01..MF-10`), chưa có cột `VA-nn`, phân lớp `T5`, và mã shot `S01..Snn` khiến `craft_signals.py` báo `no shot rows`. | Khó chạy sàng lọc cơ học tự động trước khi dựng `vidkit.comic`. | Bổ sung cột `VA-nn / T-class` (hoặc bảng ánh xạ `S01..S10` ↔ `MF-01..MF-10`) trong `06_VISUAL_STORYBOARD.md` khi hoàn thiện gói trước `HG-2`. | Tăng nhẹ độ dài bảng storyboard. | `Open` |
| `ERR-L03` | `long/en/05_SCRIPT.md` (`B07`) & `long/06_VISUAL_STORYBOARD.md` (`MF-10`) | Vai 3 / Vai 4 | **Minor** | Ở cảnh `POV` (`B07`), câu gợi ý mẫu giao cho giọng `Gemma (Jessica)` nhưng `MF-10` chưa ghi chú nhãn `"Sample reply"` rõ trên bong bóng thoại và chưa gắn `Ref:` phong cách cho nhân vật đồng nghiệp. | Người học có thể nhầm `Gemma` đang ngồi ở bàn làm việc thay vì hiểu đây là câu gợi ý mẫu cho góc nhìn `POV`. | Ghi rõ trong `MF-10` prompt/chú thích hiển thị nhãn `"Sample reply"` trên bong bóng gợi ý và gắn `Ref:` phong cách `ZUP-01` (`BP-20`). | Không làm tăng chi phí sinh ảnh. | `Open` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

- [ ] Không cần quay lui hệ thống (Đã sửa trực tiếp tại Tầng 5/6 và phúc kiểm đạt 100%).
- [x] **Hoàn thiện tại Tầng 6 (`QG-6` → `06b_AUDIO_DESIGN.md` & `02_SOURCE_DOSSIER.md`):** Cần đóng `ERR-L01` (khóa tệp `VA-04` `CC0` kèm URL/tác giả) trước khi tái thẩm định `QG-7` và trình Owner `HG-2`. Các mục `ERR-L02`, `ERR-L03` ở mức `Minor` có thể xử lý đồng thời.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã kiểm định trong ngữ cảnh độc lập ở `Idea Stage` (tách rõ `chờ giọng` / `chờ ảnh Owner` / `chờ dựng`); 5 vai dẫn đủ mã `B01..B07`, `MF-01..MF-10`, `F-01..F-05`, `I-01`, `U-01`, `VA-01..04` và kết quả `check_narration.py` / `craft_signals.py`.
- [x] `[QG7-CRIT-2]`: Kịch bản & storyboard khớp `01`, `03`, `04`, `CH-1..CH-6`, `AX-1..AX-7` (`0` lời dẫn Việt); `AA-22`, `AA-23` đạt (`AA-07` chờ ảnh Owner).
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
