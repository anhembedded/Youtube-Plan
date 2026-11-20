# Tầng 0B — Quy chuẩn Biên tập Ngách (Niche Editorial Rules)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Cập nhật hai hệ thống kể chuyện và phân loại AX theo [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md) và [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md); Tái cấu trúc chuẩn mực máy đọc ngày 2026-11-20)
- **Hồ sơ gốc:** [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md)

---

## 1. Năm Nguyên tắc Biên tập Cốt lõi (Core Editorial Principles)

Nguyên tắc chỉ đạo toàn kênh ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):
> *"We tell the story of the war, and the stories of the people who lived through it. We examine military operations, decisions, and consequences, while also exploring the lives, choices, and experiences of the people caught within the conflict. Both are essential to understanding the war."*

| Mã nguyên tắc | Tên nguyên tắc | Ràng buộc biên tập bắt buộc | Ứng dụng theo trục nội dung | Hành vi bị cấm |
| :--- | :--- | :--- | :--- | :--- |
| `[ED-PRIN-01]` | **Begin Where They Stood**<br>(`CH-6`, [D-095](../../../Decisions/D-095_amn13-story-begins-where-vietnamese-stood.md)) | Bắt đầu câu chuyện từ vị trí thực địa và những gì người trong cuộc tại mặt trận thực sự biết và đối mặt. | - *Trục Tác chiến:* Bắt đầu tại vị trí đơn vị, chiến hào, tọa độ thực tế.<br>- *Trục Con người:* Bắt đầu từ môi trường sống, gia đình và biến cố cụ thể. | **[NGHIÊM CẤM]** Kể chuyện bằng lăng kính bàn giấy xa rời thực địa hoặc tóm tắt tài liệu khô khan. |
| `[ED-PRIN-02]` | **Historical Perspective, Not Hindsight**<br>(`CH-7`, [D-099](../../../Decisions/D-099_amn13-put-the-audience-in-the-moment.md)) | Đặt khán giả vào thời điểm nhân vật ra quyết định mà chưa biết trước kết cục lịch sử. | - *Trận đánh:* Áp dụng kỹ thuật căng thẳng thời gian thực (*real-time tension*).<br>- *Tiểu sử:* Theo dõi bước ngoặt đời người, không cưỡng ép nhịp dồn dập. | **[NGHIÊM CẤM]** Dùng kết quả hậu chiến hoặc kiến thức của người đi sau để chế giễu, phán xét nhân vật. |
| `[ED-PRIN-03]` | **Human Consequences**<br>(`CH-7`, [D-094](../../../Decisions/D-094_amn13-story-not-data-lecture.md)) | Cầu nối bắt buộc giữa hai trục: hoạt động quân sự và số phận con người phải soi chiếu cho nhau. | - *Trận đánh:* Thể hiện tổn thất, áp lực sinh tử và cái giá phải trả.<br>- *Tiểu sử:* Làm rõ bối cảnh chiến sự và cơ chế lịch sử chi phối đời nhân vật. | **[NGHIÊM CẤM]** Làm phim tác chiến chỉ toàn vũ khí/mũi tên, hoặc làm phim tiểu sử tách rời bối cảnh thời cuộc. |
| `[ED-PRIN-04]` | **Cinematic Historical Prose**<br>(`CH-7`, [D-098](../../../Decisions/D-098_amn13-cinematic-historical-prose.md)) | Văn phong gợi hình, cuốn hút, chuẩn xác; được kể kịch tính hơn văn phong khô của tư liệu gốc ([D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md)). Nhịp điệu phim biến chuyển linh hoạt theo đề tài. | - *Giao tranh / Tác chiến:* Nhịp sắc gọn, đanh thép, kịch tính có căn cứ.<br>- *Phận người / Ký ức:* Nhịp chậm, sâu lắng, giàu sức gợi, vẫn giữ sức căng của câu chuyện. | **[NGHIÊM CẤM]** Bịa thêm dữ kiện hay nội tâm để tạo kịch tính, bi kịch hóa rẻ tiền (*melodrama*), ngôn từ giật gân vượt bằng chứng. Kịch tính từ nhịp, tương phản và cách dựng thì được phép. |
| `[ED-PRIN-05]` | **Evidence-Based Multi-perspective**<br>(`CH-6`, [D-091](../../../Decisions/D-091_amn13-topics-open-neutral-sourcing.md)) | Đối chiếu nguồn tư liệu đa phương có phương pháp; công khai các điểm mâu thuẫn. | Đánh giá trọng lượng chứng cứ theo tính độc lập và độ tin cậy, không cào bằng cơ học số lượng nguồn. | **[NGHIÊM CẤM]** Áp đặt một nguồn duy nhất hoặc che giấu các hồ sơ đối lập có giá trị. |

