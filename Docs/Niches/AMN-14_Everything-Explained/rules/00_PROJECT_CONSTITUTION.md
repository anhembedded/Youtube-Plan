# Tầng 0A — Tôn chỉ Kênh & Lằn ranh Đỏ của Ngách (Niche Charter & Red Lines)

- **Mã ngách:** `AMN-14`
- **Tên làm việc ban đầu (Working Brand Name):** *Everything Explained* *(đề xuất tên kênh chính thức tại Gate 2: **`ConMeoBietBoi`**, [SRC-478](../../../README.md#7-source-register); phong cách người dẫn: kỹ sư phần mềm nhúng chơi guitar)*
- **Tagline:** *Understand what happened. Discover how it works.* *(Hiểu chuyện gì đã xảy ra. Khám phá nó vận hành thế nào.)*
- **Ngày ban hành:** 2026-11-26 (khởi tạo khung Tầng 0 theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md) và chốt [Q-035](../../../README.md#5-open-question-register))
- **Cơ chế ràng buộc:** Luật tối cao của ngách `AMN-14`; mọi hồ sơ, mô hình cơ chế, kịch bản và bản dựng từ `WORKFLOW_01` đến `WORKFLOW_08` phải tuyệt đối tuân thủ.

---

## 0. Khối Biến Ràng buộc Hệ thống (Layer 0 Workflow Binding Block)

| Biến chuẩn hóa (`Layer 0 Key`) | Giá trị Khai báo cho Ngách `AMN-14` | Tầng Sử dụng Chính |
| :--- | :--- | :--- |
| **`TARGET_AUDIENCE`** | **`Domestic-VN` (Khán giả tiếng Việt tò mò về cách thế giới vận hành):** Người thường xuyên tiếp xúc tin tức/xu hướng hoặc gặp tình huống đời thực muốn hiểu cơ chế ẩn phía sau, không đòi hỏi nền tảng chuyên môn sâu, ưa thích logic rõ ràng, ví dụ gần gũi và hình ảnh trực quan (định dạng chính `16:9` thời lượng tự nhiên theo nội dung [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md); Shorts `9:16` 1–3 phút là **định dạng phân phối** có thể cắt/chuyển thể từ bất kỳ cấp độ nào, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)). | Tầng 1, 3, 5, 7, 8 (`AUDIENCE-CALIBRATION`) |
| **`SCOPE_BOUNDARIES`** | **`[SCOPE-MAIN]`:** Các sự kiện, hiện tượng hoặc hệ thống thỏa mãn **có cơ chế đáng giải thích + có đủ bằng chứng xác minh**; **loạt thử đầu khóa 2 trụ cột mũi nhọn (`4B`):** `PIL-01` (Technology & Digital Systems) và `PIL-02` (Engineering & Physical World) ([Q-035](../../../README.md#5-open-question-register)).<br>**`[SCOPE-LATER]`:** `PIL-03`, `PIL-04`, `PIL-05` chỉ mở rộng sau khi kênh đã định hình tệp khán giả ổn định ở `PIL-01` + `PIL-02`.<br>**`[SCOPE-OUT]`:** Kênh tổng hợp tin tức thuần túy, bình luận chính trị thiếu căn cứ, suy đoán chưa có nguồn khi sự vụ chưa kết luận, tư vấn y tế/tài chính/an toàn nguy hiểm. | Tầng 0, 1, 2, 7 (`SCOPE-BINDING`) |
| **`DUAL_AXIS_DEFINITION`** | **`Macro Axis` (Cơ chế & Hệ thống):** Thành phần, chức năng, tương tác, chuỗi nhân quả, vòng phản hồi.<br>↔ **`Micro Axis` (Sự kiện, Ví dụ & Góc nhìn Người trong cuộc):** Sự kiện thời sự/hiện tượng cụ thể + lăng kính thực tế của chủ kênh (kỹ sư phần mềm nhúng, người chơi guitar, [SRC-478](../../../README.md#7-source-register)). | Tầng 3, 4, 7 (`DUAL-AXIS`) |
| **`NICHE_HANDOFF_OVERRIDES`** | • **Tầng 1–2 (`Topic Qualification` & `Source Dossier`):** Bắt buộc chấm 5 tiêu chí chọn đề tài với `Evidence` là điều kiện cổng cứng (`01_EDITORIAL_RULES.md` §4), và lập Sổ nguồn phân tách `Confirmed` (`F-n`) / `Inferred` (`I-n`) / `Unknown` (`U-n`).<br>• **Tầng 3–4 (Bắt buộc trước Tầng 5):** Bắt buộc hoàn thành **Mô hình hóa Cơ chế (`Mechanism Modeling`)** gồm sơ đồ hệ thống/nhân quả/luồng trước khi chuyển sang viết lời kịch bản (`01_EDITORIAL_RULES.md` §5). | Tầng 1, 2, 3, 4, 5, 7 (`NICHE-HANDOFF`) |

---

## 1. Sứ mệnh, Tầm nhìn & Lời hứa Biên tập

- **Sứ mệnh (Mission):** **Discovery-driven Edutainment** — khám phá cách thế giới vận hành cùng một kỹ sư tò mò, gần gũi và dí dỏm; người xem vừa hiểu thêm, vừa thích thú với hành trình đi đến sự hiểu đó ([D-190](../../../Decisions/D-190_amn14-edutainment-and-dual-engine.md)).
- **Tầm nhìn (Vision):** Xây dựng một thư viện kiến thức tiếng Việt đáng tin cậy đa lĩnh vực theo nguyên tắc [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md): **một nền tri thức dùng chung — nhiều video độc lập — các mức độ sâu khác nhau — ứng dụng thực tế cho từng sản phẩm cụ thể** (*Biết → Hiểu → Áp dụng* cho chủ đề thực hành, song song giải mã hiện tượng/cơ chế thuần cho chủ đề khoa học–công nghệ).
- **Triết lý sáng tạo hiện hành (D-192):** *Curiosity First, Understanding Follows.* Quan sát và câu hỏi tự nhiên dẫn đến phát hiện; mô hình tư duy hình thành khi đã có lý do để thấy nó. Không giấu thông tin an toàn hoặc giả vờ khám phá.
- **Triết lý Biên tập Cốt lõi:**
  > *One shared knowledge foundation. Multiple standalone videos. Different levels of depth.*
  > *(Xu hướng hay câu hỏi đời thực cung cấp điểm chạm; cơ chế và bằng chứng tạo ra giá trị lâu bền.)*
- **Lời hứa với Người xem (Editorial Promise):** Khi xem video, khán giả cần nhận được một lời giải thích thực sự, không chỉ là một bản tóm tắt sự kiện — *"Sau khi xem, bạn không chỉ biết thêm một sự kiện. Bạn hiểu thêm một phần cách thế giới vận hành."*
- **Lợi thế Cạnh tranh & Tông truyền đạt của Kênh:** Kênh không cạnh tranh bằng tốc độ đưa tin, và **không đi theo hướng giảng bài học thuật khô khan** ([SRC-482](../../../README.md#7-source-register)). Kênh giữ **giá trị cơ chế thực chất** ở lớp nền, nhưng thể hiện như một **hành trình thỏa mãn trí tò mò, khám phá công nghệ và cơ chế** sao cho **mức lớp 9 vẫn hiểu dễ dàng** ([SRC-480](../../../README.md#7-source-register)), qua góc nhìn liên ngành **kỹ sư cơ điện tử** của người dẫn trung tâm.

---

## 2. Đối tượng Khán giả Mục tiêu (Định nghĩa theo Nhu cầu Nhận thức)

Thay vì chia theo tuổi hay nghề nghiệp thuần túy, khán giả của `AMN-14` được định nghĩa qua **nhu cầu nhận thức** với **chuẩn tiếp nhận mức học sinh lớp 9 ([SRC-480](../../../README.md#7-source-register))**:
- Tò mò về cách thế giới vận hành; thường xuyên tiếp xúc tin tức, hiện tượng và xu hướng mới.
- Muốn hiểu sâu bản chất cơ chế thay vì chỉ biết "chuyện gì đã xảy ra".
- Không cần kiến thức chuyên môn đại học hay nghề kỹ sư: mọi vấn đề phức tạp (AI, mã hóa, vi điều khiển, điện–nhiệt–áp suất) phải được bóc tách bằng tư duy trừu tượng và ẩn dụ gần gũi sao cho một học sinh lớp 9 vẫn theo kịp mạch logic.

**Đặc điểm trải nghiệm bắt buộc hướng tới:**
1. Người chưa biết chủ đề vẫn hiểu được bối cảnh ngay từ đầu.
2. Thuật ngữ bắt buộc được giải thích trước khi dùng nhiều lần.
3. Quan hệ nhân quả phải đúng và dễ hiểu; thứ tự khán giả khám phá không mặc định theo mục lục phân tích cơ chế. Triết lý Discovery-first theo `01_EDITORIAL_RULES.md` §1b.
4. Mỗi video có đúng một câu hỏi trung tâm và một câu trả lời xứng đáng (không cố tình giữ lại đáp án để câu thời lượng).
5. Không tạo cảm giác nhồi nhét kiến thức.
6. Có giá trị thưởng thức từ tình huống, khám phá, cá tính hoặc hình/âm; không quy đổi thành mật độ câu đùa. Hai engine theo `01_EDITORIAL_RULES.md` §1a, persona theo `03_STYLE_GUIDE.md` §2a.

---

## 3. Các Nguyên tắc Bất biến của Ngách

1. **Làm lại 100%, không sao chép (`Clarify C1`):** Sự kiện và xu hướng chỉ là điểm khởi đầu; kịch bản, sơ đồ và phần dẫn giải là sáng tạo mới của kênh. Không cắt ghép video tin tức hay bài giảng của người khác để kể thay.
2. **Bằng chứng đi trước Giải thích:** Không xuất bản khi chưa đủ nguồn đáng tin cho các khẳng định cốt lõi; giữ ranh giới nghiêm ngặt giữa `Confirmed`, `Inferred` và `Unknown`.
3. **Hiểu cơ chế trước khi viết lời:** Nếu người viết chưa hiểu cơ chế đủ để tự vẽ sơ đồ giải thích, chưa được chuyển sang Tầng 5 (viết kịch bản).
4. **Cổng phê duyệt của Owner:** Mọi quyết định về tên thương hiệu, lộ mặt (`Q-009` / `Q-035`), nguồn tư liệu `Mức C`, tạo kênh, chi tiền và đăng tải đều thuộc thẩm quyền của Owner.

---

## 4. Chín Lằn ranh Đỏ Bất biến (Red Lines)

| Mã | Quy tắc cấm / hạn chế | Cơ chế kiểm soát |
| :--- | :--- | :--- |
| `[RED-01]` | **Không biến suy luận thành sự kiện đã xác nhận.** | Gắn nhãn `Confirmed` (`F-n`) vs `Inferred` (`I-n`) trong `02_SOURCE_DOSSIER.md`. |
| `[RED-02]` | **Không khẳng định nguyên nhân tai nạn khi chưa có kết luận đủ căn cứ.** | Chờ báo cáo điều tra/kỹ thuật gốc; nếu còn điều tra phải ghi rõ phần `Unknown` (`U-n`). |
| `[RED-03]` | **Không sử dụng thông tin lỗi thời như thông tin hiện tại.** | Kiểm tra mốc thời gian và trạng thái mới nhất của sự kiện (`Event date` vs `Publication date`). |
| `[RED-04]` | **Không dựng hình ảnh giả để người xem hiểu nhầm đó là bằng chứng thực tế.** | Sơ đồ mô phỏng ghi rõ là minh họa cơ chế; tuyệt đối không tạo ảnh AI giả hiện trường. |
| `[RED-05]` | **Không khai thác bi kịch và nỗi đau con người để giật lượt xem.** | Kiểm ở Tầng 1 và Tầng 7; ưu tiên cơ chế kỹ thuật/hệ thống thay vì chi tiết thương tâm. |
| `[RED-06]` | **Không đưa lời khuyên nguy hiểm về y tế, tài chính, an toàn hoặc kỹ thuật.** | Chỉ giải thích cơ chế; không phát ngôn khuyến nghị đầu tư hay thao tác tự sửa rủi ro cao. |
| `[RED-07]` | **Không biến kênh thành nơi bình luận chính trị thiếu căn cứ.** | Bám dữ kiện kiểm chứng được; nêu đa chiều nếu nguồn uy tín khác nhau. |
| `[RED-08]` | **Không bắt buộc phải làm video về mọi xu hướng.** | Cổng loại đề tài ở Topic Qualification (`Evidence` không đạt là loại ngay). |
| `[RED-09]` | **Không xuất bản khi chưa đủ bằng chứng cho những khẳng định cốt lõi.** | Dừng ở Cổng `QG-2` hoặc quay lui bổ sung hồ sơ nguồn trước khi dựng. |

---

## 5. Mô hình Kinh doanh & Nền tảng Mục tiêu

- **Nền tảng chính:** YouTube — định dạng dài `16:9` (thời lượng tự nhiên theo chiều sâu cơ chế & bằng chứng, [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) hướng tới ngưỡng 8.000 giờ xem của Chương trình Đối tác (`SRC-340`, `D-088`, [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md)).
- **Nền tảng / định dạng phân phối ngắn:** YouTube Shorts `9:16` (1–3 phút) và Facebook Reels ([D-046](../../../Decisions/D-046_drop-tiktok-from-validation.md)), là **định dạng phân phối** có thể xuất phát từ bất kỳ cấp độ kiến thức nào (`Level 1`, `Level 2`, `Level 3`), mỗi Short phải mang giá trị độc lập và dẫn tới video dài liên quan nhất; **không mặc định phễu Shorts → Long có hiệu quả khi chưa có số liệu phân tích chứng minh** ([D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)).
