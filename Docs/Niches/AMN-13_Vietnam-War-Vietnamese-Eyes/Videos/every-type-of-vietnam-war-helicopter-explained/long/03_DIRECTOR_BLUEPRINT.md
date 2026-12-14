# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản dài 16:9)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`; giữ phương án B ưu tiên + A/C cạnh tranh trước `HG-1`)*
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` · **`REALIZATION_PROFILE`:** `Footage-Led Historical Encyclopedia` — *Observation-led Discovery × Role-Based Design Contrast* (`01 Historical Footage` `VF-01..10` + `02 Archival Photography` `VA-01..28` + `03 Historical Editorial UI` `T4`, `0` `T7`, `0` `T8` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md))
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia` [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md))
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.0` *(trình Owner duyệt `🔴 HG-1`; mọi lựa chọn đóng gói giữ trạng thái `PACKAGING-EVIDENCE-COMPATIBLE` đến khi Owner ký khóa `PACKAGING-LOCKED`)*

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Thay vì đọc thuộc thông số kỹ thuật theo danh sách từ A đến Z, phim dài `16:9` (`~9:30–11:30` thời lượng tự nhiên theo mật độ tư liệu [`D-163`](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) đặt người xem ngay vào chuyển động thực địa của **những đoạn phim chiến trường thật (`1080p` & lưu trữ NARA/KTV)**, khám phá vì sao từ cánh đồng Sóc Trăng ẩm nóng (`1961–1964`) đến đỉnh núi Tây Nguyên và vùng trời miền Bắc, **cùng một cuộc chiến lại tạo ra những hình dáng trực thăng kỳ lạ khác nhau**—và điều gì xảy ra khi sức nóng nhiệt đới, địa hình hay sổ tay bảo dưỡng chưa dịch buộc các lực lượng phải thay đổi cỗ máy giữa cuộc chiến.
- **Điều kiện đầu vào:**
  - [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) (`v1.1` duyệt bởi Owner ngày `2026-12-14`): `Narrative Engine = Footage-led Historical Discovery`; `Central Question`: *Why did different forces in the Vietnam War deploy such radically different helicopter shapes—and how did combat, terrain, and human limits reshape those designs across both sides of the war?*
  - [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`🟢 QG-2 PASS`): `11` mệnh đề sự thật (`F-01..11`), `I-01`, giả thuyết `H-01` (`DMZ 6/1968`), khoảng trống `U-01`, `6` neo kể chuyện `SF-01..06` và [`../assets/MANIFEST.md`](../assets/MANIFEST.md) (`28` ảnh `VA-01..28`, `10` đoạn phim cắt sạch `VF-01..10`, `7` cuộn Archive.org `AO-01..07`, `3` kho xin phép `🔴 PERMISSION REQUIRED`).
- **Ràng buộc định dạng & ngách (khớp Layer 0):**
  - **Khung hình & An toàn `16:9`:** `1920×1080`; toàn bộ video lưu trữ (`VF-01..10`) đặt `fit: "contain"` giữ nguyên tỷ lệ gốc (`03_STYLE_GUIDE.md` §1.4); `source-tag` và nhãn `T6` bảo tàng/hậu chiến hiển thị minh bạch không đè tiêu đề hay phụ đề (`source_y` chuẩn `FX-01`).
  - **Lằn ranh Nội dung (`[BAN-01]`, `[BAN-06]`, `[RED-01..06]`):** `100%` phi thao tác (không mô tả quy trình điều khiển, lắp đạn hay bảo trì chi tiết); `0` cảnh thương vong đẫm máu (dùng `VA-07`, `VF-01..10` sạch, tránh khung thương tích của `VA-08` hoặc giữ góc xa); `0` dùng hình `UH-1` minh họa nhầm `H-21`, `CH-46`, `CH-54`, `Mi-6`; `0` *"sát thủ"*/ca ngợi hỏa lực; tôn trọng bối cảnh `VNAF` & `VPAF` không ép twist kịch tính nhân tạo.
- **Phụ thuộc trọng yếu & Điểm xin quyết định Owner tại `HG-1`:**
  1. **Khóa Packaging (`Title B` ưu tiên vs `A` vs `C` + `Thumbnail Concept A` chính):** Xem Module 2 & §5.
  2. **Nhánh tư liệu động `AO-01..07` & kho xin phép `🔴 PERMISSION REQUIRED`:** Hệ thống đã đủ `10` clip `VF-01..10` (`UH-1` & `CH-47`) + `28` ảnh `VA-01..28` để chạy sản xuất ngay mà **không bị chặn**; nếu Owner muốn kéo thêm clip động cho `H-21` (`AO-01`), `VNAF UH-34` (`AO-02`), `CH-46 720p` (`AO-03`) hay `OH-6A` (`AO-04`) bằng mạng nhanh trước `HG-2`, hoặc mở xin phép `Viện Phim Việt Nam` (`VN-VFI-DSF`), cần xác nhận phạm vi ngay tại `HG-1`.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột `01` — [`00_PROJECT_CONSTITUTION.md`](../../../rules/00_PROJECT_CONSTITUTION.md) & [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md))* | **Các dòng trực thăng theo `5` nhiệm vụ cốt lõi (`H-21/UH-34` $\rightarrow$ `UH-1` $\rightarrow$ `OH-6A/AH-1` $\rightarrow$ `CH-47/46/54/53/HH-3E/53` $\rightarrow$ `VNAF/VPAF Mi-4/Mi-6`)** | Mỗi thiết kế là lời giải vật lý trực quan cho một rào cản thực địa (nhiệt/độ cao Tây Nguyên, tiết diện mặt trước `36 inch`, gãy trục `CH-46`, cẩu khung rỗng `CH-54`, tiếp dầu trên không `HH-3E`, phân tán `MiG` của `Mi-6`): `F-01..F-11`, `I-01`. |
| **`[AXIS-HUM]`** *(Điểm neo con người xác thực, không bi kịch hóa gượng gạo)* | **(1) Thiếu tá Charles L. Kelly (`1/7/1964`, `Dust Off` Vĩnh Long); (2) Thiếu tá Harry Dunn (`17/12/1965`, `KC-130` tiếp dầu `CH-3`); (3) Người lính kỹ thuật/phi công `VNAF` trước `6.000` trang tài liệu & phi công Trung đoàn `919` (`Mi-4/Mi-6`)** | Neo công nghệ vào gánh nặng thật và sự xoay xở của con người ở cả hai phía (`F-05, F-08, F-09, F-10`, `SF-03, SF-05, SF-06`) theo [`Editorial-and-Trust.md`](../../../Channel/Editorial-and-Trust.md) `CH-1..CH-7`, tuyệt đối không bịa thoại hay nội tâm. |

**`[HUM-SCHEMA]`:**
- **Thiếu tá Charles L. Kelly (`57th Medical Detachment`):** Vai trò: Chỉ huy đơn vị tải thương đầu tiên tại Đồng bằng sông Cửu Long; Sự việc & hành động: Sáng `1/7/1964` tại Vĩnh Long giữa hỏa lực dày đặc từ chối rút lui bằng câu bộ đàm xác thực *"When I have your wounded"*; Hệ quả: Hy sinh trong lúc cứu thương binh Mỹ–VNCH (`SRC-604` tr. `37–38`). Nội tâm chưa ghi chép: `UNKNOWN` (không suy diễn).
- **Thiếu tá Harry P. Dunn, James Eastman & Richard Wright (`USAF H-3 Office`):** Vai trò: Phi công & kỹ sư thử nghiệm; Hành động: Chế mũi tiếp dầu và thử bay trên luồng gió `KC-130` `"như thuyền trên sóng"` ngày `17/12/1965` chống lại dự báo gãy cánh của giới kỹ thuật; Hệ quả: Mở đường tiếp dầu trên không từ `6/1967` (`SRC-593` tr. `82–84`).
- **Tập thể phi công & kỹ thuật viên `VNAF` / `VPAF Trung đoàn 919`:** Ghi ở cấp đơn vị/lịch sử có nguồn (`SRC-598..603`), không bịa cá nhân đại diện (`N/A` tiểu sử cá nhân riêng).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo (kế thừa & điều chỉnh từ Layer 0):**
  - Tham chiếu gốc: [`Niche.md`](../../../Niche.md), [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md) §3 (`[ED-PRIN-01..06]`), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.1–1.4 & §4.1 (*Curious, knowledgeable, observant, conversational, lightly witty, respectful, independent*), và [`Best-Practice-Visuals/README.md`](../../../Channel/Best-Practice-Visuals/README.md) (`BP-01..04`).
  - **Điều chỉnh trọng tâm so với `EP-01` (dẫn [`D-216`](../../../../../Decisions/D-216_amn13-mandatory-archival-footage-discovery.md) & `01 v1.1`):** Nếu `EP-01` mở bằng bảng bảo tàng tĩnh rồi mới tìm bổ sung clip, **`EP-03` đảo ngược tỷ trọng ngay từ Blueprint**: **`01 Historical Footage`** (`VF-01..10`) là sân khấu dẫn chuyện mở đầu và giữ nhịp bay thực tế, còn `02 Archival Photography` (`VA-01..28`) làm ảnh cận chứng minh thiết kế (*close inspection*), kèm **`03 Historical Editorial UI`** (đồ họa trong suốt trên ảnh/phim, `0` hộp đen PowerPoint đứng im hay lặp lời thoại).
  - Các chiều không áp dụng/lược bỏ: Không ép luận đề bi kịch triết lý; không gắn khung giả thuyết tranh cãi `DMZ 6/1968` (`H-01`) thành mạch chính (chỉ ghi chú minh bạch ở phần ghi nguồn/chú thích nếu nhắc tới, tránh gây nhiễu).
- **Trình tự khám phá:** Phân biệt *bảng tồn kho nghiên cứu* (`15+` biến thể trong `SRC-563`) với **thứ tự người xem trải nghiệm**: người xem bắt đầu từ **cảnh thật ngoài bãi đáp**, thấy ngay **hiện vật kỳ lạ hoặc vấn đề** (*vì sao chiếc này gù lưng, vì sao chiếc kia mất sạch khoang bụng, vì sao chiếc khác mỏng chỉ `36 inch`*), tự nhận ra mâu thuẫn bằng mắt rồi mới mở lời giải kỹ thuật & hệ quả con người. Không giấu đáp án để làm kịch tính giả.
- **Narrative Engine & câu hỏi trung tâm:** `Footage-led Historical Discovery × Engineering-and-Geography Contrast` — *Why did different forces across the Vietnam War fly radically different helicopters—and how did tropical physics, battlefield threats, and logistics force those machines to mutate?*
- **Hai Engine & Payoff thưởng thức:**
  - *Knowledge Engine:* Phân biệt trực quan các họ trực thăng qua vai trò (`Utility / Medevac`, `Scout + Gunship`, `Medium & Heavy Lift`, `Combat SAR`, `RVNAF & VPAF Fleet`) cùng các con số có `Quant Scope` minh bạch.
  - *Entertainment Engine:* Niềm vui **"Nhìn là Hiểu Cơ chế" (`Visual Design Reveals`)** — cảm giác thú vị khi nhận ra những hình dáng tưởng như kỳ quặc (`H-21` thân cong, `AH-1G` mỏng dẹp `VA-12`, `CH-54` khuyết bụng `VA-17`, `HH-3E` vòi mũi `VA-20`, `Mi-6` cẩu tiêm kích `VA-25`) đều có lý do thực địa rất cụ thể, nhẹ nhàng hóm hỉnh trước sự ngoan cố của tự nhiên & thiết kế nhưng hoàn toàn trang trọng khi chạm tới cái giá con người (`Dust Off`, `frequent wind`).
- **Kết quả nhận thức (`Supported Payoff`):** Khán giả hiểu trọn vẹn rằng trực thăng không phải "vũ khí thần kỳ thống nhất bầu trời" — mọi nhánh từ `US Army`, `USMC`, `USAF` đến `VNAF` và `VPAF` đều phải liên tục trả giá bằng hỏng hóc cấu trúc, bảo dưỡng, thời tiết nóng ẩm và lưới lửa mặt đất (`I-01`).
- **Hướng đề xuất & đánh đổi:** Đã so sánh `3` dàn ý tại `02_SOURCE_DOSSIER.md` §4 (`Phương án A` Niên biểu tuyến tính vs `B` Duyệt theo quân chủng vs **`C` Bách khoa Vai trò Thực địa + Hai phía Việt Nam**). Khuyến nghị **Phương án C** vì tránh lặp lại `UH-1`/`UH-34` ở 4 quân chủng, giữ trọn vẹn hình hài cuốn *Field Guide* năng động qua footage, và làm nổi bật nét riêng của ngách *Where They Stood* mà không giẫm sân `EP-02` (*Battle Timeline*).
- **Dấu ấn & đối chiếu trong ngách (`EP-01`):** Kế thừa phong cách *Battlefield Bronze* (chuyển ngữ nhẹ khi cần trên nền sáng/tối tùy chất ảnh), nguyên tắc **100% đúng mẫu từng cảnh** (`VA-01 H-21`, `VA-11/12 Cobra`, `VA-16 CH-46`), thẻ `source-tag` góc trái, `Editorial Borderless` đồ họa trong suốt (`BP-03`), và tách đôi `10 s Selected Sources` $\rightarrow$ `15 s Native End Screen` ở kết tập (`SRC-588`).

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-EVIDENCE-COMPATIBLE` — trình Owner chọn khóa `PACKAGING-LOCKED` tại `HG-1`):**
  - **Tiêu đề chính đề xuất (`Option B`, `44` ký tự):** **`The Helicopters of the Vietnam War Explained`**
  - **Hai biến thể A/B giữ lại:** **`Vietnam War Helicopters: Beyond the Huey`** (`40` ký tự, `Option C` — cực mạnh cho tệp khán giả đã quen hình tượng Huey) và **`Every Type of Vietnam War Helicopter Explained`** (`46` ký tự, `Option A` — dùng nếu giữ đoạn liệt kê nhanh các mẫu tiền thân `OH-13S/UH-19/CH-37B/HH-43F/Mi-1`).
  - **Ba ý tưởng Thumbnail (`0` `C1` sách in, `0` ảnh `T7`):**
    1. **Concept A (*Đề xuất Chính — `Fleet Shapes Showcase`*):** Bố cục 3 khối hình thật tương phản cực gắt trên nền `Battlefield Bronze` trầm hoặc bầu trời mây lưu trữ: khung chính `UH-1` (`VF-02`/`VA-05`), đặt cạnh hình khung rỗng `"bọ ngựa"` `CH-54` (`VA-18`) và mũi nhọn `AH-1G` (`VA-11`); nhãn ngắn 2–3 chữ tối đa (`"BEYOND THE HUEY"` hoặc không chữ để hình tự nói).
    2. **Concept B (*`Width Paradox`*):** Đặt song song mặt trực diện siêu mỏng `AH-1G` (`VA-12` Cà Mau) cạnh thân rộng cửa mở `UH-1` (`VA-05`), kèm nhãn nhỏ `"WHY SO THIN?"`.
    3. **Concept C (*`Two Skies / Heavy Giants`*):** Đối xứng `CH-47 Chinook` (`VA-14`) và `Mi-6 Hook #7609` (`VA-25` Hà Nội) trên nền phân đôi bản đồ/vi phim.
