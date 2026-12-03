# Kiến trúc Sản xuất Video Dài 16:9 — Song kiếm chung một vỏ (`36.25.1452a–c`)

| Field | Value |
| :--- | :--- |
| Định dạng | Video ngang 16:9 (`1920 × 1080`, 30 fps, H.264) |
| Thời lượng mục tiêu | **8 đến 15 phút** (Chuẩn kích hoạt Mid-roll Ads của YouTube theo [D-114](../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)) |
| Ngách & Kênh | `AMN-8` — Objects of Asia |
| Hiện vật chính | *Double Sword with Scabbard*, The Metropolitan Museum of Art, New York (`36.25.1452a–c`, `SRC-413`) |
| Nguồn đối chiếu | `SRC-413` (Met), `SRC-414` (Stone 1934), `SRC-415` (Dekker 2020), `SRC-416` (Oger 1908–1909) |
| Khung tư liệu | 3 tầng hình ảnh & B-roll theo [D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md) |

---

## 1. Cấu trúc 5 Hồi Điện ảnh (Multi-Act Narrative Architecture)

```
[0:00 ── 2:30]  Hồi 1: Nghịch lý Thị giác & Phát hiện tại Bảo tàng Met
[2:30 ── 5:30]  Hồi 2: Giải phẫu Cơ khí — Nghệ thuật Ghép Phẳng & Độ dày Lưỡi Kiếm
[5:30 ── 8:30]  Hồi 3: Phẩm hàm Triều đình vs. Thực chiến Sinh tồn
[8:30 ── 11:30] Hồi 4: Sáu Chất liệu Cung đình & Mộc bản Dân tộc học Henri Oger 1908
[11:30 ── 14:00] Hồi 5: Võ học Song kiếm Cổ truyền & Di tặng George C. Stone 1935
[14:00 ── 15:00] Vĩ thanh: Triết lý Ẩn mình, Thẻ Bảo tàng & Câu hỏi Kết
```

---

### Hồi 1: Nghịch lý Thị giác & Phát hiện tại Bảo tàng Met (0:00 – 2:30)
- **Mục tiêu:** Mở ra không gian tĩnh lặng, dẫn dắt người xem từ phòng trưng bày vũ khí của The Metropolitan Museum of Art (New York) tới một hiện vật độc nhất vô nhị mang mã số `36.25.1452a–c`.
- **Dẫn chuyện:**
  - Thiết lập góc nhìn toàn cảnh về bao kiếm dài 87,6 cm với hoa văn khảm xà cừ óng ánh. Mọi chi tiết bên ngoài đều đánh lừa trực giác: trông như một thanh gươm đơn quý tộc thanh nhã.
  - Camera đẩy chậm vào phần chuôi ngà voi, rọi sáng vào khe rãnh tinh vi chia đôi chuôi kiếm thành hai nửa đối xứng.
  - Khoảnh khắc bất ngờ: khi thanh kiếm được rút khỏi bao, vỏ gỗ không chứa một mà là **hai lưỡi kiếm độc lập**, hoàn toàn tách rời nhưng ghép khít đến mức không tạo ra một tiếng va đập hay rung lắc.
- **Tư liệu hình ảnh:**
  - `VA-01` (Ảnh Met, `4000 × 4000 px`): lia từ chuôi ngà dọc thân vỏ xà cừ.
  - `VA-02` (Ảnh Met, cực cận chuôi): phóng đại đường rãnh đối xứng.
  - `VA-03` (Ảnh Met): hai thanh kiếm đặt tách rời bên cạnh vỏ kiếm.

---

