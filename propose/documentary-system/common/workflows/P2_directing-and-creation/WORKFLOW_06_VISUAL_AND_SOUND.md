# WORKFLOW-06 — Thiết kế Phân cảnh Thị giác & Âm thanh (Visual Storyboard & Audio Design)

- **Tầng:** Tầng 6 (Quy trình 2: Đạo diễn & Sáng tác)
- **Cổng chất lượng:** `QG-6` (Cổng Phân cảnh Hình & Âm; chuyển sang Tầng 7 thẩm tra phản biện 5 vai trước khi trình Owner duyệt tại 🔴 **HUMAN GATE 2**)
- **Sản phẩm bàn giao:**
  - `[format]/06_VISUAL_STORYBOARD.md` (Bảng phân cảnh khung hình 10 trường)
  - `[format]/06b_AUDIO_DESIGN.md` (Bản thiết kế âm thanh 4 lớp)
  - `[format]/storyboard/` (Thư mục chứa các khung hình phác thảo / mockup phân cảnh)
- **Mẫu hồ sơ:** [06_VISUAL_STORYBOARD.template.md](../../artifact-templates/06_VISUAL_STORYBOARD.template.md), [06b_AUDIO_DESIGN.template.md](../../artifact-templates/06b_AUDIO_DESIGN.template.md)
- **Tài liệu phương pháp liên quan:** [GUIDE_VISUAL_STORYTELLING.md](../../guides/GUIDE_VISUAL_STORYTELLING.md)

---

## 1. Role (Vai trò Sở hữu)
- **Đạo diễn Hình ảnh (Cinematographer / Visual Director) & Chuyên viên Thiết kế Âm thanh (Sound Designer).**
- Chịu trách nhiệm kiến tạo toàn bộ ngôn ngữ thị giác và không gian âm thanh bao quanh kịch bản lời dẫn, biến kịch bản văn học thành một tác phẩm nghe-nhìn đa tầng nghĩa.

---

## 2. Objective (Mục tiêu Cốt lõi)
- Chuyển hóa kịch bản thoại từ Tầng 5 thành một bảng phân cảnh thị giác chi tiết đến từng giây và một kế hoạch âm thanh điện ảnh chuẩn mực.
- Tuyệt đối loại bỏ lỗi "hình ảnh minh họa hời hợt cho câu chữ"; hình ảnh và âm thanh phải có đời sống độc lập, bổ trợ tầng nghĩa sâu sắc hơn lời nói.
- Chuyển giao sản phẩm sang Tầng 7 để Hội đồng Phản biện 5 vai thẩm định độc lập (`QG-7`), trước khi trình nộp trọn gói tiền kỳ để Owner trực tiếp phê duyệt tại **Cổng cứng 2 (Human Gate 2)** nhằm bảo vệ thời gian của Owner.

---

## 3. Inputs (Đầu vào Bắt buộc)
1. `[format]/[lang]/05_SCRIPT.md` (Đã đạt cổng `QG-5`): Kịch bản chi tiết qua 3 lượt viết.
2. `[format]/03_DIRECTOR_BLUEPRINT.md` (Đã được Owner duyệt): Ngữ pháp thị giác, bảng màu, ngữ pháp âm thanh và khoảng lặng.
3. `[format]/04_STORY_ARCHITECTURE.md`: Cấu trúc Beat Sheet và thời lượng.
4. `02_SOURCE_DOSSIER.md` (Đã đạt `QG-2`): Danh mục tư liệu gốc trong `evidence/` và kiểm tra bản quyền.

---