- **Cửa mở (`0–25 s` — Bridge tới lời hứa Tiêu đề):** Không chạy logo kênh dài; mở bằng cú cắt động **`1080p`** cánh quạt `UH-1` quay gầm trong mây xám (`VF-01`), nối nhanh bóng `UH-1` lướt qua chân trời tím (`VF-07`), `CH-47` cẩu lựu pháo lơ lửng (`VF-04`/`VF-10`) và cắt chớp hai hiện vật bất ngờ (`CH-54` khung rỗng `VA-17` + `Mi-6` Hà Nội `VA-25`) — xác lập ngay lời hứa: từ những cỗ máy dễ hỏng nhất đầu thập niên 1960 đến bầu trời cả hai phía năm 1975.
- **Nhịp & Cầu nối Độc lập (`~9:30–11:30` dự kiến, tái định chuẩn sau `05`):**
  - Giao thoa nhịp **mở bằng footage chiến trường (`Show`) $\rightarrow$ neo ánh nhìn vào chi tiết thiết kế (`Observe`) $\rightarrow$ giải thích cơ chế & con người (`Explain`)**.
  - Áp dụng **Function-First Terminology** & giới hạn địa danh `Toponym Budget <= 3–4` vùng chiến lược hiển thị dần trên bản đồ `CH-12` (*Mekong Delta / Sóc Trăng*, *Central Highlands / Tây Nguyên*, *I Corps / Khe Sanh–DMZ*, *Hanoi / Gia Lâm*).
  - **Đối chiếu chống trùng lặp (`Anti-Overlap Matrix` trong `01 v1.1`):** Khác `EP-01` chỉ nói thoáng vai trò chở quân/pháo `M102` của `UH-1`/`CH-47`; giữ sâu phần chiến dịch riêng (`Ia Drang`, `Lam Sơn 719`) lại cho `EP-02`.
