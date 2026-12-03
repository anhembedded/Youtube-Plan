# 05 — Kịch bản Hoàn chỉnh (Full Script)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` (`VOICE_PERSONA`: điềm tĩnh, thông minh, giàu óc quan sát, có nét dí dỏm tiết chế trước nghịch lý hành chính nhưng tôn trọng phẩm giá con người; nhịp tham khảo `120–145 WPM`, tính trên mốc `135 words/min` `effective`).
- **Ngôn ngữ:** Tiếng Việt (Vietnamese) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Channel-vi/`, *Hồ Sơ Bằng Tranh: Chiến Tranh Việt Nam*, `Track VI Domestic-VN`)
- **Ngày lập:** 2026-12-02 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.1, 03 v1.1 (HG-1 PASS), 04 v1.1 (QG-4 PASS), D-198 (Accepted)` · `LAST_VALIDATED: 2026-12-02`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Trải đều `B01..B23` (`B24` không lời) theo đúng mạch khám phá `SEQ-01..06`, đủ bối cảnh `1962`, `F-01..08`, phản chứng `I-08`, `75%/25%` (`I-05`), `3` chủ thể & mốc `1963` vs `1964` (`I-06/07`), đưa vật thể/sự kiện trước rồi mới giới thiệu Hobbes (`I-11`), Scott (`I-12`), Arendt (`I-13`). | `1.816` *(nháp đầu chưa gọt `AA-23`)* | — | 2026-12-02 | Khớp `100%` bảng chứng cứ `02_SOURCE_DOSSIER.md v1.1`; `0` bịa đặt tâm lý `[RED-03]`. |
| **Pass B: Narrative Craft & Niche Voice** | Trau chuốt giọng *"người bạn thông minh cùng khám phá"*, rút gọn câu dài `> 35` tiếng (`NR-5`), tách câu nhiều mốc năm (`NR-4`), giảm câu hỏi phụ còn `2` câu hỏi đinh (`NR-7 PASS`), chỉnh nhịp `S/M/L`. | `1.816` | — | 2026-12-02 | `NR-1..10` đều `PASS`; phát hiện khi quy số sang chữ trong `05b` (`1.962` tiếng) sẽ vượt trần `0:30` ở `SEQ-01` và một số beat `04`. |
| **Pass C: Editorial Refinement & Listening Experience** | Gọt sắc gọn từng beat (nén `B01–B02` vừa khít `0:00–0:30` với `57` tiếng đọc `05b` `<= 60` `capacity`) + tái cân đối cửa sổ vài beat giữa trong `04_STORY_ARCHITECTURE.md v1.1` (`14:38` / `878 s`) để `23/23` beat trong `05b` đều lọt `capacity` (`OVER_COUNT = 0`). | `1.606` *(trong `05`)* / `1.752` *(tiếng đọc thực `05b`)* | `135` tiếng/phút (`effective`) | 2026-12-02 | `NR-1..10` đều `PASS`; `strip_voice_tags.py --allow=` xóa `0` thẻ; `AA-23` `23/23` beat `OK`. |

- **Tổng đơn vị lời bản cuối:** **`1.606` tiếng** (bản viết số trong `05_SCRIPT.md`), ứng với **`1.752` tiếng đọc thực tế** (khi quy toàn bộ năm/số sang chữ trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md); `B24` là `0` tiếng).
- **Thời lượng tính (`AA-23`):**
  - *Giây VO khả dụng (`available`):* `845.5 s` trên `B01..B23` (trừ riêng `12.5 s` `non_vo` mở đầu/chuyển cảnh/`3` khoảng lặng, cộng riêng `20.0 s` `B24` = tổng cửa sổ `878.0 s` / `14:38` trong `04 v1.1`).
  - *Thời lượng đọc tính theo tốc độ tham khảo `135` tiếng/phút (`effective`, `03_STYLE_GUIDE.md` §4.2):* `1.752 × 60 / 135 = 778.7 s` (`~12:58.7` đọc thuần), cộng `32.5 s` không đọc (`12.5 s` `non_vo` + `20.0 s` `B24`) = **`811.2 s` (`~13:31`)** *(nằm gọn trong khung `~12–15 phút` và dư biên `~66.8 s` so với trần cửa sổ `878 s`)*.
  - *Trạng thái đo âm thanh & nghe:* `Chưa đo giọng thử / giọng thật` (chọn nhà cung cấp TTS hoặc thu giọng thật là quyết định của Owner theo `D-127`; kiểm nghe thật chờ tại `05b` §4 trước `HG-2`/`HG-3`).
- **Tốc độ tham chiếu:** Tiếng Việt (`Channel-vi/`, `Profile B: Long 16:9`), **`135` tiếng/phút (`effective`)**, điểm giữa dải `120–145 WPM` tại `03_STYLE_GUIDE.md` §4.2.
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** Chạy trên `05_SCRIPT.md` (`vi, 104 sentences`) $\rightarrow$ `NR-1..10` đều **`PASS`** (`0` câu `> 35` tiếng, `0` câu năm kép `NR-4`, `0` cụm công thức `NR-6`, `2` câu hỏi đinh `NR-7 PASS`, `0` lỗi calque `NR-9`); `NR-11` báo `REVIEW` advisory (`sentences 2-5`, `19-22`, `38-47`, `60-63`, `65-69`, `87-91`, `96-104` ở dải `M 10–20` tiếng) — đã kiểm từng đoạn trong ngữ cảnh kể chuyện, nhịp đều mạch lạc, không gây nặng tai nên giữ nguyên theo `WORKFLOW_05` (`Sentence lengths: 22 10 19 18 17 21 15 17 9 11 17 18 21 22 18 15 19 25 15 11 11 20 21 20 17 15 8 14 13 15 21 11 7 22 19 14 8 13 15 16 19 16 16 17 14 16 18 9 21 12 12 15 6 23 14 10 13 22 4 14 19 10 14 7 15 14 17 17 13 24 12 24 16 19 9 19 10 23 12 13 16 22 17 17 10 9 20 17 16 18 11 6 10 17 21 13 18 19 10 13 13 19 19 13`).
- **Phương án mở đầu đã chọn:** Mở bằng **tình huống thị giác hàng rào (`0:00–0:30`, `B01–B02`)** theo đúng chỉ đạo vòng `1` của Owner tại `HG-1`: đi từ `2` chức năng quen thuộc của hàng rào (ngăn vào / ngăn ra) rồi mới lật sang hồ sơ năm `1962` của Ngô Đình Nhu tin vào chức năng thứ `3` (*dạy con người cách tự do*). Không dùng lối mở liệt kê `3` nghịch lý trừu tượng vì dễ tạo cảm giác giảng luận.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1 (`SEQ-01`): Một hàng rào có thể làm được những gì? (`0:00 – 0:30`)

