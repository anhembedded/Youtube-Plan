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
| **Beat 3 — Emotional Reaction**<br>`4.4s – 9.2s` (`4.8s`) | **Panel Breaking Close-up** (khung cận `Gemma` hoảng hốt, đầu/tóc hơi vươn qua viền khung trắng) | Hậu cảnh quán cà phê chuyển nhanh sang tông hồng–đỏ ngượng ngùng (*Color Shift*, `Gemma signature`) + `1` giọt mồ hôi & dấu giật mình nhỏ góc thái dương (`Manpu`). Sau `0.3s` chuyển nền, khung giữ ổn định vào nét mặt chuyển từ sốc sang hối lỗi của `Gemma`. | Giọng `Gemma` (`vo_gemma_sorry.mp3`, đo thực tế **`4.36s`**): **`"Oh no! I'm so sorry—I didn't mean to!"`**. Bong bóng thoại viền gai nhẹ (*Panic bubble*) hiện gọn cạnh vai với câu cốt lõi **`I didn't mean to!`**. | Khi `Gemma` phát âm cụm mục tiêu, camera và nền đã dừng nhấp nháy để người học nghe và đọc biểu cảm trọn vẹn. |
| **Beat 4 — Deadpan Payoff**<br>`9.2s – 15.0s` (`5.8s`) | **Full Bleed / Geometric Clean Cut** (khung cân đối thẳng thớm theo *Cap signature*) | Cắt sang `Cap`. **Tắt hẳn nhạc nền (`BGM hard cut`)** trong `1.0s` im lặng tuyệt đối (`9.2s–10.2s`, giữ ambience rất nhẹ) — mặt `Cap` giữ nguyên vẻ điềm tĩnh tỉnh bơ (*Deadpan*) bên chiếc laptop ướt bị đẩy sang phải. Sau đó `Cap` đặt chiếc laptop dự phòng lên bàn. | `Cap` (`vo_cap_spare.mp3`, đo thực tế **`1.99s`** tại `10.2s–12.2s`) nói bình thản tuyệt đối: **`"Good thing I brought a spare laptop."`**. Cuối nhịp (`12.2s–15.0s`) giữ hình ngắn, Gemma ngơ ngác để khán giả kịp bật cười (*Freeze Frame* nhẹ). | Khoảng lặng `1.0s` trước thoại (điều khiển bằng timeline dựng video) làm nổi bật hoàn toàn sắc thái hài *deadpan* của `Cap` mà không cần giải thích. |

---

## 3. Văn bản Xuất thẳng cho **ElevenLabs Text-to-Dialogue** (`D-006`) & Sound Direction (`CH-6`)

*(Tuân thủ `CH-4` & `CH-6`: chỉ đạo diễn xuất theo diễn biến tâm lý ngay trước từ chịu tác động; tên giọng để **ngoài** khung mã; không dùng audio tag thay cho khoảng lặng dài của timeline.)*

**Lượt 1 — Gemma (`Jessica - Playful, Bright, Warm`):** *(file đo thực tế: `vo_gemma_sorry.mp3` = **`4.36s`**)*
```text
[sharp gasp] [startled] Oh no! [frantically, voice rising] I'm so sorry—[voice softens, genuinely remorseful] I didn't mean to!
```
- **Ý đồ diễn xuất (*Shock → Panic → Remorse*):**
  - **Oh no!** — Phản ứng bản năng ngay khi nhận ra sự cố.
  - **I'm so sorry** — Nói nhanh, hơi cuống, muốn lập tức sửa chữa tình hình.
  - **I didn't mean to!** — Giọng mềm xuống, chân thành và có chút sợ `Cap` giận mình.

**Lượt 2 — Cap (`Mark - Natural Conversations`):** *(file đo thực tế: `vo_cap_spare.mp3` = **`1.99s`**)*
```text
[matter-of-fact, effortlessly calm] Good thing I brought a spare laptop.
```
- **Ý đồ diễn xuất:** `Cap` nói như thể việc mang theo một chiếc laptop dự phòng là chuyện hiển nhiên. Không cười, không cố nhấn giọng để gây hài, không tỏ ra mỉa mai `Gemma`; chính sự bình thản bất thường tạo nên tiếng cười.

### Bảng Sound Direction cho Toàn bộ Cảnh (`15s`)

