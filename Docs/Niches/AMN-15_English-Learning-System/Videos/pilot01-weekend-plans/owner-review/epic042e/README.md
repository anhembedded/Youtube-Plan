# Pilot 01 — Production Integration Spike

**Trạng thái:** Đã có preview để Owner kiểm nghe/xem; chưa nghiệm thu timeline, audio, publication hoặc tập Pilot hoàn chỉnh. Phạm vi: [EPIC-042E](../../../../../../../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md), `AC 1/2/4`, `D-214`, `AX-1..AX-7`.

## At a glance

- **Nguồn chỉ đạo:** Owner trong chat `2026-12-05`: “Art direction accepted. Minor-to-moderate presentation refinements required. Proceed with Pilot integration.” Đây là duyệt hướng mỹ thuật, chưa phải duyệt bản dựng hoặc phát hành.
- **Xem:** [Trang phát preview](index.html) · [so sánh ở chiều rộng 640 px](mobile-640.jpg) · [booklet](booklet/index.html) · [PDF 6 trang](booklet/booklet.pdf).
- **Giữ nguyên:** scrapbook, Gemma POV, café và tranh booklet đã duyệt. Hai bản sprite chỉ xử lý alpha tại [sprite-edges](sprite-edge-report.json); không gen artwork, thêm giọng hoặc mở rộng thư viện trình bày.
- **Còn chờ:** Owner nghe và kiểm điện thoại; End Screen trên đúng timeline Pilot trong YouTube Studio; bản đầy đủ thuộc `EPIC-042F`.

## 1. Video thực tế để kiểm

Số đo từ `ffprobe` và `ffmpeg ebur128`, nguồn máy đọc: [render-validation.json](render-validation.json). Cả ba là preview tích hợp `1920×1080`, `24 fps`, `H.264`, `AAC-LC 48 kHz`, `BT.709` limited; mỗi file nhỏ hơn `50 MiB` (`D-028`).

| Preview | Thời lượng / khung | Âm lượng / true peak | SHA256 đầu |
| :--- | :--- | :--- | :--- |
| [Your Turn](your-turn-pilot01.mp4) | `15.001 s` / `360` | `−14.6 LUFS` / `−1.5 dBTP` | `b59d30ee3d29` |
| [Passive Listening](passive-listening-pilot01.mp4) | `18.378 s` / `441` | `−14.8 LUFS` / `−1.5 dBTP` | `ed8dfab3255c` |
| [Notebook → Summary → End Screen](notebook-summary-endscreen-pilot01.mp4) | `41.583 s` / `998` | `−15.0 LUFS` / `−1.2 dBTP` | `0a8f803c6d3e` |

Chênh track hình/tiếng nhỏ hơn một khung hình. Your Turn dùng `T16` (Gemma mời), `7.0 s` chờ và `T17` (Cap đọc đáp mẫu cho người học). Câu đáp hiển thị hai dòng; dấu câu chia câu thay dấu gạch ngang trong bản thu, không đổi từ nói. Passive Listening dùng `T02` của Cap và `T03` của Gemma; [sentence-timing.json](sentence-timing.json) ghi các đoạn nguồn và người nói. Các điểm `2.38 / 3.89 / 5.62 s` nằm trong khoảng nghỉ đo bằng `silencedetect`, không suy ra từ số chữ. Nghe xác nhận từng từ/câu vẫn chờ Owner.

## 2. Đối chiếu review

| Mục | Kết quả đã dựng | Bằng chứng |
| :--- | :--- | :--- |
| `TPL-02` | Phrase lớn, chủ động hai dòng; meaning/calendar/margin note lớn hơn; nét nhấn cong. Nghĩa rain check: “Can we do this another time?” | [Note 02](plates/TPL-02_02.png), đủ năm note trong clip và mobile sheet |
| `TPL-05` | Giữ Question → Think & Speak → One natural reply; label và lời đáp chung một khối giấy không đuôi | [Đáp án](plates/TPL-05_one_natural_reply.png), clip có audio gốc |
| `TPL-06` | Giữ tranh; đủ năm target; tăng phrase/meaning, giảm khoảng cách thừa | [Summary](plates/TPL-06.png) |
| `TPL-08` | Giữ café màu, dùng bìa `BK-01`, “See you next time!”; CTA kết thúc ở `49%` chiều rộng | [End Screen](plates/TPL-08.png); placement Studio chưa kiểm |
| `PL-01` | Giữ scale/composition; co alpha mép sprite một pixel nguồn; chia câu, semantic highlight, label Cap/Gemma và strip không đuôi; metadata “Listen & Enjoy” | [Khung thoại](plates/PL-01_03.png), clip `18.378 s` |
| Booklet | Đóng gói nguyên tranh sáu trang, `contain` giữ đủ mép; PDF nhúng RGB lossless | [Booklet sheet](booklet-contact.jpg), [PDF render thật](pdf-contact.jpg) |