- **Kết & Hành động Sau câu chuyện (`~25 s` cuối theo `03_STYLE_GUIDE.md` §1.3):** Khép mạch nhận thức ở cảnh boong tàu `USS Okinawa` & bầu trời `1975` (`VA-27, VA-28`) cùng ý đọng từ `I-01`. Sau dấu chấm hết tự nhiên: hiện **`10 s` thẻ `Selected Sources` gọn sạch** (gồm đầy đủ ghi công bắt buộc `US National Archives 127-R-4819`, `KTV / Korea Archives KOGL Type 1`, `kitmasterbloke / Diego Delso / Alan Wilson CC BY`), rồi mới chuyển sang **`15 s` Native End Screen** riêng biệt (`WHERE THEY STOOD` ở bên trái, bên phải dẫn thẳng sang tập công khai `EP-01: The Weapons of the Vietnam War Explained` hoặc nút Subscribe, không đặt chữ giữ chỗ *"coming soon"*).

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~10 phút` tham chiếu) | Người xem học gì và vì sao quan trọng | Giá trị trải nghiệm, thay đổi kỳ vọng & lý do đi tiếp | Bằng chứng & Cấp thông tin |
| :--- | :--- | :--- | :--- |
| **0 · Opening Footage Hook (`0–25 s`)** | Trực thăng không chỉ là chiếc `UH-1` trong phim Hollywood; toàn cuộc chiến là cuộc thử nghiệm khổng lồ các thiết kế hoàn toàn khác nhau. | Vượt khỏi định kiến "Huey là tất cả"; kích thích tò mò qua nhịp cắt động `1080p` (`VF-01, VF-07, VF-10`). | `I-01`, `VF-01, 07, 10`, `VA-17, 25`. **Thiết yếu.** |
| **1 · Piston Pioneers (`~1.5 min`)** | Thế hệ piston đầu chiến tranh (`H-21 Shawnee` của Lục quân `12/1961` & `UH-34 Choctaw` của TQLC `4/1962`, cùng chuyển giao `24` chiếc cho `VNAF` `6/1964`). Học quy luật đầu tiên: hơi nóng–độ ẩm triệt tiêu công suất động cơ piston. | Phá lầm tưởng rằng `Huey` mở màn cuộc chiến; tạo cảm giác lịch sử hữu hình khi nhìn thân cong `"chuối bay"` `VA-01` & chiếc `UH-34` hoàng hôn mang cờ VNCH `VA-02`. | `F-01`, `F-02`, `VA-01..04` *(tùy chọn `AO-01, AO-02`)*. **Thiết yếu.** |
| **2 · The Turbine Backbone & Dust Off (`~2.5 min`)** | Bước nhảy tua-bin khí sinh ra `UH-1` (`A/B/C/D/H`, `1 hp / 3 lb` engine weight) — nhưng chính độ cao & nhiệt `95°F` Tây Nguyên phơi bày giới hạn **`184 lb`** của `UH-1D`, buộc động cơ `L-13` trên `UH-1H` (`1.063 lb`) ra đời và làm xương sống cho `850.000–900.000` lượt di tản *Dust Off*. | Chuyển từ giải thích kỹ thuật (*vì sao một lần nữa máy bay phải nâng cấp dù vỏ ngoài y hệt*) sang nhịp lắng nhân văn có thật (`Maj. Charles L. Kelly`, `1/7/1964`). | `F-03`, `F-04`, `F-05`, `SF-01, SF-05`, `VF-02, 03, 06, 08, 09`, `VA-05, 07`. **Thiết yếu.** |
| **3 · Eyes & Claws: Pink Teams (`~1.5 min`)** | Cặp đôi trinh sát `OH-6A Cayuse` ("Loach", `1966`, tiền thân `OH-13S/CH-23`) + trực thăng vũ trang chuyên biệt `AH-1G Cobra` (`9/1967`); lý do ra đời buồng lái dọc thân siêu hẹp và lý do TQLC Mỹ ép bằng được bản hai động cơ `AH-1J Sea Cobra`. | Khoảnh khắc **"nhìn thấy bằng mắt"** (`VA-12` góc chính diện vs `VA-05`) giúp khán giả tự hiểu lý do quân sự chỉ trong 3 giây mà không cần đọc bài giảng thông số. | `F-06`, `SF-02`, `VA-09..12` *(tùy chọn `AO-04`)*. **Thiết yếu.** |
| **4 · Heavy Giants & Mid-Air Rescue (`~2.5 min`)** | Phân nhánh chở nặng (`CH-47 Chinook` & thử nghiệm thất bại `"Go-Go Bird"`, `CH-46 Sea Knight` nứt đuôi làm mất `47%–48%` sức tải USMC `1967`, `CH-54 Skycrane` bỏ khoang bụng để cẩu `20.760 lb`, `CH-53`) + nhánh cứu nạn tầm xa USAF (`HH-43F` $\rightarrow$ `HH-3E/HH-53` với thử nghiệm cưỡi luồng gió `KC-130` `12/1965` & giới hạn *Linebacker II* / *Koh Tang*). | Liên tiếp `3` bất ngờ cơ khí thật: thất bại nứt cấu trúc `CH-46`, thân rỗng xương sống `CH-54`, và cú tự chế cần tiếp dầu của Thiếu tá Harry Dunn (`VA-20` `4K`). | `F-07`, `F-08`, `SF-03, SF-04`, `VF-04, 05, 10`, `VA-13..21` *(tùy chọn `AO-03, AO-07`)*. **Thiết yếu.** |
| **5 · Two Vietnamese Skies & 1975 (`~2.0 min`)** | Mở rộng cân bằng sang hai phía Việt Nam: `VNAF` với gánh nặng bàn giao ồ ạt & **`6.000` trang** sổ tay chưa dịch khiến nửa đội bay `UH-1` có lúc nằm đất (`VA-06, 15, 27`); song song với `VPAF Trung đoàn 919` (`14` tổ `Mi-4`, `7` tổ `Mi-6` đầu `1966`, phân tán dưới lưới lửa Mỹ và cẩu `MiG`, pháo, hàn đê Nhất Trai `1971`, dẫn sang tái biên chế `1975`). | Trả trọn lời hứa ngách *Where They Stood*: không biến hai phía thành đối đầu võ đài giả tạo mà cho thấy bài toán vận hành riêng biệt của người Việt trên chính bầu trời quê hương, khép ở `4/1975`. | `F-09`, `F-10`, `F-11`, `U-01`, `SF-06`, `VA-06, 15, 23..28`. **Thiết yếu.** |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác (`D-216` — 4 lớp phối hợp linh hoạt):**
  - **`01 Historical Footage` (Chủ lực chuyển động):** `VF-01..VF-10` dùng `fit: "contain"` tôn trọng khung hình lịch sử, màu phim gốc không tẩy sửa giả hiện đại.
  - **`02 Archival Photography` (Soi chi tiết & Bối cảnh):** `VA-01..VA-28` dùng `pan-and-tilt-reveal` êm chậm để mắt kịp đọc hình dáng/dấu hiệu (`T1-ARCHIVE` tách bạch nhãn với `T6-CONTEMPORARY` bảo tàng/hậu chiến `2013–2025`; crop sạch mép trắng `VA-19`, crop hàng xe dưới chân `VA-24` ở Tầng 6).
  - **`03 Historical Editorial UI` & `04 Technical Diagram (`T4`):** Dùng **Editorial Borderless** RGBA trong suốt đặt trên cảnh động/nền trầm (`BP-03`) cho thang đo `184 lb vs 1.063 lb`, chiều ngang thân `AH-1G vs UH-1` và bản đồ hoạt họa `CH-12` (tuân thủ `D-147` Hoàng Sa/Trường Sa & tên biển nếu lộ khung biển Đông). **`0` scene cần vẽ `T8`**; **`0` *skeletal animation***; **`0` 2.5D bẻ méo phối cảnh** (`03_STYLE_GUIDE.md` §1.4).
