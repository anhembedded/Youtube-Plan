# 04 — Cấu trúc Chuyện kể (Story Architecture — Bản ngắn 9:16)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` (`2026-12-14`: đồng bộ thời lượng đo thực `12/12` TTS `54.00 s` + nhịp nghỉ/hold `9.10 s` = **`1:03.10` / `63.10 s`**, giữ trọn dải `60–75 s` & bỏ nhắc chi tiết cải biến cơ khí theo `05 v1.2` / `[BAN-06]`) · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1, 03 v1.2 (HG-1 LOCKED)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn (`Sequence Map`)

- **Cấu trúc đã chọn & Đối chiếu Trade-off:** Triển khai **`1` câu chuyện xuất xứ hiện vật (`K-50M`) qua `4` pha (`PHASE-1..4`) / `6` beat (`1:03.10` / `63.10 s` theo giọng thật `54.00 s`, đối chiếu baseline nháp `1:08`)**, thay vì cắt `18` súng (`3 giây/khẩu`) thành danh sách đọc tên gấp gáp và đụng vùng an toàn `9:16`. *Đánh đổi:* Không đại diện trực tiếp các nhóm pháo/máy bay trên khung dọc — vai trò đó chuyển sang nút phễu cuối video (`D-088`) dẫn về bản dài `16:9`.
- **Dấu ấn cấu trúc:** Giữ tinh thần *Observation-led Discovery & Illustrated Curiosity* (`short/03 v1.2` `HG-1 LOCKED`) và Persona *Natural Amused Storyteller (C)* (`D-218`), mọi chữ và chủ thể giữ gọn trong vùng an toàn `9:16` (`top >= 12%`, `bottom >= 28%`, `right >= 15%`), và giữ nguyên ranh giới phi thao tác (không mô tả quy trình cắt/gia công, không zoom controls `VA-41`, không `skeletal animation`).
- **Thời lượng dự kiến / đo thực theo `05b` (`D-212`):** **`1:03.10` (`63.10 s`)** *(nằm trong dải `60–75 s` của `short/03 v1.2` và `60–130 s` của `[PLAT-SHORTS]`)*.
- **Phạm vi được phép:** [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) **`v1.2`** (`HG-1 LOCKED`, `PACKAGING-LOCKED`: *Why This 1962 Gun Had Traces of 3 Countries*, `SRC-586`), [`assets/MANIFEST.md`](../assets/MANIFEST.md) (`VA-08`, `VA-07`, `VA-41`), và tùy chọn `VA-44` (`T8` nhãn cố định `"Technical reconstruction"`, `0.0s -> end`, `D-184`).

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm |
| :--- | :---: | :--- | :--- |
| **`PHASE-1` · Visual Hook (`1941` vs `1962`)** | `0:00.0 - 0:07.4` (`7.4s`) | Nhìn thấy ngay cặp đối sánh ngoại hình: một khẩu tiểu liên Thế chiến II dài thân báng gỗ cạnh một phiên bản `1962` thu gọn hơn hẳn, đặt câu hỏi nguồn gốc. | Bố cục đối xứng trên–dưới đọc được ngay khi tắt tiếng (`0–3 s`); `0.6s` hở đầu tạo lực hút mắt trước khi giọng dẫn vào câu hỏi. |
| **`PHASE-2` · 3-Country Provenance** | `0:07.4 - 0:32.7` (`25.3s`) | Lần theo đường đi lịch sử từ `PPSh-41` Liên Xô $\rightarrow$ `Type 50` Trung Quốc $\rightarrow$ di sản báng rút kiểu `MAT-49` Pháp được xưởng `Z1` (`1962`) ghi nhận gắn với `K-50M` (phi thao tác). | Kết hợp `VA-08` với đồ họa bản đồ dòng chảy nguồn gốc `CH-12` trong safe zone (`1941 PPSh-41 -> China Type 50 -> 1962 Z1 & MAT-49`, không bịa năm `1950` cho `Type 50`), giải thích chức năng trước tên gọi. |
| **`PHASE-3` · DIA Archival Confirmation** | `0:32.7 - 0:53.3` (`20.6s`) | Bật payoff *"family tree"* rồi thấy chính sổ tay nhận diện của Cục Tình báo Quốc phòng Hoa Kỳ (`DIA`, `1983`) ghi nhận riêng `K-50M` — xác thực chéo mà không bịa sản lượng (`[G-3]`). | Giữ `0.9s` khoảng dừng tự nhiên khi trang `VA-41` (`1228×1582`) hiện rõ dòng `Figure 42. North Vietnamese K-50M submachinegun`, cấm zoom controls. |
| **`PHASE-4` · Ecosystem Payoff & Funnel** | `0:53.3 - 1:03.1` (`9.8s`) | Nhận ra `K-50M` chỉ là một mảnh của hệ sinh thái pha tạp nhiều thế hệ (`I-01`), nối mượt sang bản dài `16:9` *The Weapons of the Vietnam War Explained*. | Collage thu nhỏ `5` ảnh `READY` (`VA-25, 27, 29, 32, 40`) + `1.86s` giữ khung dẫn `D-088` sạch trên safe zone. |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