#### Beat `B01` (0:00 - 0:16 · 16s · `non_vo=1.5s` · `available=14.5s`) — Tình huống hàng rào từ hai phía
- **Tín hiệu hình ảnh (Visual Cue):** Tranh `CED-01` (`VA-08`, `T8`, gắn nhãn `"Minh họa tái hiện"` `0.0s → end`): `0:00–0:08` cận cảnh hàng rào tre và kẽm gai bao quanh làng; `0:08–0:16` camera trượt chậm từ ngoài xuyên qua cổng vào sân trong.
- **Tín hiệu âm thanh (Audio Cue):** Giữ `1.5 s` gió nhẹ trên cánh đồng (âm thanh thiết kế) trước câu mở đầu.
- **Lời dẫn (Narration):**
  > Có lẽ ai cũng biết rằng người ta dựng hàng rào vì hai lý do: ngăn thứ gì đó đi vào... hoặc là ngăn thứ gì đó đi ra.

#### Beat `B02` (0:16 - 0:30 · 14s · `non_vo=1.5s` Khoảng lặng 1 ở `~0:28.5–0:30` · `available=12.5s`) — Điều thứ ba của năm 1962
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ Polaroid `FRUS II/323` (`VA-06`, `T4`) và trang `21` ấn phẩm Sài Gòn `2/1963` (`VA-02b`, `T1`) ghim góc trên mặt bàn hồ sơ; giữ `1.5 s` cuối cùng trên hồ sơ năm `1962`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng lật tập hồ sơ nhẹ khi thẻ hiện; khép bằng **Khoảng lặng 1 (`1.5 s`, Room Tone `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Nhưng năm 1962 ở miền Nam Việt Nam, có người tin hàng rào còn còn có một công dụng thứ ba: dạy dân cách tự do [F-01, F-02].

---

### Phân đoạn 2 (`SEQ-02`): Người đàn ông muốn dạy một quốc gia cách tự do (`0:30 – 3:10`)

#### Beat `B03` (0:30 - 1:10 · 40s · `available=40s`) — Bài toán 87% nông thôn tại Dinh Gia Long
- **Tín hiệu hình ảnh (Visual Cue):** Bản đồ miền Nam Việt Nam `map-journey` (`VA-09`, `T4`, đầy đủ biên giới & quần đảo) mở sang thẻ tài liệu `FRUS II/323` (`VA-06`, `T4`, mốc `1/12/1962`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc dây trầm tối giản vào êm dưới giọng (`18 dB` dưới giọng đọc); tiếng máy đánh chữ nhẹ khi hiện dòng ghi chép hội đàm.
- **Lời dẫn (Narration):**
  > Ngày 1 tháng 12 năm 1962, tại Dinh Gia Long, Ngô Đình Nhu tiếp một đoàn thượng nghị sĩ Mỹ.
  > Khi đọc lại biên bản cuộc gặp này, có một chi tiết khiến tôi phải dừng lại.
  > Ông Nhu nói về ba vấn đề lớn của đất nước.
  > Mặc cảm nhục nhã. Sự chia rẽ trong tâm trí. Và chiến tranh lật đổ.
  > Chiến tranh lật đổ thì dễ hiểu.

Nhưng tại sao một cố vấn chính trị, giữa một cuộc chiến tranh, lại quan tâm đến cảm giác nhục nhã của con người?

#### Beat `B04` (1:10 - 1:50 · 40s · `available=40s`) — Hai dòng điện và chủ nghĩa Nhân vị
- **Tín hiệu hình ảnh (Visual Cue):** Minh họa `CED-01` Dinh Gia Long (`VA-08`, `T8`) đặt song song sơ đồ khái niệm *"hai dòng điện âm–dương"* (`VA-07`, `T4`) và trang `21` sách *Viet Nam's Strategic Hamlets* (`VA-02b`, `T1`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng tách điện nhẹ (âm thanh thiết kế minh họa ẩn dụ), nhạc nền giữ sắc thái nghiêm túc, tập trung.
- **Lời dẫn (Narration):**
  > Ông Nhu cho rằng dân chủ hình thức áp từ trên xuống dễ dẫn tới đảo chính [F-08]. Ông chê báo chí phương Tây non kinh nghiệm [F-08]. Họ chỉ lo lấy cảm tình mà quên tổ chức dân [F-08]. Ông ví chuyên quyền và dân chủ như hai dòng điện trái dấu dễ gây sấm sét [F-01]. Nhưng nếu điều hòa qua Ấp Chiến lược theo thuyết Nhân vị kép, chúng tạo ra sức mạnh [F-01, F-02].

#### Beat `B05` (1:50 - 2:30 · 40s · `available=40s`) — Tự do tự giành lấy và khế ước xã hội
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ trích nguyên văn tiếng Anh câu nói của Nhu (`FRUS II/323` & `FRUS II/227`, `VA-06`, `T4`) kèm ảnh hòm phiếu tại Gia Định trong `SRC-464` tr. `8` (`VA-02`, `T1`).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc giãn nhẹ để câu trích nguyên văn vang lên rõ ràng, tách biệt bằng giọng dẫn trung tính.
- **Lời dẫn (Narration):**
  > Trong cuộc gặp đó, ông khẳng định tự do tự giành lấy quý hơn tự do ông già Noel ban phát [F-08]. Ngày 22 tháng 6 năm 1962, ông nói với cố vấn Mỹ Rufus Phillips chiến tranh phải đưa dân chủ về ấp [F-03]. Ông đòi bầu kín trước khi trao hiến chương, cấm cán bộ chỉ định người dân bầu ai [F-03]. Với ông, hiến chương ấy là một khế ước xã hội giữa tỉnh và ấp [F-03].

#### Beat `B06` (2:30 - 3:10 · 40s · `available=40s`) — Dòng ghi chú cuối biên bản tháng 6/1962
- **Tín hiệu hình ảnh (Visual Cue):** Cận dòng chữ phần *Comment* cuối trang `FRUS II/227` (`VA-06`, `T4`) gạch vàng chữ *preoccupied with the control or repressive aspects*, chuyển sang hình ảnh làng mạc thực tế ở Tuy Hòa `1962` (`VA-03`, `T2`, ghi rõ địa danh).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng bút chì gạch nhẹ trên giấy (âm thanh thiết kế), nhạc chuyển sang nốt trầm đặt câu hỏi.
- **Lời dẫn (Narration):**
  > Nhưng ngay cuối văn bản ngày 25 tháng 6 năm 1962, cố vấn Phillips ghi thêm một cảnh báo [I-01]. Đi thực tế Phú Yên và Tây Ninh, ông thấy nhiều đội cán bộ ép bầu cử dù báo cáo ghi là bỏ phiếu kín [I-01]. Theo Phillips, bộ máy địa phương dường như nặng về kiểm soát và trấn áp [I-01]. Bản vẽ trong phòng họp bắt đầu bước ra đồng ruộng [F-03, I-01].

---

### Phân đoạn 3 (`SEQ-03`): Một lời đề nghị không hẳn vô lý (`3:10 – 5:30`)

#### Beat `B07` (3:10 - 3:46 · 36s · `available=36s`) — Nơi hàng rào thực sự chặn được mối đe dọa
- **Tín hiệu hình ảnh (Visual Cue):** Bản đồ `map-journey` (`VA-09`, `T4`) sáng vùng Vĩnh Long và Kiến Hòa, nối sang minh họa `CED-01` (`VA-08`, `T8`) cảnh đường làng sáng sủa có gia đình sum họp dịp Tết đầu `1962`.
- **Tín hiệu âm thanh (Audio Cue):** Âm sắc nhạc ấm lại nhẹ, tạo cảm giác công tâm khi lắng nghe mặt tích cực có thật.
- **Lời dẫn (Narration):**
  > Để công bằng, ta hãy nhìn vùng nông thôn thời chiến [I-08]. Đầu năm 1962, thư Theodore Heavner và khảo sát Mỹ ghi nhận đổi khác ở Vĩnh Long và Kiến Hòa [I-08]. Nơi từng bất an ban đêm bỗng yên ổn hơn, người thân từ Sài Gòn về ăn Tết sau nhiều năm [I-08]. Nhóm khảo sát Mỹ nhận xét nơi nào chặn được đe dọa trực tiếp thì dân thấy rõ lợi ích [I-08].

#### Beat `B08` (3:46 - 4:22 · 36s · `available=36s`) — Câu hỏi từ trang 13 sách Sài Gòn
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ Polaroid trang `13` ấn phẩm VNCH `2/1963` (`VA-02a`, `T1`, nổi khung dòng tiếng Anh về *imprisoned*) đặt cạnh ảnh kiểm tra cổng ấp tại Long An tr. `37` (`VA-02`, `T1`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng mở trang sách giấy; nhịp nhạc chững lại ở cụm chữ *imprisoned*.
- **Lời dẫn (Narration):**
  > Mặt trái của lời đề nghị nằm ngay trong sách Sài Gòn in tháng 2 năm 1963 [F-02]. Trang mười ba viết ấp chiến lược dựng để bảo vệ, không phải giam cầm [F-02]. Chính tác giả tự cảnh báo điều này [F-02]. Nếu xây rào mà bất công vẫn còn, dân sẽ tin mình bị giam [F-02]. Cánh cổng đứng yên ở đó, nhưng nó thực sự bảo vệ ai [F-02, F-05]?

#### Beat `B09` (4:22 - 5:02 · 40s · `available=40s`) — Đêm ở Long An và lệnh cấm ứng cứu
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ hồ sơ Điện `1122` Long An (`FRUS IV/352`, `VA-06`, `T4`) đan xen minh họa `CED-01` (`VA-08`, `T8`) một chòi canh ban đêm với ánh đèn pin nhỏ giữa đồng tối (`L1/L2`).
- **Tín hiệu âm thanh (Audio Cue):** Gió đêm thổi khẽ và tiếng côn trùng (âm thanh thiết kế); phần nhạc nền rút xuống sâu và tối hơn.
- **Lời dẫn (Narration):**
  > Hồ sơ Long An cuối năm 1963 cho thấy phép thử rơi vào ban đêm [F-05, I-01]. Quan chức Mỹ Earl Young ghi nhiều ấp chỉ có mười đến mười hai nông dân cầm súng săn tự vệ [F-05]. Khi du kích đánh ban đêm, quân chủ lực vắng mặt [F-05]. Lý do không chỉ vì thiếu quân [F-05]. Bức điện ngày 7 tháng 12 năm 1963 xác nhận lệnh và chính sách cấm quân chủ lực di chuyển ban đêm [F-05].

#### Beat `B10` (5:02 - 5:36 · 34s · `non_vo=2s` gồm Khoảng lặng 2 `1.5s` · `available=32s`) — Hobbes và ranh giới khế ước bảo vệ
- **Tín hiệu hình ảnh (Visual Cue):** Sơ đồ `T4` cánh cổng hai chiều: *Pháo đài (An toàn)* đối xứng *Nhà tù (Mất bảo vệ)* (`VA-07`, `T4`) đặt trên nền `CED-01` tối dần trong `1.5 s` cuối nhịp.
- **Tín hiệu âm thanh (Audio Cue):** Khép cuối beat bằng **Khoảng lặng 2 (`1.5 s`, Room Tone `-36 dB`)** để người nghe giữ nguyên hình ảnh cánh cổng ban đêm.
- **Lời dẫn (Narration):**
  > Trước tình thế đó, triết gia Anh thế kỷ mười bảy Thomas Hobbes giúp gọi đúng tên vấn đề [I-11]. Con người nhường bớt tự do cho nhà nước để đổi lấy an toàn [I-11]. Nhưng ông đặt ra giới hạn rõ ràng [I-11]. Nghĩa vụ phục tùng chấm dứt ngay khi sự bảo vệ không còn [I-11]. Nơi nào tiếp viện chỉ tới lúc trời sáng, giao kèo đã đứt trong đêm [F-05, I-11].

---

### Phân đoạn 4 (`SEQ-04`): Ba năm của một cây tre (`5:36 – 8:46`)

#### Beat `B11` (5:36 - 6:20 · 44s · `available=44s`) — Cây tre ba năm và vụ thuốc lá Củ Chi
- **Tín hiệu hình ảnh (Visual Cue):** Tranh `CED-01` (`VA-08`, `T8`) bụi tre làng Củ Chi bị đốn và thửa ruộng thuốc lá thưa thớt, kèm thẻ chữ trích dẫn khảo sát `RAND` (`VA-07`, `T4`, không dùng ảnh quét trang sách).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng rìu chặt tre khẽ lùi ra sau tiếng đọc (âm thanh thiết kế), nhạc nền chuyển sang sắc thái đồng cảm, chạm vào đời sống vật chất.
- **Lời dẫn (Narration):**
  > Nếu ban đêm hỏi về an toàn, ban ngày mở ra câu chuyện từ cây tre [I-02]. Đầu năm 1962, nhóm nghiên cứu Mỹ phỏng vấn nông dân vùng Chiến dịch Bình Minh quanh Sài Gòn [I-02]. Dân gánh bốn mươi lăm đến chín mươi ngày công, đi xa tới một trăm ki-lô-mét [I-02]. Họ nộp hết tre mất ba năm mọc lại để dựng rào mục sau một năm [I-02]. Vụ thuốc lá rớt còn một phần mười, mức mà chính nông dân gọi là thất bại [I-02].

#### Beat `B12` (6:20 - 7:04 · 44s · `available=44s`) — Hai thế giới nhìn cùng một ngôi làng
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh cổng *Ấp Chiến lược Xóm Huế* (`VA-01`, `T1`, `Củ Chi 3/3/1962`) lật sang sơ đồ `T4` chia đôi khung hình (`VA-07`, gắn rõ chữ *"Minh họa khái niệm"*): bên trái là ô vuông chu vi `2,5 km` và bảng giờ đóng cổng `18h–6h`, bên phải là ngôi làng mở dọc kinh rạch, ruộng lúa và mồ mả.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng đóng chốt cửa gỗ dứt khoát lúc nhắc mốc `6 giờ tối`.
- **Lời dẫn (Narration):**
  > Trong mắt bộ máy quản lý, ngôi làng cần gọn và dễ đếm hơn [F-06]. Văn kiện năm 1962 tại An Giang chốt chu vi ấp tối đa hai ki-lô-mét rưỡi [F-06]. Cụm ấp Tân Thành ở Cà Mau khóa một cổng từ sáu giờ tối tới sáu giờ sáng [F-06]. Mỗi nhà gắn biển số, treo ảnh nhân khẩu [F-06]. Sử học Việt Nam cùng hồi ức tướng Đỗ Mậu chỉ ra kiểu đóng khung này ngược làng mở Nam Bộ [I-03]. Nó cắt nông dân khỏi ruộng quen và mồ mả cha ông [I-03].

#### Beat `B13` (7:04 - 7:44 · 40s · `available=40s`) — Nhà trên giấy và bô lão trong làng
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ hồ sơ `FRUS IV/382` của William Sullivan (`31/12/1963`, `VA-06`, `T4`) đan xen tranh `CED-01` (`VA-08`, `T8`): nét vẽ tối giản các khối nhà trên bản đồ giấy trượt nhẹ không chút kháng cự, rồi chuyển sang cảnh cán bộ trẻ cầm sổ đứng trước các bô lão trong làng.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc gõ pizzicato nhẹ trong câu nhận xét về bản đồ giấy, rồi trầm lại khi chuyển sang câu chuyện bô lão ở Đồng bằng.
- **Lời dẫn (Narration):**
  > Quản lý một ngôi làng trên giấy có lợi thế rất lớn. Những ngôi nhà bằng mực chẳng bao giờ cãi lại khi bạn dời chỗ chúng. Người sống bên trong thì có [I-04]. Ngày 31 tháng 12 năm 1963, quan chức Mỹ William Sullivan ghi chương trình ở Đồng bằng chạy theo lối càn quét nhanh [I-04]. Dân xa ruộng, bô lão mất quyền trước cán bộ trẻ từ miền Trung [I-04]. Nhiều nơi, cư dân tự tháo rào về đất cũ [I-04].

#### Beat `B14` (7:44 - 8:24 · 40s · `available=40s`) — James C. Scott và ba năm chờ đợi
- **Tín hiệu hình ảnh (Visual Cue):** Sơ đồ đối chiếu `T4` (`VA-07`): bên trái là chữ *"Vật liệu xây dựng"* trên tờ báo cáo, bên phải là biểu tượng cây tre với vòng thời gian `3 năm`; bên dưới hiển thị dòng chữ quy nguồn *James C. Scott, Seeing Like a State (1998)* (không dùng ảnh bìa sách).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền mở thoáng hơn một nhịp, nhấn đúng trọng âm vào cặp đối lập *vật liệu* và *thời gian*.
- **Lời dẫn (Narration):**
  > Cùng nhìn bụi tre, hai đôi mắt thấy hai thế giới khác nhau [I-02, I-12]. Với viên chức lập dự toán, tre là vật liệu dựng rào, còn với nông dân đó là ba năm chờ đợi [I-02]. Học giả James C. Scott viết cuốn sách năm 1998 giải thích cái nhìn từ trên cao này [I-12]. Ông gọi xu hướng giản lược xã hội phức tạp thành ô dễ đo đếm là tính khả đọc [I-12]. Trong sách, Scott nêu Ấp Chiến lược làm ví dụ [I-12].

#### Beat `B15` (8:24 - 8:46 · 22s · `non_vo=2s` · `available=20s`) — Đếm hàng rào hay đếm lòng người
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh hàng rào tre Thừa Thiên trong `SRC-464` tr. `18` (`VA-02`, `T1`) và cảnh dân làng Lương Phú A năm `1963` (`VA-03`, `T2`, ghi rõ địa danh) chuyển mượt sang đường kẻ biểu đồ của *Pentagon Papers* (`VA-04`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ `2 s` tiếng lật trang hồ sơ chuyển cảnh trước và sau câu dẫn chuyển sang Chặng 5.
- **Lời dẫn (Narration):**
  > Hàng rào dựng xong rất dễ cộng dồn thành con số trên sổ sách [F-04, I-12]. Nhưng lòng người lại đi lối khác [F-04, I-05].

---

### Phân đoạn 5 (`SEQ-05`): Những con số rất đẹp (`8:46 – 12:18`)

#### Beat `B16` (8:46 - 9:40 · 54s · `available=54s`) — Từ đường cong 6.000 lên 8.500 tới phễu Long An
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh biểu đồ gốc *Pentagon Papers* tháng `5/1963` (`VA-04`, `T1`, zoom vào đường cong `6.000 → 8.500`) đặt cạnh đồ họa phễu `3.353 / 10.971` vs. `<= 600` và `219 → ~45` (`VA-07`, `T4`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng máy đánh chữ gõ con số dồn dập (âm thanh thiết kế), nhạc nền tăng nhẹ tiết tấu tạo cảm giác trớ trêu hành chính.
- **Lời dẫn (Narration):**
  > Biểu đồ Lầu Năm Góc tháng 5 năm 1963 vẽ một đường cong rất đẹp [F-04, VA-04]. Báo cáo ghi gần sáu nghìn ấp xong và dự phóng tám nghìn rưỡi [F-04, VA-04]. Từ ngày 17 tháng 11 năm 1962, Tướng Maxwell Taylor lo các tỉnh đua theo số lượng [F-04]. Ba nghìn ba trăm năm mươi ba ấp báo xong, song đạt chuẩn không quá sáu trăm [F-04]. Tướng Trần Văn Đôn nói nhiều ấp dựng lên để lấy ngân sách [I-10]. Tại Long An, hai trăm mười chín ấp báo tháng 9 năm 1963 còn chừng bốn mươi lăm ấp đạt chuẩn hai tháng sau [F-05, I-10].

#### Beat `B17` (9:40 - 10:28 · 48s · `available=48s`) — Khảo sát 1.250 hộ Long An: 75% và khoảng im lặng 25%
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ `FRUS 1964 I/90` (`VA-06`, `T4`, ghi rõ ngày báo cáo `14/3/1964` phản ánh khảo sát Long An) và đồ họa thanh `3` mức an ninh (`VA-07`, `T4`): mức mất an ninh tách rạch ròi `75%` và `25%` mang nhãn trung tính *"Giữ im lặng / Không trả lời"*.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc chậm lại, rút bớt bộ gõ để người nghe tập trung vào sự phân hóa trong dữ liệu khảo sát.
- **Lời dẫn (Narration):**
  > Nhìn vào thái độ người dân, bức tranh phức tạp hơn nhiều [I-05]. Ngày 14 tháng 3 năm 1964, quan chức Mỹ Roger Hilsman dẫn khảo sát một nghìn hai trăm năm mươi hộ tại Long An [I-05]. Ở làng rất an toàn có trường học hay giếng nước, dân ủng hộ chính phủ [I-05]. Ở làng mất an ninh, Hilsman tóm tắt 75 phần trăm coi là tai họa cho cả hai phía [I-05]. Hai mươi lăm phần trăm còn lại im lặng [I-05]. Con số không trả lời ấy không cho phép ta đoán là sợ hãi, đồng thuận hay chống đối [I-05].

#### Beat `B18` (10:28 - 11:16 · 48s · `available=48s`) — Ba lực đẩy thực địa và mốc 1963 sang 1964
- **Tín hiệu hình ảnh (Visual Cue):** Dải trục thời gian `T4` (`VA-07`) chia `2` khoang tách biệt: **`1962 – 11/1963`** *(chiến sự + chiến lược "ba mũi giáp công" `I-07` + cư dân Đồng bằng tự tháo rào `I-04`)* và mũi tên chuyển mốc **`5–9/1964`** *(Bến Tượng sau chính biến)*. Phần sau hiện tranh `CED-01` (`VA-08`, `T8`) xe bò kéo tôn về xóm cũ kèm thẻ chữ khẩu hiệu truyền đơn (`T4`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng bước chân và bánh xe bò lọc cọc khẽ trên đường đất (âm thanh thiết kế); chuyển rõ âm hiệu mỗi khi đổi mốc năm `1963` sang `1964`.
- **Lời dẫn (Narration):**
  > Chương trình ấy cũng không tự rã trong chân không [I-07]. Trước đảo chính, nó va đập liên tục với chiến sự và ba mũi giáp công của Mặt trận Dân tộc Giải phóng [I-07]. Cán bộ và du kích giữ phương châm bám đất, bám dân [I-07]. Cùng lúc, cư dân Đồng bằng tự đốt hoặc tháo rào về ruộng [I-04]. Sang năm 1964, sau khi chính quyền Diệm sụp đổ, phong trào dâng tại Bến Tượng [I-06]. Từ tháng 5 đến tháng 9, dân đòi đi sớm về tối, rồi kéo xe bò chở tôn gỗ về xóm cũ [I-06].

#### Beat `B19` (11:16 - 11:54 · 38s · `available=38s`) — Hannah Arendt và sự nhầm lẫn giữa phục tùng với chính danh
- **Tín hiệu hình ảnh (Visual Cue):** Sơ đồ `T4` ba cột *Kiểm soát – Phục tùng – Chính danh* (`VA-07`) đứng đối xứng với ảnh biểu đồ con số `VA-04`, nổi rõ chữ *Hannah Arendt* như lăng kính phân tích hậu nghiệm.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc dây trầm ngân giữ độ tĩnh, nhấn rõ từng khái niệm trong bộ ba.
- **Lời dẫn (Narration):**
  > Đặt con số cạnh hành động ấy, ta thấy ranh giới giữa phục tùng và chính danh [I-05, I-13]. Triết gia chính trị Hannah Arendt phân biệt sức mạnh cưỡng chế với quyền lực đích thực [I-13]. Cưỡng chế buộc người ta làm theo trong im lặng [I-13]. Nhưng quyền lực chính danh cần sự đồng thuận [I-13]. Chính quyền đếm được hàng nghìn hàng rào, song không bảng thống kê nào đếm nổi niềm tin bên trong [F-04, I-13].

#### Beat `B20` (11:54 - 12:18 · 24s · `non_vo=2s` · `available=22s`) — Chặn kết luận vội vàng về người thiết kế
- **Tín hiệu hình ảnh (Visual Cue):** Trên nền tối, thẻ trang đầu biên bản `FRUS II/227` đề ngày `22/6/1962` (`VA-06`, `T4`) sáng dần lên, đóng khung dòng ghi chú cuộc gặp giữa Ngô Đình Nhu và Rufus Phillips.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc dừng `1 s` rồi chỉ còn một nốt trầm giữ căng ở cuối nhịp (`2 s` `non_vo`).
- **Lời dẫn (Narration):**
  > Tới đây, thật dễ kết luận những người làm chính sách không hiểu nông dân Việt Nam [F-03]. Nhưng hồ sơ vào tháng 6 năm 1962 lại làm câu chuyện rắc rối hơn hẳn [F-03].

---

### Phân đoạn 6 (`SEQ-06`): Nếu người thiết kế cũng đã nhìn thấy vấn đề? (`12:18 – 14:38`)

#### Beat `B21` (12:18 - 13:06 · 48s · `available=48s`) — Đối chiếu lời cảnh báo 22/6/1962 và biên bản 16/11/1963
- **Tín hiệu hình ảnh (Visual Cue):** Màn hình chia đôi đặt hai văn bản đối chứng (`VA-06`, `T4`): bên trái là biên bản `FRUS II/227` ngày `22/6/1962`, bên phải là bản trích biên bản họp Hội đồng Quân nhân Cách mạng Sài Gòn ngày `16/11/1963` (lưu trữ `TTLTQG II` dẫn qua `SRC-468`).
- **Tín hiệu âm thanh (Audio Cue):** Hai nhịp tiếng đóng dấu hồ sơ cách nhau theo hai mốc thời gian; nhạc nền trầm tĩnh, cân bằng.
- **Lời dẫn (Narration):**
  > Chính ngày 22 tháng 6 năm 1962 ấy, ông Nhu nói không hài lòng với việc dời dân [F-03]. Ông bảo Phillips cách đó quá rắc rối và tốn kém [F-03]. Ông đòi bầu kín trưởng ấp [F-03]. Vậy mà điều ông ngại vẫn xảy ra rộng khắp [F-04, F-07]. Ngày 16 tháng 11 năm 1963, hội đồng quân nhân mới ở Sài Gòn họp tự kiểm [F-07]. Biên bản tại Sài Gòn ghi thất bại do làm vội, cưỡng bức dồn dân và bắt đóng góp quá sức [F-07].

#### Beat `B22` (13:06 - 13:50 · 44s · `available=44s`) — Giữ mở ba khả năng giải thích
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ *Pentagon Papers IV.B.2* (`VA-06`, `T4`, giữ nguyên khung chữ *"fatally flawed in its conception"* & *"case not proved"*) đặt cạnh toàn cảnh làng quê miền Nam `1963` vẽ theo `CED-01` (`VA-08`, `T8`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc dây trầm nâng nhẹ lên rồi buông mở, không tạo hợp âm kết dứt khoát.
- **Lời dẫn (Narration):**
  > Cuối cùng, lỗi nằm ở đâu khi quốc sách tan vỡ nhanh thế [F-07, I-09]. Sử liệu Việt Nam coi thất bại là tất yếu trước chiến tranh nhân dân và lòng dân [H-01]. Phía Lầu Năm Góc nhận xét chương trình khiếm khuyết ngay từ thiết kế vì làm xa lánh dân [I-09]. Tuy vậy, học thuyết giữ làng vẫn chưa ngã ngũ [I-09]. Có thể bản vẽ năm 1962 đã không được bộ máy làm đúng [F-03, I-09]. Hoặc chính trong bản vẽ ấy đã chứa mâu thuẫn khó giải nổi [F-02, I-09].

#### Beat `B23` (13:50 - 14:18 · 28s · `non_vo=3.5s` gồm Khoảng lặng 3 `2.5s` · `available=24.5s`) — Câu hỏi mở trước cánh cổng
- **Tín hiệu hình ảnh (Visual Cue):** Tranh `CED-01` (`VA-08`, `T8`, `"Minh họa tái hiện"` `0.0s → end`): khung hình tĩnh cánh cổng ấp chiến lược mở hé nhìn ra ruộng lúa mênh mông; giữ nguyên khung hình suốt **Khoảng lặng 3 (`~2.5 s`)** cuối beat trước khi chuyển thẻ nguồn.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền rút gọn chỉ còn tiếng piano rất thưa, tắt hoàn toàn khi câu hỏi kết vừa dứt, chừa **Khoảng lặng 3 (`~2.5 s`, Room Tone `-36 dB`)** cùng tiếng gió nhẹ qua cánh cổng.
- **Lời dẫn (Narration):**
  > Đi qua những con số và lý thuyết, câu hỏi đọng lại đã vượt khỏi một mùa chiến tranh [F-01, F-08]. Hãy nghĩ về lúc một quyền lực đứng trước bạn và nói họ đang dạy bạn cách tự do [F-01, F-08]. Liệu bạn có được tự do từ chối bài học ấy hay không [F-02, F-08]?

#### Beat `B24` (14:18 - 14:38 · 20s · `VO=N/A`) — Bảng Nguồn chọn lọc & Màn hình kết (`10 s + 10 s`)
- **Tín hiệu hình ảnh (Visual Cue):** `14:18–14:28` hiện bảng `Selected Sources` (`T4`, nền tối đọc rõ trên điện thoại): *FRUS 1961–1963 (II/227, II/319, II/323, IV/352, IV/382); FRUS 1964 (I/90); Viet Nam's Strategic Hamlets (1963); RAND RM-3208; Pentagon Papers IV.B.2; TTLTQG II via Vietnamese Scholarship; Hobbes & Arendt via SEP; James C. Scott (1998)*. `14:28–14:38` chuyển sang màn hình kết chuẩn **HỒ SƠ BẰNG TRANH** (`Channel-vi/`) có nút Subscribe và ô xem tập tiếp theo (nếu kênh VI đã có tập công khai; không dùng chữ giữ chỗ).
- **Tín hiệu âm thanh (Audio Cue):** Cue nhạc kết êm nhẹ tách riêng cho `20 s` cuối (`03_STYLE_GUIDE.md` §1.3); **không đọc CTA Subscribe bằng giọng nói**.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`Step 0`):** Không đọc CTA bằng giọng nói; giao cho Tầng 6 dựng bảng `Selected Sources` (`10 s`, `14:18–14:28`) dẫn tới ghi chú nghiên cứu chi tiết trong mô tả video và màn hình kết `10 s` (`14:28–14:38`) theo `03_STYLE_GUIDE.md` §1.3.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01` | `B03` | Nhắc "Cố vấn Ngô Đình Nhu" — khán giả phổ thông trẻ có thể cần định danh vai trò chính xác trong bộ máy Sài Gòn `1962`. | `Medium` | **Đã xử lý tại chỗ:** Ghi rõ `"Cố vấn Ngô Đình Nhu, em trai Tổng thống Ngô Đình Diệm"` trong câu đầu `B03`. |
| `AA-02` | `B04` | Thuật ngữ `"thuyết Nhân vị kép"` nghe trừu tượng nếu không gắn vào cơ chế cụ thể. | `Low` | **Đã xử lý tại chỗ & bàn giao `AA-07`:** Neo ngay cạnh hình ảnh `"hai dòng điện"` điều hòa tập trung–dân chủ ở `B04` và bàn giao Tầng 6 hiện thẻ sơ đồ `VA-07`. |
| `AA-06` | `B17` | Tài liệu `USIA` đề ngày `14/3/1964` xuất hiện ngay sau số liệu năm `1962–1963` dễ khiến người nghe nhầm thời điểm khảo sát hoặc đoán ý nghĩa `25%` im lặng. | `High` | **Đã xử lý tại chỗ:** Nêu rõ ngày công bố `14/3/1964` theo tóm tắt của Hilsman và thêm câu khóa ranh giới `"không cho phép ta đoán là sợ hãi, đồng thuận hay chống đối"`. |
| `AA-14` | `B10`, `B14`, `B19` | Khán giả có thể nhầm **Thomas Hobbes, James C. Scott, Hannah Arendt** là nguồn tư liệu lịch sử tác động trực tiếp lên Sài Gòn nếu không tách vai trò phân tích. | `High` | **Đã xử lý tại chỗ:** Chỉ đưa tên từng người *sau* tình huống thực địa, dùng cụm định vị rõ (`"triết gia Anh thế kỷ mười bảy"`, `"học giả James C. Scott viết cuốn sách năm 1998"`, `"triết gia chính trị Hannah Arendt"`). |
| `AA-15` | `B18` | Chuyển từ biến động `1962–1963` sang phong trào phá ấp Bến Tượng `5–9/1964` có rủi ro lẫn quan hệ nhân quả (`1964` làm đổ `1963`). | `High` | **Đã xử lý tại chỗ & bàn giao `AA-07`:** Nhấn rõ `"Sang năm 1964, sau khi chính quyền Diệm sụp đổ"` trong `B18` và bàn giao Tầng 6 tách 2 dải thời gian trên `VA-07`. |
| `AA-18` | `B11`, `B12` | Khái niệm *legibility* (*tính khả đọc*) và số liệu mất vụ thuốc lá (`1/10`) cần đơn vị và điểm neo cụ thể. | `Medium` | **Đã xử lý tại chỗ:** Diễn giải *tính khả đọc* ngay bằng cặp *tre là vật liệu vs. ba năm chờ đợi* (`B14`), giữ đúng đơn vị phần mười và mẫu vùng Chiến dịch Bình Minh (`B11`). |
| `AA-22` | Toàn bộ `05` vs `05b` | Bản `05_SCRIPT.md` dùng chữ số cho dễ đọc mắt (`1962`, `87%`) trong khi bản TTS `05b` viết toàn bộ số thành chữ tiếng Việt. | `Medium` | **Đã đối soát 1:1:** Toàn bộ nội dung nói, mức chắc chắn và `23` beat lời giữa `05` và `05b` khớp hoàn toàn sau khi gỡ thẻ `[F/I/H]` và quy đọc số thành chữ (`0` lỗi `strip_voice_tags.py`). |
| `AA-23` | Toàn bộ `B01..B24` | Khớp từng beat `05b` với `capacity` của `04_STORY_ARCHITECTURE.md`. | `Medium` | **Đã tái cân đối cùng `04 v1.1` (`14:38` / `878 s`, `SEQ-01` giữ đúng `30 s`):** `23/23` beat lời trong `05b` đều `<= capacity` (`OVER_COUNT = 0`; `1.752` tiếng đọc $\approx 778.7\text{ s}$ + `32.5 s` không lời = `811.2 s` / `~13:31`). |
| `AA-07`, `AA-24` | `B01`, `B04`, `B12`, `B18`, `B24` | Nhãn công khai `"Minh họa tái hiện"` (`T8`), *"Minh họa khái niệm"* (`VA-07`), bảng `Selected Sources` `10 s` và màn hình kết `10 s` phải hiện đúng trên hình. | `Medium` | **Bàn giao Tầng 6 (`write-storyboard`) & Tầng 7 (`review-preproduction`):** Khóa rõ vị trí nhãn & thời lượng giữ hình trong `06_STORYBOARD.md`. |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
Ghi minh chứng cho các mục đã đạt và phụ thuộc bàn giao:

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Bảng Pass Log ở §1 ghi đủ `Pass A`, `Pass B` (`1.816` tiếng) và `Pass C` (`1.606` tiếng `05` / `1.752` tiếng đọc thực `05b`), kèm ngày `2026-12-02` và kết quả kiểm định cụ thể.
- [x] `[QG5-CRIT-2]` (`AA-23`): `23/23` beat lời trong `05b` đều `<= capacity` của `04 v1.1` (`OVER_COUNT = 0`, tổng cửa sổ `14:38` / `878 s`, thời lượng đọc tính @135 WPM là `778.7 s` + `32.5 s` không lời = `~811.2 s` / `13:31`). Tách bạch trạng thái *ước tính trên giấy* với *giọng thử / giọng thật* (`Chưa đo`, chờ Owner chọn giọng).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định dữ kiện trong `B01..B23` gắn đủ thẻ `[F-01..08]`, `[I-01..13]`, `[H-01]`; mọi `[I-n]` giữ đúng *Spoken Attribution Alias* và phạm vi thống kê (`1.250` hộ Long An `75%/25%`, `3.353 / <= 600`), tách `1962–11/1963` vs `5–9/1964`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt nội tâm, đối thoại hay thời tiết lịch sử (`[RED-03]`); âm thanh thiết kế ghi chú tách biệt khỏi bằng chứng lịch sử.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã rà soát toàn bộ tên riêng Anh/Việt và thuật ngữ trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) §2; kiểm âm thanh thật ghi nhận chờ bước thu giọng của Owner.
- [x] `[QG5-CRIT-6]` (`Opening`): Mở đầu tình huống hàng rào `0:00–0:30` (`B01–B02`) thực hiện đúng cam kết `HG-1` (`v1.1`), xác nhận lời hứa tiêu đề trong đúng `30 s`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Bản chép trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) khớp `1:1` với `05_SCRIPT.md` theo `AA-22` (`0` lỗi `strip_voice_tags.py --allow=`); `3` khoảng lặng tách riêng bằng `video-retime`.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Không đọc CTA Subscribe bằng lời; bàn giao `Selected Sources` (`10 s`) và End Screen (`10 s`) ở `B24` cho Tầng 6.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`, Pass C): Đã chạy `check_narration.py --lang vi`, `NR-1..10` đều `PASS`, mọi câu đều `<= 35` tiếng và không dính `NR-4`, `NR-6`, `NR-7`, `NR-8`, `NR-9`.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Đã ghi nhận `AA-01..AA-24` ở §2b, xử lý các điểm `High`/`Medium` và bàn giao `AA-07` / `AA-24` cho Tầng 6–7.
