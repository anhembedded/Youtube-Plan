# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, Short 03 v1.0 (HG-1 bản gốc), D-219, D-220` · `LAST_VALIDATED: 2026-12-03 (v1.0)`
- **Ngày sửa:** 2026-12-15
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 REVISE (`QG-4` mở lại) · Đề xuất cấu trúc mới chờ tái duyệt định hướng và phản biện.

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

**Plot twists. Punchlines. English.** Tình huống hụt kèo kéo người xem vào. Cách hai người xử lý hụt kèo giữ người xem lại. Hai cụm tiếng Anh giúp họ nhận ra và diễn đạt một tình huống quen thuộc.

**Câu hỏi của cảnh:** Gemma đã ăn diện tới bước cuối thì Cap xin dời kèo. Cô sẽ làm gì với tối thứ Sáu vừa trống? Cú lật thứ hai đến khi cô biến kèo mới thành một cuộc thương lượng vui, còn Cap đáp bằng cách ghi luôn bánh vào lịch với vẻ nghiêm túc như lên lịch công việc.

| Phương án | Cơ chế kể | Quyết định |
| :--- | :--- | :--- |
| Ba nhịp v1.0 | Chuẩn bị, gặp sự cố, dời lịch và nhẹ nhõm. | Hai cụm dễ hiểu. Kết thúc ngay khi lịch mới hiện ra nên người đã biết hai cụm có ít lý do chờ cú chốt. |
| `I Put on Real Pants for This` trong bản gửi | Hài từ công sức ăn diện. Gemma mặc cả thêm bánh, sau đó đổi đồ ngủ. | Giữ nỗi bực rất đời thường. Cú đổi đồ ngủ dễ đọc, nhưng Cap chỉ đồng ý và phần thưởng nằm ngoài hành động của hai người. |
| **Bánh thành mục chính thức trong lịch** | Gemma làm quá công sức đi chơi. Cap bắt đúng trò và biến nó thành việc nhỏ cần xác nhận. Cô chốt lịch ngay rồi bỏ bước chuẩn bị cuối. | **Chọn.** Đồng hồ, giày và lịch cùng kể câu chuyện. Cú chốt thuộc về cả hai người và đọc được qua hình. |