### Hồi 2: Giải phẫu Cơ khí — Nghệ thuật Ghép Phẳng & Độ dày Lưỡi Kiếm (2:30 – 5:30)
- **Mục tiêu:** Đi sâu vào kỹ thuật chế tác kim khí và cơ học chính xác của thợ rèn Việt Nam thời Nguyễn.
- **Dẫn chuyện & Dữ kiện:**
  - Phân tích thông số hồ sơ Met: chiều dài mỗi thanh kiếm 82,1 cm, lưỡi dài 65,1 cm, trọng lượng kiếm A là 447,9 g và kiếm B là 394,1 g (`F-2`). Sự chênh lệch trọng lượng nhẹ chứng minh tính thủ công độc bản.
  - **Mặt phẳng tiếp xúc (The Flat Inner Face):** Khác với kiếm đơn thông thường có sống kiếm nổi ở giữa cả hai mặt, song kiếm ghép chung một vỏ bắt buộc phải mài phẳng lì mặt trong. Khi úp vào nhau, hai mặt phẳng tạo thành một khối liền khối hoàn hảo.
  - **Tiết diện tam giác & Rãnh mài lõm (Hollow-ground Triangular Section):** Mặt ngoài của mỗi lưỡi kiếm được mài vát lõm tinh xảo dẫn về sống lưng trung tâm, tạo độ cứng vững tối đa khi va đập mà vẫn giữ trọng lượng nhẹ để thi triển bằng một tay (`F-5`).
  - Mũi kiếm vát nhọn theo phong cách kiếm chiến (male-style piercing point) thời Lê–Nguyễn (`SRC-415`).
- **Tư liệu hình ảnh:**
  - Đồ họa kỹ thuật 3D / HUD caliper (`scale-bracket`, `loupe-inset`): mô phỏng mặt cắt tiết diện tam giác, đo độ khít giữa hai mặt phẳng.
  - `VA-03` chụp macro các rãnh mài lõm trên thân lưỡi thép.

---

### Hồi 3: Phẩm hàm Triều đình vs. Thực chiến Sinh tồn (5:30 – 8:30)
- **Mục tiêu:** Thiết lập độ căng trí tuệ (`EI-3`): Phân biệt rạch ròi giữa gươm quan lại nghi lễ cung đình và thanh song kiếm thực chiến này.
- **Dẫn chuyện & Dữ kiện:**
  - Bối cảnh triều Nguyễn thế kỷ 18–19 tại Huế: Các quan lại văn võ khi thiết triều mang theo những thanh kiếm nghi lễ lộng lẫy để biểu thị phẩm hàm và trật tự triều chính (`F-6`, `SRC-415`).
  - **Sự thật về kiếm nghi lễ:** Nhiều thanh kiếm nghi lễ cung đình thời Nguyễn có lưỡi thép mỏng manh, thậm chí chưa tôi cứng, chuôi kiếm và bao kiếm được bọc bằng lá bạc dát mỏng dập nổi hình rồng mây bên ngoài lõi nhựa thông mềm. Nếu dùng trong giao tranh thật, chúng sẽ gãy gập ngay nhát chém đầu tiên.
  - **Ngược lại hoàn toàn với hiện vật Met `36.25.1452a–c`:**
    - Lưỡi thép đặc tôi luyện kiên cố.
    - Chuôi bằng ngà voi nguyên khối chịu lực va đập cực lớn, không hề rỗng ruột.
    - Các vòng đai họng bao và chóp bao gia cố bằng hợp kim đồng và bạc dày dặn để chống nứt vỡ khi rút kiếm nhanh.
  - Câu hỏi lịch sử: Ai là người sở hữu vũ khí này? Không phải một vị quan thiết triều đơn thuần, mà là một võ quan cao cấp hoặc nhân vật quý tộc thường xuyên phải di chuyển qua những vùng hiểm trở, cần một vũ khí tự vệ bí mật núp bóng vẻ ngoài tao nhã.
- **Tư liệu hình ảnh:**
  - Tầng 2 (Đối chứng so sánh, [D-047](../../../../Decisions/D-047_search-supplemental-assets-after-script-approval.md)): Ảnh kiếm quan lại nghi lễ triều Nguyễn bọc bạc dập nổi lưu tại Bảo tàng Lịch sử Quốc gia hoặc Met để đối chiếu trực quan.
  - Trích dẫn chuyên khảo Peter Dekker (2020) làm chứng cứ học thuật.

---

