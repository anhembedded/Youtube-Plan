# Hướng Dẫn Thiết Kế Thumbnail & Công Thức Hook Kênh "Where They Stood" (`AMN-13`)

Tài liệu chuẩn hóa hệ thống hình ảnh đại diện (Thumbnail / Cover) và cấu trúc Tiêu đề + Hook kéo lượt nhấp (CTR) cho toàn bộ các tập phim của ngách **AMN-13 (Where They Stood: Vietnam War)**, áp dụng cho cả bản dài (16:9) và bản ngắn (9:16 Shorts / Reels / TikTok).

---

## 1. Bản chất của Hook Lịch sử YouTube (Tại sao các tiêu đề thông tin đơn thuần thất bại?)

> [!IMPORTANT]
> **Quy luật "Story Gap" của YouTube:** Khán giả không nhấp vào video để đọc một dòng tóm tắt thông tin trung lập (như *"Sự kiện Vịnh Bắc Bộ 1964"* hay *"Hai bản đọc, một báo cáo"*). Họ nhấp vào vì có một **Khoảng trống nhận thức (Curiosity Gap)** hoặc một **Nghịch lý chấn động** giữa những gì họ từng biết và sự thật vừa được phơi bày.

### 1.1. Quy tắc Vàng: Cân bằng giữa Hook Tò mò & Điểm neo Bối cảnh (Context Anchor)

> [!IMPORTANT]
> **Nếu Thumbnail hoặc Tiêu đề chỉ có chữ giật gân (như "IT NEVER HAPPENED" hay "THE FATAL LIE") mà thiếu mất Từ khóa Bối cảnh ("VIETNAM WAR", "GULF OF TONKIN 1964"):**
> Khán giả lướt qua trang chủ sẽ không nhận diện được đề tài lịch sử, dễ tưởng là một sự kiện hư cấu hoặc chiến tranh Trung Đông/Thế chiến 2.
> 
> **Công thức chuẩn quốc tế (Context Anchor + Curiosity Gap):**
> 1. **Trên Thumbnail:** Bắt buộc có **Huy hiệu Bối cảnh (Context Badge)** nhỏ, sắc sảo ở góc trên: `GULF OF TONKIN · 1964` hoặc `VIETNAM WAR ARCHIVES` (viền chỉ đồng cổ `Battlefield Bronze`), đi kèm văn bản công điện đánh máy rõ tiêu đề `REPORT: GULF OF TONKIN · AUGUST 1964`.
> 2. **Trên Tiêu đề (Title):** Phải lồng ghép trực tiếp các từ khóa chủ lực `Vietnam War` hoặc `Gulf of Tonkin 1964` vào sau câu Hook:
>    - `The Declassified Lie That Started the Vietnam War`
>    - `The Attack That Never Happened: Gulf of Tonkin 1964`
>    - `Two Words That Dragged America Into Vietnam (Tonkin 1964)`

### Ma trận 4 Công thức Hook Thực chiến cho Kênh Tài liệu Chiến tranh

| Công thức | Tâm lý kích hoạt | Ví dụ Tiêu đề (Title) | Chữ trên Thumbnail (Text) |
| :--- | :--- | :--- | :--- |
| **1. The Impossible Lie<br>(Nghịch lý & Dối trá)** | Nghi ngờ thể chế, tò mò về sự thao túng tầm vĩ mô | `The Declassified Cable That Fabricated a War`<br>*(Bức điện giải mật đã thêu dệt nên một cuộc chiến)* | **IT NEVER HAPPENED.**<br>*(Chưa từng xảy ra)* |
| **2. The Micro-Trigger<br>(Cái sảy nảy cái ung)** | Sự phi lý tột cùng: một chi tiết vụn vặt kéo sập cả thế giới | `Two Words That Dragged America Into Vietnam`<br>*(Hai chữ kéo nước Mỹ lún sâu vào Việt Nam)* | **ONE WORD.<br>10 YEARS OF WAR.** |
| **3. The Phantom Threat<br>(Bóng ma trong bóng tối)** | Căng thẳng quân sự nghẹt thở, sự hoang tưởng của hỏa lực | `They Went to War Over an Attack That Never Happened`<br>*(Họ phát động chiến tranh vì một đòn tấn công không có thật)* | **THE FATAL MISTAKE.**<br>*(Sai lầm chí mạng)* |
| **4. The Hidden Archive<br>(Bí mật giải mật bị vùi lấp)** | Cảm giác độc quyền, sự thật bị giấu kín 40 năm | `The 9-Word Translation America Tried to Hide`<br>*(Bản dịch 9 chữ nước Mỹ cố chôn giấu suốt 40 năm)* | **TOP SECRET // 40 YEARS** |

---

## 2. Hệ thống Hình Mẫu Thumbnail Toàn Kênh (Thumbnail Templates)