| Beat # | Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng (`F/I/H/U`) | Điểm neo Thị giác (`Visual Anchor` & Trạng thái/Dự phòng) |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **`B01`** | `PHASE-1` | `0:00.0 - 0:07.4 (7.4s)` `VO[en; measured=6.08s; non_vo=0.6s; total=7.40s]` | Hiện đối xứng trên–dưới hai dáng súng `1941` (`PPSh-41`) vs `1962` (`K-50M`), ghi rõ đây là montage đối chiếu chứ không chụp chung cùng tỷ lệ; đặt câu hỏi vì sao `K-50M` có hình dáng đó. | Mở móc tò mò tức thì | `[OPEN-Q1]` | `F-05` | `VA-08` (`T6 CC0` `4624×2608`) + `VA-07` (`T1 PD` `1066×323` `contain` trong khung sạch) hoặc tùy chọn `VA-44` (`T8` `"Technical reconstruction"` `0.0s -> end`). |
| **`B02`** | `PHASE-2` | `0:07.4 - 0:20.1 (12.7s)` `VO[en; measured=11.68s; non_vo=0s; total=12.70s]` | Giới thiệu `PPSh-41` (khẩu tiểu liên Liên Xô thời Thế chiến II `1941`) và phiên bản sản xuất tại Trung Quốc (`Type 50`, không bịa năm chưa kiểm), giải thích chức năng trước tên riêng cho người xem mới. | Cấp bối cảnh tiền đề | `N/A` | `F-05`, `SRC-583` | `VA-08` (`T6 CC0`) + đồ họa bản đồ dòng chảy nguồn gốc `CH-12` trong vùng an toàn `9:16` (`y: 260–1320 px`, có animation định hướng, Hoàng Sa/Trường Sa nếu khung bản đồ bao phủ `D-147`). |
| **`B03`** | `PHASE-2` | `0:20.1 - 0:32.7 (12.6s)` `VO[en; measured=11.44s; non_vo=0s; total=12.60s]` | Theo dấu tới xưởng quân giới `Z1` năm `1962` và mối liên hệ với báng trượt kiểu `MAT-49` Pháp (`SRC-582 tr. 69`) trên nền xuất xứ `K-50M` — tuyệt đối phi thao tác, không mô tả bước cắt gia công cơ khí. | Khám phá liên kết 3 nước | `N/A` | `F-05`, `SRC-571`, `SRC-582` | `VA-07` (`T1` `contain` giữ nguyên nhãn bảo tàng) + sơ đồ xuất xứ `1941 USSR PPSh-41 -> China Type 50 -> 1962 Z1 + France MAT-49` (`T4` trong safe zone `9:16`, sạch `C1`). |
| **`B04`** | `PHASE-3` | `0:32.7 - 0:40.2 (7.5s)` `VO[en; measured=5.68s; non_vo=0.9s; total=7.50s]` | Khép cú payoff *"family tree"* trên sơ đồ 3 quốc gia, rồi dành `0.9s` mở trang hồ sơ giải mật `DIA DST-1110H-394-76 tr. 81` để mắt người xem tự đọc tiêu đề tài liệu quân đội Hoa Kỳ về `K-50M`. | Khoảnh khắc xác chứng | `[PAYOFF-Q1]` | `F-05`, `SRC-583` | `VA-41` (`T1` `PD-USGov` `1228×1582` **khung trang tổng quan, cấm zoom vào các nhãn controls**). |
| **`B05`** | `PHASE-3` | `0:40.2 - 0:53.3 (13.1s)` `VO[en; measured=11.92s; non_vo=0s; total=13.10s]` | Xác nhận chéo từ hai phía (`Việt Nam` + `DIA`): dù tồn tại rõ trong tài liệu tình báo đối phương, tổng số khẩu xuất xưởng `Z1` không được ghi trong hồ sơ kiểm chứng (`[G-3]`) nên giữ trung thực ở mốc năm `1962`. | Tin cậy & Trung thực khoảng trống | `N/A` | `F-05`, `U-01/[G-3]` | `VA-41` (`T1` nhãn nguồn `DIA DST-1110H-394-76, p. 81`, đoạn `67.a`) kết hợp `VA-07` (`contain`). |
| **`B06`** | `PHASE-4` | `0:53.3 - 1:03.1 (9.8s)` `VO[en; measured=7.20s; non_vo=1.86s; total=9.80s]` | Khép ý nghĩa chung `I-01`: `K-50M` chỉ là một ví dụ của kho vũ khí đa thế hệ; mở cầu nối `D-088` dẫn sang video dài *The Weapons of the Vietnam War Explained* và giữ `1.86s` cuối cho vùng chạm/thẻ liên kết. | Kết gọn & Dẫn phễu `D-088` | `N/A` | `I-01` | Collage thu nhỏ `VA-25, 27, 29, 32, 40` (`T6`, `READY` ở `MANIFEST.md`) trong `x: 72–910 px`, `y: 260–1320 px` dẫn sang video dài. |

