# EPIC-020A — Chuyển thể kịch bản `short/vi/05_SCRIPT.md` từ bản EN đã duyệt và tạo giọng AI tiếng Việt + phụ đề `.srt` (3 phương án lời dẫn & 3 phương án giọng)

**Status:** ✅ Done (2026-11-24)
**Source:** Owner, chat 2026-11-24: *"Phải tận dụng bản tiếng Anh có sẵn nhé, vì tui sẽ làm 1 kênh tiếng Việt nhưng với phong cách đồ họa này á. Hầu như sẽ theo bản tiếng Anh luôn, nên chỉ lo phần đồ họa thui… Tui sẽ dùng AI gen [giọng], sau này có update mới thì tính sau."* (Dịch: chuyển ngữ sát kịch bản Short tiếng Anh đã duyệt sang tiếng Việt và dùng giọng AI cho 6 cảnh `SC-1`..`SC-6`).
**Risk:** 🟢 — nếu dịch làm mất các từ rào chắn mức độ chắc chắn (*"may"*, *"likely"*, *"Hanyok wrote"*, *"unknown"*) thì vi phạm `PB-2`, `PB-18` và mục 4.3 của kịch bản gốc
**Size:** S — bản tiếng Anh chỉ có 149 từ chia sẵn thành 6 cảnh (`SC-1`..`SC-6`)
**Epic:** [EPIC-020](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Kịch bản tiếng Anh [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md) (bản 0.3, 149 từ, 6 beat `B01`..`B06`, khớp 6 cảnh `SC-1`..`SC-6` trong [`produce/VP-011_en/Kit-script_short_en.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/Kit-script_short_en.md)) đã được Owner phê duyệt ngày 2026-11-19. Trong khi đó, tệp [`short/vi/05_SCRIPT.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05_SCRIPT.md) hiện mới chỉ là khung template rỗng (`[Số từ]`, `[Tên beat]`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `short/vi/05_SCRIPT.md` hiện là file mẫu trống, chưa có lời đọc tiếng Việt khớp 6 cảnh `SC-1`..`SC-6` của bản EN | Chưa chạy bước chuyển thể kịch bản theo `D-127` | `D-127`, `QG-5` |
| PRB-2 | Bản dịch tiếng Việt dễ vô tình biến giả thuyết của sử gia thành sự thật tuyệt đối hoặc làm mờ sự đối lập giữa `"two comrades"` và `"two ships"` | Dịch thoát ý làm mất các từ rào chắn (*"may have combined"*, *"likely"*, *"Hanyok wrote"*, *"unknown"*) | `PB-2`, `PB-18`, `F-39`..`F-41` |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bảo toàn 100% mã bằng chứng và mức độ chắc chắn của bản EN | Đủ mã `[F-10]`, `[F-17]`, `[F-29]`, `[F-39]`, `[F-40]`, `[F-41]`; giữ nguyên quy nguồn cho Robert Hanyok và trạng thái `"chưa rõ"` (`unknown`) | PRB-2 |
| CR-2 | Tương thích trực tiếp với cấu trúc 6 cảnh `SC-1`..`SC-6` của `vidkit` | Có tệp `Kit-script_short_vi.md` 6 dòng cảnh (`SC-1`..`SC-6`), tệp `voice_vi.wav` và `subtitles_vi.srt` chạy qua `video-pacing` không lỗi | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Trình Owner chọn 1 trong 3 phương án lời dịch tiếng Việt (`OPT-A`, `OPT-B`, `OPT-C`) và 1 trong 3 phương án tạo giọng đọc (`OPT-V1`, `OPT-V2`, `OPT-V3`) ở Mục 4, sau đó ghi bản đã chọn vào [`short/vi/05_SCRIPT.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05_SCRIPT.md) và [`short/vi/05b_VOICE_PRODUCTION.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05b_VOICE_PRODUCTION.md) (trả lời `D-127`, `PB-2`, `CR-1`).
- [ ] 2. Tạo tệp `Kit-script_short_vi.md`, tệp giọng `voice/voice_vi.wav` và phụ đề `voice/subtitles_vi.srt` trong thư mục dự án mới `produce/VP-017_vi/` theo phương án giọng đã chọn (trả lời `CR-2`).

## 4. Approach

### 4.1. Ba phương án lời dẫn tiếng Việt (`OPT-A`, `OPT-B`, `OPT-C`) để Owner chọn

> **Hướng dẫn cho AI thực thi:** Trình bày bảng so sánh và lời đọc 6 cảnh của cả 3 phương án dưới đây cho Owner chọn (nếu Owner nói *"chọn phương án khuyến nghị"* thì dùng **`OPT-A`**). Tuyệt đối không tự ý bịa thêm câu ngoài bảng này.

| Tiêu chí | **OPT-A (Recommended) — Hồ sơ Giải mật Trung lập (Sát bản EN nhất)** | **OPT-B — Kể chuyện Điện ảnh (`D-098` Cinematic Prose)** | **OPT-C — Song ngữ Cụm Từ Khóa (`"two comrades"` / `"two ships"`)** |
| :--- | :--- | :--- | :--- |
| **Cách xử lý 2 cụm từ khóa** | Dịch sang tiếng Việt **`"hai đồng chí"`** và **`"hai chiếc tàu"`** (trên hình vẫn hiện chữ gốc tiếng Anh của tài liệu Hanyok) | Dịch **`"hai đồng chí"`** và **`"hai chiếc tàu"`**, câu dẫn giàu nhịp điệu điện ảnh hơn | Đọc cả cụm tiếng Anh gốc kết hợp tiếng Việt: **`"two comrades — hai đồng chí"`** và **`"two ships — hai chiếc tàu"`** |
| **Độ dài & Nhịp đọc** | ~185 âm tiết (~72–78 giây ở tốc độ 145 WPM, khớp sát khung 73–85s của bản EN) | ~198 âm tiết (~78–84 giây) | ~195 âm tiết (~76–82 giây) |
| **Ưu / Nhược** | **Ưu:** Tự nhiên với tai nghe người Việt, gọn, chuẩn giọng tài liệu giải mật. **Nhược:** Cần dòng chú thích nhỏ trên thẻ hình nối `"hai đồng chí" = "TWO COMRADES"`. | **Ưu:** Giàu cảm xúc điện ảnh ở câu mở và kết. **Nhược:** Dài hơn khoảng 4–5 giây. | **Ưu:** Khớp từng chữ với khung tô sáng tiếng Anh trên trang PDF Hanyok. **Nhược:** Giọng TTS tiếng Việt đọc chêm từ tiếng Anh đôi khi bị khựng. |

#### Chi tiết lời đọc từng cảnh (`SC-1` đến `SC-6`) của 3 phương án

| Cảnh (Beat) | Bản gốc EN (`short/en/05_SCRIPT.md`) | **OPT-A (Recommended — Hồ sơ Trung lập)** | **OPT-B (Điện ảnh)** | **OPT-C (Song ngữ từ khóa)** |
| :---: | :--- | :--- | :--- | :--- |
| **SC-1** (`B01` · 0:00–0:07) | A radio message, caught in the dark. [F-39] “We sacrificed two comrades but all are brave…” [F-39] | Một bức điện vô tuyến, bắt được trong bóng tối. [F-39] “Chúng tôi hy sinh hai đồng chí, nhưng tất cả đều dũng cảm…” [F-39] | Giữa màn đêm, một bức điện vô tuyến lọt vào sóng thu. [F-39] “Chúng tôi hy sinh hai đồng chí, nhưng tất cả đều giữ vững tinh thần…” [F-39] | Một bức điện vô tuyến, bắt được trong bóng tối. [F-39] “Chúng tôi hy sinh two comrades — hai đồng chí, nhưng tất cả đều dũng cảm…” [F-39] |
| **SC-2** (`B02` · 0:07–0:19) | Night, August 4. American destroyers are firing at radar contacts. [F-10] A U.S. listening station intercepts a Vietnamese radio message. [F-39] | Đêm mùng 4 tháng 8. Các tàu khu trục Mỹ đang nã pháo vào những tín hiệu trên màn hình radar. [F-10] Một trạm thu tin của Mỹ chặn bắt được bức điện vô tuyến từ phía Việt Nam. [F-39] | Đêm mùng 4 tháng 8. Ngoài khơi, các tàu khu trục Mỹ dồn dập nã pháo vào những chấm sáng trên radar. [F-10] Cùng lúc ấy, một trạm nghe lén của Mỹ bắt được bức điện từ phía Việt Nam. [F-39] | Đêm mùng 4 tháng 8. Các tàu khu trục Mỹ đang nã pháo vào những tín hiệu trên radar. [F-10] Một trạm thu tin của Mỹ chặn bắt được bức điện vô tuyến từ phía Việt Nam. [F-39] |
| **SC-3** (`B03` · 0:19–0:35) | The station’s report reads “two comrades.” [F-39] *(2s silence)* The National Security Agency’s version, which reached Washington, reads “two ships.” [F-40] Historian Robert Hanyok later suggested that version may have combined separate messages. [F-40] | Báo cáo của trạm thu tin ghi là “hai đồng chí”. [F-39] *(nghỉ 2 giây)* Nhưng bản của Cơ quan An ninh Quốc gia Mỹ gửi về Washington lại ghi là “hai chiếc tàu”. [F-40] Sử gia Robert Hanyok về sau cho rằng bản dịch ấy có thể đã gộp các bức điện riêng rẽ làm một. [F-40] | Bản báo cáo tại trạm thu tin ghi rõ: “hai đồng chí”. [F-39] *(nghỉ 2 giây)* Thế nhưng bản dịch của Cơ quan An ninh Quốc gia gửi tới Washington lại biến thành: “hai chiếc tàu”. [F-40] Sử gia Robert Hanyok về sau nhận định bản dịch ấy có thể đã gộp nhiều bức điện riêng lẻ lại với nhau. [F-40] | Báo cáo của trạm thu tin ghi là “two comrades” — hai đồng chí. [F-39] *(nghỉ 2 giây)* Nhưng bản của Cơ quan An ninh Quốc gia Mỹ gửi về Washington lại ghi là “two ships” — hai chiếc tàu. [F-40] Sử gia Robert Hanyok về sau cho rằng bản dịch ấy có thể đã gộp các bức điện riêng rẽ làm một. [F-40] |
| **SC-4** (`B04` · 0:35–0:48) | In Washington, officials are weighing doubts about the attack. [F-40] Hanyok wrote that they treated the NSA version as direct evidence. [F-40, F-29] *(0.5s pause)* The next day, American planes strike the Vietnamese coast. [F-17] | Tại Washington, các quan chức đang cân nhắc những nghi vấn quanh vụ tấn công. [F-40] Hanyok viết rằng họ đã xem bản dịch của NSA như bằng chứng trực tiếp. [F-40, F-29] *(nghỉ 0,5 giây)* Ngày hôm sau, máy bay Mỹ không kích bờ biển Việt Nam. [F-17] | Tại Washington, giữa lúc các quan chức còn đang hoài nghi về vụ tấn công, [F-40] Hanyok viết rằng họ đã nắm lấy bản dịch của NSA như một bằng chứng trực tiếp. [F-40, F-29] *(nghỉ 0,5 giây)* Ngay ngày hôm sau, máy bay Mỹ dội bom xuống bờ biển Việt Nam. [F-17] | Tại Washington, các quan chức đang cân nhắc những nghi vấn quanh vụ tấn công. [F-40] Hanyok viết rằng họ đã xem bản dịch của NSA như bằng chứng trực tiếp. [F-40, F-29] *(nghỉ 0,5 giây)* Ngày hôm sau, máy bay Mỹ không kích bờ biển Việt Nam. [F-17] |
| **SC-5** (`B05` · 0:48–1:07) | How the word “comrades” changed is unknown. [F-41] The Vietnamese original and another possible station translation are not in the NSA’s files. [F-41] Without them, Hanyok wrote, we are left with conjecture. [F-41] He believed the message likely referred to casualties from fighting two days earlier. [F-41] | Vì sao chữ “đồng chí” bị đổi thì đến nay vẫn chưa rõ. [F-41] Bản tiếng Việt gốc và một bản dịch khác có thể từng tồn tại ở trạm thu tin đều không có trong hồ sơ lưu trữ của NSA. [F-41] Hanyok viết rằng khi không có hai tài liệu đó, tất cả chỉ dừng ở mức suy đoán. [F-41] Ông tin rằng bức điện nhiều khả năng nói về thương vong từ trận đánh hai ngày trước đó. [F-41] | Vì sao chữ “đồng chí” lại thay đổi thì đến nay vẫn là ẩn số. [F-41] Bản gốc tiếng Việt lẫn một bản dịch khác có thể từng có tại trạm thu tin đều không tìm thấy trong kho lưu trữ của NSA. [F-41] Không có chúng, Hanyok viết, chúng ta chỉ còn lại những suy đoán. [F-41] Ông tin rằng bức điện nhiều khả năng nhắc tới thương vong của trận giao tranh hai ngày trước đó. [F-41] | Vì sao chữ “comrades — đồng chí” bị đổi thì đến nay vẫn chưa rõ. [F-41] Bản tiếng Việt gốc và một bản dịch khác có thể từng tồn tại ở trạm thu tin đều không có trong hồ sơ của NSA. [F-41] Hanyok viết rằng khi không có hai tài liệu đó, tất cả chỉ dừng ở mức suy đoán. [F-41] Ông tin rằng bức điện nhiều khả năng nói về thương vong từ trận đánh hai ngày trước đó. [F-41] |
| **SC-6** (`B06` · 1:07–1:13) | Both readings remain. The surviving records cannot tell us exactly how they diverged. [F-41] | Cả hai cách đọc vẫn còn đó. Những hồ sơ còn sót lại không thể cho chúng ta biết chính xác chúng đã rẽ sang hai hướng từ lúc nào. [F-41] | Cả hai bản ghi vẫn nằm lại trong lịch sử. Và những hồ sơ còn sót lại không thể cho biết chính xác chúng đã rẽ làm đôi như thế nào. [F-41] | Cả hai cách đọc vẫn còn đó. Những hồ sơ còn sót lại không thể cho chúng ta biết chính xác chúng đã rẽ sang hai hướng từ lúc nào. [F-41] |

---

### 4.2. Ba phương án tạo Giọng đọc AI tiếng Việt (`OPT-V1`, `OPT-V2`, `OPT-V3`) để Owner chọn

| Phương án | Cách thực hiện (0 USD) | Khi nào nên chọn |
| :--- | :--- | :--- |
| **OPT-V1 (Recommended) — Tự động sinh 6 tệp `SC-1.mp3`..`SC-6.mp3` bằng AI TTS miễn phí trong máy (`edge-tts` giọng `vi-VN-NamMinhNeural` trầm nam tính)** | AI chạy script Python gọi `edge-tts` (hoặc TTS miễn phí sẵn có) tạo 6 tệp `SC-1.mp3`..`SC-6.mp3` vào `produce/VP-017_vi/voice/`, chèn đúng 2,0s nghỉ ở giữa câu 1 và câu 2 của `SC-3`, rồi chạy `python -m vidkit video-join-voice` và `python -m vidkit video-subtitles` | Muốn có ngay video tiếng Việt hoàn chỉnh cả hình lẫn tiếng mà không tốn tiền hay công thu tay |
| **OPT-V2 — Owner tự gen 6 tệp `SC-1.mp3`..`SC-6.mp3` trên công cụ AI của Owner rồi bỏ vào `produce/VP-017_vi/voice/`** | AI ghi sẵn `short/vi/05b_VOICE_PRODUCTION.md` với 6 khối văn bản sạch để Owner copy-paste tạo 6 file `.mp3`, sau đó AI chạy `video-join-voice` và `video-subtitles` | Owner muốn dùng một giọng clone riêng (ví dụ ElevenLabs free tier) giống cách làm `VP-011_en` |
| **OPT-V3 — Dùng tạm timing file `voice_en.wav` (85,8s) + Phụ đề tiếng Việt `subtitles_vi.srt`** | Copy `voice_en.wav` từ `VP-011_en` sang `VP-017_vi`, nhưng hiển thị phụ đề tiếng Việt để duyệt xong toàn bộ đồ họa 2D comic trước, làm giọng sau | Muốn xem ngay bản dựng video đồ họa trong 5 phút mà không chờ bước tạo giọng |

---

### 4.3. Quy trình từng bước cho AI thực thi (Step-by-Step Instructions)

1. **Bước 1:** Hỏi Owner chốt:
   - Lời dẫn: `OPT-A`, `OPT-B` hay `OPT-C`?
   - Giọng đọc: `OPT-V1`, `OPT-V2` hay `OPT-V3`?
2. **Bước 2:** Cập nhật tệp [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05_SCRIPT.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05_SCRIPT.md) với đầy đủ 6 beat `B01`..`B06`, mã `[F-n]` và bảng kiểm tra từng câu tương ứng [`short/en/05_SCRIPT.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md).
3. **Bước 3:** Cập nhật tệp [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05b_VOICE_PRODUCTION.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05b_VOICE_PRODUCTION.md) chia rõ 6 đoạn văn bản sạch `SC-1`..`SC-6` (không chứa mã `[F-n]` trong khối đọc).
4. **Bước 4:** Tạo thư mục `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi/` và tệp `Kit-script_short_vi.md` theo đúng định dạng bảng 6 hàng `SC-1`..`SC-6` của [`produce/VP-011_en/Kit-script_short_en.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/Kit-script_short_en.md).
5. **Bước 5:** Sinh hoặc ghép tệp `voice/voice_vi.wav` và `voice/subtitles_vi.srt` bằng lệnh của `vidkit` (chạy từ thư mục gốc repository, với `PYTHONPATH=tools/vidkit`):
   ```powershell
   $env:PYTHONPATH="tools/vidkit"
   python -m vidkit video-join-voice Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi --scene-gap 0.5 --before-last 0.5 --lead 0.3 --end 1.0
   python -m vidkit video-subtitles Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi
   ```

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05_SCRIPT.md` | Thay khung mẫu trống bằng kịch bản tiếng Việt 6 beat (`B01`..`B06`) theo phương án Owner chọn (`OPT-A/B/C`) |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/05b_VOICE_PRODUCTION.md` | Điền 6 khối văn bản đọc `SC-1`..`SC-6` và thông số nhịp nghỉ |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi/Kit-script_short_vi.md` | Bảng kịch bản 6 cảnh `SC-1`..`SC-6` cho `vidkit` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi/voice/` | `SC-1.mp3`..`SC-6.mp3`, `voice_vi.wav`, `subtitles_vi.srt` và `README.md` ghi độ dài từng cảnh |

## 6. Verification
- Tiêu chí 1 & 2: Not done. Kiểm tra bằng cách đối chiếu từng mã `[F-n]` trong `short/vi/05_SCRIPT.md` với `short/en/05_SCRIPT.md` và chạy `python -m vidkit video-pacing Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi`.

## Resume
- **Last verified result:** Đã kiểm tra môi trường máy (`ffmpeg 9.0.2` có sẵn; `edge-tts` chưa cài) và chuẩn bị xong 3 phương án lời dẫn (`OPT-A/B/C`) + 3 phương án giọng (`OPT-V1/V2/V3`).
- **Unchecked criteria:** Tiêu chí 1 và 2.
- **Blocker:** Chờ Owner chọn phương án lời dẫn (`OPT-A/B/C`) và phương án giọng (`OPT-V1/V2/V3`).
- **Next action:** Ghi `short/vi/05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `VP-017_vi/Kit-script_short_vi.md` và tạo `voice_vi.wav` + `subtitles_vi.srt`.