Toàn bộ các file mẫu độ phân giải cao đã được xuất vào thư mục: [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Art/`](Art/).

### 2.1. Bản Dài 16:9 (YouTube Main — 1920×1080)

1. **Mẫu A — The Declassified Dossier (Hồ sơ Mật & Giấy Ngà Bị Bôi Đen):**
   - **Tệp:** `thumbnail-template-16x9-A-declassified.jpg`
   - **Bố cục:** Bên trái là trang tài liệu gốc đóng dấu mật với vệt băng đen che chữ (Redacted Bar). Bên phải là chân dung Tổng thống LBJ hoặc nhân vật chủ chốt chìm trong nền đen đồng cổ.
   - **Chữ chính:** `IT NEVER HAPPENED.` (Vàng đồng tương phản trên nền than).
   - **Dòng phụ:** `The 9 Words That Fabricated a War`.

2. **Mẫu B — The Tactical Radar & Gunfire (Màn hình Radar & Bóng ma Đêm):**
   - **Tệp:** `thumbnail-template-16x9-B-radar-phantom.jpg`
   - **Bố cục:** Màn hình radar xanh lân tinh quét giữa biển đêm, bên phải là bóng chiến hạm khai hỏa pháo sáng loang vệt đỏ.
   - **Chữ chính:** `THE FATAL MISTAKE.` (Đỏ cảnh báo chiến tranh).
   - **Dòng phụ:** `Firing at Ghosts in the Dark`.

---

### 2.2. Bản Ngắn 9:16 (YouTube Shorts / Facebook Reels / TikTok Cover — 1080×1920)

Quy tắc sống còn của bản dọc: **Vùng an toàn (Vertical Safe Zone)**:
- 15% trên cùng: Không để chữ sát mép trên để tránh thanh trạng thái điện thoại.
- 25% dưới cùng: Tuyệt đối không để chữ vì là nơi chứa tiêu đề Shorts, tên kênh, nút Like, Share, Remix.
- Toàn bộ hook chính dồn vào khoảng **tọa độ Y từ 150px đến 450px** và **khung tài liệu nổi bật ở giữa màn hình (900px đến 1150px)**.

1. **Mẫu Dọc A — One Word, 10 Years of War:**
   - **Tệp:** `thumbnail-template-9x16-A-one-word.jpg`
   - **Top Hook:** Huy hiệu đỏ `SECRET ARCHIVES`, dòng chữ lớn cực nét `ONE WORD. 10 YEARS OF WAR.`
   - **Center Card:** Hộp viền vàng đồng trích nguyên văn: `"Sacrificed Two Comrades" -> "Two Ships"`.
   - **Bottom Tag:** `The Lie That Trapped America`.

2. **Mẫu Dọc B — The Phantom Sea (Đại dương Trống rỗng):**
   - **Tệp:** `thumbnail-template-9x16-B-empty-ocean.jpg`
   - **Top Hook:** Huy hiệu radar lục `GULF OF TONKIN 1964`, dòng chữ `EMPTY OCEAN. FULL SCALE WAR.`
   - **Center Card:** Trích nhật ký sĩ quan sonar: `No Boats Sighted. Freak Weather.`
   - **Bottom Tag:** `They Fired at Nothing for 2 Hours`.

---

## 3. Nguyên tắc Phối Hợp Thumbnail + Title (Quy tắc "Không Lặp Lại")

> [!WARNING]
> Không bao giờ chép lại nguyên văn tiêu đề lên Thumbnail! Nếu Tiêu đề ghi *"The Declassified Cable That Fabricated a War"* mà Thumbnail cũng ghi *"The Declassified Cable That Fabricated a War"*, bạn đã lãng phí 50% cơ hội thu hút người xem.

- **Thumbnail đưa ra CÂU ĐỐ / NGHỊCH LÝ:** `IT NEVER HAPPENED.`
- **Tiêu đề đưa ra NGỮ CẢNH & HẬU QUẢ:** `The Declassified Cable That Fabricated a War`
- **Kết quả tâm lý:** Khán giả tự hỏi: *"Cái gì chưa từng xảy ra? Tại sao một bức điện lại dựng nên cả một cuộc chiến?"* -> **Tỉ lệ nhấp (CTR) tăng vọt.**

---

## 4. Quy chuẩn Bắt buộc Khi Xuất bản Mọi Tập Mới (`publish-video`)

1. **Khảo sát video thực tế trên YouTube trước khi chốt Title & Thumbnail:** Không thiết kế theo phỏng đoán chung chung; trợ lý bắt buộc phải mở/tìm trực tiếp các video tài liệu chiến tranh Việt Nam / cùng đề tài đang chạy thật trên YouTube (`Real Time History`, `Johnny Harris`, `Our History`, `PBS`, `The Life Guide`, v.v.) và đối chiếu lại bộ `photo-set/` của tập trước (`gulf-of-tonkin-1964`) để chọn bố cục, bảng màu, số chữ (0–4 từ) và tránh đè góc phải dưới (vùng tem thời lượng `MM:SS`).
2. **Thumbnail là một bước bắt buộc trong pha xuất bản (`publish-video`):** Mỗi tập dài 16:9 tiếng Anh phải xuất đủ **3 phương án Thumbnail A/B/C (`1920 × 1080`)** cho *YouTube Studio Test & Compare* (kèm `thumbnail_16x9.jpg` mặc định theo Slot 1) vào cả `photo-set/` và `long/en/publish/` bằng tư liệu ảnh/văn bản lưu trữ sạch quyền của chính tập phim (không dùng ảnh AI).