- **Tốc độ tham chiếu & Đo thực TTS (`05b v1.2`):** Tiếng Anh `Short 9:16` đo thực trên `12/12` tệp MP3 `Chuck Miller · Eleven v4` (`54.00 s` thô) + `3` nhịp mở/giữ có chủ đích (`B01` `0.60s`, `B04` `0.90s`, `B06` `1.86s`) & khoảng nghỉ tự nhiên giữa câu. Tổng thời lượng trên `VP-040_en`: **`1:03.10` (`63.10 s`)**; **`142` đơn vị đọc** *(vẫn đạt dải `60–75 s`)*.

---

## 3. Kiểm tra Tiến triển & Cổng `QG-4`

- **Bàn giao sang Tầng 5 (`write-script`) & Tầng 6 (`write-storyboard`):**
  - *Tầng 5:* Giữ trần từng beat (`154 từ` tổng), mở đầu đi thẳng vào `1941 vs 1962`, giải thích chức năng trước tên `PPSh-41` và `MAT-49`, tuyệt đối không bịa tổng sản lượng `Z1` (`[G-3]`) và không dùng câu chữ mô tả cách cắt gọt cơ khí.
  - *Tầng 6:* Đặt toàn bộ chữ và hình trong vùng an toàn `9:16` (`top >= 12%`, `bottom >= 28%`, `right >= 15%`), giữ `VA-07` trong hộp `contain` sạch không upscale vỡ hạt, dùng `VA-41` ở mức **khung trang tổng quan (cấm zoom controls)**, gắn `"Technical reconstruction"` (`0.0s -> end`) nếu dùng `VA-44`, và ghi công `CC` đầy đủ theo [`../assets/MANIFEST.md`](../assets/MANIFEST.md).
- **Kết luận cổng `QG-4`:** **`🟢 PASS`** — Sẵn sàng mở Tầng 5 (`write-script`) song song hoặc nối tiếp bản dài.

| Mã | Kết quả & dẫn chứng |
| :--- | :--- |
| `[QG4-CRIT-1]` | **🟢 PASS** — Chọn `1` câu chuyện xuất xứ (`K-50M`) qua `4` pha phù hợp *Observation-led Discovery* & phễu `D-088`, dành đủ `non_vo` ở `B01`, `B04`, `B06`. |
| `[QG4-CRIT-2]` | **🟢 PASS** — Đủ 8 cột chuẩn V3 (`B01..B06`), cộng tổng chuẩn `68 s` / `154 từ` theo `165 WPM` (`basis=effective`), không trừ trùng nhịp thở. |
| `[QG4-CRIT-3]` | **🟢 PASS** — Mọi dữ kiện nối về `F-05`, `I-01`, `U-01/[G-3]`; `VA-08`, `VA-07`, `VA-41` đồng bộ `assets/MANIFEST.md` (cấm zoom controls `VA-41`), `VA-44` tùy chọn không chặn. |
| `[QG4-CRIT-4]` | **🟢 PASS** — Thi hành `short/03 v1.2` (`HG-1 LOCKED`), đưa điểm tựa xưởng `Z1` & lính mang rừng rậm có nguồn, giải thích thuật ngữ trước ký hiệu (`NO PRIOR MODEL`). |
| `[QG4-CRIT-5]` | **🟢 PASS** — Không chứa lời thoại hoàn chỉnh (Tầng 5) hay shot/timecode từng khung (Tầng 6), phi thao tác `100%`. |
| `[QG4-CRIT-6]` | **🟢 PASS** — Nêu rõ trade-off loại kiểu liệt kê 18 súng trong 60s, bảo toàn *Battlefield Bronze* `9:16`, mọi phụ thuộc có phương án dự phòng chạy ngay. |