---

## 2. Hai Hệ thống Kỹ thuật Kể chuyện (Storytelling Pipelines)

```mermaid
flowchart TD
    subgraph Tầng 1 và Tầng 3
        Choice{"Lựa chọn Trục Dự án"}
        Choice -->|Trục Tác chiến| SysMil["Pipeline A: Military Storytelling"]
        Choice -->|Trục Con người| SysHum["Pipeline B: Human Storytelling"]
        Choice -->|Kết hợp| SysCombo["Pipeline Hybrid: Tác chiến gắn liền Phận người"]
    end
```

### 2.1. Quy trình A — Military Documentary Storytelling `[PIPE-MIL]`
Áp dụng cho phim về trận đánh, chiến dịch, chiến thuật, tình báo và hoạt động quân sự:
1. `[MIL-01] Mở đầu Tác chiến:` Mở bằng một tình huống chiến sự cụ thể, tín hiệu hiện trường hoặc mệnh lệnh chỉ huy then chốt có tính bước ngoặt.
2. `[MIL-02] Tái dựng Timeline:` Khôi phục diễn biến theo thứ tự thời gian và mức độ thông tin mà người trong cuộc tại thời điểm đó có thể tiếp cận.
3. `[MIL-03] Không gian & Lực lượng:` Định vị địa hình (bản đồ 3 cấp), phân tích tương quan lực lượng, chiến thuật và mục tiêu của các bên.
4. `[MIL-04] Đối chiếu Hai phía:` Soi chiếu góc nhìn, tin tình báo và quyết định chỉ huy của các bên tham chiến.
5. `[MIL-05] Đúc kết & Hậu quả:` Đánh giá kết quả chiến thuật, ý nghĩa chiến lược và hậu quả thực tế đối với con người.

### 2.2. Quy trình B — Human Documentary Storytelling `[PIPE-HUM]`
Áp dụng cho phim về tiểu sử nhân vật, người lính, dân thường, tù nhân và số phận cá nhân:
1. `[HUM-01] Mở đầu Nhân vật:` Mở bằng một con người cụ thể, một nghịch lý cuộc đời hoặc một khoảnh khắc bước ngoặt đời người.
2. `[HUM-02] Bối cảnh Thời cuộc:` Thiết lập môi trường gia đình, xã hội, chính trị và cơ chế chiến tranh bao quanh nhân vật.
3. `[HUM-03] Bước ngoặt & Hành động:` Theo dõi các quyết định, lựa chọn và hành động của nhân vật qua từng giai đoạn lịch sử.
4. `[HUM-04] Đối chiếu Đa nguồn:` Đối chiếu hồ sơ lưu trữ chính thức với hồi ức cá nhân, thư từ, nhật ký và công trình sử học.
5. `[HUM-05] Số phận & Ký ức:` Phân tích hậu quả cuộc đời, mất mát và cách lịch sử/cộng đồng nhớ về họ qua thời gian.

*Năm bước của mỗi quy trình là menu để đạo diễn chọn và đổi thứ tự theo câu chuyện, không là khuôn dùng lại cho mọi video (`[RED-06]`, [D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md)).*

---

## 3. Ma trận Tiêu chuẩn Trải nghiệm Khán giả (`AX-1` đến `AX-10`)

### 3.1. Phân loại 3 Nhóm Tiêu chuẩn AX
1. **Universal AX (Áp dụng bắt buộc cho mọi phim):**
   - `AX-1` (Hook 30s đầu), `AX-3` (Giữ câu hỏi trung tâm), `AX-4`/`AX-5` (Khoảng lặng có sức nặng), `AX-6` (Minh bạch hồ sơ), `AX-7` (Nhân vật có danh tính cụ thể), `AX-8` (Chuyển cảnh điềm tĩnh), `AX-9` (Âm nhạc tiết chế), `AX-10` (Đúc kết nhân văn).
2. **Military Techniques (Kỹ thuật trục Tác chiến):** Bản đồ tác chiến 3 cấp, đối chiếu quyết định chỉ huy, tái dựng diễn biến chiến trường.
3. **Human Techniques (Kỹ thuật trục Con người):** Phục dựng mạch đời, bối cảnh xã hội, lời chứng và ký ức số phận.

### 3.2. Bảng Ràng buộc Kỹ thuật AX theo Trục Nội dung