- **Bảng Visual Payoff & Sẵn sàng Tài sản (`[RULE-03-CREATIVE-FEASIBILITY]`):**

| Khám phá / Chuyển biến cốt lõi | Hình cần thấy & Lớp thể hiện (`D-216`) | Trạng thái quyền & nhãn công khai | Tầng phụ trách, năng lực & dự phòng |
| :--- | :--- | :--- | :--- |
| **1 · Không khí bãi đáp & đội hình thực tế (`Opening`)** | Cánh quạt `UH-1` gầm gió mây xám + `UH-1` & `CH-47` bay ngang chân trời (`01 Footage`: `VF-01, VF-07, VF-10`). | `🟢 CLEARED / WITH CONDITIONS` (ghi công `127-R-4819`, `KOGL Type 1`). | Đã cắt sạch (`0` lỗi). **Dự phòng:** có sẵn `VF-03`, `VF-06`. |
| **2 · Độ bền nhiệt piston (`H-21` vs `UH-34`)** | Hàng `"chuối bay"` `H-21` `1963` (`VA-01`) cạnh `UH-34` RVNAF hoàng hôn (`VA-02`) & TQLC `HMM-362` (`VA-03`). | `🟢 CLEARED PD-USGov` (`VA-01..03`). Tùy chọn kéo thêm clip `AO-01, AO-02`. | Sẵn sàng ngay (`1361px–4246px`). **Dự phòng:** dùng ảnh `VA-01..03` kết hợp thẻ niên đại `T4`. |
| **3 · Cú nhảy `184 lb` $\rightarrow$ `1.063 lb` (`UH-1D/H` & `Dust Off`)** | Khoang cửa mở `VF-02` + cất cánh bụi đỏ `VF-03` + `UH-1` tải thương `VA-07` + đồ họa `T4` thanh áp suất nhiệt `95°F` Tây Nguyên (`F-04`). | `🟢 CLEARED / WITH CONDITIONS` (`0` thương tích máu me `[BAN-01]`, bỏ `VA-08`). | Sẵn sàng ngay + cần render sơ đồ `T4` trong suốt ở Tầng 6. |
| **4 · Vì sao `Cobra` hẹp chỉ `~36 inch` (`Pink Teams`)** | Ảnh trực diện `AH-1G` Cà Mau (`VA-12`) đặt đối chiếu song song với thân rộng `UH-1` (`VA-05`) kèm `T4` thước bề ngang trung thực (`Honest Collage`), cộng `OH-6A` (`VA-09, 10`). | `🟢 CLEARED PD-USGov / CC0` (ghi rõ đối chiếu hai ảnh khác nguồn/bối cảnh). | Sẵn sàng ngay (`AO-04` tùy chọn cho clip `OH-6A`). |
| **5 · Khung rỗng `CH-54`, nứt `CH-46` & vòi tiếp dầu `HH-3E`** | `CH-47` cẩu nặng (`VF-04, VF-05`, `VA-14`), lính `CH-46` Khe Sanh (`VA-16`), `CH-54` khung xương (`VA-17, VA-18`), và `VA-20` `HC-130P` tiếp dầu đôi `HH-3E + HH-53B`. | `🟢 CLEARED / WITH CONDITIONS` (ghi công `Alan Wilson CC BY-SA 2.0` ở `VA-18`, `USMC CC BY 2.0` ở `VA-19`). | Sẵn sàng ngay (`AO-03, AO-07` tùy chọn). |
| **6 · Hai bầu trời Việt Nam (`VNAF` & `VPAF 919`)** | `VNAF`: lễ bàn giao `62` `UH-1` `1970` (`VA-06`), Nhảy dù `CH-47` (`VA-15`), boong tàu `Frequent Wind` `1975` (`VA-27, 28`). `VPAF`: `Mi-4` `#5951` (`VA-23`), `Mi-6` `#7609` Hà Nội (`VA-24` crop dưới, `VA-25`), `Mi-8` (`VA-26` nhãn `2013`), bản đồ `CH-12` tuyến sơ tán Gia Lâm/Kiến An. | `🟢 CLEARED / WITH CONDITIONS` (tất cả ảnh Hà Nội ghi công `kitmasterbloke CC BY 2.0`; nhãn rõ bảo tàng / hậu chiến `2013`). `🔴` Kho phim VN giữ ngoài vòng sản xuất trừ khi Owner duyệt xin phép. | Sẵn sàng ngay (`0` phụ thuộc `🔴`). |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Định hướng Giọng & Mastering (`03_STYLE_GUIDE.md` §3–4):** Giọng đọc tiếng Anh nam/nữ trầm ấm, giàu hiếu kỳ trí tuệ (`Eleven v4`, tốc độ mục tiêu **`135–150 WPM`**, theo chuẩn đo *Chuck Miller* `~148–150 WPM` không bao giờ ép `retime` giọng vừa sẵn timecode); chuẩn xuất bản **`-14.0 LUFS (±1.0 LUFS)`**, True Peak **`<= -1.0 dBFS`**, nhạc nền nằm dưới giọng trong dải **`12–26 dB`** (`D-138`).
- **Phân biệt Âm thanh Lịch sử vs Thiết kế:** Toàn bộ `10` đoạn phim `VF-01..10` đều **tắt rạch ròi âm gốc rè nhiễu (`-an`)**; không ghép tiếng nổ súng/mô phỏng chiến trường giả tạo làm như bản ghi thực tế. Chỉ dùng **nhạc nền trầm tiết chế (`cello / ambient drone / sparse pulse`)**, tiếng không gian gió/lật hồ sơ rất nhẹ mang tính `designed sound`, đổi màu phối khí tự nhiên theo từng `2–3` phút giữa `5` chặng vai trò.
- **Silence Map (Mục đích quan sát, không quota cứng):**
  1. *Chặn nhịp chuyển chương Heavy Lift (`VA-17` `CH-54` khung rỗng hoặc `VA-20` `HC-130P` tiếp dầu):* Dừng `1.0–1.5 s` nền room tone `-36 dB` để mắt khán giả kịp đọc kết cấu kỳ lạ trước khi giọng giải thích cất lên.
  2. *Khoảnh khắc `Dust Off` (`1/7/1964`, `SF-05`) & boong tàu `USS Okinawa` `4/1975` (`VA-27`):* Nghỉ `1.2–2.0 s` giữ tôn trọng nhân văn, tuyệt đối không chèn tiếng nổ hay chuyển nhạc lên cao trào sướt mướt.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn (`[ED-PRIN-01..06]`):** Giữ cân bằng đa quân chủng và hai phía Việt Nam như cùng một bầu trời chiến tranh; không biến câu chuyện thành cuộc thi bên nào "tối tân" hơn, không thổi phồng `H-01` (*DMZ 6/1968*) hay bịa tổng tổn thất `VPAF` (`U-01`).