## 4. Non-negotiable rules (Nguyên tắc Bất biến)
1. **Không bóp cổ đạo diễn (Asset có sẵn hoặc Asset Spec mới):** Đạo diễn hoàn toàn tự do kiến tạo tầm nhìn nghệ thuật đỉnh cao. Trường tư liệu nguồn cho phép ghi `[Asset có sẵn: <path>]` hoặc `[Asset Spec mới: <mô tả chi tiết yêu cầu đồ họa/render/quay/tạo mới>]` để khâu sản xuất kỹ thuật giải quyết sau. Tuyệt đối không để hạn chế kỹ thuật hay kho tư liệu hiện tại bóp nghẹt ý tưởng nghệ thuật.
2. **Hình ảnh không đơn thuần là minh họa:** Tuyệt đối cấm lỗi tư duy "lời đọc nhắc đến xe tăng thì chỉ chiếu hình xe tăng đứng yên"; hình ảnh phải có góc máy, chuyển động, ẩn dụ thị giác hoặc đặt trong bối cảnh rộng lớn hơn để khơi gợi suy ngẫm.
3. **Không để hình ảnh "chết" quá 4 giây:** Mọi cảnh quay giữ hình quá 3-4 giây bắt buộc phải có chuyển động máy (Pan, Tilt, Push-in chậm) hoặc biến chuyển ánh sáng để duy trì năng lượng thị giác.
4. **Quy trình qua cổng nghiêm ngặt (QG-7 trước, HG-2 sau):** Sau khi hoàn thành Storyboard và Thiết kế âm thanh, sản phẩm phải qua Hội đồng Phản biện 5 vai tại Tầng 7 (`QG-7`) xử lý triệt để khuyết tật trước khi Owner ký duyệt Cổng cứng 2 (`HG-2`). Cấm thu giọng chính thức hoặc dựng bản hoàn chỉnh khi chưa có phê duyệt `HG-2`.
5. **Tuân thủ quy chuẩn âm thanh nền tảng:** Mọi thiết kế âm thanh phải tuân thủ chuẩn mastering **-14 LUFS (±1.0 LUFS)** và đỉnh True Peak $\le$ -1.0 dBFS để đảm bảo trải nghiệm hoàn hảo trên loa điện thoại; khoảng lặng phải giữ lớp Room Tone (-36 dB) tránh hiện tượng "chết âm thanh" (Dead Air).

---

## 5. Tasks / Steps (Các Bước Thực hiện)

### Bước 1: Xây dựng Bảng Phân cảnh Thị giác 10 Trường (`06_VISUAL_STORYBOARD.md`)
Bẻ kịch bản thành từng Shot (mỗi shot từ 2 đến 6 giây). Mỗi cảnh quay phải ghi nhận đầy đủ 10 trường thông tin:
1. `Mã Shot (Shot #)`: Định danh tuần tự (`S01`, `S02`...).
2. `Khớp Beat / Kịch bản`: Trỏ về Beat tương ứng trong Beat Sheet (`B01`, `B02`...).
3. `Thời lượng (Duration)`: Mốc giây chính xác (ví dụ: `0:00 - 0:06`).
4. `Cỡ cảnh & Cú máy (Framing)`: Extreme Close-Up (ECU), Close-Up (CU), Medium Shot (MS), Wide Shot (WS), Top-down...
5. `Mô tả Hình ảnh (Visual Description)`: Chi tiết bối cảnh, hành động hoặc chủ thể trong khung hình.
6. `Ẩn dụ Thị giác (Visual Metaphor)`: Ý niệm trừu tượng hoặc cảm xúc mà khung hình truyền tải.
7. `Chuyển động (Camera Motion)`: Slow Push-in, Subtle Pan, Track theo chi tiết, Zoom out hé lộ bối cảnh...
8. `Tệp tư liệu nguồn (Source Asset)`: Đường dẫn tệp ảnh/video tư liệu có sẵn (`[Asset có sẵn: assets/images/...]`) hoặc mô tả yêu cầu sản xuất mới (`[Asset Spec mới: ...]`).
9. `Không khí Ánh sáng / Màu sắc (Atmosphere)`: Ánh sáng hắt nghiêng, tương phản cao, gam màu lạnh/ấm...
10. `Chuyển cảnh & Safe Zone 9:16 (Transition & Safe Zone)`: Cut trực diện, Cross dissolve nhẹ, Fade to black... và ghi chú vùng an toàn khi hiển thị dạng 9:16.

### Bước 2: Tạo Khung hình Phác thảo / Mockup (`storyboard/`)
- Đối với các phân cảnh cao trào, phức tạp hoặc có bố cục đồ họa đặc thù: tạo khung hình mẫu/mockup lưu vào thư mục `storyboard/` để người thẩm định và Owner dễ dàng hình dung trước khi dựng.

### Bước 3: Thiết kế Không gian Âm thanh 4 Lớp (`06b_AUDIO_DESIGN.md`)
Thiết kế chi tiết 4 lớp âm thanh đồng hành cùng hình ảnh:
- **Lớp 1: Giọng đọc (Voiceover - VO):** Kênh âm thanh chủ đạo, xử lý Sidechain Ducking.
- **Lớp 2: Nhạc nền (BGM):** Lựa chọn bài nhạc chuẩn từ kho kênh, xác định điểm vào/ra, điểm chuyển bài (Music Transition) và mức giảm âm khi có lời (-18 dB đến -24 dB).
- **Lớp 3: Âm thanh Môi trường (Ambience / Room Tone):** Tiếng gió rít, tiếng mưa rơi, tiếng drone điện tử âm u giữ độ sâu không gian; duy trì mức -36 dB tại các khoảng lặng để tránh Dead Air.
- **Lớp 4: Hiệu ứng Âm thanh (SFX):** Tiếng gõ bàn phím, tiếng cọt kẹt cánh cửa, tiếng nổ xa xăm, tiếng kim loại va chạm... tại các điểm nhấn kịch tính.
- **Lập bản đồ khoảng lặng (Silence Timing):** Xác định chính xác các điểm tắt hết nhạc nền để tạo sự chú ý cực độ trước câu chốt quan trọng (dưới 3 giây).

