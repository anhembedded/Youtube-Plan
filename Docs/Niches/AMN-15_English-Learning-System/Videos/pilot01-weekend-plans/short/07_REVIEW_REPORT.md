# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Short 9:16)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (đối chiếu `short/03_DIRECTOR_BLUEPRINT.md`, `Channel/README.md` `CH-1..CH-6`, `AX-1..AX-7`, `Series-28-Day-Evaluation.md`, `Zodiac-Universe_Character-Bible.md`, `Comic-Visual-Language-System_CVLS.md`).
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` — bộ ảnh `Master Frames MF-01..MF-04` chưa sinh (`chờ ảnh Owner`) và tệp giọng ElevenLabs chưa tạo (`chờ giọng`). Toàn bộ thông số phụ thuộc tệp giọng/khung hình thật được ghi `chờ giọng` / `chờ dựng`.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phản biện chạy trong subagent riêng biệt, độc lập về ngữ cảnh với phiên soạn thảo `01–06b` (độc lập về ngữ cảnh, **không** độc lập về model). Không chỉnh sửa bất kỳ tệp `01–06b` nào trong quá trình kiểm định.
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, short/03 v1.0 (HG-1), short/04 v1.0, short/05 v1.0, short/06 v1.0` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 REVISE

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`short/en/05_SCRIPT.md`, `37` câu) | `4 REVIEW` / `7 PASS` (đã giải trình) | `NR-1` & `NR-8` phát sinh do dấu `-` đầu dòng markdown (`- **Visual:**`, `- **Audio:**`, `- **Hội thoại...**`). `NR-2` (câu `<= 5` từ) do câu phản ứng ngắn (*"Huh?"*) và dòng nhãn — **JUSTIFIED**. `NR-5` (`3` câu `19–24` từ gồm cả nhãn/tag): lời thoại nói thực tế `11–14` từ, phù hợp `A2→B1` (`chờ giọng`). `Sentence lengths: 10 4 11 8 7 12 6 10 3 4 24 5 5 1 1 5 21 1 4 7 13 8 7 4 4 7 9 8 11 7 19 10 3 11 3 7 5` (`NR-11 PASS`). |
| `craft_signals.py` (`--format short --lang en`) | Exit `1`: `no shot rows in .../short` | `short/06_VISUAL_STORYBOARD.md` chỉ có bảng `3` beat (`BS01–BS03`), thiếu cột `VA-nn` / `T5` và định dạng shot chuẩn (ghi nhận `ERR-S03` mức `Minor`). |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | `chờ ảnh Owner` (`0` ảnh đã sinh) | Theo `[RULE-07-IDEA-LEVEL]`, bản Short tái sử dụng `MF-01..MF-04` từ `long/` (`chờ ảnh Owner`). |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
- **Đối chiếu `short/en/05_SCRIPT.md` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):**
  - `BS02` (*"Hey, something came up at work."*) gắn đúng `F-03`; `BS03` (*"Can we take a rain check on tonight? Tomorrow at ten?"*) gắn đúng `F-01` & `I-01` (*Cambridge Dictionary* `SRC-556`).
  - `0` lời dẫn tiếng Việt (`CH-2`), `0` lỗi thổi phồng độ chắc chắn hay `[RED-03]`.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
- **Cầu nối Packaging → Mở đầu (`AX-1`):** `BS01` (`0:00–0:06`) mở ngay bằng `Gemma` soi đồng hồ `17:55` + *PING* tin nhắn, khớp **Phương án B** (`Can We Take a Rain Check? (Real English)`), độc lập `100%` (`AX-6`).
- **Mâu thuẫn nội tại giữa `short/05b` và `long/en/05` (`ERR-S02` — Major):**
  - `short/en/05b_VOICE_PRODUCTION.md` dòng 7 ghi: `Trạng thái: 🟢 Pass (tái sử dụng trực tiếp audio cắt từ long/en SEQ-01)`.
  - Tuy nhiên, lời thoại trong `short/en/05_SCRIPT.md` **khác** với `long/en/05_SCRIPT.md`:
    - `long` `B01`: `"Ready for coffee and cake—"` vs `short` `BS01`: `"Ready for coffee—"` (cắt giữa cụm).
    - `long` `B02`: `"I'm so sorry—something came up at work right before I logged off."` vs `short` `BS02`: `"Hey, something came up at work."` (câu không tồn tại trong `long`).
    - `long` `B03`: `"How about tomorrow morning at ten? My treat."` vs `short` `BS03`: `"Tomorrow at ten?"` (câu không tồn tại trong `long`).
  - Do đó, không thể cắt audio trực tiếp từ `long/en` như `short/05b` khẳng định; phải tạo file ElevenLabs riêng cho Short (tốn thêm credit/giờ `C3`) hoặc chỉnh lời Short khớp hoàn toàn với `long/en`.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
