# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Short 9:16)

> [Quy tắc biên tập AMN-15](../../../rules/01_EDITORIAL_RULES.md) · Lượt phản biện tiếp theo áp tiêu chí QG-7 của D-219. Ghi timecode hoặc cue cho nhịp, giọng nhân vật và khả năng suy nghĩa trên đúng bản được kiểm.

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 (`~28s`)
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (đối chiếu `short/03_DIRECTOR_BLUEPRINT.md`, `short/04_STORY_ARCHITECTURE.md`, `Channel/README.md` `CH-1..CH-6`, `AX-1..AX-7`, `Series-28-Day-Evaluation.md`, `Zodiac-Universe_Character-Bible.md`, `Comic-Visual-Language-System_CVLS.md`).
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` — bộ ảnh `Master Frames MF-01..MF-03` từ `long/` chưa sinh (`chờ ảnh Owner`) và tệp giọng ElevenLabs chưa tạo (`chờ giọng`). Toàn bộ thông số phụ thuộc tệp giọng/khung hình thật được ghi `chờ giọng` / `chờ ảnh Owner` / `chờ dựng`.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phản biện chạy trong subagent riêng biệt, độc lập về ngữ cảnh với phiên soạn thảo `01–06b` (độc lập về ngữ cảnh, **không** độc lập về model). Không chỉnh sửa bất kỳ tệp `01–06b` nào trong quá trình kiểm định.
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, short/03 v1.0 (HG-1), short/04 v1.0, short/05 v1.0, short/05b (fixed), short/06 (fixed), short/06b v1.0` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-7` (tái kiểm định sau khi sửa `short/05b` & `short/06`, trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 REVISE *(đã đóng `ERR-S02`, `ERR-S03`; còn duy nhất `ERR-S01` mức `Major` kế thừa `VA-04` chưa khóa tệp `CC0`)*

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`short/en/05_SCRIPT.md`, `37` câu) | `4 REVIEW` / `7 PASS` (đã giải trình) | `NR-1` (`-…` x3) & `NR-8` (`- visual` x3, `- audio` x3, `- hội` x3) phát sinh do dấu `-` đầu dòng markdown — **JUSTIFIED**. `NR-2` (câu `<= 5` từ) do nhãn dòng và câu phản ứng ngắn (*"Huh?"*) — **JUSTIFIED**. `NR-5` (`3` câu `19–24` từ: câu `11`, `17`, `31`) tính cả nhãn người nói và `[tag]`; lời thoại nói thực tế dài `11–13` từ, phù hợp `A2→B1` (`chờ giọng`). `NR-11` đạt `PASS`. |
| `strip_voice_tags.py --check` (`short/en/05_SCRIPT.md`) | `removed 0 tag(s)` (exit `0`) | Đúng chuẩn `[tag cảm xúc]` ElevenLabs. |
| `craft_signals.py` (`--format short --lang en`) | Exit `1`: `no shot rows in .../short` | `short/06_VISUAL_STORYBOARD.md` đã bổ sung cột `Shot ID` (`S01..S03`), `Beat & Window`, và `Nguồn (VA / T5)`; script `craft_signals.py` báo `no shot rows` do cú pháp backtick/tiêu đề cột. Đã kiểm thủ công `M-1..M-6`. |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | `chờ ảnh Owner` (`0` ảnh đã sinh) | Theo `[RULE-07-IDEA-LEVEL]`, bản Short tái sử dụng `MF-01..MF-03` từ `long/` (`chờ ảnh Owner`). |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
- **Đối chiếu `short/en/05_SCRIPT.md` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):**
  - `BS02` (*"Hey, something came up at work."*) gắn đúng `F-03`; `BS03` (*"Can we take a rain check on tonight? Tomorrow at ten?"*) gắn đúng `F-01` & `I-01` (*Cambridge Dictionary* `SRC-556`).
  - `0` lời dẫn tiếng Việt (`CH-2`), `0` lỗi thổi phồng độ chắc chắn hay `[RED-03]`.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
- **Cầu nối Packaging → Mở đầu (`AX-1`):** `BS01` (`0:00–0:06`) mở ngay bằng `Gemma` soi đồng hồ `17:55` + *PING* tin nhắn, khớp **Phương án B** (`Can We Take a Rain Check? (Real English)`), độc lập `100%` (`AX-6`).
- **Xác minh `ERR-S02` phần giọng đọc (`🟢 Đã sửa`):** `short/en/05b_VOICE_PRODUCTION.md` đã bỏ hoàn toàn dòng khẳng định *"tái sử dụng trực tiếp audio cắt từ `long/en` `SEQ-01`"*, chuyển sang **`gen riêng 3 lượt thoại cô đọng cho Short 9:16`**, khớp **100% nguyên văn** với `short/en/05_SCRIPT.md` (`AA-22 PASS`). *(Lưu ý đồng bộ nhỏ: dòng 19 trong `short/en/05_SCRIPT.md` vẫn còn ghi chú cũ Pass A–C `"tái sử dụng trực tiếp audio/Master Frame từ long/en"`, mức `Minor` không chặn `QG-7`.)*

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
- **Độ khớp `short/03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Giữ đúng tương phản `17:55` của `Gemma` × `Cap`, khoảng lặng `0.8s` (`0:13.2–0:14.0` trong `short/06b`) trước câu *"Can we take a rain check on tonight?"* (`BS03`) và sticker lịch *Fri 6PM → Sat 10AM* (`SF-02`).
- **Tách nhịp Nghe–Nhìn (`LINT-COMIC-SPLIT-ATTENTION`):** `ImpactFrameLayer` trong `S02` (`BS02`) đặt trước lời thoại, không đè lên `CK-03` / `CK-04`.
- **Kiểm tra Thủ công (`M-1..M-6`):** `S01` hiểu ngay không cần tiếng (`Gemma` cầm túi + đồng hồ `17:55`); `S02` tách trên/dưới `Gemma` hụt hẫng / `Cap` bên laptop; `S03` giữ `0.8s` nhịp chờ trước lịch hẹn mới và nụ cười nhẹ nhõm của `Gemma`.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
- **Xác minh `ERR-S02` phần hình ảnh & `ERR-S03` (`🟢 Đã sửa`):**
  - `short/06_VISUAL_STORYBOARD.md` đã bổ sung cột `Shot ID` (`S01..S03`), `Beat & Window` (`0:00–0:28`), và cột `Nguồn (VA / T5)`.
  - Ánh xạ *Master Frame* đã sửa khớp chính xác `long/06_VISUAL_STORYBOARD.md v2.0`: `S01` dùng `MF-01` (`Gemma` + `17:55`), `S02` dùng `MF-02 + MF-03` cho `DiagonalSplitLayer` (`Gemma` hụt hẫng / `Cap` bên laptop báo lỗi), và `S03` dùng `MF-03` (`DeadpanHoldLayer` `0.8s` + overlay lịch + `Gemma` cười nhẹ nhõm).