- **Phạm vi:** một tình huống giữa hai người bạn, tối thứ Sáu trước giờ hẹn, dời sang thứ Bảy 10 giờ. Không chuyển cảnh sang ngày hôm sau. Giữ tiêu đề đã khóa của [Short 03](03_DIRECTOR_BLUEPRINT.md) làm lời hứa hiện hành để đối chiếu.
- **Upstream:** [01 Editorial Direction](../01_EDITORIAL_DIRECTION.md) giữ AX-6 và khả năng hiểu A2–B1 qua trải nghiệm. [02 Source Dossier](../02_SOURCE_DOSSIER.md) giữ chứng cứ ngôn ngữ. [Short 03](03_DIRECTOR_BLUEPRINT.md) đã duyệt bản mở 17:55, sự cố công việc, lịch thứ Bảy và kết nhẹ nhõm. Phương án này thay cách mở qua chi tiết đôi giày, điểm kết và lựa chọn plate. Đưa đúng phạm vi đó về Layer 3 để tái duyệt HG-1. Bản này là đề xuất, chưa mở việc viết hoặc dựng theo phương án mới.
- **Giọng nhân vật:** đọc [Gemma](../../../Channel/characters/gemma/profile.json), [Cap](../../../Channel/characters/cap/profile.json) và [Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md). Gemma phản ứng nhanh, dùng cử chỉ rộng và tự tìm cách biến thất vọng thành trò vui. Cap xử lý lịch trước, đáp bằng hành động cụ thể và giữ deadpan. Chất hài đến từ việc hai người bắt được ý nhau như bạn bè.
- **Cách học:** `CK-03` *Something came up* gắn với việc bất ngờ phát sinh ở chỗ làm. `CK-04` *Can we take a rain check?* gắn với một lời đề nghị hẹn lại thực sự. Natural English, Show Don't Explain, zero Vietnamese narration. Cảnh tự khép lại theo AX-6.

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :--- | :--- | :--- |
| `SEQ-S1` | `0:00 - 0:14 (14s)` | Gemma sắp bước ra cửa, Cap gặp sự cố công việc và đề nghị giờ hẹn mới. | Tin nhắn tới ở bước chuẩn bị cuối. Sự cố xuất hiện cùng CK-03. Lịch thứ Sáu → thứ Bảy xuất hiện cùng CK-04. |
| `SEQ-S2` | `0:14 - 0:28 (14s)` | Gemma biến hụt kèo thành màn mặc cả nhỏ. Cap đưa bánh vào lịch. Cô nhận lời và buông chiếc giày còn đang cầm. | Đôi giày trả về hình mở. Cap dùng lịch để xác nhận cả giờ hẹn và trò đùa. Cho phản ứng cuối đủ khoảng thở. |

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
| Beat # | Phân đoạn | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng & Fuel | Điểm neo Thị giác (`Visual Anchor`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`BS01`** | `SEQ-S1` | `0:00 - 0:03 (3s)` `VO=N/A` | Gemma đứng ở cửa, ăn diện xong trừ một chiếc giày còn trên tay. Đồng hồ hiện 17:55. Điện thoại rung khi cô chuẩn bị xỏ giày. Sự hào hứng khựng lại. | Nhận ra ngay một lần chuẩn bị đi chơi sắp bị cắt ngang. | MỞ — tin nhắn là gì và cô có ra cửa được không? | Chi tiết hư cấu nội bộ. | Cửa, chiếc giày, điện thoại. Master 9:16 dự kiến mới. |
| **`BS02`** | `SEQ-S1` | `0:03 - 0:08 (5s)` `VO[en; non_vo=1s; available=4s; rate=125 wpm; basis=effective; capacity=8w; draft=7w]` | Việc gấp hiện trên màn hình công việc của Cap. Anh dừng chuẩn bị rời đi, báo sự cố qua CK-03. Thái độ chân thành, vừa đủ để hiểu vì sao tối nay vỡ kèo. | Hiểu lý do qua hành động. Tương phản nhịp cuống nhẹ của Gemma với cách xử lý gọn của Cap. | ĐÓNG nguyên nhân. MỞ câu hỏi có hẹn lại không. | `F-03` cho nghĩa. Sự cố cụ thể là tình huống hư cấu. | Cap phải ở lại với việc đang dang dở. `VA-02` là ứng viên nếu giữ được cue trong 9:16. |
| **`BS03`** | `SEQ-S1` | `0:08 - 0:14 (6s)` `VO[en; non_vo=1s; available=5s; rate=125 wpm; basis=effective; capacity=10w; draft=9w]` | Cap dùng CK-04 và đưa thời điểm thay thế thứ Bảy 10 giờ. Cùng một lịch chuyển từ thứ Sáu sang thứ Bảy. Gemma hiểu đề nghị và còn giữ chiếc giày trong tay. | Người xem hiểu dời hẹn và chờ xem cô sẽ chấp nhận ra sao. | TIẾN TRIỂN — lịch mới được đề nghị, lời nhận còn mở. | `F-01`, `I-01` trong phạm vi bạn bè và hẹn lại thật, `SF-02`. | Hai mốc lịch trực quan. Graphic lịch dự kiến mới, chưa cấp VA-ID. |
| **`BS04`** | `SEQ-S2` | `0:14 - 0:21 (7s)` `VO[en; non_vo=3s; available=4s; rate=125 wpm; basis=effective; capacity=8w; draft=6w]` | Gemma dùng chiếc giày còn cầm để nhấn mạnh công sức chuẩn bị. Cô lấy lại vẻ tinh nghịch và ra điều kiện có croissant cho lịch mới. Cap lắng nghe bình thản và chuyển sự chú ý sang lịch. | Hài quan sát từ việc coi chuyện nhỏ rất nghiêm túc. Chờ Cap đáp theo cách riêng. | MỞ tiền đề cú chốt — Cap sẽ phản ứng hay mặc cả lại? | Chi tiết hư cấu nội bộ. | Chiếc giày như vật chứng, phản ứng sáng rõ của Gemma đối lập với độ tĩnh của Cap. Reaction plate dự kiến mới. |
| **`BS05`** | `SEQ-S2` | `0:21 - 0:28 (7s)` `VO=N/A` | Cap cập nhật lời mời thứ Bảy 10 giờ, thêm biểu tượng croissant như một mục thực sự rồi gửi lại ngay. Gemma nhận lời, thả chiếc giày xuống và quay vào nhà với vẻ hài lòng. | Payoff hình ảnh. Cap bắt trò bằng hành động. Gemma thắng nhỏ và tối thứ Sáu khép lại. | ĐÓNG — hẹn lại đã được nhận, chiếc giày trả về hình mở. | Chi tiết hư cấu nội bộ. | Lịch đã cập nhật, dấu xác nhận và chiếc giày được trả về chỗ cũ. Giữ khoảng 2 giây cho phản ứng/kết. Plate dự kiến mới. |

**Timing và VO.** `28s` ở `1080×1920 @ 24 fps` tương ứng 672 frame ở bản dự kiến. `non_vo=15s`, gồm toàn bộ BS01 và BS05. `available=13s`. `125 wpm` kế thừa từ `Short 04 v1.0` trong Git và là tốc độ hiệu dụng dự toán, đã tính nhịp nói thông thường. Sàn năng lực theo beat lần lượt là 0/8/10/8/0 từ, tổng 26. Dự toán 0/7/9/6/0, tổng 22. Chừa riêng khoảng ngắt cho reaction. Tầng 5 kiểm số từ thực tế, Tầng 5b kiểm take đã đọc. Nếu CK-04 cần thêm nhịp đọc, điều tiết trong BS03 trước khi đụng khoảng lặng cuối.