### Hồi 4: Sáu Chất liệu Cung đình & Mộc bản Dân tộc học Henri Oger 1908 (8:30 – 11:30)
- **Mục tiêu:** Tôn vinh đỉnh cao mỹ nghệ thủ công truyền thống qua 6 chất liệu và tranh khắc dân tộc học Tầng 3 ([D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)).
- **Dẫn chuyện & Dữ kiện:**
  - Sáu chất liệu trên một tác phẩm: Thép, Ngà voi, Gỗ quý, Xà cừ, Đồng và Bạc (`F-3`).
  - **Nghệ thuật cẩn xà cừ (khảm trai):** Vỏ kiếm bằng gỗ quý bọc kín xà cừ óng ánh ngũ sắc. Người thợ cẩn trai đã tỉ mỉ cưa từng mảnh vỏ trai biển, mài bóng và gắn chặt vào lòng gỗ.
  - **Họa tiết Dơi và Chữ Thọ:** Con dơi trong âm Hán-Việt đọc là *Phúc* đồng âm với hạnh phúc, kết hợp chữ *Thọ* tượng trưng cho phúc lộc và trường thọ (`F-7`). Một nghịch lý sâu sắc: biểu tượng của phúc đức và sự sống dài lâu lại bao bọc lấy hai lưỡi thép có khả năng đoạt mạng trong chớp mắt.
  - **Mộc bản Henri Oger (1908–1909, `SRC-416`):**
    - Chiếu các mộc bản dân tộc học trong *Technique du peuple annamite* (Miền công cộng, Tầng 3 `D-113`): Cảnh các lò rèn vũ khí thủ công tại Hà Nội và Huế với ống bễ thụt lò lửa đỏ rực; cảnh thợ khảm trai ngồi tỉ mẩn cưa giũa xà cừ bên bàn gỗ.
    - Cho người xem thấy những bàn tay vô danh của thợ thủ công Việt Nam thế kỷ 18–19 đã tạo tác nên kiệt tác này ra sao.
- **Tư liệu hình ảnh:**
  - `VA-01` cận cảnh óng ánh ngũ sắc của xà cừ dưới các góc sáng.
  - `VA-04`: Bộ mộc bản Henri Oger 1908 (`SRC-416`) với nhãn minh bạch công khai: `"Minh họa: Henri Oger (1908) · Miền công cộng"`.

---

### Hồi 5: Võ học Song kiếm Cổ truyền & Di tặng George C. Stone 1935 (11:30 – 14:00)
- **Mục tiêu:** Đặt hiện vật vào bối cảnh võ học thực chiến và hành trình lịch sử đưa hiện vật vào Viện bảo tàng Met.
- **Dẫn chuyện & Dữ kiện:**
  - **Võ thuật song kiếm cổ truyền Việt Nam:** Sử dụng hai tay hai kiếm (*song thủ kiếm*) là một trong những bộ môn kiếm thuật khó nhất, đòi hỏi sự cân bằng tuyệt đối giữa não bộ và thể chất (`F-8`).
  - **Yếu tố bất ngờ sống còn (The Element of Surprise):**
    - Đao kiếm thông thường mang hai vỏ bên hông sẽ lập tức báo hiệu cho kẻ thù biết ý định tác chiến.
    - Mang song kiếm chung một vỏ, người đeo trông hoàn toàn bình thản. Khi bị phục kích hoặc giáp mặt, động tác rút kiếm lập tức tạo ra hai đường vũ khí: một thanh dùng để chặn đứng đòn tấn công của đối thủ, thanh còn lại lập tức phản kích vào khoảng hở hiểm yếu.
  - **Hành trình đến Bảo tàng Metropolitan:**
    - George Cameron Stone (1859–1935) — kỹ sư luyện kim người Mỹ, người dành cả đời nghiên cứu và sưu tập các vũ khí xuất chúng của châu Á (`F-9`, `SRC-414`).
    - Năm 1935, ông di tặng toàn bộ bộ sưu tập hơn 3.000 hiện vật cho Met. Thanh song kiếm Việt Nam được bảo tồn nguyên vẹn qua gần một thế kỷ, trở thành minh chứng vô giá cho đỉnh cao chế tác vũ khí Đông Nam Á.
- **Tư liệu hình ảnh:**
  - Mộc bản võ thuật cổ truyền Oger 1908 minh họa các thế múa kiếm và đấu kiếm truyền thống.
  - Tài liệu lưu trữ học thuật từ cuốn sách kinh điển của Stone (1934).

---

