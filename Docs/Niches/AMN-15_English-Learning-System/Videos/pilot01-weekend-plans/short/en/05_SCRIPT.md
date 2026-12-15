# 05 — Kịch bản Hoàn chỉnh (Short 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16`
- **Ngôn ngữ:** Tiếng Anh (English)
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-15
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, Short 03 v1.1, Short 04 v1.2` · `LAST_VALIDATED: 2026-12-15 (văn bản và dự toán)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Tách báo sự cố, đề nghị giờ mới và quy tắc đùa. | 25 | — | 2026-12-15 | Giữ hai cụm và dành hình cho cú lật. Mở câu Gemma với *Wait a second*, dùng *I wear* ở bản thử chữ. |
| **Pass B: Narrative Craft & Niche Voice** | Làm rõ giọng Gemma và Cap. | 24 | — | 2026-12-15 | Đổi thành *Hang on* và *I'm wearing* để Gemma bắt ý nhanh và chỉ riêng chiếc giày đang mang. |
| **Pass C: Editorial Refinement & Listening Experience** | Kiểm đọc liền mạch trên chữ và nhịp. | 24 | 125 | 2026-12-15 | Giữ lời xin lỗi ngắn, nhắc giờ qua một câu riêng, để phản ứng cuối tự kể. |

- **Tổng đơn vị lời:** 24 từ tiếng Anh, lần lượt 6/6/3/2/7 ở `R01..R05`. Đếm contraction là một từ.
- **Thời lượng tính:** 11,52 giây lời ở 125 wpm hiệu dụng tham chiếu từ [Short 04 v1.2](../04_STORY_ARCHITECTURE.md). 14 giây VO khả dụng, 14 giây không lời đã dành riêng. Thời lượng thực tế chờ take đúng cấu hình.
- **Sàng lọc lời nói:** `check_narration.py` cho vector `6 6 3 2 7`, 10 PASS và 1 REVIEW. NR-2 là hai câu ngắn liên tiếp ở R03–R04. Giữ vì đây là lượt đổi người nói: Cap xác nhận giờ, Gemma báo vừa nảy ý. Kiểm khoảng giao lượt khi nghe take.
- **Mở đầu:** BS01 cho thấy Gemma gần ra cửa khi cuộc gọi tới lúc 17:55. Phần mở im lời để người xem bắt được trạng thái một giày trước khi nghe Cap.
- **Canon:** [Gemma](../../../../Channel/characters/gemma/profile.json), [Cap](../../../../Channel/characters/cap/profile.json), [Character Bible](../../../../Channel/Zodiac-Universe_Character-Bible.md).

## 2. Kịch bản Chi tiết

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
### SEQ-S1 · Hụt kèo và đề nghị hẹn lại

#### Beat `BS01` (`0:00 - 0:03`)
- **Cue hình:** 17:55. Gemma đã xỏ một chiếc giày, chiếc kia còn trên tay. Cuộc gọi của Cap đến.
- **Lời:** Không thoại.

#### Beat `BS02` (`0:03 - 0:08`)
- **Cue hình:** Qua cuộc gọi, thấy Cap phải ở lại xử lý việc trên máy.
- **`R01` · Cap:** Sorry, something came up at work. `[F-03]`

#### Beat `BS03` (`0:08 - 0:14`)
- **Cue hình:** Lịch chuyển từ chiều tối thứ Sáu sang thứ Bảy 10 giờ. Gemma còn cầm chiếc giày thứ hai.
- **`R02` · Cap:** Can we take a rain check? `[F-01, I-01]`
- **`R03` · Cap:** Tomorrow at ten? `[SF-02]`

### SEQ-S2 · Một chiếc thành hai

#### Beat `BS04` (`0:14 - 0:21`)
- **Cue hình:** Gemma cho Cap thấy chiếc đang mang. Cap ghi một croissant vào lịch.
- **`R04` · Gemma:** Hang on.
- **`R05` · Gemma:** One croissant for each shoe I'm wearing.

#### Beat `BS05` (`0:21 - 0:28`)
- **Cue hình:** Gemma xỏ nốt chiếc thứ hai và khoe cả đôi. Cap cập nhật hai croissant, giữ nguyên thứ Bảy 10 giờ. Gemma xác nhận và giữ vẻ đắc ý. Hình cho thấy cả hai cùng bắt trò.
- **Lời:** Không thoại, dành trọn nhịp cuối cho cú chốt.

## 2b. Kiểm toán Giả định Khán giả

