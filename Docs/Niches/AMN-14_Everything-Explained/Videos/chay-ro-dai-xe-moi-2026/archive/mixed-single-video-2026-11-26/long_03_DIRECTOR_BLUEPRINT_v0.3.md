> **[ARCHIVED — SUPERSEDED BY D-170 (2026-11-27)]** Bản nháp hỗn hợp một video đơn lẻ cũ (`long/03_DIRECTOR_BLUEPRINT.md`); lưu trữ để đối chiếu lịch sử.

# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Xe máy mới mua: Chạy rô-đai thế nào cho đúng? (`chay-ro-dai-xe-moi-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn Khóa theo Định dạng (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9 (0–30s xác nhận lời hứa Title/Thumbnail · bản đồ Open Loop mỗi 2–3 phút · khoảng lặng 1.0–2.5s có chọn lọc)`
- **Ngách:** `AMN-14_Everything-Explained` (`ConMeoBietBoi` · `TOPIC-09`)
- **Phiên bản:** `v0.3` (Quay lui từ `QG-5` theo tái cấu trúc **Action-First → Mechanism-to-Decision** `[ED-07]` của Owner ngày 2026-11-26, [SRC-506](../../../../../../README.md#7-source-register), `VD-09`)
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` — 🔴 **HUMAN GATE 1 (Owner Review)**
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn, Tính khả thi Tư liệu & Điểm mới (Director Statement & Feasibility)

<!-- REQUIRED: VISION, CREATIVE_FEASIBILITY, NOVELTY -->
- **Tầm nhìn trải nghiệm người xem:** Đảo trục trải nghiệm từ *"học cơ khí xong mới biết mình phải làm gì"* sang **Action-First → Mechanism-to-Decision (`[ED-07]`)**: *Người xem vừa nhận xe máy mới → biết ngay việc đầu tiên cần làm (`0:00–0:45`, mở HDSD đúng mẫu xe ghi 3 thông số) → đi vào bên trong động cơ để hiểu vì sao phải chạy rà (`0:45–2:45`) → nắm các nguyên tắc vận hành thực tế gắn liền cơ chế tải/nhiệt/làm mát (`2:45–5:15`) → đối chiếu sự khác nhau giữa mẫu xe, lốp/phanh và lời khuyên trực tuyến (`5:15–8:15`) → mang về Checklist 3 bước áp dụng ngay (`8:15–9:00`)*. Mỗi phần giải thích cơ chế bắt buộc gắn trực tiếp với một quyết định hoặc hành động cụ thể của người lái.
- **Bám sát tư liệu thật & Yêu cầu kỹ thuật (`[RULE-03-CREATIVE-FEASIBILITY]`):**
  - *Tư liệu nền (`T1–T6` từ `02_SOURCE_DOSSIER.md`):* Giữ nguyên bộ `7` Visual Masters `PRO-007` (`VM-01..VM-07`) + `2` ảnh tham khảo FAA (`VA-01..VA-02`) + cảnh Hybrid bên xe máy/HDSD (`VA-21..VA-26`; không dùng `VA-27`), `0` `Tier C`, `0` `T7`. Không cần thu thập thêm nguồn mới; toàn bộ điều chỉnh là sắp xếp lại trình tự và mục đích từng khối kiến thức.
  - *Lưu ý minh bạch hình ảnh (`[RED-04]`):* `VA-01..VA-02` gắn nhãn tham khảo nguyên lý piston–xi-lanh; sơ đồ phóng đại gắn nhãn minh họa cơ chế, không theo tỷ lệ thực tế; bảng so sánh `VM-04` ghi rõ tên mẫu xe, thị trường, năm/phiên bản và nguồn (`SRC-486..490`).
  - *Yêu cầu kỹ thuật mới (`[TECH-REQUEST]`):* **Không — Dùng năng lực dựng hiện có** (`vidkit` + `PRO-007` theo `D-155`).
- **Điểm khác biệt so với 2 video gần nhất của kênh (`[RULE-03-NOVELTY]`):** Là tập thử đầu tiên (`Pilot 01`) của `AMN-14`. Khác biệt phương pháp ở bản `v0.3`: khởi phát bằng **hành động thực tế của người mới mua xe (`0:00–0:45`)** rồi dùng cơ chế kỹ thuật để củng cố từng quyết định vận hành (`Action-First`), thay vì giấu lời khuyên thực tế tới phút thứ 3.
- **Ranh giới bất biến (`[RULE-03-SEPARATION]`):** Chỉ thiết kế kiến trúc nhận thức, ánh xạ cơ chế–hành động, nhịp sóng giữ chân và ngữ pháp hình–âm; không viết lời dẫn chi tiết hay bảng chia shot ở tầng này.

---

## 2. Đan cài Hai Trục Nội dung & Điểm tựa Con người (`RULE-03-DUAL-AXIS` & `RULE-03-HUMAN-SCHEMA`)

<!-- REQUIRED: MACRO_AXIS, MICRO_AXIS, HUMAN_ANCHOR -->
| Trục nội dung (theo `00_PROJECT_CONSTITUTION.md` của ngách) | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm (dẫn mã `F/I/H/U`) |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`Macro Axis` — Cơ chế kỹ thuật phục vụ quyết định thực tế)** | Mọi cơ chế giải thích phải gắn ngay với một hành động hoặc quyết định của người lái | `crosshatch` & `plateau honing` → lý giải vì sao cần giai đoạn rà khớp nhẹ đầu đời (`F-02`, `F-04`); tiếp xúc piston–xéc-măng → lý giải tránh tải cao/thốc ga sớm (`F-03`, `F-07`, `I-02`); dải tải/vòng tua biến thiên → lý giải tránh chạy lì 1 tốc độ (`F-07`, `I-01`); làm mát gió vs dung dịch & truyền lực → lý giải vì sao nổ máy tại chỗ là không cần thiết (`F-08`, `F-09`); dầu/lọc → lý giải kiểm tra mốc thay dầu trong HDSD (`I-03`, `F-05`, `F-06`); lốp/phanh mới → tránh phanh gấp/cua gắt lúc đầu (`F-11`, `F-12`). |
| **Trục Vi mô (`Micro Axis` — Trải nghiệm nhận xe & Lăng kính kỹ sư)** | Khởi đầu và dẫn dắt xuyên suốt từ câu hỏi thực dụng của người vừa nhận xe mới | Tình huống đại diện một người vừa nhận xe máy mới đứng trước nhiều lời khuyên trái chiều, mở quyển HDSD giấy (`VA-21`, `VA-22`) cùng người dẫn kỹ sư để tìm ra **cần làm gì trước → tại sao phải làm vậy → kiểm chứng lại lời khuyên ngoài đời**. |

### Hồ sơ Con người (`[HUM-SCHEMA]` / Điểm tựa Tập thể xác thực — Tình huống đại diện)
- **Chế độ áp dụng:** `Điểm tựa tập thể xác thực (tình huống đại diện người vừa nhận xe máy mới tại VN cùng người dẫn kỹ sư trung tâm, không phải thống kê hành vi)`
1. **Bối cảnh & Vai trò:** Người mua xe máy mới tại Việt Nam (`Wave Alpha`, `Vision`, `Winner X`, `Exciter 155`, hoặc xe điện `Feliz` — `F-01`, `F-05`, `F-06`, `F-10`) đối diện ngay các câu hỏi thực tế trong tuần đầu nhận xe.
2. **Biến cố / Trải nghiệm thực tế:** Nghe cùng lúc các chỉ dẫn mâu thuẫn về tốc độ chạy, nổ máy tại chỗ và mốc thay dầu (`F-05..F-08`, `F-13`, `U-01..U-06`).
3. **Lựa chọn & Hành động:** Mở đúng quyển HDSD của mẫu xe mình ngay từ bước đầu (`SEQ-01`), đối chiếu cơ chế kỹ thuật phía sau từng quy định (`SEQ-02`, `SEQ-03`) và kiểm chứng lời khuyên truyền miệng (`SEQ-04`).
4. **Cái giá & Hệ quả:** Tránh lãng phí thay dầu dày đặc không bắt buộc, tránh nổ máy tại chỗ kém làm mát trên xe gió, và giữ an toàn khi lốp/phanh mới còn đang làm quen mặt đường/đĩa (`F-08`, `F-11..F-13`).
5. **Tiếng nói trực tiếp / Vật chứng trích dẫn:** `SF-01` (`FAA`), `SF-03` (`MAHLE`), `SF-04` (`Honda`/`Yamaha`), `SF-05` (`FAQ Honda VN`), `SF-07` (trích dẫn đối chiếu ẩn danh `SRC-498`, `[RED-02]`).

---

## 2a. Bảng Nối Cơ chế → Hành động Thực tế (`[ED-07]` & `01_EDITORIAL_RULES.md §5`)

*(Giữ nguyên toàn bộ độ chính xác cơ chế của Mô hình `0 + 8` câu hỏi từ `v0.2` — tách Hướng dẫn hãng `[Confirmed]` vs Giải thích cơ khí `[Inferred]`, sửa `60%` tải trọng chở của ví dụ Honda, bỏ số `80 µm`, `50–60%` góc nghiêng và số ô tô Ferodo/EBC — nay khóa thêm cột **Hành động thực tế đi kèm** cho từng mảnh cơ chế.)*

```mermaid
flowchart TD
    S0["Buoc 0: Nhan xe may moi -> Mo dung HDSD mau xe<br/>(3 thong so: giai doan, gioi han, moc bao duong)"] --> EV["Xe dien (vd: Feliz)<br/>Khong co cum xi-lanh xang (F-10)"]
    S0 --> G["Xe may xang (Xe so · Tay ga · Con tay)<br/>Kieu xe KHONG quyet dinh moc chung"]
    G --> M1["Be mat Plateau + Crosshatch (F-02, F-04)<br/>-> Hanh dong: Can giai doan van hanh ban dau theo HDSD"]
    G --> M2["Tiep xuc Piston - Xec-mang & Tai/Nhiet (F-03, I-01, I-02)<br/>-> Hanh dong: Bien thien toc do, tranh thoc ga & qua 60% tai trong cho (vd Honda)"]
    G --> M3["Lam mat gio vs dung dịch & Truyen luc (F-08, F-09)<br/>-> Hanh dong: Khong dung no may tai cho lam cach ro-dai"]
    G --> M4["Dau & loc quan ly hat mai min (I-03)<br/>-> Hanh dong: Tra moc thay dau lan dau trong HDSD (F-05, F-06)"]
    G --> M5["Lop & Phanh moi tach biet (F-11, F-12)<br/>-> Hanh dong: Tranh phanh gap & cua gat giai doan dau"]
```

| Cơ chế kỹ thuật (`02_SOURCE_DOSSIER`) | Quyết định / Hành động thực tế của người mới mua xe | Ranh giới chứng cứ cần giữ |
| :--- | :--- | :--- |
| **1. `Crosshatch` giữ dầu + `Plateau` chịu tải (`F-02`, `F-04`)** | Hiểu tại sao xe mới dù gia công chính xác vẫn cần giai đoạn chạy rà đầu đời theo sổ tay (và vì sao chạy rà không phải cố làm hỏng máy) | Không đưa `80 µm`; tách đỉnh chịu tải vs rãnh dầu; không suy từ `crosshatch` ra cùng một mốc km |
| **2. Tiếp xúc Piston–Xéc-măng & Dải tải/nhiệt (`F-03`, `F-07`, `I-01`, `I-02`)** | Tránh thốc ga đột ngột, tránh chở nặng quá mức khuyến nghị (`60%` tải trọng chở trong ví dụ Honda) và không giữ mãi một chế độ tốc độ khi hãng khuyên thay đổi | Tách Lớp 1 (HDSD Honda) vs Lớp 2 (cơ chế liên quan có giới hạn suy luận); `60%` là tải trọng chở, không phải độ mở ga |
| **3. Làm mát gió vs dung dịch & Truyền lực (`F-08`, `F-09`, `SF-05`)** | Không dựng chống đứng nổ máy tại chỗ nhiều phút để chạy rô-đai | Dẫn đúng FAQ Honda VN *"không cần thiết để chạy rà"*, không biến thành lệnh cấm nổ máy mọi tình huống; phân biệt xe gió vs dung dịch |
| **4. Dầu nhớt & Bộ lọc (`I-03`, `F-05`, `F-06`)** | Kiểm tra và thực hiện đúng mốc bảo dưỡng / thay dầu lần đầu trong HDSD của mẫu xe mình | Không khẳng định hạt mài là lý do duy nhất tạo ra mốc `1.000 km` |
| **5. Lốp mới & Má phanh mới (`F-10..F-12`, `I-05`)** | Tránh tăng tốc gắt, phanh gấp và vào cua nghiêng sâu ngay khi mới nhận xe (kể cả xe điện) | Không dùng số km/dặm ô tô Ferodo/EBC; không nói mọi lốp đều có chất tách khuôn giống nhau; bỏ `50–60%` góc nghiêng |

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
| Phương án | Ý niệm trung tâm & Câu hỏi kịch tính | Điểm bùng nổ nhận thức (Cognitive Synthesis + mã `F/I`) | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A (Tái cấu trúc Action-First)** | **Đi từ việc người mới nhận xe cần làm trước tiên, rồi mổ xẻ cơ chế để giải thích từng hành động:** Mở bằng câu hỏi *"Vừa nhận xe mới, làm gì trước khi nghe lời khuyên chạy rô-đai?"* → chốt bước mở HDSD ghi 3 thông số → kéo vào manh mối vân xước `crosshatch` để trả lời *vì sao* phải tuân thủ giới hạn đó → hướng dẫn cách chạy thực tế gắn cơ chế → đối chiếu lời khuyên mạng & chốt Checklist. | Người xem không chỉ biết xéc-măng và `crosshatch` để làm gì, mà hiểu **mỗi quy tắc lái xe trên đường xuất phát từ tương tác vật lý thật trong máy, lốp, phanh** — và biết tự tra đúng HDSD cho chiếc xe mình (`F-02..F-13`). | Mở đầu không còn giật thẳng vào ảnh phóng đại xi-lanh ở giây `0–3` mà đi qua quyển HDSD & chiếc xe mới ở giây `0–25` rồi mới đẩy vào `crosshatch` ở giây `25–45`. | 🟢 **Khuyến nghị (`SRC-506`)** |
| **Phương án 1B (Mechanism-First cũ)** | Mở thẳng bằng kính lúp `crosshatch` trong `0–15 s` và giảng hết `2–3` phút cấu tạo xi-lanh trước khi nói tới cách chạy xe. | Tạo tò mò thị giác mạnh trong `15 s` đầu. | Khiến người tìm kiếm cách chạy xe mới phải đợi tới phút thứ `3` mới nhận được hướng dẫn thực tế (đã bị Owner bác bỏ ở `QG-5`). | ⚪ Loại bỏ tại `VD-09` |

### Module 2: Chuyển hóa Khán giả, Cầu nối Đóng gói & Đường cong Nhịp điệu (`Packaging Bridge & Pacing Arc`)
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge`, `[RULE-03-OPENING-HOOK]`):**
  - *Title / Thumbnail (`01_EDITORIAL_DIRECTION.md` §2):* Tiêu đề chính **`Xe máy mới mua: Chạy rô-đai thế nào cho đúng?`** (`46` ký tự) + Thumbnail chia đôi: xe máy mới & HDSD vs kính lúp soi vân xi-lanh **`VÂN XƯỚC CÓ CHỦ Ý?`**.
  - *Cách xác nhận ngay trong `0:00–0:45` (`SEQ-01`):*
    - **`0:00–0:25` (Practical Promise Validation):** Phá ngay hai ngộ nhận phổ biến (*chạy nhẹ là tốt* / *xe đời mới khỏi rô-đai*, `U-03`, `U-01`, `SRC-508`), hướng thẳng tới người lần đầu sở hữu xe và trao hành động đầu tiên: mở đúng HDSD mẫu xe mình ghi `3` thứ (*giai đoạn chạy rà, giới hạn vận hành, mốc bảo dưỡng đầu*) vì không có một con số chung (`F-05`, `F-06`).
    - **`0:25–0:45` (Thumbnail Hook Bridge):** Đặt câu hỏi nối trực diện vào Thumbnail **`VÂN XƯỚC CÓ CHỦ Ý?`**: *Nhưng tại sao một chiếc xe mới xuất xưởng lại cần giai đoạn vận hành đặc biệt như vậy? Manh mối nằm ngay trên thành xi-lanh (`F-02`, `VM-01`).*
- **Sự chuyển hóa của người xem (Before → After):**
  - Người chưa có kiến thức cơ khí sau khi xem có thể giải thích được **mình cần làm gì trong giai đoạn đầu của chiếc xe mới mua, tránh điều gì, tìm số liệu ở đâu, và vì sao máy/lốp/phanh lại cần như vậy** (đạt phép kiểm *Audience Task Fulfillment*).
- **Đường cong Nhịp điệu `5` phân đoạn (`9:00 = 540 s`, bám khung Owner `SRC-506` & khóa `Profile B`):**
  1. **`SEQ-01` (`0:00 – 0:40` · `40 s` | `7.4%` — `<= 40 s` chuẩn `Profile B` & vùng `30–45 s` đầu):** *Bạn vừa mua xe mới. Cần làm gì trước tiên?* — Mở HDSD ghi 3 thông số, khoanh phạm vi xe xăng vs xe điện, dẫn thẳng vào manh mối `crosshatch` trên thành xi-lanh.
  2. **`SEQ-02` (`0:40 – 2:45` · `125 s` | `23.1%`):** *Tại sao xe mới cần chạy rà?* — Định nghĩa chức năng 4 bộ phận lõi (`piston, xéc-măng khí, xéc-măng dầu, thành xi-lanh`), giải mã `crosshatch` & `plateau honing`, phá hiểu lầm CNC; **mỗi cơ chế đều chốt ngay ý nghĩa vận hành**.
  3. **`SEQ-03` (`2:45 – 5:15` · `150 s` | `27.8%`):** *Trong những km đầu, nên chạy thế nào?* — Phần thực hành chính: tách Hướng dẫn hãng (`F-07`, `F-08`, ví dụ `60%` tải trọng Honda) với Giải thích cơ khí (`I-01..I-03`) về thay đổi tốc độ, tránh thốc ga/tải nặng, không dùng nổ máy tại chỗ làm cách chạy rà (phân biệt làm mát gió vs dung dịch), và vai trò dầu/lọc.
  4. **`SEQ-04` (`5:15 – 8:15` · `180 s` | `33.3%`):** *Những lời khuyên nào nên tin?* — Đối chiếu khác biệt mẫu xe (`Wave/Vision/Winner X 500 km` vs `Exciter 155 Maldives 1.600 km`), lịch thay dầu lần đầu theo HDSD, tách gọn `3` ý lõi cho lốp & phanh mới (`F-11`, `F-12`), và *Final Reality Check* đối chiếu `3` lời khuyên trực tuyến với HDSD (`F-13`, `U-03`, `U-04`, `U-06`) + `hard break-in` (`H-01`).
  5. **`SEQ-05` (`8:15 – 9:00` · `45 s` | `8.3%` — `<= 50 s` thoát nhanh `Profile B`):** *Checklist khi nhận xe mới* — `3` bước áp dụng ngay (tách nguyên tắc chung vs thông số từng mẫu xe/linh kiện) + câu hỏi mở xe máy điện (`AX-8`) & CTA gọn.
- **CTA Plan (`[QG3-CRIT-7]`):** Đặt tại cuối `SEQ-05` (`8:45–9:00`), mời người xem bình luận mẫu xe đang chạy & câu hỏi về xe điện (`AX-8`), nhắc đăng ký kênh nhẹ sau khi giao đủ Checklist.

### Module 3: Kiến trúc Phơi bày Thông tin & Bảng Mốc Giữ chân (`>= 2` phương án)
| Phương án Phơi bày | Trình tự Gieo (`Plants`) → Trì hoãn (`Delayed Reveal`) → Giải quyết (`Payoff`) | Đánh đổi giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án 3A (Action-First Loop)** | Giao ngay hành động bước 1 (`mở HDSD`) ở `0:00–0:25` → Gieo câu hỏi *tại sao phải tuân thủ giới hạn đó?* qua hình `crosshatch` ở `0:25–0:40` → Giải mã cấu tạo máy (`0:40–2:45`) → Mở tiếp câu hỏi *vậy ra đường chạy xe cụ thể thế nào và khác nhau giữa các xe ra sao?* (`2:45–5:15` & `5:15–8:15`) → Tổng hợp và đóng bằng Checklist (`8:15–9:00`). | Giữ người xem ở lại vì họ nhận ngay giá trị thực tế từ giây `20`, đồng thời biến toàn bộ phần kỹ thuật thành câu trả lời cho hành động của chính họ. | 🟢 **Khuyến nghị** |
| **Phương án 3B** | Chèn cả phần đối chiếu 3 lời khuyên mạng lên đầu `SEQ-01` trước khi vào HDSD và động cơ. | Dễ biến video thành clip bóc lỗi mạng ngay phút đầu, thiếu nền cơ khí để người xem tự hiểu chỗ sai. | ⚪ Dự phòng |

#### Bảng Mốc Giữ chân (`Retention Checkpoint Table` — `Profile B`)
| Mốc thời gian | Cơ chế Giữ chân | Dữ kiện & Tư liệu neo (`F/I/H/U`, `VM-nn`) | Câu hỏi mở giữ người xem đi tiếp |
| :--- | :--- | :---: | :--- |
| **Mốc 1 (`0:00–0:40` · `SEQ-01`)** | Click-Promise thực dụng (mở HDSD ghi 3 mục, `500` vs `1.600 km`, khóa xe xăng) + cầu nối `VÂN XƯỚC CÓ CHỦ Ý?` | `F-01`, `F-02`, `F-05`, `F-06`, `F-10`, `VA-21`, `VA-22`, `VM-01`, `VM-04` | Tại sao một động cơ mới tinh lại bắt buộc người lái phải tuân thủ những giới hạn chạy rà như trong sổ tay? |
| **Mốc 2 (`~2:45` · `SEQ-02 → SEQ-03`)** | Payoff bề mặt (`crosshatch` + `plateau` + 4 bộ phận lõi) → mở Re-Hook thực hành | `F-02..F-04`, `U-01`, `VA-01`, `VM-01`, `VM-02` | Nếu bên trong máy đã rà khớp như vậy, ngoài đường cụ thể mình nên chạy thế nào — kéo ga, chở nặng và nổ máy tại chỗ ra sao? |
| **Mốc 3 (`~5:15` · `SEQ-03 → SEQ-04`)** | Payoff cách vận hành thực tế gắn cơ chế tải/nhiệt/làm mát → mở Re-Hook kiểm chứng | `F-07..F-09`, `I-01..I-03`, `SF-05`, `VM-02`, `VM-03` | Nếu nguyên lý động cơ giống nhau, tại sao mỗi mẫu xe lại ghi mốc khác nhau, lốp và phanh mới thì sao, và lời khuyên trên mạng cái nào đáng tin? |
| **Mốc 4 (`~7:30–8:15` · cuối `SEQ-04`)** | Final Reality Check & Cognitive Synthesis (`VM-06` đối chiếu 3 lời khuyên + `H-01`) → sang Checklist | `F-05`, `F-06`, `F-11..F-13`, `H-01`, `U-03..U-06`, `VM-04..VM-06` | Tổng hợp toàn bộ nguyên lý và sổ tay lại thành đúng 3 bước làm thực tế cho chính chiếc xe của bạn như thế nào? |

### Module 4: Ngữ pháp Thị giác & Bảng màu (`>= 2` phương án)
| Phương án Thị giác | Ngữ pháp khung hình & Nhịp đổi trạng thái | Ánh xạ `T1–T6` & Thời lượng | Đánh đổi sản xuất | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 4A (Giữ hệ `7` Visual Masters `PRO-007` + Hybrid)** | Dùng `7` template SVG/GSAP nền tối (`VM-01..VM-07`) kết hợp cảnh quay Hybrid bên xe máy & HDSD (`VA-21..VA-26`, không dùng `VA-27`) + `2` ảnh FAA (`VA-01..VA-02`). Đảo thứ tự xuất hiện của `VM-04` / `VA-22` lên `SEQ-01` trước `VM-01`/`VM-02`, sau đó giữ nguyên `3` quy tắc chuẩn `VM` (`VD-08`). Đo `~75%` đồ họa / `~25%` Hybrid theo **tổng thời lượng hiển thị**. | `T2` (`VA-01..02`) + `T4/T5 PRO-007` (`VM-01..07`) + `T6` Hybrid (`VA-21..26`). | Tái sử dụng toàn bộ thiết kế `7` master đã chốt ở `v0.2`, chỉ đổi thứ tự dựng theo trục Action-First (`R-40` an toàn). | 🟢 **Khuyến nghị** |
| **Phương án 4B** | Quay thực cảnh xưởng & bảng trắng toàn tập (`> 70%` `T6`). | `T6 > 70%`, `T4/T5 < 30%`. | Khó minh họa bề mặt `plateau`/`crosshatch` và tốn giờ dựng (`R-40`). | ⚪ Dự phòng |

*(Bảng màu tối `#0D1117`/`#141B24`, xanh `#38BDF8`/`#2DD4BF` cho màng dầu & HDSD, hổ phách/đỏ `#F59E0B`/`#F87171` cho tải bất lợi/lỗi truyền miệng; tỷ lệ cỡ cảnh theo thời lượng `~45%` Macro/CU · `~40%` Medium/Mặt cắt · `~15%` Wide/Hybrid giữ nguyên từ `v0.2`.)*

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng (`Profile B`)
- **BGM & SFX:** Giữ chuẩn gói `pack.json` theo `D-135` / `D-138` (`18 dB` dưới giọng đọc, khoảng `12–26 dB` dưới giọng); SFX sạch (lật trang HDSD thật, click chuyển thẻ, không hiệu ứng giật gân).
- **Bản đồ Khoảng lặng (`~1.0–2.0 s` Room Tone nhẹ tùy nhịp đọc thực tế):**
  - *Khoảng lặng 1 (`~0:40`, cuối `SEQ-01`):* `~1.0–1.5 s` chuyển từ tình huống nhận xe & HDSD vào không gian vi mô xi-lanh.
  - *Khoảng lặng 2 (`~5:15`, cuối `SEQ-03`):* `~1.2–1.8 s` sau phần vận hành gắn cơ chế, trước khi mở sang bảng so sánh mẫu xe & kiểm chứng lời khuyên.
  - *Khoảng lặng 3 (`~8:15`, cuối `SEQ-04`):* `~1.5–2.0 s` khoảng lắng nhận thức sau đối chiếu 3 lời khuyên với HDSD, trước khi vào Checklist `SEQ-05`.

### Module 6: Góc nhìn Tác giả, Điểm neo Giác quan (`SF-n`) & Giải mã Khán giả
- **Góc nhìn tác giả:** Người kỹ sư cơ điện tử đồng hành cùng người mới nhận xe, giải thích cơ chế vừa đủ để người nghe hiểu **tại sao phải làm theo từng bước đó** (`[ED-07]`).
- **3 Điểm neo Giác quan (`SF-n`):** Tương phản mặt `plateau` vs rãnh dầu (`SF-01`, `SF-03`), thiếu luồng gió qua xe làm mát không khí khi nổ tại chỗ (`SF-05`), bề mặt bóng trơn sang lì mờ của lốp mới (`SF-06`).
- **Giải mã Khán giả (`Domestic-VN` chuẩn lớp 9):** Đảm bảo thỏa toàn bộ 6 câu hỏi của phép kiểm **Audience Task Fulfillment** (`01_EDITORIAL_RULES.md §6`): trong `30–45 s` đầu biết ngay bắt đầu từ đâu, mọi cơ chế nối thẳng tới hành động, phân biệt động cơ vs lốp/phanh vs xe điện, và kết thúc bằng Checklist áp dụng được cho chính xe mình.

---

## 4. Rà soát Cổng QG-3 & Phê duyệt lại của Owner (`🔴 HG-1`)

- [x] `[QG3-CRIT-1]`..`[QG3-CRIT-7]`: Đã cập nhật trọn vẹn hướng **Action-First → Mechanism-to-Decision** (`[ED-07]`), giữ nguyên mọi hiệu chỉnh chứng cứ từ `v0.2` & `VD-08`, giữ hệ `7` Visual Masters (`VM-01..VM-07`), đồng bộ `SEQ-01` `0:00–0:40` (`<= 40 s` chuẩn `Profile B` trong vùng `30–45 s` đầu) và `SEQ-05` `8:15–9:00` (`45 s <= 50 s`).
- [x] `[QG3-CRIT-8]` (`[RULE-03-HUMAN-GATE]`): Owner xác nhận thực thi cấu trúc *Action-First* (`v0.3`) cho Tầng 4–5 ([SRC-506](../../../../../../README.md#7-source-register), [SRC-507](../../../../../../README.md#7-source-register), 2026-11-26) -> `PASS 🔴 HG-1`.

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off — Lần 2 sau quay lui `VD-09`)
- [x] Phê duyệt Bản thiết kế đạo diễn `v0.3` (Tiêu đề mới **`Xe máy mới mua: Chạy rô-đai thế nào cho đúng?`** + cấu trúc **Action-First** `1A / 3A / 4A`) để mở khóa Tầng 4 và Tầng 5.
- **Phương án Owner chọn & Chỉ đạo:** *"ua, chua update script har nis"* sau khung đề xuất tái cấu trúc tại [SRC-506](../../../../../../README.md#7-source-register) ([SRC-507](../../../../../../README.md#7-source-register): xác nhận cập nhật thẳng Tầng 4–5 theo `v0.3` `1A / 3A / 4A`, `SEQ-01` `0:00–0:40`, `SEQ-05` `8:15–9:00`)
- **Ngày duyệt:** 2026-11-26
- **Người duyệt:** Nathan Tran