- **Độ khớp `short/03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Giữ đúng tương phản `17:55` của `Gemma` × `Cap`, khoảng lặng `0.8s` trước câu *"Can we take a rain check on tonight?"* (`BS03`) và sticker lịch *Fri 6PM → Sat 10AM* (`SF-02`).
- **Tách nhịp Nghe–Nhìn (`LINT-COMIC-SPLIT-ATTENTION`):** `ImpactFrameLayer` trong `BS02` đặt trước lời thoại, không đè lên `CK-03` / `CK-04`.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
- **Kiểm tra tham chiếu Master Frame (`ERR-S02` phần hình ảnh):** Trong `short/06_VISUAL_STORYBOARD.md`, `BS02` (`0:06–0:14`) ghi nguồn là `MF-02` (`long/`) để làm `DiagonalSplitLayer` trên/dưới (`Gemma` hụt hẫng / `Cap` bên laptop lỗi). Tuy nhiên trong `long/06_VISUAL_STORYBOARD.md`, `MF-02` chỉ có một mình `Cap` bên laptop (cảnh `Gemma` hụt hẫng nằm ở `MF-03` hoặc ghép từ `MF-01` + `MF-02`). Tương tự, `BS03` dùng `MF-04` (cận cảnh bàn tay cầm điện thoại) nhưng kịch bản `BS03` yêu cầu thấy `Gemma` bật cười nhẹ nhõm.
- **Vùng an toàn `9:16` & Xem tắt tiếng:** `chờ ảnh Owner` & `chờ dựng` (kiểm tra vị trí `VectorSpeechBubbleLayer` và sticker lịch tránh vùng UI Shorts khi crop `9:16`).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
- **Pháp lý Âm thanh (`ERR-S01` — Major):** `short/06b_AUDIO_DESIGN.md` kế thừa `SFX-01`, `SFX-02`, `SFX-03`, `BGM-01` (`VA-04`) từ `long/06b_AUDIO_DESIGN.md`, hiện vẫn ở trạng thái `🔴 UNVERIFIED` / `⚪ Cần tải & ghi URL`. Điều kiện `QG-2` cấm qua `HG-2` khi chưa khóa tệp `CC0`.
- **Nguyên bản & Tỷ lệ người lớn (`C1`, `R-47`, `CH-5`):** `100%` tài nguyên tự dựng (`MF-01..MF-04`), `0` `T7`, `0` nội dung trẻ em.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-S01` | `short/06b_AUDIO_DESIGN.md` & `02_SOURCE_DOSSIER.md` (`VA-04`) | Vai 5 | **Major** | `SFX-01..03` và `BGM-01` (`VA-04`) chưa có URL/tác giả/giấy phép `CC0` xác thực (`🔴 UNVERIFIED`), vi phạm điều kiện mở của `QG-2` trước `HG-2`. | Chặn cổng `HG-2` và rủi ro bản quyền âm thanh khi xuất bản Shorts. | Khóa tệp `SFX-01..03` & `BGM-01` `CC0` trong `long/06b` và `02_SOURCE_DOSSIER.md` (`🟢 CLEARED`). | Kế thừa trực tiếp từ `ERR-L01`, không tốn thêm công riêng cho Short. | `Open` |
| `ERR-S02` | `short/en/05b_VOICE_PRODUCTION.md` (dòng 7), `short/en/05_SCRIPT.md` (`BS01–03`), `short/06_VISUAL_STORYBOARD.md` (`BS02–03`) | Vai 2 / Vai 4 | **Major** | (1) `short/05b` ghi *"tái sử dụng trực tiếp audio cắt từ `long/en` `SEQ-01`"*, nhưng lời thoại `BS01–03` khác `long/05` (`"Hey, something came up at work."`, `"Tomorrow at ten?"` không có trong `long`). (2) `short/06` `BS02` chỉ định `MF-02` (chỉ có `Cap`) cho khung tách đôi `Gemma / Cap` (đúng ra phải ghép `MF-01`+`MF-02` hoặc cắt từ `MF-03`), và `BS03` dùng `MF-04` (tay cầm điện thoại) nhưng thoại mô tả `Gemma` bật cười nhẹ nhõm. | Đến Tầng 8 không thể cắt audio từ `long/en` như kế hoạch, gây lệch tiến độ/chi phí ElevenLabs hoặc hụt khung hình `Gemma` ở `BS02–03`. | Chốt 1 trong 2 hướng: (a) Xác nhận sinh riêng audio Short trong `short/05b` (bỏ dòng tái sử dụng audio `long`), hoặc (b) sửa câu `short/05` khớp nguyên văn `long/05`; đồng thời sửa `short/06` `BS02` thành `MF-03` (hoặc `MF-01 + MF-02`) và `BS03` thành `MF-04` + `MF-01` (nụ cười `Gemma`). | Sinh riêng tốn thêm 1 lượt ElevenLabs ngắn (`~38` từ); hoặc sửa thoại giữ nguyên chi phí `0`. | `Open` |
| `ERR-S03` | `short/06_VISUAL_STORYBOARD.md` (toàn bảng) | Vai 4 | **Minor** | Bảng chỉ có `3` dòng beat (`BS01–03`), thiếu cột `VA-nn / T5` và mã shot `S01..Snn` nên `craft_signals.py` báo `no shot rows`. | Không chạy được kiểm tra tự động `craft_signals.py`. | Bổ sung cột `VA-nn / T5` và mã shot `S01..S03` khi cập nhật `ERR-S02`. | Tăng nhẹ độ dài bảng. | `Open` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