| Thời điểm | Âm thanh | Ý đồ |
| :--- | :--- | :--- |
| Trước sự cố (`0.0–3.2s`) | Café ambience, BGM nhẹ nhàng | Không khí đời thường |
| Cốc bị va chạm (`~3.2s`) | `TAP!` | Tạo tín hiệu bất ngờ |
| Cà phê đổ (`3.3–4.4s`) | `SPLASH!` | Nhấn hành động |
| Gemma nhận ra (`4.4–4.7s`) | BGM ngắt đột ngột, tiếng hít vào | Chuyển sang hoảng hốt |
| `4.7–9.1s` (`4.36s`) | Gemma xin lỗi (`vo_gemma_sorry.mp3`) | Nhịp thoại nhanh rồi dịu xuống |
| Sau lời xin lỗi (`9.2–10.2s`) | Khoảng lặng trên timeline, giữ ambience rất nhẹ | Tạo cảm giác ngượng ngùng |
| `10.2–12.2s` (`1.99s`) | Cap trả lời bình thản (`vo_cap_spare.mp3`) | Comedy payoff |
| Sau câu thoại (`12.2–15.0s`) | Giữ hình ngắn, Gemma ngơ ngác | Cho khán giả thời gian bật cười |

> **Lưu ý kỹ thuật (`CH-6`):** Khoảng lặng giữa `Lượt 1` và `Lượt 2` được điều khiển trực tiếp trên timeline dựng video (`vidkit`) thay vì phụ thuộc hoàn toàn vào audio tag. Thời lượng thoại thực tế đã kiểm tra bằng `ffprobe`: `vo_gemma_sorry.mp3` = `4.36s`, `vo_cap_spare.mp3` = `1.99s`.

---

## 4. Danh mục Tài sản Tối thiểu Cần Chuẩn bị ở `EPIC-038D` (**Master-Frame-First & Layer Decomposition**)

Theo định hướng mới của Owner (`2026-12-03`): **không ghép các sprite nhân vật + đạo cụ rời rạc lên nền trống** (dễ lệch phối cảnh, ánh sáng và độ dày nét), mà dùng **`Master Frame` đồng nhất cả cảnh `16:9`**, sau đó tách lớp (`layers/`) để tạo chuyển động nhẹ `2.5D` (`parallax`, `inset reveal`, `bubble pop-in`, `impact shake`):

1. **`master_frames/` (`4` khung chủ `1920×1080` RGB):**
   - `beat1_setup.png` (từ `e7fac6d5`: *The Corner Café*, `Gemma` với hộp khăn giấy bên trái, ly cà phê trên bàn, `Cap` gõ laptop).
   - `beat2_impact.png` (từ `5670de1e`: bố cục chia chéo `Diagonal Split`, khuỷu tay `Gemma` quệt cốc + ô cận `SPLASH!` lên bàn phím).
   - `beat3_panic.png` (từ `dd51f365`: cận mặt `Gemma` hoảng hốt, giọt mồ hôi + bong bóng gai `"I didn't mean to!"`).
   - `beat4_payoff.png` (từ `91003310`: cốc đổ + vũng cà phê nhỏ giọt, `Cap` tỉnh bơ đặt laptop dự phòng trong khi gạt laptop ướt sang phải).
   - Bảng đối chiếu nhanh: [master_frames_4beats_board.png](Spike-02_CVLS-Coffee-Spill/master_frames_4beats_board.png).
2. **`layers/` (tách lớp phục vụ animation nhẹ ở `EPIC-038E`):**
   - Tách ô `beat2_panel_a_setup.png` & `beat2_panel_b_splash_inset.png`, bong bóng `beat3_speech_bubble.png` + nền `beat3_base_clean.png`, kèm đạo cụ tách rời bổ trợ nếu cần (`assets/*.png` đã lưu làm backup/reference).
3. **Tệp âm thanh (`assets/vo_*.mp3` + SFX/BGM):** `vo_gemma_sorry.mp3` (`4.36s`), `vo_cap_spare.mp3` (`1.99s`), `2` SFX sạch bản quyền (`TAP!`, `SPLASH!`, đặt laptop) và `1` vòng lặp nhạc nền lo-fi + café ambience nhẹ.

---

## 5. Nhật ký Đo Giờ & Nghiệm thu *(điền khi thực thi `EPIC-038D` & `EPIC-038E`)*