### Vĩ thanh: Triết lý Ẩn mình, Thẻ Bảo tàng & Câu hỏi Kết (14:00 – 15:00)
- **Mục tiêu:** Cô đọng triết lý nhân sinh và thực hiện đầy đủ 5 dấu hiệu tin cậy của kênh (`CH-9`, `CH-12`, `CH-13`, `D-033`, `D-062`).
- **Dẫn chuyện:**
  - Nhìn lại toàn cảnh hiện vật: Từ vỏ ốc xà cừ lấp lánh đến hai lưỡi thép tôi rèn sắc lạnh.
  - Triết lý ẩn mình của người xưa: Không phô trương sức mạnh; giấu sự kiên cường đằng sau vẻ ngoài thanh nhã và điềm đạm.
  - **Câu hỏi kết thúc mở:** *"Giữa vẻ đẹp tinh mỹ của nghệ thuật và sự tàn khốc của thực chiến, nếu mang thanh kiếm này bên mình, bạn sẽ trân trọng nó như một tác phẩm nghệ thuật, hay dựa vào nó như một vũ khí sinh tồn?"*
  - **Thẻ bảo tàng hai lớp chuẩn điện ảnh (40 giây cuối):**
    - Lớp hồ sơ bảo tàng: Tên, chất liệu, kích thước, số hiệu Met `36.25.1452a–c`.
    - Lớp biên tập & AI: `"Nghiên cứu & biên tập: Objects of Asia · Giọng đọc: AI"`.
    - Lời hứa kênh: `"Thà để ngỏ một câu hỏi còn hơn đưa ra câu trả lời mà bằng chứng không bảo vệ được."` ([D-062](../../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md)).
    - Lời mời follow nhẹ nhàng: `"Follow Objects of Asia để khám phá điều lịch sử để lại."`

---

## 2. Kế hoạch Âm thanh & Âm nhạc theo Hồi ([D-103](../../../../Decisions/D-103_vidkit-scene-music-and-looped-effects.md))

| Hồi | Thời lượng | Tâm trạng / Nhạc nền đề xuất | Mức âm |
| :--- | :--- | :--- | :--- |
| Hồi 1 | 0:00 – 2:30 | Tĩnh lặng, bí ẩn, tiếng kim loại ngân xa nhẹ (`-22 dB`) | Âm lượng nền dịu |
| Hồi 2 | 2:30 – 5:30 | Nhịp điệu cơ khí chính xác, tiếng bễ lò rèn mờ xa, SFX thước đo HUD | `-24 dB` dưới giọng |
| Hồi 3 | 5:30 – 8:30 | Âm sắc nhã nhạc cung đình Huế trầm buồn, đối lập với nhịp trống trận | `-20 dB` mờ chuyển chéo |
| Hồi 4 | 8:30 – 11:30 | Âm thanh dân gian mộc mạc, tiếng giũa xà cừ, tiếng lửa than | `-22 dB` |
| Hồi 5 | 11:30 – 14:00 | Kịch tính, dồn dập rồi đĩnh đạc, tiếng rít gió thanh kiếm | `-18 dB` |
| Vĩ thanh | 14:00 – 15:00 | Chuông thiền trầm ngân sâu (`SFX-08`), không gian mở | `-25 dB` hòa êm |

---

## 3. Kế hoạch Dựng & Công cụ (vidkit Pipeline)
1. **Khung hình:** `1920 × 1080` (16:9 ngang), chữ phụ đề cỡ `34 px` đặt tại đáy màn hình an toàn (`y = 960`), dòng nguồn góc trên bên trái (`y = 80`).
2. **Sử dụng vidkit FX:**
   - `micro-push` (Cinematic Ken Burns ngang).
   - `spotlight` (Rake lighting / Spotlight quét bề mặt lưỡi kiếm).
   - `scale-bracket` & `loupe-inset` (Technical HUD Callout & Loupe phóng đại mặt phẳng ghép).
   - `split-compare` (Split screen so sánh vỏ và hai kiếm).
   - `info-card` (Glassmorphic cards cho 6 chất liệu).
   - `footage-clip` (Footage clip / B-roll mộc bản Oger mờ chuyển động nhẹ, [D-101](../../../../Decisions/D-101_vidkit-fx17-footage-clip.md)).
