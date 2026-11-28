> **[ARCHIVED — SUPERSEDED BY D-170 (2026-11-27)]** Bản nháp hỗn hợp một video đơn lẻ cũ (`long/vi/05_SCRIPT.md`); lưu trữ để đối chiếu lịch sử.

# 05 — Kịch bản Hoàn chỉnh (Full Script)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Xe máy mới mua: Chạy rô-đai thế nào cho đúng? (`chay-ro-dai-xe-moi-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9 (Action-First · Conversational Tension ~80% + Final Synthesis ~20% · Re-hook mở câu hỏi mới ở mỗi điểm chuyển Sequence · tương phản nhịp sóng S/M/L · thoát nhanh SEQ-05 <= 45–50s)`
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** `AMN-14_Everything-Explained` (`ConMeoBietBoi` · `TOPIC-09`)
- **Phiên bản:** `v0.3` (Gỡ toàn bộ ngầm định kỹ thuật cho khán giả chưa biết gì về máy móc — chuẩn lớp 9 thật sự: giải thích hình dung đời thường trước mọi thuật ngữ `xi-lanh`, `piston`, `xéc-măng`, `60% tải trọng`, `làm mát gió`, `vòng/phút`, `chất chống dính khuôn`, `VD-12`, [SRC-509](../../../../../../README.md#7-source-register))
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Action-First** | Đảo toàn bộ mạch theo `04` `v0.3`, mở đầu theo chỉ đạo Owner (`SRC-508`), gắn mọi cơ chế với hành động | 1.321 | — | 2026-11-26 | Phát hiện còn nhiều từ ngầm định kỹ thuật (`xi-lanh`, `piston`, `plateau honing`, `bộ truyền lực`, `chất tách khuôn`) với người mới (`SRC-509`) |
| **Pass B: Grade-9 Zero-Assumed-Jargon Rewrite** | Bỏ/dịch toàn bộ từ ngầm định sang hình ảnh đời thường trước khi gọi tên (`xi-lanh` = ống kim loại đốt xăng, `piston` = cục trụ đẩy bánh xe, `plateau` = đỉnh phẳng như ngọn núi mài bằng), giữ nguyên `B01` của Owner | 1.492 | — | 2026-11-26 | Kiểm tra từng câu dưới góc nhìn học sinh lớp 9 chưa từng mở máy xe (`SRC-509`); không giả định trước bất kỳ thuật ngữ cơ khí nào |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén gọn & căn lại nhịp sóng `S/M/L` (`B05`, `B06`, `B10`, `B12`, `B13`), giữ `0 REVIEW` trên `check_narration.py` và đạt 100% *Audience Task Fulfillment* | 1.492 (`83` câu) | `145` | 2026-11-26 | Đạt `0 REVIEW` (`NR-1..NR-11` `PASS`), `strip_voice_tags.py` `removed 0 tag(s)` |

- **Tổng số từ bản hoàn thiện:** `1.492` từ (`83` câu; tính thêm `~184` từ giải thích trực quan cho chuẩn lớp 9 so với `Pass A`)
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng`):** `~10:22` (`~622 s` tại `145` WPM + `4.5 s` khoảng lặng `video-retime`, nằm trong dải `8–12 phút` của Long 16:9 `Profile B`)
- **Tốc độ đọc tham chiếu (WPM):** `145` WPM *(trong dải `120–145` WPM chuẩn tiếng Việt `Profile B`)*
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `10 2 12 3 25 30 10 27 17 16 19 6 18 18 8 26 22 12 23 15 23 26 24 16 16 9 17 14 24 9 16 19 10 26 25 14 24 23 12 29 18 5 18 29 17 22 8 20 20 12 3 18 18 27 24 21 14 20 19 33 21 25 9 15 9 19 20 13 23 15 23 13 25 16 22 35 15 10 17 21 14 31 20` (`0 REVIEW` trên `83` câu)

### 1.1. Hai Phương án Mở đầu cho Beat `B01` (`0:00–0:25` — `[RULE-05-ALTERNATIVES]`)

| Phương án Mở đầu | Lời dẫn thử nghiệm (`B01`) | Đánh đổi giữ chân (Retention Trade-off) | Quyết định |
| :--- | :--- | :--- | :---: |
| **Phương án Mở đầu A (Chốt theo chỉ đạo Owner `SRC-508`)** | Xe mới mua thì cứ chạy nhẹ nhàng là tốt? Không hẳn. [U-03] Xe đời mới gia công chính xác rồi thì không cần rô-đai? Cũng chưa chắc. [U-01][F-04] Nếu đây là chiếc xe đầu tiên của bạn, có những điều cần hiểu trước khi quyết định cách sử dụng và chăm sóc nó. Trước hết, hãy mở đúng sách hướng dẫn theo xe và ghi lại ba mục: giai đoạn chạy làm quen máy, giới hạn lúc chạy và mốc bảo dưỡng đầu. [F-05][F-06] Bởi không có một con số chung cho tất cả. [F-05][F-06] | Giữ nguyên 3 câu mở đầu của Owner (`SRC-508`), dịch nốt chữ "rô-đai" thành "chạy làm quen" ngay khi mở sách, giao hành động bước 1 trước khi đụng bất kỳ thuật ngữ động cơ nào. | 🟢 **Khuyến nghị (`SRC-508`, `SRC-509`)** |
| **Phương án Mở đầu B (Dự phòng)** | Bạn vừa dắt xe máy mới về và nghe cùng lúc hai lời khuyên trái ngược: người bảo chạy thật chậm, người bảo xe đời mới khỏi chạy rà. [U-01][U-03] Khoan làm theo cả hai. Việc đầu tiên lại nằm ngay trong quyển sổ mỏng đi kèm theo xe. [F-05][F-06] | Vào sổ tay nhanh nhưng câu chữ chưa sắc bằng hai cú phản trực giác của Phương án A. | ⚪ Dự phòng |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. -->

### Phân đoạn 1 (`SEQ-01`): Bạn vừa mua xe mới. Cần làm gì trước tiên? (`0:00 - 0:40`)

#### Beat `B01` (`0:00 - 0:25` · `25 s`) — Phá hai ngộ nhận mở màn & Mở đúng HDSD ghi 3 mục
- **Tín hiệu hình ảnh (Visual Cue):** Hybrid owner đứng cạnh chiếc xe máy mới (`VA-21` `[T6]`) khi nêu hai lầm tưởng → `0:12` mở quyển HDSD giấy (`VA-22` `[T6]`) + thẻ `VM-04` `[T4]` hiện `3` mục cần ghi (*Giai đoạn chạy rà | Giới hạn lúc chạy | Mốc bảo dưỡng đầu*) cạnh đối chiếu `500 km` vs `1.600 km`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng mở trang giấy HDSD thật; BGM tối giản mở nhịp gọn (`18 dB` dưới giọng theo `D-135`).
- **Lời dẫn (Narration):**
  > Xe mới mua thì cứ chạy nhẹ nhàng là tốt? Không hẳn. [U-03] Xe đời mới gia công chính xác rồi thì không cần rô-đai? Cũng chưa chắc. [U-01][F-04] Nếu đây là chiếc xe đầu tiên của bạn, có những điều cần hiểu trước khi quyết định cách sử dụng và chăm sóc nó. Trước hết, hãy mở đúng sách hướng dẫn theo xe và ghi lại ba mục: giai đoạn chạy làm quen máy, giới hạn lúc chạy và mốc bảo dưỡng đầu. [F-05][F-06] Bởi không có một con số chung cho tất cả. [F-05][F-06]

#### Beat `B02` (`0:25 - 0:40` · `15 s`) — Khóa phạm vi xe xăng & Dẫn vào manh mối (0 thuật ngữ lạ)
- **Tín hiệu hình ảnh (Visual Cue):** `VM-04` `[T4]` montage nhanh `3` kiểu xe máy xăng (*xe số, tay ga, côn tay*) + `1` mẫu *xe điện* (`Feliz` tách ra ngoài) → `0:34` đẩy kính lúp vào bên trong động cơ `VM-01` `[T5]` lộ vân xước **`VÂN XƯỚC CÓ CHỦ Ý?`** (nhãn *"Minh họa cơ chế, không theo tỷ lệ thực tế"*); kết bằng **Khoảng lặng 1 (`~1.0–1.5 s`)**.
- **Tín hiệu âm thanh (Audio Cue):** Click chuyển thẻ; **Khoảng lặng 1 (`1.2 s` Room Tone nhẹ)** cuối `B02`.
- **Lời dẫn (Narration):**
  > Tập này nói về xe số, tay ga và côn tay chạy xăng, còn xe máy điện chạy bằng pin và mô-tơ nên cấu tạo khác hẳn. [F-01][F-10] Nhưng vì sao một chiếc xe xăng mới xuất xưởng lại cần chạy làm quen như vậy. Câu trả lời nằm bên trong một chiếc ống kim loại nhỏ ngay giữa động cơ. [F-02]

---

### Phân đoạn 2 (`SEQ-02`): Tại sao xe mới cần chạy rà? (`0:40 - 2:45`)

#### Beat `B03` (`0:40 - 1:15` · `35 s`) — Hình dung chiếc ống, cục đẩy và vòng ôm trước khi gọi tên
- **Tín hiệu hình ảnh (Visual Cue):** `0:40–0:58` ảnh `VA-01` `[T2]` (nhãn *"Hình ảnh kỹ thuật tham khảo nguyên lý piston–xi-lanh, không phải cấu tạo chính xác của mẫu xe đang nói đến"*) → `0:58–1:15` `VM-02` `[T5]` hoạt ảnh rõ ràng: tia lửa đốt xăng → đẩy cục kim loại tụt xuống → làm quay bánh xe, sau đó mới hiện nhãn tên *xi-lanh, piston, xéc-măng*.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng trượt kim loại nhẹ khi tách lớp; BGM giữ nhịp đều.
- **Lời dẫn (Narration):**
  > Hãy tưởng tượng bên trong máy xe xăng có một chiếc ống kim loại rỗng để đốt cháy xăng. Chiếc ống đó gọi là xi-lanh. [F-02] Chạy lên xuống khít sát bên trong ống là một cục kim loại trụ tròn gọi là piston. [F-03] Mỗi lần xăng nổ ở phía trên, cục piston bị đẩy tụt xuống để kéo bánh xe quay. Nhưng nó không cọ trần vào thành ống. [F-03] Quanh thân nó có hai nhóm vòng kim loại mỏng, gọi là xéc-măng: vòng trên giữ kín hơi nổ, vòng dưới gạt đều lớp dầu nhớt. [F-03] Vì mấy mặt kim loại này mới lần đầu ép vào nhau, những cây số đầu quyết định độ êm lâu dài. [F-02][F-03]

#### Beat `B04` (`1:15 - 1:55` · `40 s`) — Giải mã vân xước giữ dầu bằng ẩn dụ đời thường
- **Tín hiệu hình ảnh (Visual Cue):** `VM-01` `[T5]` zoom từ thành ống trông bóng mịn vào lưới rãnh chéo li ti giữ lớp màng dầu xanh ngọc → `1:35` hiện mũi tên nối sang dòng *"Chạy đúng hướng dẫn để giữ lớp dầu làm quen"*.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng chuyển zoom; nhịp giọng chậm vừa.
- **Lời dẫn (Narration):**
  > Nhìn bằng mắt thường, mặt trong của ống xi-lanh trông rất bóng. Nhưng khi soi thật gần, nhà máy lại cố ý mài các đường rãnh chéo li ti đan nhau, gọi là vân crosshatch. [F-02] Nếu thành ống trơn tuột như mặt gương, dầu nhớt sẽ trượt hết xuống đáy. [F-02] Mấy rãnh nhỏ đó giữ lại một màng dầu cực mỏng để các vòng xéc-măng trượt lên xuống mà không bị khô cháy. [F-02] Hiểu lớp dầu mỏng này, bạn sẽ thấy vì sao xe mới cần chạy nhẹ nhàng đúng hướng dẫn để mọi thứ ăn khớp nhịp nhàng. [F-02]

#### Beat `B05` (`1:55 - 2:20` · `25 s`) — Ẩn dụ ngọn núi mài bằng thay vì thuật ngữ khô cứng
- **Tín hiệu hình ảnh (Visual Cue):** `VM-01` `[T5]` phóng đại mặt cắt giống dãy ngọn núi nhỏ bị mài bằng đỉnh thành mặt phẳng (`plateau` hiển thị chú thích nhỏ trên hình), giữ nguyên thung lũng chứa dầu, gạch bỏ chữ *"khỏi cần rô-đai"*.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng tách lớp sắc gọn.
- **Lời dẫn (Narration):**
  > Hiện đại hơn nữa, các đỉnh nhọn vi mô trên bề mặt đó đã được nhà máy mài bằng sẵn trước khi giao xe. [F-04] Giống như san phẳng ngọn núi chỉ để lại thung lũng sâu bên dưới chứa dầu. [F-04] Vì thế, câu nói xe đời mới làm chuẩn rồi thì khỏi rô-đai là chưa đủ. [U-01] Làm bề mặt kỹ chỉ giúp mau khớp hơn. [F-04] Nó không bỏ hẳn bước chạy rà, và chạy rà cũng không phải cố làm hỏng máy. [F-04]

#### Beat `B06` (`2:20 - 2:45` · `25 s`) — Re-Hook #1: Vậy ra đường chạy cụ thể thế nào?
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sang Hybrid `VA-22`, `VA-23` `[T6]` tay cầm chìa khóa/lật mục giới hạn vận hành trong HDSD, nối sang bảng `VM-03` `[T4]`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng mở khóa/lật trang; BGM nhích nhịp dẫn vào phần thực hành.
- **Lời dẫn (Narration):**
  > Ta đã hiểu vì sao máy mới vẫn cần thời gian khớp với nhau. [F-04] Nhưng khi dắt xe ra đường thật, bạn chạy chậm cỡ nào, chở nặng ra sao hay có cần đứng nổ máy chờ không. Cùng xem ngay những việc nên làm và tránh.

---

### Phân đoạn 3 (`SEQ-03`): Trong những ki-lô-mét đầu, nên chạy thế nào? (`2:45 - 5:15`)

#### Beat `B07` (`2:45 - 3:25` · `40 s`) — Thực hành 1: Tay ga, tốc độ & giải thích rõ 60% sức chở
- **Tín hiệu hình ảnh (Visual Cue):** `VM-03` `[T4]` hiện bảng *Ví dụ Hướng dẫn Honda VN (`SRC-486..489`)* minh họa hình người/đồ không vượt `60%` sức chở tối đa của xe → `3:05` cắt sang tay ga & đồng hồ xe thật (`VA-23`, `VA-24` `[T6]`).
- **Tín hiệu âm thanh (Audio Cue):** Click hiện từng quy tắc; giọng gần gũi, dễ hình dung.
- **Lời dẫn (Narration):**
  > Trước hết là quy định ghi trong sách và trang hỏi đáp của Honda Việt Nam. [F-07] Trong năm trăm cây số đầu, bạn tránh vặn hết ga và tránh thốc ga tăng tốc đột ngột. [F-07] Đừng chạy đường dài mãi ở đúng một tốc độ. [F-07] Về tải nặng, Honda khuyên không chở quá sáu mươi phần trăm sức chở tối đa của xe, tức cỡ hơn nửa mức tải cho phép. [F-07] Nhớ đây là sức nặng chở trên xe trong ví dụ của Honda, không phải độ vặn tay ga hay luật chung cho mọi hãng. [F-07]

#### Beat `B08` (`3:25 - 4:05` · `40 s`) — Cơ chế giải thích Thực hành 1 bằng ngôn ngữ dễ hiểu
- **Tín hiệu hình ảnh (Visual Cue):** `VM-03` `[T5]` hiện 3 trạng thái: (1) đổi tốc độ vừa phải, (2) giữ lì 1 tốc độ, (3) vặn hết ga/chở quá nặng → `3:45` minh họa nhiệt độ tăng gắt khi ép nặng quá sớm.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng chuyển trạng thái đồ họa.
- **Lời dẫn (Narration):**
  > Tài liệu kỹ thuật động cơ giải thích phần nào lý do phía sau. [I-01] Khi bạn thay đổi tốc độ vừa phải, máy được chạy qua nhiều mức nặng nhẹ khác nhau thay vì đứng mãi một nhịp. [I-01] Lực đẩy từ hơi xăng cháy cũng góp phần ép mấy vòng xéc-măng áp sát thành ống hơn ở một số tình huống. [I-01] Đó là suy luận liên quan, không phải nguyên nhân duy nhất. [I-01] Còn theo khuyến cáo của hãng xe, thốc ga hay chở quá nặng sớm dễ khiến chỗ kim loại mới cọ vào nhau bị nóng gắt và quá sức. [I-02]

#### Beat `B09` (`4:05 - 4:45` · `40 s`) — Thực hành 2: Giải thích rõ làm mát gió vs két nước & bánh răng kéo bánh
- **Tín hiệu hình ảnh (Visual Cue):** `VM-03` `[T5]` tách hai khung: xe làm mát bằng gió tự nhiên (`Wave`, `Vision`) vs xe có két nước & quạt (`Winner X`, `Exciter`), chỉ rõ bánh răng/dây truyền kéo bánh xe đứng im khi dựng chống đứng → `4:25` hiện trích `FAQ Honda VN 2021` (`SF-05`).
- **Tín hiệu âm thanh (Audio Cue):** Click chuyển mẫu xe; giọng rạch ròi.
- **Lời dẫn (Narration):**
  > Tiếp theo là thói quen dựng chống đứng nổ máy tại chỗ hàng chục phút để chạy rà. Bạn không cần làm vậy. [F-08] Trang hỏi đáp Honda Việt Nam nêu rõ nổ máy tại chỗ để rô-đai là không cần thiết. [F-08] Khi xe đứng yên, gió tạt qua làm nguội máy rất kém, nhất là các mẫu làm mát bằng gió tự nhiên dù bạn bật quạt hay xối nước. [F-08] Lúc đó phần truyền lực kéo bánh xe cũng đứng im, không chạy làm quen cùng máy. [F-08] Ngay cả xe có két nước và quạt làm mát cũng có hệ thống riêng, nên đừng đánh đồng mọi dòng xe. [F-09]

#### Beat `B10` (`4:45 - 5:15` · `30 s`) — Thực hành 3: Bụi kim loại, lọc dầu & mốc thay nhớt + Khoảng lặng 2
- **Tín hiệu hình ảnh (Visual Cue):** `VM-02` `[T5]` hiện dòng dầu nhớt cuốn các hạt bụi kim loại siêu nhỏ về tấm lọc dầu → `5:00` giữ **Khoảng lặng 2 (`~1.2–1.8 s`)** rồi cắt về Hybrid `VA-22` `[T6]` mở bảng `VM-04` `[T4]`.
- **Tín hiệu âm thanh (Audio Cue):** **Khoảng lặng 2 (`1.5 s` Room Tone nhẹ)** ở cuối beat → cue nhạc chuyển sang phần kiểm chứng.
- **Lời dẫn (Narration):**
  > Cuối cùng là chuyện thay nhớt lần đầu. Khi mặt kim loại mới cọ nhẹ vào nhau, vài hạt bụi kim loại siêu nhỏ có thể rơi ra. [I-03] Theo sổ tay bảo dưỡng hãng xe, dầu nhớt và tấm lọc sẽ gom giữ các hạt bụi này lại. [I-03] Vì vậy hãy xem đúng mốc thay nhớt trong sổ tay xe. Đừng đoán mò. [F-05][F-06] Nhưng giữa hàng loạt con số và mẹo truyền miệng ngoài kia, đâu mới là thứ nên tin.

---

### Phân đoạn 4 (`SEQ-04`): Những lời khuyên nào nên tin? (`5:15 - 8:15`)

#### Beat `B11` (`5:15 - 6:00` · `45 s`) — Khác biệt mẫu xe & giải thích vòng/phút trên đồng hồ tua
- **Tín hiệu hình ảnh (Visual Cue):** `VM-04` `[T4]` hiện bảng ghi đủ mẫu, thị trường, năm, nguồn: `Wave Alpha 2025`, `Vision 2025`, `Winner X 2024` (Honda VN `500 km`, dầu `1.000 km`) vs `Exciter 155 UBNVE0E0 2023` (bản tiếng Anh Maldives `1.600 km`, `5.000/7.500 r/min`, dầu + lọc `1.000 km`) → `5:38` Hybrid `VA-22` `[T6]` lật trang sách thật.
- **Tín hiệu âm thanh (Audio Cue):** Click mở bảng đối chiếu; giọng rõ ràng.
- **Lời dẫn (Narration):**
  > Mở bảng so sánh từng mẫu xe ra mới thấy vì sao không có một con số chung. [F-05][F-06] Ba mẫu Honda tại Việt Nam là Wave Alpha, Vision và Winner X đều ghi năm trăm cây số đầu và thay nhớt ở một nghìn cây. [F-05] Còn bản hướng dẫn tiếng Anh của Yamaha Exciter một năm lăm lưu hành ở Maldives ghi tới một nghìn sáu trăm cây số. [F-06] Sách chia hai chặng giữ tốc độ quay của máy dưới năm nghìn rồi bảy nghìn năm trăm vòng mỗi phút. [F-06] Kiểu xe số, tay ga hay côn tay không tự quyết định quy trình. [F-05][F-06] Ta không biết hết tính toán nội bộ của hãng, nên cứ mở đúng sách mẫu xe mình mà theo.

#### Beat `B12` (`6:00 - 6:30` · `30 s`) — Lốp mới và phanh mới: giải thích chất chống dính khuôn & rà phanh
- **Tín hiệu hình ảnh (Visual Cue):** Hybrid cận lốp & đĩa phanh (`VA-25`, `VA-26` `[T6]`) → `6:15` chuyển sang `VM-05` `[T5]` hai khung tách biệt hoàn toàn khỏi động cơ.
- **Tín hiệu âm thanh (Audio Cue):** BGM hạ nhẹ giữ độ tỉnh táo.
- **Lời dẫn (Narration):**
  > Ngoài động cơ ra, còn hai thứ ảnh hưởng trực tiếp tới an toàn là lốp và phanh mới. Khi đúc lốp cao su ở nhà máy, có loại lốp vẫn còn lớp chất chống dính khuôn nên lúc đầu bám đường chưa tốt nhất, kể cả trên xe điện VinFast Feliz. [F-10][F-11] Không phải mọi lốp đều phủ lớp đó giống nhau, nhưng vẫn nên chạy tăng dần từ tốn theo hãng lốp. [F-11] Còn má phanh và đĩa phanh mới giống hai mặt chưa ôm khít hoàn toàn, cần thời gian bóp phanh êm để ăn khớp đều. [F-12] Lốp và phanh tách biệt hẳn với động cơ. Bởi vậy bạn nhớ tránh phanh gấp và ôm cua gắt lúc mới nhận xe. [F-11][F-12][I-05]

#### Beat `B13` (`6:30 - 7:05` · `35 s`) — Đối chiếu 2 lời khuyên trực tuyến đầu với HDSD
- **Tín hiệu hình ảnh (Visual Cue):** `VM-06` `[T4]` hiện bảng 3 cột (*Lời khuyên trực tuyến | Nguồn ẩn danh | HDSD mẫu xe* — `[RED-02]`) cho 2 hàng đầu → `6:48` bật cột HDSD.
- **Tín hiệu âm thanh (Audio Cue):** Click hiện cột đối chiếu; giọng điềm tĩnh.
- **Lời dẫn (Narration):**
  > Giờ ta đối chiếu ba lời khuyên trên mạng. [F-13] Lời khuyên thứ nhất là chạy rùa bò đều ga hai mươi đến hai mươi lăm cây số giờ. [U-03] Chạy chậm không sai, nhưng giữ mãi một tốc độ lại lệch hướng dẫn thay đổi tốc độ của Honda. [F-07][U-03] Thứ hai là dựng xe nổ máy tại chỗ nhiều phút để rô-đai. [U-06] Như đã đối chiếu, Honda nêu việc đó không cần thiết để chạy rà, dù không phải lệnh cấm nổ máy mọi lúc. [F-08]

#### Beat `B14` (`7:05 - 7:40` · `35 s`) — Đối chiếu lời khuyên 3 (`300 km`) & chạy gắt (`hard break-in`)
- **Tín hiệu hình ảnh (Visual Cue):** `VM-06` `[T4]` bật hàng 3 (*Ép thay nhớt `300 km`*) + thẻ ghi chú cho chạy gắt (`H-01`) → `7:22` Hybrid `VA-22` `[T6]` chỉ mốc `1.000 km` trên HDSD.
- **Tín hiệu âm thanh (Audio Cue):** Click hiện hàng 3; nhịp chậm hơn ở đoạn chốt phạm vi.
- **Lời dẫn (Narration):**
  > Lời khuyên thứ ba là bắt buộc thay nhớt ngay ở ba trăm cây số. [U-04] Thay sớm hay không tùy bạn, nhưng biến nó thành luật chung lại lệch lịch bảo dưỡng của bốn mẫu xe vừa xem. [F-05][F-06][U-04] Còn trào lưu kéo hết ga thật gắt ngay từ đầu thì sao. Video không khuyến nghị cách đó vì trái hướng dẫn nhẹ nhàng trong sổ tay phổ thông, và bạn nên làm theo tài liệu hãng. [H-01]

#### Beat `B15` (`7:40 - 8:15` · `35 s`) — Final Reality Check & Cognitive Synthesis + Khoảng lặng 3
- **Tín hiệu hình ảnh (Visual Cue):** `VM-06` thu gọn, Hybrid owner khép quyển HDSD đặt lên yên xe (`VA-22` `[T6]`) → `7:58` hiện tóm tắt 1 dòng nối hành động–cơ chế; kết bằng **Khoảng lặng 3 (`~1.5–2.0 s`)**.
- **Tín hiệu âm thanh (Audio Cue):** BGM lắng êm; **Khoảng lặng 3 (`1.8 s` Room Tone nhẹ)** cuối `B15`.
- **Lời dẫn (Narration):**
  > Sau tất cả, điều quan trọng nhất không phải là học vẹt mấy mẹo truyền miệng. [I-04] Chạy rô-đai tồn tại để máy, lốp và phanh mới có thời gian ổn định an toàn từ những cây số đầu. [F-02][I-05] Khi đã hiểu chuyện gì diễn ra bên trong ống xi-lanh và dưới mặt lốp, bạn tự biết vì sao phải mở đúng sổ tay thay vì nghe một công thức chung cho mọi xe. [F-04][I-04]

---

### Phân đoạn 5 (`SEQ-05`): Checklist khi nhận xe mới (`8:15 - 9:00`)

#### Beat `B16` (`8:15 - 8:45` · `30 s`) — Checklist 3 bước áp dụng ngay
- **Tín hiệu hình ảnh (Visual Cue):** `VM-07` `[T4]` hiện 3 bước Checklist cạnh cảnh Hybrid owner lật trang bảo dưỡng HDSD (`VA-22` `[T6]`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết ấm áp; tick nhẹ mỗi bước.
- **Lời dẫn (Narration):**
  > Trước khi chạy chiếc xe mới, bạn chỉ cần nhớ đúng ba bước gọn này. Một là xem xe mình chạy xăng hay chạy điện. [F-01][F-10] Hai là giữ nguyên tắc chung: chạy tăng dần nhẹ nhàng, tránh thốc ga và phanh gấp. [F-07][F-11][F-12] Sau đó, tra đúng giới hạn và lịch thay nhớt trong sổ tay của mẫu xe và hãng linh kiện đó. [F-05][F-06][F-11] Ba là luôn lấy sách hãng để kiểm chứng mọi lời khuyên bên ngoài. [I-04]

#### Beat `B17` (`8:45 - 9:00` · `15 s`) — Câu hỏi mở xe máy điện & CTA gọn
- **Tín hiệu hình ảnh (Visual Cue):** Cảnh owner cạnh xe (`VA-21` `[T6]`) + thẻ mở `VM-04` xe máy điện (`AX-8`, `F-10`) và End-Screen sạch.
- **Tín hiệu âm thanh (Audio Cue):** Cue nhạc kết gọn gàng.
- **Lời dẫn (Narration):**
  > Còn với xe máy điện không có ống xi-lanh hay piston, bộ phận tạo lực của nó chạy thế nào và cần giữ gì lúc mới mua lại là chuyện khác. [F-10] Hãy bình luận mẫu xe bạn đang đi và đăng ký kênh để mình mổ xẻ tiếp ở tập sau.

---

**Bàn giao phần kết và nguồn (`Step 0 Public Evidence & CTA Handoff`):**
- **CTA nói thành lời:** Đặt gọn trong `B17` (`SEQ-05`, cuối video), không chèn CTA xin like/subscribe ở `0:00–1:30`.
- **Thẻ nguồn công khai cho Tầng 6 (`write-storyboard`):** Bảng `VM-04` (`B11`) và màn hình kết ghi rõ tên tài liệu, năm và thị trường của `SRC-486` (*Wave Alpha 2025 VN*), `SRC-487` (*Vision 2025 VN*), `SRC-488` (*Winner X 2024 VN*), `SRC-489` (*FAQ Honda VN 2021*), `SRC-490` (*Exciter 155 UBNVE0E0 2023 — English Maldives*), `SRC-492` (*VinFast Feliz 2020 VN*), `SRC-493` (*FAA Powerplant Ch.1*), `SRC-494` (*MAHLE 2021*), `SRC-495` (*Michelin*). Các ví dụ trực tuyến ở `B13–B14` (`SRC-498..501`) ẩn danh tên shop/tác giả theo `[RED-02]`.

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 & Phép kiểm `Audience Task Fulfillment`

### 3.1. Phép kiểm Bắt buộc `Audience Task Fulfillment` (`01_EDITORIAL_RULES.md §6`)
| Câu hỏi kiểm tra (`01_EDITORIAL_RULES.md §6`) | Vị trí đáp ứng trong `05_SCRIPT.md` `v0.3` | Đạt? |
| :--- | :--- | :---: |
| Trong `30–45 s` đầu, người xem biết ngay nên bắt đầu từ đâu? | `B01` (`0:00–0:25`): mở đúng HDSD theo xe ghi 3 mục (*giai đoạn chạy làm quen, giới hạn lúc chạy, mốc bảo dưỡng đầu*) | ✅ Có |
| Mỗi phần giải thích kỹ thuật có liên hệ với hành động thực tế? | `B03–B05` (ống xi-lanh/dầu/núi mài bằng → vì sao cần chạy nhẹ đúng hướng dẫn), `B08` (nhiệt/lực đẩy → đổi tốc độ, tránh thốc ga), `B09` (gió/truyền lực → không nổ tại chỗ để rô-đai), `B10` (bụi kim loại/lọc → tra mốc thay nhớt), `B12` (lốp/phanh → tránh phanh gấp/cua gắt) | ✅ Có |
| Người xem biết những việc cần tránh trong giai đoạn chạy rà? | `B07`, `B09`, `B12`, `B14` | ✅ Có |
| Người xem biết lấy thông tin riêng cho mẫu xe của mình ở đâu? | `B01`, `B10`, `B11`, `B16` | ✅ Có |
| Checklist cuối video đủ cụ thể để áp dụng? | `B16` (`3` bước rõ ràng) | ✅ Có |
| Người xem phân biệt được chạy rà động cơ với làm quen lốp/phanh? | `B12` tách biệt rõ lốp/phanh khỏi xi-lanh máy | ✅ Có |

### 3.2. Bảng Đánh giá Cổng `QG-5` (`ACCEPTANCE`)
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đủ 3 lượt viết `Pass A → Pass B → Pass C`.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): `1.492` từ (`~10:22` gồm `4.5 s` khoảng lặng ở `145` WPM, phù hợp `Profile B` `8–12 phút`).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% mệnh đề gắn `[F/I/H/U]`, `[I-n]` dùng `Spoken Alias <= 5 từ`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt tâm lý (`[RED-03]`).
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đủ Từ điển Phát âm trong `05b_VOICE_PRODUCTION.md` §2.
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Có 2 phương án mở đầu `B01` rõ ràng (`A` theo `SRC-508` vs `B` dự phòng).
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Sạch thẻ cấm (`strip_voice_tags.py`), `05b` tách sạch `[F-n]` và khoảng lặng `video-retime`.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Nguồn hiển thị công khai & CTA cuối `B17`.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đạt `check_narration.py` với `Total REVIEW rows: 0` (`NR-1..NR-11` đều `PASS`).
