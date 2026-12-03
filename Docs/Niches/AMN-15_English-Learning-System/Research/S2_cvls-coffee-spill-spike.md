# Spike `S-2` — Kiểm chứng Animation & Độ hiểu `CVLS` `15–20 giây` (*Gemma × Cap: Coffee Spill*) (`AMN-15`)

| Trường | Giá trị |
| :--- | :--- |
| **Mã Spike** | `AMN-15 S-2` (nối tiếp [Spike `S-1` giọng AI & QA](S1_voice-and-linguistic-qa.md)) |
| **Phiên bản & Ngày** | `0.1` (`2026-12-03`) — Blueprint ready, chờ thực thi `EPIC-038D` & `EPIC-038E` |
| **Quyết định mở khóa** | [D-206](../../../Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) ([SRC-549](../../../README.md#7-source-register)) — thực nghiệm hẹp trước khi mở khóa Pilot 01 (`EPIC-038B`) hoặc xây thư viện `CVLS` mở rộng |
| **Phục vụ kiểm chứng** | `A38` (*hiểu không cần bản dịch*), `A40` (*nguyên bản chống Inauthentic Content*), `A41` (*ngữ điệu đối lập Gemma × Cap*), `A43` & `KPI-7` (*giờ làm thực tế dưới trần `C3`*), `R-42`, `R-43`, `R-44`, `R-47` |
| **Tham chiếu gốc** | [CVLS `v0.1`](Comic-Visual-Language-System_CVLS.md) · [Character Consistency Bible `v1.1`](../Channel/visual-references/Character-Consistency-Bible.md) (`BP-20`) · `BP-01` (`Gemma`), `BP-02` (`Cap`), `BP-09`, `BP-19` ([visual-references](../Channel/visual-references/README.md)) · [Sample `M-01 v0.2`](Sample_Show-Dont-Explain_I-Didnt-Mean-To.md) |

---

## 1. Câu hỏi kiểm chứng & Tiêu chí Đạt/Dừng (`4` biến số thực nghiệm)

Trước khi đầu tư làm cả một tập Pilot dài (`4–10` phút) hay xây thư viện component lớn, đoạn video ngắn **`15–20 giây` (`1920×1080 @ 24 fps`)** này phải trả lời bằng sản phẩm thật `4` câu hỏi:

| Mã | Câu hỏi cần đo | Cách kiểm chứng | Ngưỡng Đạt (`Pass`) / Điều kiện Dừng (`Stop`) |
| :--- | :--- | :--- | :--- |
| **`S2-Q1` (Visual Feel)** | Kết hợp `Minimum Viable CVLS` trên `vidkit.comic` thuần Python ([D-207](../../../Decisions/D-207_vidkit-comic-module-and-character-bundles.md)) có tạo ra cảm giác *"truyện tranh sống động có cảm xúc"* (*Level 3 look trên hạ tầng Level 2*) thay vì slideshow ảnh tĩnh không? | Owner xem trực tiếp bản `.mkv` `15–20s` có đầy đủ âm thanh | **Đạt:** Owner xác nhận nhịp dựng, bong bóng thoại, va chạm và *deadpan* đạt chất lượng mong muốn. |
| **`S2-Q2` (Consistency & Cutout)** | Tách nền `RGBA` cho tóc hai màu của `Gemma`, kính/áo khoác của `Cap` và giữ tỷ lệ chiều cao `164 cm` vs `182 cm` (`BP-20`) qua `4` nhịp cắt có bị lem viền hoặc lệch nhân vật không? | Kiểm tĩnh `4` khung chính (`EPIC-038D`) + chạy `video-review` trên bản dựng (`EPIC-038E`) | **Đạt:** `0` lỗi viền trắng bẩn, mặt và tỷ lệ khớp `Character Consistency Bible v1.1`, giữ nguyên giải phẫu người lớn (`R-47`). |
| **`S2-Q3` (`A38` Comprehension)** | Khi **tắt hoàn toàn phụ đề tiếng Việt** và tuân thủ *Quy tắc Tách nhịp Nghe – Nhìn*, người xem `A2→B1` có hiểu ngay nghĩa `"I didn't mean to!"` (vô tình làm đổ, không cố ý) và câu đùa tỉnh bơ của `Cap` không? | Đưa clip không phụ đề cho người học mục tiêu xem và hỏi lại ý nghĩa tình huống | **Đạt:** Hiểu đúng sự đối lập giữa *ý định lấy đồ/xoay người* và *sự cố đổ nước*, không nhầm thành cố tình hay xin lỗi xã giao chung chung. |
| **`S2-Q4` (`A43` / `KPI-7` Time-box)** | Chuẩn bị asset + lập trình/ghép cảnh cho `15–20 giây` tốn bao nhiêu giờ thực tế của AI và của Owner? Khi ngoại suy lên tập `4–6 phút` (có tái sử dụng component), có nằm trong phần tải bền vững của `C3 = 35 giờ/tuần` chia `4` ngách không? | Ghi nhật ký bấm giờ thật từng khâu ở `EPIC-038D` & `EPIC-038E` | **Dừng/Chỉnh nếu:** Công chuẩn bị asset thủ công cho `15s` quá lớn khiến ngoại suy `1` tập dài vượt trần phân bổ tuần của `AMN-15` (`R-42`). |

---

## 2. Kịch bản Đạo diễn `4` Nhịp (*Setup → Impact → Reaction → Deadpan Payoff*, `~15 giây`)

- **Bối cảnh:** Bàn gỗ gần cửa sổ tại *The Corner Café* (`BP-09`, `BP-15`, `BP-19`).
- **Nhân vật & Tỷ lệ (`BP-20`):** **Gemma** (`23` tuổi, `164 cm`, `7.25` đầu, *Y2K Maximalist*) và **Cap** (`26` tuổi, `182 cm`, `7.75` đầu, *Dark Academia*). Không dùng nhân vật thứ ba để tận dụng ngay cặp giọng `Jessica` + `Mark` đã được Owner duyệt ở `S-1`.

| Nhịp & Thời lượng | Bố cục Khung (`CVLS-P`) | Hình ảnh & Chuyển động (`Layer 01..06`) | Bong bóng, Chữ & Âm thanh (`Layer 07` + Audio) | Tuân thủ *Tách nhịp Nghe – Nhìn* |
| :--- | :--- | :--- | :--- | :--- |
| **Beat 1 — Setup & Intention**<br>`0.0s – 3.2s` (`3.2s`) | **Full Bleed** (`16:9` quán cà phê ấm áp, `Layer 04` có hơi nước nhẹ) | `Cap` ngồi gõ laptop tập trung; `Gemma` đứng cạnh bàn (`thấp hơn rõ theo chuẩn 164 vs 182 cm`), mắt tươi cười nhìn sang hộp khăn giấy/túi xách bên cạnh (**thể hiện rõ ý định không nhắm vào ly cà phê**, `QA-6`) rồi xoay người vươn tay. | Nhạc nền lo-fi quán cà phê êm nhẹ + tiếng gõ phím nhẹ. Chưa có thoại, chưa có bong bóng chữ. | Thiết lập rõ `Intention` bằng mắt nhìn và hướng tay trước khi tai nạn xảy ra. |
| **Beat 2 — Impact**<br>`3.2s – 4.4s` (`1.2s`) | **Diagonal Split + Inset Panel** (cắt chéo khuỷu tay chạm ly + khung lớn chiếc cốc nghiêng bắn nước) | `2` khung *Impact Frame* tương phản mạnh lúc chạm $\rightarrow$ `Speed Lines` hướng tâm + vệt cà phê đá văng ra sát mép bàn phím (`Layer 02` cốc & nước tách rời); rung camera ngắn `180 ms` + *Dutch Tilt* nhẹ `4°`. | Chữ tượng thanh **`SPLASH!`** bung nghiêng theo vệt nước; tiếng va cốc + tiếng nước đổ sắc nét; nhạc nền khựng nhỏ lại. **Không đặt lời thoại tiếng Anh đè lên giây nổ này.** | Toàn bộ hiệu ứng mạnh nổ xong trong `1.2s` *trước* khi nhân vật mở miệng nói. |
| **Beat 3 — Emotional Reaction**<br>`4.4s – 8.6s` (`4.2s`) | **Panel Breaking Close-up** (khung cận `Gemma` hoảng hốt, đầu/tóc hơi vươn qua viền khung trắng) | Hậu cảnh quán cà phê chuyển nhanh sang tông hồng–đỏ ngượng ngùng (*Color Shift*, `Gemma signature`) + `1` giọt mồ hôi & dấu giật mình nhỏ góc thái dương (`Manpu`). Sau `0.4s` chuyển nền, khung giữ ổn định vào nét mặt hối lỗi của `Gemma`. | Giọng `Gemma` vang lên rõ ràng: **`"Oh no! I'm so sorry—I didn't mean to!"`**. Bong bóng thoại viền gai nhẹ (*Panic bubble*) hiện gọn cạnh vai với câu cốt lõi **`I didn't mean to!`**. | Khi `Gemma` phát âm cụm mục tiêu, camera và nền đã dừng nhấp nháy để người học nghe và đọc biểu cảm trọn vẹn. |
| **Beat 4 — Deadpan Payoff**<br>`8.6s – 15.0s` (`6.4s`) | **Full Bleed / Geometric Clean Cut** (khung cân đối thẳng thớm theo *Cap signature*) | Cắt sang `Cap`. **Tắt hẳn nhạc nền (`BGM hard cut`)** trong `1.0s` im lặng tuyệt đối — mặt `Cap` giữ nguyên vẻ điềm tĩnh tỉnh bơ (*Deadpan*), giọt cà phê nhỏ xuống mép bàn. Sau đó tay `Cap` nhẹ nhàng kéo chiếc laptop đang ướt sang một bên và đặt chiếc laptop dự phòng từ cặp da lên bàn. | `Cap` nói giọng khô, trầm tĩnh: **`"Good thing I brought a spare laptop."`** (`Không` cần bong bóng thoại màu mè, chỉ giữ biểu cảm tĩnh). Cuối nhịp (`13.8–15.0s`) bật nhẹ `1` nốt bass lo-fi khép cảnh (*Freeze Frame* nhẹ). | Khoảng lặng `1.0s` trước thoại làm nổi bật hoàn toàn sắc thái hài *deadpan* của `Cap` mà không cần giải thích. |

---

## 3. Văn bản Xuất thẳng cho **ElevenLabs Text-to-Dialogue** (`D-006`)

*(Tuân thủ quy chuẩn đã khóa ở `S-1`: tên giọng/nhân vật đặt **ngoài** khung mã; bên trong mỗi khung copy chỉ chứa `[tag diễn xuất]` và lời thoại tiếng Anh.)*

**Lượt 1 — Gemma (`Jessica - Playful, Bright, Warm`):** *(dùng cho Beat 3, khoảng `4.6s – 8.2s`)*
```text
[gasps softly, panicked, genuinely apologetic]
Oh no! I'm so sorry—I didn't mean to!
```

**Lượt 2 — Cap (`Mark - Natural Conversations`):** *(dùng cho Beat 4 sau `1.0s` im lặng, khoảng `9.6s – 13.5s`)*
```text
[calm pause, completely deadpan, dry humor]
Good thing I brought a spare laptop.
```

---

## 4. Danh mục Tài sản Tối thiểu Cần Chuẩn bị ở `EPIC-038D` (`Master Scene First`)

Không tạo dư thừa ngoài nhu cầu của `15` giây này:
1. **`bg_cafe_table_1080p.png`:** Nền sạch quán cà phê *The Corner Café* (không dính nhân vật hay chiếc cốc trên bàn), mở rộng thêm `10%` biên để camera lắc/zoom không hở mép.
2. **`chr_gemma_reach.png` & `chr_gemma_panic_closeup.png` (`RGBA`):** `2` tư thế/cận mặt của `Gemma` khớp tỷ lệ `164 cm / 7.25 heads` và màu tóc/trang phục của `BP-01`, có viền mực sạch không lem alpha.
3. **`chr_cap_typing.png` & `chr_cap_deadpan_spare.png` (`RGBA`):** `2` trạng thái của `Cap` khớp `182 cm / 7.75 heads` và kính/áo khoác của `BP-02` (`1` dáng đang làm việc, `1` dáng tỉnh bơ đặt chiếc laptop thứ hai).
4. **`prop_iced_coffee_upright.png`, `prop_iced_coffee_tilt.png`, `fx_coffee_splash.png`, `fx_manpu_sweat.png` (`RGBA`):** `4` tệp đạo cụ/hiệu ứng vẽ rời (`prop_iced_coffee_*` có nắp vòm nhựa trong suốt `alpha ~23%`).
5. **Tệp âm thanh:** `2` file thoại xuất từ ElevenLabs (`Lượt 1` + `Lượt 2`), `2` SFX có sẵn/tự tạo sạch bản quyền (`tiếng chạm cốc/nước đổ`, `tiếng đặt laptop`) và `1` vòng lặp nhạc nền lo-fi ngắn không bản quyền.

---

## 5. Nhật ký Đo Giờ & Nghiệm thu *(điền khi thực thi `EPIC-038D` & `EPIC-038E`)*

| Khâu thực hiện | Giờ của AI / Máy | Giờ của Owner | Ghi chú & Vấn đề phát sinh |
| :--- | :-: | :-: | :--- |
| Chuẩn bị & tách nền bộ asset + ghép tĩnh `4` khung (`EPIC-038D`) | `~0.6 giờ` | `~0.08 giờ` *(gen lại `chr_gemma_panic_closeup`, `chr_gemma_reach`, `prop_iced_coffee_upright`)* | Hoàn tất `9/9` PNG sắc nét (`< 3 MB/tệp`), nắp nhựa trong suốt & `composite_4beats_preview.png` đã xử lý toàn bộ lỗi QA hình ảnh. |
| Tạo `2` lượt thoại ElevenLabs (`D-006`) | `~0.05 giờ` *(chuẩn bị text)* | `TODO` *(Owner bấm tạo 2 file)* | `2` khối Dialogue `Jessica + Mark` đã khóa sẵn ở §3. |
| Lập trình `Minimum Viable CVLS` trên `vidkit.comic` & render `.mkv` (`EPIC-038E`) | `TODO → EPIC-038E` | `TODO → EPIC-038E` | — |
| **Tổng cộng cho `15s` & ước tính ngoại suy sang `1` tập `4–6 phút`** | `TODO → EPIC-038E` | `TODO → EPIC-038E` | Đối chiếu trần phân bổ của `AMN-15` trong `C3 = 35 giờ/tuần` |