**Ràng buộc chuyển giao.** Cinematic comic theo [ZUP-01](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md). Dùng static cuts, pose có chủ ý, reaction và sound timing. Sticker lịch có chức năng kể chuyện, tiếng rung và khoảng lặng làm rõ chuyển trạng thái. Đọc đồng hồ, tay cầm giày, mốc lịch và lời xác nhận trong khung 9:16. Tạo master mới nếu plate cũ đòi hy sinh biểu cảm hoặc tỷ lệ. Giữ continuity phục trang và sao má của Gemma. Không dùng skeletal animation. `VA-04` còn phải khóa đúng tệp dùng cho Short trước HG-2 theo [báo cáo phản biện](07_REVIEW_REPORT.md). Dùng giữ hình trong animatic nếu âm thanh chưa được khóa.

## 3. Kiểm tra tiến triển & cổng QG-4

| Tiêu chí | Kết quả ở lượt sửa này |
| :--- | :--- |
| `QG4-CRIT-1` · Mạch, lời hứa và payoff | Đã map câu chuyện từ cú hụt kèo đến nhận lời. Cú chốt mới chờ tái duyệt ở Short 03. |
| `QG4-CRIT-2` · Schema, timing và VO | Đủ 8 cột, 5 beat nối kín trong 28 giây. Số học là dự toán, chiều dài take chưa đo. |
| `QG4-CRIT-3` · Nguồn và điểm neo | Đối chiếu `F-01`, `F-03`, `I-01`, `SF-02` với dossier. Chi tiết giày và bánh là hư cấu nội bộ. Plate mới có điểm neo, chưa nhận VA-ID hoặc chứng nhận sẵn sàng. |
| `QG4-CRIT-4` · Blueprint và ngữ cảnh | `BS02` có lý do lịch đổi. `BS03` và `BS05` cho thấy lời hẹn lại thật. Khác biệt về hook, payoff và plate được chuyển về HG-1 đúng phạm vi Short. |
| `QG4-CRIT-5` · Phân tầng | Beat Sheet mô tả hành động, mục đích, thời lượng và cue. Lời thoại đầy đủ thuộc Tầng 5, shot list thuộc Tầng 6. |
| `QG4-CRIT-6` · Phương án và phụ thuộc | Đã so ba hướng. Còn tái duyệt blueprint, phản biện kiến trúc và khóa tài sản âm thanh đúng tầng. |

### Entertainment & Character Gate trong QG-4

Đây là tiêu chí thực thi của QG-4 cho AMN-15 theo [rule biên tập](../../../rules/01_EDITORIAL_RULES.md). Dùng các mốc sau khi phản biện kiến trúc, rồi xác minh lại khi có script/animatic.

| Câu hỏi | Bằng chứng cần có | Khi cần REVISE |
| :--- | :--- | :--- |
| Có lý do dừng lại và xem hết dù biết hai cụm chưa? | 0–3 giây đọc được ý định ra ngoài và sự gián đoạn. Khi bỏ thông tin học, người xem vẫn có lý do chờ cách hai người chốt kèo. | Người xem chỉ chờ nghĩa từ hoặc tưởng tập kết thúc khi lịch mới hiện ra. |
| Hài có phát sinh từ đúng hai nhân vật không? | Thử hoán đổi hành động ở BS04–05. Màn làm quá với chiếc giày hợp Gemma. Việc đưa croissant vào lịch và đáp tỉnh hợp Cap. | Phản ứng đổi vai vẫn y nguyên hoặc Cap bị diễn cường điệu để ép tiếng cười. |
| Cú chốt có đọc được và khép mạch không? | Bản dọc tắt tiếng cho thấy lịch chốt, Gemma nhận lời và chiếc giày trở lại. Lượt có tiếng cho người học A2–B1 kể lại lý do đổi lịch và phân biệt dời hẹn với từ chối hẳn. | Croissant che giờ hẹn, cú kết phải giải thích bằng thoại, hoặc câu chuyện cần xem tập dài mới hiểu. |

**Kết luận:** 🟡 **REVISE (`QG-4`)**. Trình lại Short 03 trong phạm vi hook, payoff và hướng tạo plate. Sau HG-1 đúng phạm vi, phản biện QG-4 bằng tiêu chí ở trên. Kết quả của v1.0 là hồ sơ lịch sử.

### Tài liệu cần đồng bộ sau duyệt

- [Short 03 Blueprint](03_DIRECTOR_BLUEPRINT.md), rồi [05 Script](en/05_SCRIPT.md) và [05b Voice Production](en/05b_VOICE_PRODUCTION.md). Chuyển năm beat, giữ hai cụm, thử lời thoại nói tự nhiên và cue deadpan.
- [06 Storyboard](06_VISUAL_STORYBOARD.md) và [06b Audio Design](06b_AUDIO_DESIGN.md). Kiểm crop dọc, nối chiếc giày đầu/cuối, độ đọc lịch, hold và nguồn SFX.
- [07 Review](07_REVIEW_REPORT.md), [08 Final QC](en/08_FINAL_QC.md) và [Publish Pack](en/publish/Publish-Pack.md). Duyệt đúng revision, giữ kết trọn vẹn. Cầu nối vào tập dài thuộc gói đăng, sau khi đã có tập đích.