- **Vùng an toàn `9:16` & Xem tắt tiếng:** `chờ ảnh Owner` & `chờ dựng` (kiểm tra vị trí `VectorSpeechBubbleLayer` và sticker lịch tránh vùng UI Shorts khi crop `9:16`).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
- **Pháp lý Âm thanh (`ERR-S01` — Major vẫn mở):** `short/06b_AUDIO_DESIGN.md` kế thừa `SFX-01`, `SFX-02`, `SFX-03`, `BGM-01` (`VA-04`) từ `long/06b_AUDIO_DESIGN.md`, hiện vẫn ở trạng thái `🔴 UNVERIFIED` / `⚪ Cần tải & ghi URL`. Điều kiện `QG-2` cấm qua `HG-2` khi chưa khóa tệp `CC0`.
- **Nguyên bản & Tỷ lệ người lớn (`C1`, `R-47`, `CH-5`):** `100%` tài nguyên tự dựng (`MF-01..MF-03`), `0` `T7`, `0` nội dung trẻ em.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-S01` | `short/06b_AUDIO_DESIGN.md` & `02_SOURCE_DOSSIER.md` (`VA-04`) | Vai 5 | **Major** | `SFX-01..03` và `BGM-01` (`VA-04`) kế thừa từ `long/06b` vẫn chưa có URL/tác giả/giấy phép `CC0` xác thực (`🔴 UNVERIFIED`), vi phạm điều kiện mở của `QG-2` trước `HG-2`. | Chặn cổng `HG-2` và rủi ro bản quyền âm thanh khi xuất bản Shorts. | Khóa tệp `SFX-01..03` & `BGM-01` `CC0` trong `long/06b` và `02_SOURCE_DOSSIER.md` (`🟢 CLEARED`). | Kế thừa trực tiếp từ `ERR-L01`, không tốn thêm công riêng cho Short. | `Open` |
| `ERR-S02` | `short/en/05b_VOICE_PRODUCTION.md` & `short/06_VISUAL_STORYBOARD.md` (`S01..S03`) | Vai 2 / Vai 4 | **Major** | `short/05b` đã chốt gen riêng `3` lượt thoại khớp `100%` `short/05`; `short/06` đã sửa ánh xạ `S02` thành `MF-02 + MF-03` và `S03` thành `MF-03` khớp `long/06 v2.0`. *(Ghi chú nhỏ: dòng 19 `short/05` còn chữ cũ "tái sử dụng audio", mức `Minor` không chặn.)* | Không còn lệch thoại hoặc thiếu khung hình `Gemma` ở `BS02–03`. | Không cần sửa thêm trước `HG-2` (có thể dọn chữ dòng 19 `short/05` khi tiện). | Tốn thêm `1` lượt gen ElevenLabs ngắn (`~38` từ). | `🟢 Đã sửa` |
| `ERR-S03` | `short/06_VISUAL_STORYBOARD.md` (toàn bảng) | Vai 4 | **Minor** | Đã bổ sung cột `Shot ID` (`S01..S03`), `Beat & Window`, và `Nguồn (VA / T5)`. *(Ghi chú nhỏ: `craft_signals.py` vẫn báo `no shot rows` do cú pháp backtick; đã kiểm thủ công `M-1..M-6`.)* | Đã khắc phục thiếu mã shot và nhãn `VA-02 / T5`. | Không cần sửa thêm. | Không. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

- [ ] Không cần quay lui hệ thống.
- [x] **Hoàn thiện tại Tầng 6 (`long/06b_AUDIO_DESIGN.md` & `02_SOURCE_DOSSIER.md`):** Đã đóng `ERR-S02` và `ERR-S03`. Chỉ còn duy nhất **`ERR-S01`** (đồng bộ từ `ERR-L01`: khóa tệp `VA-04` `CC0`) trước khi chuyển `QG-7` sang `🟢 PASS` và trình Owner `HG-2`.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã kiểm định trong ngữ cảnh độc lập ở `Idea Stage` (`chờ giọng` / `chờ ảnh Owner` / `chờ dựng`); 5 vai dẫn đủ mã `BS01..BS03`, `S01..S03`, `MF-01..MF-03`, `F-01`, `F-03`, `I-01`, `VA-01..04` và kết quả `check_narration.py` / `strip_voice_tags.py`.
- [x] `[QG7-CRIT-2]`: Ý tưởng `0–3s` hook, tiến triển, và *No Vietnamese Narration* (`CH-2`) khớp `short/03`, `short/04`, `AX-1..AX-6`; `short/05b` khớp `100%` `short/05`.
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Còn `1` lỗi `Major` đang mở (`ERR-S01`: `VA-04` chưa khóa file `CC0`).
- [ ] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` `T7`, `0` nội dung trẻ em (`R-47`), nhưng `VA-04` (`SFX/BGM`) còn `🔴 UNVERIFIED`.
- [x] `[QG7-CRIT-5]`: `LINT-COMIC-SPLIT-ATTENTION` đạt ở cấp thiết kế (`S02`); vùng an toàn `9:16` `chờ dựng`.
- [x] `[QG7-CRIT-6]`: `N/A`.
- [x] `[QG7-CRIT-7]`: `N/A — Short`.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chưa trình Owner ký `HG-2` cho tới khi đóng `ERR-S01`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** `🟡 REVISE`
- **Ngày ra quyết định:** 2026-12-03

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối). *(Chưa mở — chờ xử lý `ERR-S01` và tái kiểm `QG-7`.)*
- **Ý kiến chỉ đạo của Owner:** —
- **Ngày duyệt:** —
- **Người duyệt:** Nathan Tran
