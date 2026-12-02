# Cấu hình Kênh & Hồ sơ Thương hiệu (`AMN-15` — English Learning System)

> **Trạng thái kích hoạt:** Hồ sơ De-risk đã kích hoạt theo Gate 2 ([D-201](../../../Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)); chưa đặt tên kênh chính thức và chưa tạo tài khoản YouTube/Facebook công khai (chờ kết quả `S-1` và bản dựng Pilot 01).

| Mã | Quy chuẩn chính thức dự kiến | Nguồn xuất xứ (`Research/` & Quyết định) |
| :--- | :--- | :--- |
| `CH-1` | Định vị **`SL-04`**: Tiếng Anh giao tiếp tự nhiên cho người Việt trưởng thành (`A2→B1`, sinh viên & người đi làm mất gốc); tên kênh & bộ nhận diện `TODO → De-risk phase` (`C7`) | [Discover §3](../Research/Discover.md#3-solution-landscape-góc-của-ngách), [D-201](../../../Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) |
| `CH-2` | Thị trường `Domestic-VN`, song ngữ Việt–Anh; trục chính Long-form (`4–6`, `8–10`, `12–15` phút theo mục tiêu học tập, không khóa theo mid-roll `SRC-57`) + `Shorts` bổ trợ; đặt kênh `Not made for kids` ([SRC-86](../../../README.md#7-source-register)) | [Discover §4 DA-4/DA-8](../Research/Discover.md#da-4-hành-vi-trên-nền-tảng), [D-200](../../../Decisions/D-200_amn15-discover-scope-q047.md) |
| `CH-3` | Phân cấp 4 tầng: *Core Value* (`Natural English`), *Learning Engine* (`Spaced Repetition` Level 1–2 + `Active Recall`), *Acquisition* (`Learning by Entertainment`, `4` format luân phiên *Situation / Nuance / Stories / Memory Challenge*); **bỏ hook bắt lỗi *"Đừng nói X"*** | [Series-28-Day-Evaluation v0.2](../Research/Series-28-Day-Evaluation.md), [Discover §1a](../Research/Discover.md#1a-phân-cấp-giá-trị--triết-lý-giáo-dục) |
| `CH-4` | Giọng đọc AI song ngữ (`ElevenLabs`) kèm quy trình *linguistic QA* bắt buộc (`R-44`): hội thoại EN chốt cặp **`Jessica - Playful, Bright, Warm`** + **`Mark - Natural Conversations`** (owner duyệt 2026-12-02), xuất script theo format *ElevenLabs Text-to-Dialogue* (tên người nói nằm ngoài khung, trong ngoặc vuông `[...]` chỉ ghi `[tag cảm xúc]`, không ghi `Speaker A/B`); khai báo `"Narration: AI voice"` trong mô tả (`C5 d`, [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md)) | [Discover §4 DA-8/DA-9](../Research/Discover.md#da-8-chính-sách-và-rủi-ro), [S1_voice-and-linguistic-qa](../Research/S1_voice-and-linguistic-qa.md), [D-200](../../../Decisions/D-200_amn15-discover-scope-q047.md) |
| `CH-5` | Toàn bộ hội thoại, câu chuyện và minh họa tự viết/tự dựng `100%` bằng `vidkit` (`C1`, `SRC-54`); cấm dùng clip `BBC`, `VOA`, `British Council` hay tư liệu SGK `Global Success` (`R-47`); chống `Inauthentic Content` ([SRC-228](../../../README.md#7-source-register)) bằng bối cảnh riêng ở từng tập | [Discover §4 DA-6/DA-8](../Research/Discover.md#da-6-nguồn-và-quyền), [D-201](../../../Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) |

## AX
Trải nghiệm người xem kế thừa từ [Discover §4.2a](../Research/Discover.md#42a-trải-nghiệm-người-xem-ax-1ax-7). Dùng lại `AX-1..7` cho mọi brief video của `AMN-15` ở De-risk.

| ID | Trải nghiệm cần thiết kế |
| :--- | :--- |
| `AX-1` | Trong 15–30 giây đầu thấy ngay một tình huống giao tiếp sống hoặc câu hỏi sắc thái gợi tò mò, không mở bằng bài giảng ngữ pháp khô |
| `AX-2` | Được nghe ngữ cảnh trước (*Discovery-first*) để tự đoán ý trước khi nghe giải thích nghĩa và sắc thái |
| `AX-3` | Hiểu rõ tại sao người bản xứ chọn cụm câu đó theo sắc thái, mức trang trọng, cảm xúc — không bị dạy kiểu *"câu đúng ngữ pháp là sai"* |
| `AX-4` | Có cơ hội chủ động bật ra câu trả lời (*Active Recall*) với thời gian chờ hợp độ khó (`2–15s`), dùng được cả khi chỉ nghe tai nghe |
| `AX-5` | Nghe được ngữ điệu, trọng âm và nối âm tự nhiên, tin tưởng độ chuẩn ngôn ngữ dù là giọng AI |
| `AX-6` | Xem trọn một tập độc lập `100%` không cần xem tập trước, nhưng người xem cũ vẫn nhận ra cụm quen trong bối cảnh mới |
| `AX-7` | Rút ra được một tình huống áp dụng ngay trong đời thật (*Transfer*: nói được `1` câu phản xạ tự nhiên cuối video) (`O4`, `AC5`) |