## 3. Dữ liệu, tài nguyên và kiểm chứng

[episode-learning.json](episode-learning.json) là bộ dữ liệu thử bằng năm learning target của Pilot, đã kiểm bằng schema chính thức; chưa thay master nội dung/timeline của `EPIC-042F`. [render-bindings.json](render-bindings.json) chỉ trỏ tới artwork có sẵn. [presentation-input.json](presentation-input.json) là bản ghép sinh ra cho renderer, thêm art bindings, xuống dòng và timing đo được; không phải một schema nội dung mới hay nguồn biên tập thứ hai.

Các nguồn nội dung: [kịch bản](../../long/en/05_SCRIPT.md), [timeline hiện có](../../long/en/timeline.json), [prototypes đã duyệt](../../../../Channel/visual-references/prototypes/). Booklet giữ nguyên chữ nhúng trong tranh đã duyệt; đồng bộ chi tiết bài tập/đáp án giữa master JSON, script và toàn bộ ba sản phẩm vẫn thuộc `EPIC-042F`. Không dùng gói này làm chứng nhận đã đồng bộ tập đầy đủ.

[asset-resolution.json](asset-resolution.json) ghi kích thước, mode, bytes và hash của `20` ảnh nguồn đã dùng. Upscale không tạo thêm chi tiết. PDF: `6` trang, mỗi trang `576×816 pt` từ PNG `1200×1700` ở `150 dpi`; `6/6` ảnh RGB giải nén khớp byte với PNG; `pdftoppm` mở và render đủ sáu trang, exit `0`. Đã sửa lỗi cũ số tham chiếu PDF lệch một object; test hồi quy kiểm page → image/content.

Kiểm code: unit/niche `8`, module/niche `6`; unit/project `38`, module/project `370` trước khi thêm test PDF; test PDF mới `1` và traceability `3` đạt. Production guard từ chối ảnh note hoặc sprite thiếu. Loader chấp nhận đường dẫn media chứa mã file, đồng thời vẫn chặn mã nội bộ trong caption công khai. Lượt đầy đủ: unit `517/517`, integration `124/124`; module có `2` lỗi fingerprint và regression có `15` lỗi golden, đều tái hiện trên `main` nguyên trạng `1ec159c0` (cùng tập lỗi golden, không sửa tolerance). CLI thật xuất `46` khung + `6` trang. [verification.json](verification.json) ghi lệnh và giới hạn. Kết quả lượt kiểm cuối ghi tại [task](../../../../../../../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md#6-verification).

Rà độc lập: agent ngữ cảnh riêng, cùng họ model, đã đọc diff, toàn bộ ba [Your Turn sheet](your-turn-pilot01-3fps.jpg), [PL sheet](passive-listening-pilot01-3fps.jpg), [Notebook sheet](notebook-summary-endscreen-pilot01-3fps.jpg) lấy `3 fps`, mobile sheet và sáu trang PDF. Verdict: `PASS` phạm vi engineering preview handoff; không còn lỗi chặn sau sửa loader/asset guard/cover/PDF.

## 4. Giới hạn và Human Gate

- [ ] Nghe trên điện thoại: đúng từ, đúng người nói, ngữ điệu, điểm chuyển câu của `T02`, độ rõ và mức âm lượng.
- [ ] Đọc đủ năm target, meaning, lịch và margin note trên điện thoại thật; ảnh `640 px` là kiểm thu nhỏ, chưa thay phép thử thiết bị.
- [ ] Kiểm viền sprite và chuyển trạng thái trong clip; không thêm animation để che lỗi.
- [ ] Kiểm End Screen trên đúng bản Pilot trong Studio: hai vùng native không che bìa/CTA; xem preview thực tế và lưu bằng chứng. Phiên này chỉ truy cập được dashboard, chưa xác định/kiểm bản Pilot mới và không upload hay sửa nội dung bên ngoài.
- [ ] Owner chốt nhận xét về clip; chỉ sau đó ghi nghiệm thu `AC 4`. Hướng mỹ thuật đã duyệt không thay chữ ký timeline/audio/publication.

Các hold `7 s` luyện nói, `2 s` sau mỗi phrase, `10 s` Summary và `12 s` End Screen là chủ ý của preview này. Probe tổng quát có profile Shorts nên dòng `TE-1` đòi `9:16` không áp dụng: task khóa `16:9`; `ffprobe` xác nhận đúng. Freeze/silence REVIEW cần đọc theo các hold trên; không có chuyển động phức tạp hay BGM trong spike. `segments.py check` không chạy vì đây là ghép plate thử, chưa phải project timeline mới. `video-doctor` còn `ENV-3` thiếu `raqm` trên máy Windows; chữ ở spike được render bằng Chrome, không dùng Pillow shaping để kết luận đạt final build.