| Tiêu chuẩn | Phim Tác chiến (*Military*) | Phim Con người (*Human*) | Ràng buộc kỹ thuật |
| :--- | :--- | :--- | :--- |
| **`AX-1` — Hook 30 giây** | Tình huống chiến trường, tín hiệu hiện trường hoặc mệnh lệnh quân sự sinh tử. | Khoảnh khắc đời người, biến cố cá nhân hoặc nghịch lý số phận. | **[BẮT BUỘC]** Giữ chân người xem bằng xung đột lịch sử thực tế, kịch tính phải lấy từ hồ sơ, không bịa. Ghi giá trị Intro (30 giây đầu, YouTube Studio) và so với ba video gần nhất; chưa đặt ngưỡng số ([S-2](../Research/S2_editorial-philosophy-review.md)). |
| **`AX-2` — Đổi góc nhìn** | Luân chuyển góc nhìn chiến thuật giữa các lực lượng hai phía mặt trận. | Chuyển góc nhìn giữa nhân vật, nhân chứng, hồ sơ lưu trữ và cộng đồng. | **[NGHIÊM CẤM] Cắt đổi theo đồng hồ cứng nhắc.** Khoảng 90–120s là gợi ý nhịp điệu; chỉ chuyển góc khi mạch thông tin đòi hỏi. |
| **`AX-3` — Bản đồ ba cấp** | Thiết yếu để định vị chiến dịch, tọa độ, hải đồ và hướng tiến quân ([D-108](../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)). | Chỉ dùng khi yếu tố địa lý hoặc hành trình di chuyển gắn liền với cuộc đời nhân vật. | Bản đồ phải tuân thủ chính sách biên giới và Visual Integrity `[RED-04]`. |
| **`AX-5` — Khoảng lặng** | Đặt sau đợt giao tranh dữ dội, một tổn thất lớn hoặc quyết định chỉ huy nặng nề. | Đặt sau một lời chứng cảm động, một mất mát đau thương hoặc một phát hiện tư liệu. | Cho phép người xem có 3–5 giây chiêm nghiệm trước khi chuyển sang diễn biến tiếp theo. |
| **`AX-10` — Đúc kết nhân văn** | Khái quát cái giá của cuộc chiến và hậu quả đối với thế hệ người lính. | Đúc kết về số phận con người, sức chịu đựng và cách nhân loại đối diện với quá khứ. | **[NGHIÊM CẤM]** Kết luận bằng các khẩu hiệu tuyên truyền sáo rỗng hoặc giáo điều đạo đức. |

---

## 4. Danh mục Hành vi Bị cấm Tuyệt đối (Strict Prohibitions)

- `[BAN-01]` **[NGHIÊM CẤM]** Sử dụng hình ảnh thi thể biến dạng, máu me kinh dị vi phạm chính sách kiểm duyệt YouTube.
- `[BAN-02]` **[NGHIÊM CẤM]** Phát ngôn kích động thù hận sắc tộc, quốc gia hoặc sử dụng từ ngữ miệt thị bất kỳ bên tham chiến nào.
- `[BAN-03]` **[NGHIÊM CẤM]** Bịa đặt hoặc suy diễn tâm lý nhân vật khi không có căn cứ tư liệu xác thực (vi phạm `[RED-03]`).
- `[BAN-04]` **[NGHIÊM CẤM]** Dùng công cụ tạo sinh (AI) để vẽ giả dạng ảnh tư liệu lịch sử hoặc chân dung thời chiến (vi phạm `[RED-04]`).
- `[BAN-05]` **[NGHIÊM CẤM]** Giản lược lịch sử thành chuyện thiện - ác giản đơn hoặc phán xét thay cho bằng chứng (vi phạm `[RED-02]`).

---

## 5. Bảng Kiểm Tự động cho Kịch bản (Script Pass/Fail Checklist)
Mỗi bản kịch bản tại Tầng 5 (`05_SCRIPT.md`) bắt buộc vượt qua 6 câu hỏi kiểm tra nhị phân:

- [ ] 1. Mở đầu kịch bản có thiết lập đúng Hook 30 giây (`AX-1`) theo đặc thù của trục nội dung đã chọn không?
- [ ] 2. Việc đổi góc nhìn (`AX-2`) có tự nhiên theo mạch câu chuyện, không bị cắt vụn cơ học không?
- [ ] 3. Nhịp phim (`[ED-PRIN-04]`) có cuốn hút, gợi hình, kịch tính từ hồ sơ mà không bịa thêm hay bi kịch hóa rẻ tiền (*melodrama*) không?
- [ ] 4. Mọi lời trích dẫn nhân chứng và nhận định học thuật có được nêu rõ chủ thể phát ngôn theo `[ED-PRIN-05]` không?
- [ ] 5. Tác phẩm có giữ đúng ranh giới cấm `[BAN-01]` đến `[BAN-05]` không?
- [ ] 6. Phần kết (`AX-10`) có đạt được chiều sâu đúc kết nhân văn, tôn trọng phẩm giá con người không?