### Bước 4: Kiểm tra Cổng QG-6 và Chuyển giao
- Hoàn thiện bộ đôi tài liệu `06` và `06b`.
- Đảm bảo đạt toàn bộ tiêu chí `QG-6`.
- Chuyển giao hồ sơ sang Tầng 7 để Hội đồng 5 vai tiến hành thẩm tra độc lập (`WORKFLOW_07`).
- Sau khi `QG-7` đạt PASS, trình nộp trọn gói cho Owner phê duyệt **🔴 HUMAN GATE 2 (HG-2)** trên `TRACKING.md`.

---

## 6. Output format (Định dạng Sản phẩm Bàn giao)
Sản phẩm được lưu tại thư mục định dạng tương ứng:
- `long/06_VISUAL_STORYBOARD.md` và `long/06b_AUDIO_DESIGN.md`
- `short/06_VISUAL_STORYBOARD.md` và `short/06b_AUDIO_DESIGN.md`
- Thư mục hình ảnh mẫu: `[format]/storyboard/`
Tuân thủ đầy đủ cấu trúc mẫu tại [06_VISUAL_STORYBOARD.template.md](../../artifact-templates/06_VISUAL_STORYBOARD.template.md) và [06b_AUDIO_DESIGN.template.md](../../artifact-templates/06b_AUDIO_DESIGN.template.md).

---

## 7. Acceptance criteria (Tiêu chí Nghiệm thu Cổng QG-6)
- [ ] Bảng phân cảnh ghi đủ 10 trường thông tin cho 100% các shot, không có shot nào mô tả hời hợt.
- [ ] Mọi hình ảnh tư liệu đều xác định rõ là `[Asset có sẵn: path]` hoặc `[Asset Spec mới: spec]` (nguyên tắc không bóp cổ đạo diễn).
- [ ] Thiết kế âm thanh có đủ 4 lớp (VO, BGM, Ambience/Room Tone, SFX) và tuân thủ chuẩn âm lượng mastering -14 LUFS.
- [ ] Các khoảng lặng được định thời gian chính xác, duy trì Room Tone (-36 dB) tránh Dead Air.
- [ ] Đạt chuẩn `QG-6` sẵn sàng chuyển sang thẩm tra phản biện 5 vai tại Tầng 7 (`QG-7`), tiến tới trình Owner duyệt 🔴 **HG-2**.

---

## 8. Self-critique / Pre-gate checklist (Tự kiểm tra Trước cổng)
1. *Nếu tắt tiếng và chỉ nhìn chuỗi hình ảnh, người xem có hiểu được mạch chuyển động câu chuyện không?*
2. *Có shot nào bị lỗi "hình ảnh minh họa câu chữ" một cách nhàm chán không?*
3. *Nhạc nền có lấn át dải tần của giọng đọc không?*
4. *Các hình ảnh đề xuất có dính cờ đỏ bản quyền (`Tier C`) chưa được kiểm duyệt không?*
5. *Các shot cần đồ họa mới đã có mô tả Spec rõ ràng chưa?*

---

## 9. Handoff / Next layer & Backtrack
- **Chuyển giao thuận (Forward):** Khi đạt Cổng `QG-6`, bàn giao sang Hội đồng Phản biện để tiến hành **Tầng 7 — Báo cáo Phản biện Độc lập 5 Vai (`WORKFLOW_07`)**. Khi `QG-7` đạt PASS, gói tiền kỳ sẽ được trình Owner ký duyệt **🔴 HUMAN GATE 2 (HG-2)** trước khi sản xuất kỹ thuật.
- **Cơ chế quay lui (Backtrack):**
  - Nếu phát hiện kịch bản thoại quá dài hoặc không khớp với nhịp hình ảnh $\rightarrow$ Quay lui về **Tầng 5 (`QG-5`)** để nén lại câu chữ (Pass C).
  - Nếu thiếu tư liệu hình ảnh chất lượng cao và không khả thi tạo mới $\rightarrow$ Đạo diễn phối hợp cùng khâu biên tập để điều chỉnh góc tiếp cận mà không tự ý hạ thấp tầm nhìn nghệ thuật.