| Mã | Beat hoặc cue | Kết quả và việc chuyển giao |
| :--- | :--- | :--- |
| AA-01, AA-02, AA-03, AA-04 | BS01–03 | Cửa, giờ, công việc và lịch mới đủ để hiểu tình huống độc lập. Hai cụm có hình hỗ trợ. Không cần biết trước dàn nhân vật. |
| AA-05, AA-06, AA-07, AA-08 | BS02–05 | Việc gấp dẫn đến dời lịch. Câu R05 thiết lập quy tắc bằng tiếng Anh đơn giản. Giày, bánh và mốc 10 giờ là ba tín hiệu riêng. Tầng 6/7 kiểm cách đọc khung dọc và việc Cap thấy giày qua camera. |
| AA-09, AA-10, AA-11, AA-12 | BS01–05 | Giữ cùng cuộc gọi và lịch. Chiếc giày trở lại từ hình mở. Thanh điệu R01–03 giữ thiện chí. Câu R05 là trò đùa của nhân vật. Lịch thứ Bảy làm rõ *tomorrow*. |
| AA-13, AA-14, AA-15, AA-16, AA-17, AA-18, AA-19, AA-20 | Toàn tập | N/A với tình huống hư cấu, không có hiện vật, dữ liệu lịch sử, số đo, phát biểu phủ định theo khảo sát hoặc hướng địa lý. |
| AA-21 | R01–R05 | Hội thoại trực tiếp. Cap có câu ngắn và phương án cụ thể. Gemma tự nghĩ ra quy tắc trong tình huống. |
| AA-22, AA-23 | R01–R05 | So nguyên văn với 05b, đối chiếu từng beat theo ngân sách v1.2. Dự toán đủ cửa sổ, chưa nghe take đúng cấu hình. |
| AA-24 | BS05 | Không có catalog ID hay End Screen 16:9. Giữ khung dọc cuối sạch CTA. Cầu nối đến tập dài thuộc gói đăng. |

## 2c. Đọc trơn, đọc diễn và tám chiều nghệ thuật

Đã rà liên tục trên văn bản sạch, rồi đọc diễn theo ý định của từng nhân vật ở cấp văn bản. Đây là lượt duyệt nội bộ của bản chữ. Chờ nghe giọng Jessica và Mark thực tế.

| Chiều | Quan sát |
| :--- | :--- |
| Narrative Connectivity | Xin lỗi → đề nghị dời → giờ mới → điều kiện vui → hình trả kết quả. |
| Natural Spoken Language | Giữ câu hỏi ngắn *Tomorrow at ten?*. Đổi *I wear* thành *I'm wearing* để neo trạng thái hiện tại. |
| Narrator Personality | Không có người dẫn. R01–R03 theo giọng gọn và biết quan tâm của Cap. R04–R05 là Gemma bật ý ngay tại chỗ. |
| Emotional Range | Cap chân thành ở lời xin lỗi, thực tế khi đặt giờ. Gemma đi từ khựng lại sang tinh nghịch. |
| Entertainment Value | R05 gieo một quy tắc có thể bị chính Gemma bẻ lợi thế. Điểm chờ nằm trong hành động, ngoài nghĩa của hai cụm. |
| Humor & Wit Opportunities | Giữ hai giọng khác nhau. Cap đáp bằng lịch. Gemma nghiêm túc giả khi đưa điều kiện. |
| Setup / Payoff / Callback | Một giày ở BS01, một bánh ở BS04, hai giày và hai bánh ở BS05. |
| Performability | 6/9/9 từ ở ba beat có thoại. Cap giữ R03 như xác nhận lịch, Gemma dừng nhẹ sau R04. Tầng nghe kiểm mức lên giọng và khoảng trống thực tế. |

## 3. QG-5

| Tiêu chí | Trạng thái |
| :--- | :--- |
| QG5-CRIT-1, QG5-CRIT-3, QG5-CRIT-4, QG5-CRIT-6, QG5-CRIT-8 | Đã kiểm ở cấp văn bản. Hai cụm và sắc thái hẹn lại truy về dossier. Chi tiết giày và bánh là hư cấu đã duyệt. Khung mở và CTA bám Blueprint. |
| QG5-CRIT-2, QG5-CRIT-5, QG5-CRIT-7 | Đã kiểm dự toán, cách phát âm cần nghe và parity với 05b. Thời lượng, phát âm và nhịp giao câu chờ take đúng cấu hình. |
| QG5-CRIT-9, QG5-CRIT-10, QG5-CRIT-11 | Đã rà chữ và tám chiều. Chờ nghe lại giọng thực, rồi kiểm nghe hiểu với hình ở các tầng sau. |

**Kết luận:** QG-5 🟡 Draft. Xem [Voice Production](05b_VOICE_PRODUCTION.md) để kiểm tiếp sau khi có take.