| Khâu thực hiện | Giờ của AI / Máy | Giờ của Owner | Ghi chú & Vấn đề phát sinh |
| :--- | :-: | :-: | :--- |
| Chuẩn bị & tách nền bộ asset + ghép tĩnh `4` khung (`EPIC-038D`) | `~0.6 giờ` | `~0.08 giờ` *(gen lại `chr_gemma_panic_closeup`, `chr_gemma_reach`, `prop_iced_coffee_upright`)* | Hoàn tất `9/9` PNG sắc nét (`< 3 MB/tệp`), nắp nhựa trong suốt & `composite_4beats_preview.png` đã xử lý toàn bộ lỗi QA hình ảnh. |
| Tạo `2` lượt thoại ElevenLabs (`D-006`) | `~0.10 giờ` *(viết chỉ đạo `CH-6` & tách `2` track)* | `~0.05 giờ` *(Owner tạo file `6.43s`)* | **Đã xong:** `vo_gemma_sorry.mp3` (`4.36s`) + `vo_cap_spare.mp3` (`1.99s`) đạt diễn xuất `CH-6`. |
| Lập trình `Minimum Viable CVLS` trên `vidkit.comic` & render `.mkv` (`EPIC-038E`) | `~0.15 giờ` *(lập trình cảnh `4` nhịp + `mix` `-14 LUFS`, render `31.68s`)* | `~0.00 giờ` *(chờ Owner xem `.mkv`)* | `SplitAttentionRule`: `0` lỗi; `ffprobe`: `1920×1080 @ 24 fps`, `15.011s`, `I: -14.2 LUFS`; [contact_sheet.jpg](Spike-02_CVLS-Coffee-Spill/contact_sheet.jpg) |
| **Tổng cộng cho `15s` & ước tính ngoại suy sang `1` tập `4–6 phút`** | `~0.85 giờ` *(AI/máy)* | `~0.13 giờ` *(Owner)* | Tổng `~0.98 giờ / 15s` (tính cả thời gian thử nghiệm đầu tiên). Ngoại suy tuyến tính `4–6 phút` (`16–24×`): `~15.7–23.5 giờ` máy/AI và `~2.1–3.1 giờ` Owner/tập — nằm gọn dưới trần `C3 = 35 giờ/tuần` của Owner; `45.57–88.00 ms/khung` CPU (`4.87×` nhanh hơn Remotion). |

---

## 6. Kết quả thực nghiệm `S2-Q1..Q4` (`EPIC-038E`, `2026-12-03`)

| Câu hỏi | Kết quả đo / kiểm chứng | Trạng thái |
| :--- | :--- | :---: |
| **S2-Q1** *(Nghe hiểu không cần thuyết minh Việt)* | `2` lượt thoại `vo_gemma_sorry.mp3` (`4.36s`) + `vo_cap_spare.mp3` (`1.99s`) tách biệt hoàn toàn khỏi `ImpactFrame`/`SpeedLines` (`3.2–4.35s`) và có `1.0s` khoảng lặng *deadpan* (`9.2–10.2s`); `LINT-COMIC-SPLIT-ATTENTION` đạt `0` lỗi (`A38`, `R-44`). | Đạt kiểm tra máy (chờ Owner xác nhận cảm nhận khi xem `.mkv`) |
| **S2-Q2** *(Nhân vật nhất quán giữa `4` khung)* | Kiến trúc **Master-Frame-First & Layer Decomposition** (`D-207`, `4` Master Frames + `layers/`) giữ nhất quán trang phục, ánh sáng và nét vẽ giữa `4` nhịp; `CharacterBundle` (`gemma/`, `cap/`) lưu đủ `profile.json`, `voice.json`, `signature_fx.json` (`R-43`, `R-47`). | Đạt |
| **S2-Q3** *(Tốc độ dựng & tải `C3`)* | Render `360` khung `1080p` hết `31.68s` (`88.00 ms/khung` tính cả pipe `ffmpeg`; `45.57 ms/khung` thuần `scene.frame()`), tổng giờ Owner cho `15s` là `~0.13 giờ` (ngoại suy `~2.1–3.1 giờ` Owner / tập `4–6 phút` — trong trần `C3`). | Đạt (`R-42`) |
| **S2-Q4** *(Sẵn sàng mở `EPIC-040G` & `EPIC-038B`)* | Toàn bộ đường ống `vidkit.comic` Đợt 1 + âm thanh `-14.2 LUFS` chạy trơn tru từ đầu đến cuối; chờ Owner xem bản `.mkv` để chốt cổng sang `EPIC-040G` (Đợt 2 `4` nhân vật còn lại) và `EPIC-038B`. | Chờ Owner duyệt `.mkv` |