- **Audience Contract (`NO PRIOR MODEL`, `Toponym Budget <= 4` vùng chính):** Giải thích bằng chức năng trước mã máy bay (*"flying banana twin-rotor transport"* trước `H-21`; *"thin-framed gunship"* trước `AH-1G`; *"air-to-air tanker refueling probe"* trước `HH-3E`); chỉ hiển thị nhãn mã trên màn hình khi lời dẫn thực sự gọi tên hiện vật (`SRC-588`).
- **Storytelling Fuel bàn giao cho Layer 4 (`architect-story`):** Toàn bộ bộ `F-01..11`, `SF-01..06`, `VA-01..28` & `VF-01..10` sẵn sàng chia thành **Sequence Map (`5–6` chặng)** với từng điểm kiểm tra `Visual Proof -> Observe -> Explain`, đồng bộ hoàn toàn với bản phễu `Short 9:16`. Không chốt kịch bản chi tiết hay danh sách shot ở đây.

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint (`v1.0`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Kế thừa trọn vẹn `01 v1.1` & `02 PASS`; toàn bộ bằng chứng giữ nguyên phân hạng `F/I/H/U` & ranh giới phi thao tác (`[BAN-06]`), `100%` không viết lời thoại hay danh sách shot. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Trích dẫn và adapt chuẩn `D-215` (*Illustrated Field Guide* ưu tiên **`01 Historical Footage` `D-216`**), mở tập thẳng bằng chuyển động `1080p` khớp lời hứa `Title B` (*The Helicopters of the Vietnam War Explained*). |
| `[QG3-CRIT-3]` | **🟢 PASS** — Khớp đủ `[AXIS-MIL]` (cấu tạo–nhiệm vụ) & `[AXIS-HUM]` (`[HUM-SCHEMA]` cho `Maj. C. Kelly`, `Maj. H. Dunn`, tập thể `VNAF`/`VPAF 919`, giữ `UNKNOWN` đúng giới hạn). |
| `[QG3-CRIT-4]` | **🟢 PASS** — Module 5 phân tách rạch ròi âm thanh thiết kế vs tư liệu tắt âm, giữ mastering `D-138` (`12–26 dB`), và thiết kế `Silence Map` phi quota theo ý đồ quan sát. |
| `[QG3-CRIT-5]` | **🟢 PASS** — `Audience Contract` (`NO PRIOR MODEL`, *Function-First*), bản đồ `CH-12` xuất hiện dần theo vùng, không quá tải mã hiệu hay số liệu. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Đã đối chiếu `3` dàn ý (`A/B/C`) + `3` lựa chọn tiêu đề/thumbnail, lý giải rõ biến thể footage-first khác với `EP-01`. |
| `[QG3-CRIT-7]` | **🟢 PASS** — Toàn bộ `6` khám phá/chuyển biến ở Module 4 đều có cặp `VF`/`VA` sạch quyền + giải pháp dự phòng `0` chặn, kết tập tách đôi `10 s` nguồn + `15 s` End Screen (`SRC-588`). |
| `[QG3-CRIT-8]` | **⚪ Pending — chờ quyết định của Owner tại `🔴 HG-1`** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `[Chờ Owner — trình duyệt v1.0 ngày 2026-12-14]`
- **Các mục cần Owner chọn/xác nhận tại `HG-1`:**
  1. **Hướng Đạo diễn (`Phương án C` `6` chặng `Footage-Led Role & Design Encyclopedia`):** Đồng ý / Chỉnh?
  2. **Khóa Packaging (`Title` & `Primary Thumbnail`):** Chốt **`Title B`** (*The Helicopters of the Vietnam War Explained*, `44` ký tự) + **`Thumbnail Concept A`** (giữ **`Concept B/C`** & **`Title C/A`** test A/B) hay đổi ưu tiên?
  3. **Mở rộng Footage `Archive.org` (`AO-01..07`) & Kho xin phép `🔴 PERMISSION REQUIRED` (`VN-VFI-DSF`, `LOC-RVN-450`):** Chạy ngay bằng `10` clip `VF-01..10` + `28` ảnh `VA-01..28` sẵn trên đĩa, hay kéo thêm clip động cho `H-21`/`VNAF UH-34`/`CH-46`/`OH-6A` (`AO-01..04`) / xin phép tư liệu phía Việt Nam trước `HG-2`?
  4. **Xác nhận bản ngắn phễu `short/03_DIRECTOR_BLUEPRINT.md` (`UH-1D 184 lb vs UH-1H 1.063 lb`):** Đồng ý chạy song hành làm phễu `D-088`?
- **Packaging và `REVALIDATION_SCOPE`:** `[Giữ PACKING-EVIDENCE-COMPATIBLE tới khi Owner duyệt thành PACKAGING-LOCKED]`