- [ ] Không cần quay lui hệ thống.
- [x] **Sửa tại Tầng 5/6 (`short/05b`, `short/06`, `short/06b` & `02`):** Đóng `ERR-S01` (đồng bộ từ `long/06b`) và `ERR-S02` (chốt rõ nguồn audio Short + sửa ánh xạ `MF-01..MF-04` trong `short/06`), sau đó tái kiểm `QG-7`.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã kiểm định trong ngữ cảnh độc lập ở `Idea Stage` (`chờ giọng` / `chờ ảnh Owner` / `chờ dựng`); 5 vai dẫn đủ mã `BS01..BS03`, `MF-01..MF-04`, `F-01`, `F-03`, `I-01`, `VA-01..04` và kết quả `check_narration.py`.
- [x] `[QG7-CRIT-2]`: Ý tưởng `0–3s` hook, tiến triển, và *No Vietnamese Narration* (`CH-2`) khớp `short/03` và `AX-1..AX-6`.
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Còn `2` lỗi `Major` đang mở (`ERR-S01`, `ERR-S02`).
- [ ] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` `T7`, `0` nội dung trẻ em (`R-47`), nhưng `VA-04` (`SFX/BGM`) còn `🔴 UNVERIFIED`.
- [x] `[QG7-CRIT-5]`: `LINT-COMIC-SPLIT-ATTENTION` đạt ở cấp thiết kế (`BS02`); vùng an toàn `9:16` `chờ dựng`.
- [x] `[QG7-CRIT-6]`: `N/A`.
- [x] `[QG7-CRIT-7]`: `N/A — Short`.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chưa trình Owner ký `HG-2` cho tới khi đóng `ERR-S01` và `ERR-S02`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** `🟡 REVISE`
- **Ngày ra quyết định:** 2026-12-03

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối). *(Chưa mở — chờ xử lý `ERR-S01`, `ERR-S02` và tái kiểm `QG-7`.)*
- **Ý kiến chỉ đạo của Owner:** —
- **Ngày duyệt:** —
- **Người duyệt:** Nathan Tran
