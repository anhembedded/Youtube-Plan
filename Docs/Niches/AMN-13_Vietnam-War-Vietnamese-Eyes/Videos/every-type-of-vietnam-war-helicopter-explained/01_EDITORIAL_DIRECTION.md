# 01 — Định hướng Biên tập (Editorial Direction)

<!-- SCHEMA: EDITORIAL_DIRECTION_V4 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Every Type of Vietnam War Helicopter Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-14` <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/) · [Quyết định D-215](../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)
- **Phân loại Series:** `EP-03 / 10` trong [Series 10 Video Ưu tiên Thử nghiệm (`D-215`)](../../topic-pool/Topic-Pool.md) · **Trụ cột:** `01 · Military Encyclopedia` (tập thứ 2 theo thứ tự riêng của Trụ cột `01`, tiếp sau [`EP-01`](../weapons-of-the-vietnam-war-explained/TRACKING.md))
- **Quản lý phiên bản & Phụ thuộc (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.0`
  - `UPSTREAM_DEPENDENCIES:` `AMN-13 Layer 0 rules (D-215, D-216), Topic-Pool.md, Advisory.md (SRC-558), EP-01 (01 v1.2, 02 v2.1, 05 v1.3)`
  - `UPSTREAM_VERSIONS:` `rules/00..02 v2026-12-12 (D-215, D-216)`
  - `LAST_VALIDATED:` `2026-12-14`
  - `GATE_STATUS:` 🟡 CONDITIONAL PASS (QG-1) <!-- ENUM: "🟡 Draft", "🟢 PASS (QG-1)", "🟡 CONDITIONAL PASS (QG-1)", "🟠 REVISE (QG-1)", "⏸️ HOLD (QG-1)", "🔄 PIVOT (QG-1)", "🔴 REJECT (QG-1)" -->
  - `PACKAGING_STATUS:` `PACKAGING-CANDIDATE`
  - `INVALIDATED_BY:` `None`
  - `REVALIDATION_REQUIRED:` `Yes` (Layer 2: đối chiếu đầy đủ nguồn Việt Nam, USMC, USAF; xác minh độ phủ ảnh/footage từng nhóm trực thăng và tương thích lời hứa tiêu đề `Every Type` vs. `The Helicopters`)

> **Tóm tắt định hướng (`v1.0`):** Triển khai `EP-03` theo định hướng *Observation-led Discovery & Illustrated Curiosity* (*Illustrated Military Field Guide*) của Trụ cột `01`. Thay vì chỉ liệt kê trực thăng Mỹ như đa số đối thủ YouTube (`PRE-SRC-06`), tập phim khám phá **đủ các nhóm vai trò trực thăng chính của các bên tham chiến** — từ trực thăng piston đời đầu (`H-21`, `UH-34`), đa dụng/tấn công (`UH-1`, `CH-46`), trinh sát nhẹ (`OH-13`, `OH-6A`, `OH-58A`), trực thăng vũ trang chuyên biệt (`AH-1G Cobra`), cẩu nặng (`CH-47`, `CH-54`, `CH-53`), cứu hộ chiến trường (`HH-3E`, `HH-53`) đến nhánh ít người xem quốc tế biết là **đội trực thăng Liên Xô của Không quân Nhân dân Việt Nam (`Mi-4`, `Mi-6` cẩu tiêm kích đi sơ tán, `Mi-8`)**. Dừng tại `🟡 CONDITIONAL PASS (QG-1)` để Owner rà soát và khóa phạm vi nghiên cứu Tầng 2.

---

## 0. Vị trí trong Series & Định hướng Trụ cột `01` (`D-215`)

- **Vị trí:** Tập `EP-03 / 10` của series `D-215`, và là **tập thứ 2 thuộc riêng Trụ cột `01 · Military Encyclopedia`** (sau `EP-01` — *The Weapons of the Vietnam War Explained*).
- **Tư thế kể (`VOICE_PERSONA`):** *Observation-led Discovery & Illustrated Curiosity* (`00_PROJECT_CONSTITUTION.md` §0, `01_EDITORIAL_RULES.md` §1 `[ED-PRIN-04]`) — tò mò, tinh mắt, am hiểu lịch sử, trò chuyện tự nhiên, hóm hỉnh tiết chế trước chi tiết thiết kế/lịch sử phi bạo lực, tôn trọng hậu quả con người và không giảng bài hay đọc bảng thông số khô khan.
- **Ranh giới phi thao tác (`[BAN-06]`):** Chỉ kể về **nhận diện hình dáng, xuất xứ thiết kế, bối cảnh lực lượng, năm tháng, vai trò lịch sử và giới hạn thực tế**; cấm hướng dẫn vận hành bay, tháo lắp bảo trì, chiến thuật xạ kích/né tên lửa hay xếp hạng độ sát thương.

---

## 1. Hợp đồng Khán giả & Bảy Câu hỏi Sàng lọc (`RULE-01-AUDIENCE-CONTRACT`, `RULE-01-NARRATIVE-ENGINE`)

### 1.1. Hợp đồng Khán giả (`Audience Contract` — truyền xuống Tầng 3, 4, 5)
<!-- REQUIRED: AUDIENCE_CONTRACT -->
| Trường (`Field`) | Khai báo cụ thể cho tập này |
| :--- | :--- |
| **`Target Audience` (từ Layer 0)** | `Track EN (Channel/)` · `International-EN` ([`00_PROJECT_CONSTITUTION.md`](../../rules/00_PROJECT_CONSTITUTION.md)) |
| **`Primary Viewer`** | Khán giả quốc tế thích lịch sử quân sự, hàng không lịch sử và giải thích trực quan; gồm người xem `Browse`/`Suggested` chỉ nhận ra hình ảnh `Huey` quen thuộc nhưng chưa biết bức tranh toàn cảnh nhiều thế hệ và nhiều bên. |
| **`Channel Familiarity`** | `New viewer` & `Returning viewer` từ `EP-01` — phải tự đứng độc lập 100%. |
| **`Subject Familiarity`** | `Beginner / General knowledge`; có thể biết tên *"Huey"* hoặc *"Chinook"* từ phim ảnh/tư liệu phổ thông, nhưng không mặc định biết sự phân biệt `US Army` vs `USMC` vs `USAF` vs `RVNAF` hay sự tồn tại của trực thăng phía Bắc Việt Nam (`VPAF`). |
| **`Language Accessibility`** | `International English (ESL-friendly)`, tuân thủ *Function-First Terminology* (`[ED-PRIN-06]`): giới thiệu vai trò (*scout*, *heavy-lift crane*, *rescue hoist*) trước mã hiệu (`OH-6A`, `CH-54`, `HH-3E`), tránh đọc chuỗi mã biến thể dày đặc (`UH-1A/B/C/D/H`, `CH-46A/D/F`) thành bảng kiểm. |
| **`Discovery Context`** | `Browse` / `Suggested` chủ lực; `Search` bổ trợ (`helicopters of the vietnam war`, `vietnam war helicopters explained`). |
| **`Viewer Intent`** | Muốn nhìn cận cảnh từng kiểu dáng trực thăng kỳ lạ lẫn quen thuộc trong cuộc chiến, hiểu *tại sao* mỗi hình dáng lại tồn tại và khác nhau ra sao qua các giai đoạn. |
| **`Prior Knowledge Floor & Ceiling`** | **Tối thiểu:** Biết Chiến tranh Việt Nam diễn ra khoảng thập niên 1960–1975 và trực thăng xuất hiện nhiều. **Trần chuyên sâu:** Lịch sử thiết kế, phân loại vai trò, bối cảnh triển khai và giới hạn thực địa ở mức đại chúng; không đi sâu khí động học cánh quạt, quy trình bảo dưỡng hay thông số vũ khí tác chiến (`[BAN-06]`). |
| **`Cultural Sensitivity / Perspective`** | `[RED-02]` & `[ED-PRIN-05]`: Không biến tập phim thành phóng sự ca ngợi không lực Mỹ; đối chiếu vai trò thực tế của cả `US Army`, `USMC`, `USAF`, `RVNAF` và **Không quân Nhân dân Việt Nam (`VPAF`)** (`Mi-4`, `Mi-6`, `Mi-8`), đồng thời không bỏ qua tổn thất, giới hạn kỹ thuật và vụ báo động giả trực thăng Bắc Việt ở DMZ (`1968`). |
| **`Standalone Requirement`** | `Standalone` — người xem chưa xem `EP-01` vẫn hiểu trọn vẹn không cần giải thích lại. |
| **`Assumption Status`** | `Plausible` — tín hiệu nhu cầu `Search` và `Browse` mạnh (`PRE-SRC-06`), nhưng chưa có Analytics riêng của kênh. |

### 1.2. Bảy Câu hỏi Sàng lọc Chủ đề (`Screening Questions`)
<!-- REQUIRED: SEVEN_SCREENING_QUESTIONS -->
1. **Điểm neo cụ thể (Concrete Anchor):**
   - Bức ảnh/hồ sơ thực địa ngày `11/12/1961` khi tàu `USNS Card` cập cảng Sài Gòn dỡ `32` chiếc trực thăng hai cánh quạt vỏ piston `H-21` (`PRE-SRC-01`, `CMH Pub 90-4` tr. 3) đặt cạnh đội hình trực thăng đa vai trò cuối thập niên 1960 (`UH-1`, `AH-1G`, `CH-54`, `HH-3E`) và chiếc trực thăng khổng lồ `Mi-6` của Không quân Nhân dân Việt Nam tại bảo tàng Hà Nội (`PRE-SRC-04`, `PRE-SRC-05`).
2. **Cơ chế Dẫn chuyện & Điểm xuất phát Khán giả (`Narrative Engine` — `RULE-01-NARRATIVE-ENGINE`):**
   - *Cơ chế dẫn chuyện chọn lọc:* **`Hybrid: Object Discovery × Comparative Discovery`** vận hành bằng tư thế *Observation-led Discovery* (`01_EDITORIAL_RULES.md` §3.1).
   - *Trạng thái điểm xuất phát khán giả (`Audience Starting Point`):* **`NO PRIOR MODEL`** (tránh bịa niềm tin giả định về khán giả).
   - *Cấu trúc tò mò:*
     - `Observable Anchor`: Trực thăng đầu tiên Mỹ đưa ồ ạt sang Việt Nam năm `1961` không phải chiếc `Huey` quen thuộc, mà là những chiếc `H-21` thân cong như quả chuối chạy động cơ piston (`PRE-SRC-01`, tr. 3, 270).
     - `Verified Discovery / Mechanism`: Từ những thân piston quá tải dưới cái nóng nhiệt đới (`H-21`, `UH-34`), cuộc chiến kéo theo sự phân hóa thành **6 vai trò trực thăng chuyên biệt** (`Scout`, `Utility/Assault`, `Dedicated Gunship`, `Heavy-Lift/Crane`, `Combat Search & Rescue`) và ở phía bên kia, một chiến lược hoàn toàn khác của `VPAF` với trực thăng Liên Xô (`Mi-4`, `Mi-6`, `Mi-8`).
     - `Curiosity Gap`: **Tại sao một cuộc chiến lại tạo ra nhiều hình dáng trực thăng kỳ lạ đến vậy — và phía Bắc Việt Nam đã dùng trực thăng vào việc gì khi Mỹ gần như làm chủ bầu trời?**
3. **Câu hỏi cốt lõi (`Central Question`):**
   > **What types of helicopters flew in the Vietnam War, why did each design look the way it did, and how did both sides actually use them?**
4. **Sơ bộ Chứng cứ & Bản quyền (`Evidence & Rights Summary`):**
   - Nhánh Mỹ (`US Army` `PRE-SRC-01`, `USMC` `PRE-SRC-02`, `USAF` `PRE-SRC-03`) có nguồn chính thức công vụ (`Public Domain`) dày đặc và có sẵn tại chỗ/Archive.org. Khoảng trống cần bù tại Tầng 2: *(a)* đọc toàn văn nguồn Việt Nam cho `Mi-4 / Mi-6 / Mi-8` (`PRE-SRC-04`), *(b)* kiểm tra đầy đủ ảnh và phim lưu trữ sạch (`PD-USGov` / `CC0` / `CC BY`) cho từng nhóm vai trò tại `assets/MANIFEST.md` theo `D-216`. Chưa phát hiện blocker bản quyền đỏ không thể thay thế.
5. **Sức hút Đúng Định dạng & Giá trị Người xem (`Format-Matched Pull & Viewer Value`):**
   - *Theo `DUAL-SPLIT`:*
     - **LONG-FIT (`16:9` chủ lực):** Title/Thumbnail đánh vào **tính đa dạng hình khối dễ nhận diện** (không chỉ 1 chiếc `Huey`, mà đặt cạnh nhau những hình thù tương phản: `CH-54 Skycrane` rỗng bụng, `AH-1G Cobra` mỏng dẹt, `H-21` thân chuối, `Mi-6` khổng lồ), mở ngay `0:00–0:30` bằng sự tương phản giữa chiếc `H-21` năm `1961` và sự bùng nổ các vai trò về sau.
     - **SHORT (`9:16` phễu `D-088`):** Một phát hiện trực quan độc lập dài `60–90 s`, ví dụ câu chuyện đối lập ít ai ngờ: *Cách Không quân Việt Nam dùng trực thăng `Mi-6` cẩu giấu tiêm kích `MiG` giữa chiến tranh* (nếu Tầng 2 xác minh nguồn Việt Nam đạt chuẩn `F`), hoặc *Chiếc trực thăng Mỹ đầu tiên đến Việt Nam năm `1961` không phải `Huey`*.
   - *Hai engine trong cùng hành trình (`D-190`):*
     - **Knowledge Engine:** Phân biệt được các **vai trò chức năng** (`Observation`, `Early Piston Transport`, `Turbine Utility & Assault`, `Attack Gunship`, `Heavy-Lift & Flying Crane`, `Combat Search & Rescue`, và `VPAF Strategic/Support Transport`), hiểu xuất xứ lịch sử và giới hạn thực tế của mỗi nhóm.
     - **Entertainment Engine:** Niềm vui nhận diện hình khối lạ mắt (*"chiếc cần cẩu bay rỗng ruột `CH-54` kia cẩu cái gì?"*, *"tại sao `OH-6A` tròn như quả trứng?"*, *"tại sao `AH-1G` hẹp ngang đến mức phi công ngồi dọc?"*), xen kẽ phim lưu trữ chuyển động thật (`D-216`) và cú lật góc nhìn sang trực thăng phía Việt Nam (`VPAF`). *(Đây là giả thuyết sáng tạo Tầng 1, không khóa shot hay lời dẫn.)*
     - **Narrative Engine:** Tiến triển từ những giới hạn của thế hệ piston đầu tiên (`1961`) $\rightarrow$ bước nhảy tuabin và chuyên môn hóa theo từng bài toán chiến trường (`1963–1971`) $\rightarrow$ bức tranh đối xứng ít biết ở miền Bắc (`VPAF`) $\rightarrow$ tổng hợp bộ sưu tập trả lời câu hỏi cốt lõi.
   - *Giá trị Người xem (`Viewer Value`):*
     - **Click Promise:** Xem một cuốn *Field Guide* trực quan giải thích đủ mọi dòng trực thăng tiêu biểu của Chiến tranh Việt Nam chứ không chỉ quanh quẩn chiếc `Huey`.
     - **Viewing Value:** Liên tục đổi hình khối trực thăng, xen phim lưu trữ thật (`D-216`), ảnh bảo tàng màu sắc nét và thẻ vai trò dễ hiểu ngay cả khi không rành kỹ thuật quân sự.
     - **Payoff Value:** Nhận ra trực thăng trong cuộc chiến không phải một cỗ máy vạn năng đồng nhất, mà là một hệ sinh thái thiết kế giải quyết những bài toán rất khác nhau của cả hai phía.
     - **Memory Value:** Nhớ rõ ít nhất 4–5 hình dáng biểu tượng gắn với vai trò lịch sử (`H-21` khởi đầu, `UH-1` đa năng, `CH-54` cần cẩu bay, `AH-1G` sát thủ chuyên biệt, `HH-3E` tiếp dầu trên không cứu phi công, `Mi-6` cẩu MiG của `VPAF`).
     - **Channel Value:** Tạo cửa vào tự nhiên cho `EP-02` (các trận đánh lớn), `EP-04` (các quân đội tham chiến) và `EP-05/08` (phân tích chiến thuật/học thuyết cơ động đường không).
6. **Thông điệp đọng lại cụ thể (`Takeaway Insight`):**
   > Chiến tranh Việt Nam không chỉ là "cuộc chiến của chiếc Huey": từ những chiếc trực thăng piston quá tải năm 1961 đến những "cần cẩu bay" không thân và trực thăng cẩu tiêm kích của Bắc Việt Nam, hình dáng kỳ lạ của từng dòng trực thăng phản ánh đúng bài toán sinh tồn, hậu cần và không phận mà mỗi lực lượng buộc phải giải quyết.
7. **Kết luận Định dạng, Thời lượng Tự nhiên & Phạm vi Layer 0:**
   - *Format Fit:* `DUAL-SPLIT` (`LONG-FIT 16:9` chủ lực + `SHORT 9:16` phễu `D-088`).
   - *`ESTIMATED_NATURAL_RUNTIME` (`Provisional until Layer 4–5`):* Khoảng `9–14 phút` cho bản dài (`8–12 phút` tham chiếu tại `Topic-Pool.md`, **không khóa quota cứng theo `D-163`**) và `~60–90 s` cho bản ngắn · *`Padding Risk`:* `LOW` (7 nhóm vai trò trải dài `US Army`, `USMC`, `USAF`, `RVNAF`, `VPAF` đủ chiều sâu tự nhiên mà không cần kéo dài).
   - *Scope Layer 0:* Tuân thủ `[SCOPE-MAIN]` (`1955–1975`), dùng `[SCOPE-PRE]` (`1945–1954`, như bài học Triều Tiên/Algeria trong `SRC-563`) chỉ làm tiền đề khi cần; tuân thủ tuyệt đối `[RED-01..07]` và `[BAN-01..06]`.

---

## 2. Sổ Bằng chứng Sơ bộ & Khả thi Thị giác – Sản xuất (`RULE-01-PRELIMINARY-EVIDENCE`, `RULE-01-FORMAT-AND-PRODUCTION`)

### 2.1. Sổ Bằng chứng Sơ bộ (`Preliminary Evidence Ledger` — chuyển giao `PRE-SRC-xx -> SRC-nnn` sang Tầng 2)
<!-- REQUIRED: PRELIMINARY_EVIDENCE_LEDGER -->
| Mã nguồn sơ bộ | Đường dẫn / Định danh (`URL / Locator`) | Loại nguồn | Mức tiếp cận (`Access Status`) | Mệnh đề được hỗ trợ (`Supported Claim`) | Độ mạnh (`Provisional`) | Giới hạn đã biết (`Known Limitation`) | Khoảng trống cho Tầng 2 (`Research Gap`) |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| `PRE-SRC-01` | Kho nội bộ [`SRC-563_CMH-90-4_Airmobility-1961-1971.txt`](../../Evidence/SRC-563_CMH-90-4_Airmobility-1961-1971.txt) (Lt. Gen. John J. Tolson, *Vietnam Studies: Airmobility 1961–1971*, `CMH Pub 90-4`, 1973/1999) | Sử chính thức Lục quân Hoa Kỳ (`Archive.org` / local `PD-USGov`) | `Full access` *(đã đọc trực tiếp Mục lục, Ch. I tr. 3–8, Ch. X tr. 194–196, và Phụ lục tr. 262–277)* | Xác nhận `32` `H-21` cập bến Sài Gòn `11/12/1961`, danh mục thông số/niên đại giao hàng của `UH-19D`, `CH-34C`, `CH-23`, `OH-13S`, `CH-37B`, `UH-1A/B/C/D/H`, `CH-47A/B/C`, `CH-21C`, `CH-54`, `OH-6A`, `AH-1G` (`1/9/1967`), `OH-58A`, và vụ báo động `"Enemy Helicopters?"` `16–18/6/1968` | `Direct Primary Official` | Phản ánh góc nhìn chỉ huy Lục quân Mỹ (`1961–1971`); không bao gồm chi tiết đội bay `USMC`, `USAF` sau `1971` hoặc hồ sơ nội bộ `VPAF` | Đọc thêm các chương `Ia Drang`, `Chinook`, `Cobra`, `CH-54`, `OH-6A` trong `SRC-563` để trích lọc giai thoại/sự kiện có trang cụ thể (`F-nn`) |
| `PRE-SRC-02` | Archive.org: Lt. Col. William R. Fails, *Marines and Helicopters, 1962–1973* ([`MarinesAndHelicopters1962-1973`](https://archive.org/details/MarinesAndHelicopters1962-1973), History & Museums Div., HQ USMC, 1978, `Public Domain Mark 1.0`) | Sử chính thức Thủy quân Lục chiến Hoa Kỳ | `Partial access` *(đã kiểm trực tiếp metadata Archive.org, file `_djvu.txt`, Lời nói đầu & phần mở Ch. 1 ngày `2026-12-14`)* | Xác nhận tồn tại toàn văn lịch sử `USMC` về giai đoạn `1962–1973`, đơn vị `HMM-362` và quy chuẩn đổi ký hiệu liên quân tháng `7/1962` | `Primary Official Lead` | Chưa đọc các chương về `UH-34D` (*Operation Shufly*), `CH-46 Sea Knight` (lỗi kết cấu/bụi laterite `1966–1967`) và `CH-53 Sea Stallion` | Tải `_djvu.txt` vào `Evidence/` và đọc trực tiếp các chương `UH-34`, `CH-46`, `CH-53` để cấp `F-nn` |
| `PRE-SRC-03` | Archive.org: Earl H. Tilford, *Search and Rescue in Southeast Asia, 1961–1975* ([`DTIC_ADA114903`](https://archive.org/details/DTIC_ADA114903)) & *CORONA HARVEST* ([`23834`](https://archive.org/details/23834), `Public Domain Mark 1.0`) | Sử chính thức Không quân Hoa Kỳ (`DTIC / Office of Air Force History`) | `Metadata & File Verified` *(kiểm qua Archive.org API `2026-12-14`, có `DTIC_ADA114903_djvu.txt`)* | Đầu mối trực tiếp về đội trực thăng cứu hộ `USAF` (`HH-43`, `CH-3/HH-3E Jolly Green Giant`, `HH-53 Super Jolly`) tại Đông Nam Á `1961–1975` | `Primary Official Lead` | Chưa đọc toàn văn bản quét OCR; trang `nationalmuseum.af.mil` chặn tự động `HTTP 403` ngày `2026-12-14` | Tải `DTIC_ADA114903_djvu.txt` vào `Evidence/` và đọc trực tiếp các chương `HH-3E`, `HH-53`, tiếp dầu trên không và chiến dịch Sơn Tây (`1970`) |
| `PRE-SRC-04` | Nhánh Việt Nam: Cổng *Báo Phòng không – Không quân* ([`phongkhongkhongquan.vn`](https://phongkhongkhongquan.vn/), `HTTP 200`), *Báo Nhân Dân* ([`nhandan.vn`](https://nhandan.vn/), `HTTP 200`), cộng ảnh bảo tàng Hà Nội (`Commons` `5951 Mil Mi-4`, `7609 Mil Mi-6`) | Báo chí chính thống quân đội/nhà nước VN & Hiện vật bảo tàng | `Partial access` *(kiểm kết nối `HTTP 200` & metadata ảnh bảo tàng `Mi-4`/`Mi-6` `2026-12-14`; `baotanglichsuquansu.vn` lỗi DNS và `qdnd.vn` loop `302` khi fetch tự động)* | Xác nhận hiện vật trưng bày thật tại Việt Nam của `Mi-4` (mang số hiệu `5951`, ghi chú chuyên cơ) và `Mi-6` (số hiệu `7609`), cùng đầu mối tin tức về Lữ đoàn/Trung đoàn `919`–`916`; chi tiết `Mi-6` cẩu tiêm kích `MiG-17`/`MiG-21` (`~400` lần chuyến) hiện mới qua tóm tắt tìm kiếm web (**chưa Verified**) | `Vietnamese Lead (Hypothesis)` | Tóm tắt tìm kiếm web **không** được coi là `Verified`; trang `baotanglichsuquansu.vn` chưa truy cập trực tiếp được | Tầng 2 bắt buộc đọc toàn văn bài gốc trên `phongkhongkhongquan.vn`, `nhandan.vn`, hoặc sách *Lịch sử Không quân Nhân dân Việt Nam* / hồ sơ Bảo tàng PK-KQ để xác minh từng mốc `Mi-4`, `Mi-6`, `Mi-8` và `UH-1` thu giữ (`1975`) |
| `PRE-SRC-05` | Wikimedia Commons API (`HTTP 200`, `2026-12-14`) + kho `EP-01` [`assets/MANIFEST.md`](../weapons-of-the-vietnam-war-explained/assets/MANIFEST.md) | Ảnh `PD-USGov` / `CC BY` & Phim lưu trữ `NARA`/`DoD`/`USMC` | `Metadata, Pixel & License Verified` *(kiểm trực tiếp qua Commons API `2026-12-14`)* | Xác nhận sẵn nhiều ảnh phân giải cao & sạch quyền (`RVNAF UH-34` `4246×2822` PD, `OH-6A LOH` `1385×1067` PD, `CH-54 Tarhe` `2957×2111` PD, `HH-3E` `6000×4000` `CC BY 2.0`, `Mi-4` `5300×1365` `CC BY 2.0`, `Mi-6` `5472×1560` `CC BY 2.0`, `CH-47` Bảo tàng HCMC `5065×3469` `CC BY-SA 3.0`) và phim lưu trữ (`VF-02/05/05b/08/08b/13` của `EP-01` + `Operation-khanjar-part2-DVIDS.ogv` `1080p` PD, `1040vi0773` `720×480` PD) | `Direct Visual Lead` | Một số ảnh bảo tàng chụp ngang toàn thân rất dẹt (`5472×1560`), cần khung bố cục phù hợp; nhánh phim động của **phía Việt Nam** (`Viện Phim VN` / truyền hình) giữ cờ `🔴 PERMISSION REQUIRED` giống `EP-01` | Thực hiện đầy đủ `[RULE-02-FOOTAGE-DISCOVERY]` (`D-216`) ở Tầng 2: tải/cắt kiểm khung cho `CH-34/UH-34`, `CH-46`, `AH-1G`, `CH-54`, `OH-6A`, `HH-3E` và kiểm tra rõ kho phim VN (`🟢 CLEARED` vs `🔴 Tier C`) |
| `PRE-SRC-06` | Đo trực tiếp tìm kiếm YouTube công khai (`.github/scripts/youtube_search.py`, `hl=en&gl=US`, `2026-12-14`) cho 4 truy vấn về trực thăng Chiến tranh VN | Market & Competitor Benchmark *(KHÔNG phải sử liệu)* | `Direct measurement` | Ghi nhận `30` kết quả trên `3` truy vấn mở (`helicopters of the vietnam war`, `vietnam war helicopters explained`, `how helicopters changed the vietnam war`) + `0` kết quả `videoRenderer` khớp cụm khóa dài (`every type of vietnam war helicopter explained`). Top nổi bật: *Airspeed* (*Why the Huey Changed Warfare Forever*, `1` tháng · `563,426` views · `9:32`), *Statewide USA* (*Every U.S. Helicopter Used in The Vietnam War*, `11` tháng · `54,625` views · `8:07`), *Battle Order* (`775K` views), *Found And Explained* (`440K` views, `AH-56`), *WarMachine Blueprint* (`3,343` views, `5:36`) | `Market Signal (L2)` | Chỉ phản ánh trang đầu tìm kiếm tại US tại ngày đo (`Sampling bias`); lượt xem cao của *Airspeed* là ngoại lệ nổi bật (`Survivorship bias`) | Tầng 2 tổng hợp bảng video tương đồng (ngày đăng, view/ngày, phạm vi phủ sóng) để chốt góc khác biệt cho `PACKAGING-EVIDENCE-COMPATIBLE` |

- **Phân định trạng thái hiện tại:**
  - `Verified Observations`: `SRC-563` xác nhận danh mục trực thăng Lục quân Mỹ (`1961–1971`), mốc `11/12/1961` (`32` `H-21`), mốc `1/9/1967` (`AH-1G`), và vụ radar đêm `16–18/6/1968` (`"Enemy Helicopters?"`); `MarinesAndHelicopters1962-1973` và `DTIC_ADA114903` mở toàn văn `PD-USGov` trên Archive.org; Commons API xác nhận hàng loạt ảnh độ phân giải cao (`2K–6K`) và phim lưu trữ `PD-USGov` cho cả Mỹ, VNCH và hiện vật `Mi-4`/`Mi-6` tại bảo tàng Hà Nội; benchmark YouTube xác nhận nhu cầu tìm kiếm/duyệt lớn nhưng hầu hết đối thủ chỉ làm về trực thăng Mỹ hoặc chỉ riêng `Huey`.
  - `Provisional Narrative Hypothesis`: Tổ chức tập phim theo **6 vai trò chức năng kết hợp tiến hóa thời kỳ** (`1961 -> 1975`) cùng một chương riêng về **nhánh trực thăng của Bắc Việt Nam (`Mi-4`, `Mi-6`, `Mi-8`)** sẽ tạo trải nghiệm *Field Guide* khác biệt hẳn đối thủ mà vẫn giữ nhịp chặt chẽ.
  - `Unknowns`: Nội dung chi tiết từ nguồn Việt Nam chính thống cho `Mi-4`, `Mi-6` (số lần chuyến cẩu `MiG`, mốc năm tiếp nhận) và `Mi-8`; tỷ lệ tổn thất/chi tiết kỹ thuật đã xác minh của `CH-46` & `HH-3E`/`HH-53`; và liệu kho phim `PD-USGov` có đủ clip chuyển động sạch cho các dòng ngoài `UH-1` và `CH-47` hay không.

### 2.2. Đánh giá Khả thi Hình ảnh Cấp Chiến lược (`Visual Feasibility`)
| Hạng mục | Đánh giá sơ bộ (không viết shot list hay áp đặt animation lên Tầng 3) |
| :--- | :--- |
| **Hero Visual & Availability** | Sẵn sàng cao ở ảnh tĩnh & phim lưu trữ: có cả ảnh thời chiến (`H-21`, `UH-1`, `AH-1G`, `RVNAF UH-34`, `OH-6A`, `CH-54`) lẫn ảnh bảo tàng độ phân giải lớn (`4K–6K` `HH-3E`, `CH-47`, `Mi-4`, `Mi-6`). |
| **Primary / Comparative / Contextual Visuals** | Rất mạnh cho `01 Historical Footage` (đã có `VF-02/05/05b/08/08b/13` từ `EP-01` + `Operation Khanjar` `1080p` + `1040vi0773`) và `02 Archival Photography`; `03 Historical Editorial UI` phù hợp để đối chiếu hình khối (*Field Guide* phân nhóm theo vai trò, bản đồ `CH-12` nếu cần bối cảnh không gian). |
| **Visual Diversity / Repetition / Resolution Risks** | Nguy cơ chính là **lệch mật độ động/tĩnh giữa hai phía**: phía Mỹ có nhiều phim lưu trữ `PD-USGov`, trong khi phía Bắc Việt Nam (`Mi-4`, `Mi-6`, `Mi-8`) khả năng cao chỉ có ảnh bảo tàng ngang dài (`5472×1560`) hoặc ảnh lưu trữ cần kiểm quyền, còn phim của Viện Phim VN thuộc `Tier C` cần xin phép. |
| **Rights Risk & Public vs Commercial Distinction** | Mọi ảnh/phim `PD-USGov` (`NARA`, `USMC`, `USAF`) và `CC0` dùng sạch; ảnh bảo tàng `CC BY 2.0` (`Mi-4`, `Mi-6`, `HH-3E`) và `CC BY-SA 3.0` (`CH-47`) hợp lệ nếu ghi công đầy đủ; tuyệt đối không lấy ảnh sách thương mại (`C1`) hay video cắt từ YouTube/báo chí VN (`🔴 PERMISSION REQUIRED`). |
| **Reconstruction / AI Illustration Dependency** | Thấp — kho ảnh thật và phim lưu trữ cực phong phú. Nếu cần minh họa bổ sung hình dáng tổng quan (ví dụ góc dựng `Mi-6` cẩu khung thân máy bay khi không có ảnh sạch bản quyền), chỉ cân nhắc `T8` `"Technical reconstruction"` trong phạm vi `Q-044`/`SRC-585` (Trụ cột 01 `Track EN`) sau khi xác nhận đầy đủ ở Tầng 2. |
| **Missing Critical Assets** | Cần tìm ở Tầng 2: ảnh/clip `PD-USGov` cho `AH-1G Cobra` bay (footage), `OH-6A Cayuse` / `OH-58A`, `CH-54 Skycrane`, `CH-46 Sea Knight`, `HH-3E` / `HH-53` thực địa, và ảnh sạch quyền cho `Mi-8` (`VPAF`) hoặc `UH-1` thu giữ sau `1975`. |
| **Visual Feasibility Verdict** | **`VISUAL-ADEQUATE` (tiềm năng nâng lên `VISUAL-RICH` tại Tầng 2)** — nhánh Mỹ/VNCH đã gần đạt `VISUAL-RICH`, chỉ chờ Tầng 2 kiểm định độ phủ hình ảnh cho nhánh `VPAF` và footage cho các dòng chuyên biệt ngoài `UH-1`/`CH-47`. |

- **Research Complexity:** `MEDIUM` (nguồn chính thức `US Army`/`USMC`/`USAF` rất dồi dào, phần cần đầu tư thêm là nguồn sử liệu Việt Nam chính xác cho `VPAF` và lọc footage `D-216`).
- **Production Complexity:** `MEDIUM–HIGH` (phải điều phối 4 lớp hình ảnh `D-216` để không biến tập bách khoa nhiều chủng loại thành slideshow đọc thông số).
- **Revision Risk:** `LOW–MEDIUM` (phụ thuộc vào chốt tiêu đề `Every Type` vs. `The Helicopters` và phạm vi nhánh `VPAF` ở Tầng 2).

---

## 3. Đóng gói Thử nghiệm (`PACKAGING-CANDIDATE` — `RULE-01-PACKAGING-AND-VALUE`)

<!-- REQUIRED: PACKAGING_STRESS_TEST -->
- **Trạng thái đóng gói:** `PACKAGING-CANDIDATE` *(Chờ Tầng 2 kiểm tương thích bằng chứng & độ phủ hình ảnh → `PACKAGING-EVIDENCE-COMPATIBLE`; khóa chính thức tại Tầng 3/`HG-1` → `PACKAGING-LOCKED`)*
- **Độ tin cậy dự báo hiệu quả (`Performance Confidence`):** `Unvalidated` *(Chưa có dữ liệu Analytics của kênh; mọi nhận định là `EDITORIAL ESTIMATE` dựa trên `PRE-SRC-06`)*

| Phương án Đóng gói | Tiêu đề ứng viên (mục tiêu `≤ 55` ký tự) | Số ký tự | Lời hứa nội dung thực tế (`Factual Promise`) | Ý tưởng Hình ảnh (`Thumbnail 16:9` / `0–3 s Hook 9:16`) | Kiểm tra `[RED-*]` |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Phương án A** *(tên gốc `Topic-Pool`)* | `Every Type of Vietnam War Helicopter Explained` | `46` | Giải thích **đủ mọi nhóm loại/vai trò trực thăng chính** xuất hiện trong Chiến tranh Việt Nam (`Scout`, `Early Piston Transport`, `Utility/Assault`, `Attack Gunship`, `Heavy-Lift/Crane`, `CSAR`, và `VPAF Soviet Transport/Heavy-Lift`), nêu rõ trọng tâm là các dòng đại diện theo từng vai trò chứ không phải mọi nguyên mẫu thử nghiệm hiếm gặp | **Silhouette Contrast Grid (`16:9`):** Đặt `3–4` hình khối đối lập hẳn nhau (ví dụ `CH-54` thân rỗng, `AH-1G Cobra` mỏng dẹt, `H-21` thân chuối hoặc `Mi-6` khổng lồ), tách nền trên bố cục *Field Guide* để người xem thấy ngay *"không chỉ có mỗi Huey"*; `Short 9:16` mở bằng cảnh `Mi-6` hoặc `H-21` `0–3 s` | **Conditional Pass** *(chỉ dùng `Every Type` nếu Tầng 2 phủ đủ tất cả nhóm vai trò lớn cả 2 phía; cấm bỏ sót `USMC`/`USAF`/`VPAF`)* |
| **Phương án B** *(an toàn & đồng nhất `EP-01`)* | `The Helicopters of the Vietnam War Explained` | `44` | Tổng quan có hệ thống các dòng trực thăng tiêu biểu định hình cuộc chiến của cả hai phía (`US Army`, `USMC`, `USAF`, `RVNAF`, `VPAF`), giữ độ trung thực tuyệt đối không gây hiểu lầm là liệt kê `100%` mọi biến thể thử nghiệm | **Hero + Unexpected Counterpart (`16:9`):** Một chiếc `UH-1` hoặc `H-21` đối ứng cùng `CH-54`/`Mi-6` trên nền tư liệu thật, nhấn chữ gọn `NOT JUST THE HUEY` hoặc `6 ROLES · BOTH SIDES` | **Pass** *(không rủi ro nói quá `"Every"` như quy tắc chống overclaim của `D-215`)* |

---

## 4. So sánh Góc Tiếp cận & Độ Phức tạp Sản xuất (`RULE-01-TRADE-OFF`)

<!-- REQUIRED: ANGLE_COMPARISON_TABLE -->
- **Góc tiếp cận đề xuất ưu tiên (`Phương án C`):** *Hybrid Role-and-Evolution Field Guide* — phân tổ theo **chức năng/vai trò thiết kế** nhưng đi theo **mạch tiến hóa lịch sử `1961–1975`**, kết bằng chương đối chứng về **đội trực thăng của Bắc Việt Nam (`VPAF`)**. Lý do nổi trội: giữ được lời hứa tra cứu rõ ràng của một tập *Military Encyclopedia* (người xem biết ngay dòng máy bay này sinh ra để làm gì), nhưng vẫn có câu chuyện tiến hóa và sự tương phản đa chiều tránh lặp cấu trúc "đọc thẻ thông số" của Phương án A thuần danh mục hay trùng lặp nhịp biên niên sử của `EP-02` (Phương án B).
- **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** Chiến tranh Việt Nam không chỉ là "cuộc chiến của chiếc Huey": từ những chiếc trực thăng piston quá tải năm 1961 đến những "cần cẩu bay" không thân và trực thăng cẩu tiêm kích của Bắc Việt Nam, hình dáng kỳ lạ của từng dòng trực thăng phản ánh đúng bài toán sinh tồn, hậu cần và không phận mà mỗi lực lượng buộc phải giải quyết.

| Phương án | Lăng kính & Cơ chế dẫn chuyện | Sức hút & Độ sâu (`Audience Appeal / Narrative`) | Tin cậy Bằng chứng & Hình/Quyền (`Evidence / Visual / Rights`) | Độ khó Nghiên cứu, Sản xuất & Rủi ro Sửa lại (`LOW/MED/HIGH/UNKNOWN`) | Tiềm năng Lâu bền & Hợp kênh (`Evergreen / Channel Fit`) | Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Phương án A — Pure Functional Taxonomy** | Chia thuần theo nhóm chức năng (`Scout`, `Utility`, `Attack`, `Cargo`, `SAR`) không theo mạch thời gian | Dễ theo dõi, đúng chất bách khoa; **nhưng** dễ bị lặp nhịp "tên $\rightarrow$ công dụng $\rightarrow$ chuyển mẫu" như video đối thủ | Dễ phủ bằng chứng từng mẫu, nhưng khó tạo cảm giác tiến triển tự nhiên | Research: `LOW–MED` · Prod: `MEDIUM` · Revision: `LOW` | Cao về Search, trung bình về Retention | ⚪ Dự phòng |
| **Phương án B — Pure Chronology (`1961–1975`)** | Kể theo dòng thời gian chiến tranh và các chiến dịch trực thăng vận | Mạch lịch sử rõ, kịch tính; **nhưng** lấn sân sang `EP-02` (*Major Battles*) và khiến các dòng máy bay mới xuất hiện bị phân mảnh qua nhiều năm | Cần kiểm mốc thời gian từng chiến dịch dày hơn | Research: `MEDIUM–HIGH` · Prod: `MEDIUM` · Revision: `MEDIUM` | Dễ trùng `EP-02` | ⚪ Loại |
| **Phương án C — Hybrid Role-and-Evolution Field Guide (Both Sides)** | Đi theo **bài toán $\rightarrow$ hình dáng thiết kế** theo trình tự lịch sử: Piston đời đầu (`1961`) $\rightarrow$ Đa dụng tuabin & Trinh sát (`1963–1966`) $\rightarrow$ Vũ trang chuyên biệt (`1967`) $\rightarrow$ Cẩu nặng & Cứu hộ $\rightarrow$ Nhánh Bắc Việt (`VPAF`) | Vừa giải thích được *tại sao* hình dáng lại như vậy, vừa có nhịp tiến hóa và cú mở rộng góc nhìn sang phía Việt Nam (`Where They Stood`) | Đòi hỏi kiểm chứng thêm nguồn Việt Nam (`PRE-SRC-04`) và độ phủ hình ảnh nhánh `VPAF`; nhánh Mỹ/VNCH đã vững | Research: `MEDIUM` · Prod: `MEDIUM–HIGH` · Revision: `LOW–MED` | Rất cao — giữ trọn bản sắc `AMN-13` & khác biệt rõ so với đối thủ | 🟢 **Ưu tiên nghiên cứu Tầng 2** |

---

## 5. Phạm vi Biên tập, Bằng chứng Trái chiều & Chống Trùng lặp Series (`RULE-01-RAZOR-AND-COUNTER`, `RULE-01-SERIES-BOUNDARY`)

<!-- REQUIRED: SCOPE_BOUNDARIES -->
- **Tập trung vào (`In-Scope`):**
  1. **Thế hệ piston mở đường (`1961–1964`):** `CH-21C Shawnee` (mở màn `11/12/1961` trên `USNS Card`), `UH-34 / CH-34` (dùng bởi `USMC`, `US Army` sơ kỳ và Không quân VNCH `RVNAF`).
  2. **Trực thăng đa dụng & trinh sát nhẹ:** Dòng `UH-1 Iroquois` (*Huey* — phân biệt ngắn gọn vai trò chở quân `UH-1D/H` với bản vũ trang tiền thân `UH-1B/C`, không đọc danh sách thông số từng biến thể nhỏ), `CH-46 Sea Knight` (`USMC`), cùng bộ đôi trinh sát `OH-13 Sioux` $\rightarrow$ `OH-6A Cayuse` / `OH-58A Kiowa`.
  3. **Trực thăng vũ trang chuyên biệt:** Quá trình tách khỏi trực thăng vận tải gắn súng tạm để ra đời `AH-1G HueyCobra` (`1967`) — giải thích *vì sao* thân máy bay thu hẹp chỉ còn bề ngang một ghế ngồi.
  4. **Vận tải hạng nặng & Cứu hộ chiến trường (`CSAR`):** `CH-47 Chinook`, `CH-54 Tarhe` (*Skycrane* không thân), `CH-53 Sea Stallion` (`USMC`), và `HH-3E` / `HH-53` (*Jolly Green Giant* của `USAF`).
  5. **Góc nhìn phía Việt Nam (`VPAF` & `1975`):** Trực thăng Liên Xô viện trợ cho Không quân Nhân dân Việt Nam (`Mi-4`, `Mi-6` với vai trò chiến lược bảo toàn/sơ tán tiêm kích, `Mi-8`), cộng thêm phần chuyển giao/tiếp quản lịch sử sau `1975` nếu đủ nguồn kiểm chứng.
- **Loại trừ (`Out-of-Scope`):**
  - Chi tiết kỹ thuật buồng lái, quy trình điều khiển bay, bảo dưỡng động cơ, vũ khí xạ kích và phân tích điểm yếu để bắn hạ (`[BAN-06]`).
  - Các nguyên mẫu không triển khai chiến đấu đại trà tại Việt Nam (ví dụ `AH-56 Cheyenne` chỉ cần nhắc thoáng tối đa 1 câu bối cảnh nếu liên quan hoặc bỏ hẳn để giữ gọn, không làm phim riêng như *Found And Explained*).
  - Máy bay cánh cố định (`B-52`, `A-1 Skyraider`, `C-130`, `OV-1 Mohawk`) — chỉ xuất hiện với tư cách bối cảnh phụ nếu cần giải thích nhiệm vụ phối hợp (ví dụ `Mi-6` cẩu `MiG`, `HH-3E` cứu phi công), không biến thành phim về toàn bộ không quân.
- **Bối cảnh Bắt buộc (`Required Context`):**
  - Phân biệt rõ 5 lực lượng vận hành rất khác nhau: `U.S. Army` (học thuyết cơ động đường không), `USMC` (đổ bộ thẳng đứng từ tàu/căn cứ ven biển), `USAF` (cứu hộ phi công tầm xa), `RVNAF` (không quân VNCH kế thừa `UH-34`/`UH-1`), và `VPAF` (không quân miền Bắc dùng trực thăng cho hậu cần, chuyên cơ và bảo vệ lực lượng tiêm kích dưới áp lực không kích Mỹ).
  - Tách bạch năm giao hàng đầu tiên (`First delivery` trong `SRC-563`) với năm thực sự triển khai rộng tại Việt Nam.
- **Bằng chứng Trái chiều Bắt buộc (`Mandatory Counter-Evidence` — CẤM đẩy sang Out-of-Scope):**
  1. **Không phải "vũ khí hoàn hảo không đối thủ":** Ngay từ đầu thập niên 1960, `H-21` và `UH-34` piston yếu hơi trước cái nóng ẩm nhiệt đới (`PRE-SRC-02`); đến `1966–1967`, `CH-46` từng bị đình chỉ bay khẩn cấp vì bụi đá ong (*laterite*) làm mòn động cơ và nứt kết cấu đuôi (`PRE-SRC-02` — kiểm chứng trang cụ thể ở Tầng 2).
  2. **Nghịch lý không phận `1968` (`SRC-563` tr. 194–196):** Vụ báo động giả `"Enemy Helicopters?"` đêm `16–17/6/1968` tại DMZ khiến Không quân Mỹ và Lục quân Mỹ mâu thuẫn gay gắt về quyền kiểm soát không phận, chứng minh giả định "toàn quyền làm chủ bầu trời" mong manh ra sao.
  3. **Không thể thay thế câu chuyện bộ binh:** Sự cơ động bằng trực thăng vẫn phụ thuộc vào công tác hậu cần mặt đất, bãi đáp và đối mặt trực diện với hỏa lực phòng không từ mặt đất (giữ đúng ranh giới `[BAN-06]`: nêu thực tế lịch sử có nguồn, không sa vào thống kê bắn rơi giật gân như `Why the US Lost 3,305 Hueys`).

### Chống Trùng lặp Series (`[RULE-01-SERIES-BOUNDARY]`)
| Nội dung | `EP-01` — Weapons (đã làm `05 v1.3`) | `EP-03` — Helicopters (tập này) | `EP-02` / `EP-04` / `EP-06` (tập sau) |
| :--- | :--- | :--- | :--- |
| **Trực thăng (`H-21`, `UH-1`, `AH-1G`, `CH-47`)** | Chỉ giới thiệu ngắn `~25 s` ở `B19` (*War in the Sky*) và cảnh cẩu pháo `B16` | **Trọng tâm chính:** Khám phá đủ các vai trò (`Scout`, `Early Piston`, `Utility`, `Gunship`, `Heavy-Lift`, `CSAR`, `VPAF`), hình khối thiết kế và lịch sử sử dụng | `EP-02` chỉ dùng trực thăng như phương tiện trong các trận đánh lớn; `EP-04` xét ở cấp cơ cấu quân đội |
| **Vũ khí bộ binh, pháo, tăng, `B-52`/`SAM-2`** | Trọng tâm chính của `EP-01` (`B02..B18`, `B20`) | **Cấm lặp lại:** Chỉ nhắc tên khí tài khác khi nó là *hàng hóa* hoặc *đối tượng* giúp giải thích vai trò của chiếc trực thăng (ví dụ `CH-54` cẩu máy ủi/pháo, `Mi-6` cẩu `MiG`) | `EP-06` đi sâu xe tăng/thiết giáp |
| **Bối cảnh độc lập tối thiểu (`Standalone`)** | Giải thích bối cảnh `1955–1975` cho vũ khí | Giữ `1–2` câu định vị nhanh thời điểm `1961` và sự khác biệt không phận Bắc–Nam để khán giả chưa xem `EP-01` hiểu ngay | Các tập sau giữ cầu nối độc lập tương tự |

---

## 6. Hợp đồng Bàn giao Nghiên cứu sang Tầng 2 (`Research Handoff Contract` — `RULE-01-HANDOFF-AND-GATE`)

<!-- REQUIRED: RESEARCH_HANDOFF_CONTRACT -->
| Hạng mục Bàn giao | Nội dung ràng buộc cho Tầng 2 (`WORKFLOW_02`) |
| :--- | :--- |
| **`CENTRAL QUESTION`** | *What types of helicopters flew in the Vietnam War, why did each design look the way it did, and how did both sides actually use them?* |
| **`WORKING NARRATIVE HYPOTHESIS`** | Kết cấu **Phương án C (*Hybrid Role-and-Evolution Field Guide*)** kể theo tư thế *Observation-led Discovery* (`NO PRIOR MODEL`): đi từ hạn chế của thế hệ piston đầu tiên (`1961`) $\rightarrow$ bùng nổ chuyên môn hóa 6 vai trò trực thăng Mỹ/VNCH $\rightarrow$ chiến lược đối ứng ít người biết của trực thăng Liên Xô trong `VPAF` (`Mi-4`, `Mi-6`, `Mi-8`). |
| **`VERIFIED OBSERVATIONS` & `PRE-SRC` MAP** | Kế thừa `PRE-SRC-01` (`SRC-563` đã đọc Mục lục, Ch. I, Ch. X, Phụ lục) sang `SRC-563`; tải toàn văn `PRE-SRC-02` (*Marines and Helicopters*) và `PRE-SRC-03` (`DTIC_ADA114903`) vào `Evidence/`; truy xuất toàn văn nguồn chính thống Việt Nam từ `PRE-SRC-04` sang `SRC-nnn` mới; đo bảng thị trường đối thủ từ `PRE-SRC-06`. |
| **`ESSENTIAL CLAIMS`** | 1. Mốc và vai trò các dòng đại diện Lục quân Mỹ (`H-21`, `UH-1`, `OH-6A`/`OH-58A`, `CH-47`, `CH-54`, `AH-1G`).<br>2. Vai trò và giới hạn thực địa của trực thăng `USMC` (`UH-34`, `CH-46`, `CH-53`) và `RVNAF` (`UH-34`/`UH-1`).<br>3. Vai trò cứu hộ tầm xa của `USAF` (`HH-3E`, `HH-53`).<br>4. Sự hiện diện và nhiệm vụ lịch sử của trực thăng `VPAF` (`Mi-4`, `Mi-6` cẩu tiêm kích, `Mi-8`) được chứng minh bằng nguồn Việt Nam đáng tin cậy.<br>5. Ít nhất `2` bằng chứng trái chiều có trang/mục cụ thể (lỗi kỹ thuật/môi trường hoặc mâu thuẫn kiểm soát không phận `1968`). |
| **`OPEN QUESTIONS` & `ALTERNATIVE EXPLANATIONS`** | 1. Có nguồn Việt Nam chính thống/lưu trữ nào xác nhận chi tiết con số/mốc năm của `Mi-4`, `Mi-6` cẩu `MiG`, `Mi-8` và thời điểm lập đơn vị trực thăng không?<br>2. Giữa Phương án A (*Pure Functional*) và Phương án C (*Hybrid Role + Evolution*), dàn ý nào tránh lặp nhịp nhất khi ghép footage thật?<br>3. Liệu dữ liệu thực tế có đủ bảo vệ tiêu đề **`Every Type of Vietnam War Helicopter Explained`** (A) hay nên chọn **`The Helicopters of the Vietnam War Explained`** (B) để tránh rủi ro nói quá? |
| **`DISCONFIRMATION CRITERIA`** | `REVISE` / `PIVOT` nếu: *(a)* không tìm được nguồn Việt Nam đáng tin cậy xác minh vai trò `Mi-4`/`Mi-6`/`Mi-8` (buộc thu hẹp phạm vi tiêu đề hoặc chuyển góc tiếp cận); *(b)* kho hình ảnh/footage `PD/CC` cho các dòng ngoài `UH-1` và `CH-47` thiếu hụt nghiêm trọng đến mức rơi vào slide tĩnh; hoặc *(c)* phát hiện nội dung buộc phải chạm kỹ thuật tác chiến vi phạm `[BAN-06]`. |
| **`MINIMUM VISUAL & RIGHTS REQUIREMENTS`** | Tuân thủ `02_EVIDENCE_RULES.md` §3.1–3.2 (`D-216`): lập `assets/MANIFEST.md` đủ 9 trường cho ảnh tĩnh (`>= 1080 px` hoặc `contain`) và **bảng Archival Footage Discovery đủ 7 trường** (mở cả nhánh Mỹ/quốc tế lẫn nhánh Việt Nam, tách rạch ròi `🟢 CLEARED` vs `🔴 PERMISSION REQUIRED`). Mục tiêu phủ ít nhất `1` ảnh sạch + ưu tiên có footage sạch cho mỗi nhóm vai trò lớn; `0` ảnh sách `C1`, `0` ảnh thương tích `[BAN-01]`, `0` ảnh `T7`. |
| **`OUT-OF-SCOPE`** | Mục §5: cấm thông số vận hành/xạ kích `[BAN-06]`, cấm biến thành tập chiến dịch (`EP-02`) hay tập máy bay cánh cố định (`B-52`, `F-4`, `A-1`). |
| **`RESEARCH BUDGET` & `STOP CONDITIONS`** | Tập trung `~8–12` dòng/họ trực thăng đại diện chia theo `6–7` nhóm vai trò (không cố nhồi mọi biến thể thử nghiệm); `2–3` nguồn chính/tin cậy cho mỗi nhóm lớn (`US Army`, `USMC`, `USAF`, `VPAF`). **Điều kiện dừng (`Stop`):** Trả lời đủ `Central Question`, kiểm xong cả `Disconfirmation Criteria` và nhánh `Footage Discovery` (`D-216`) theo chất lượng chứ không chạy theo số lượng ID. |
| **`ESCALATION CONDITIONS` & `REVERSE-SYNC TRIGGERS`** | **Hỏi lại Owner (`Escalation`):** Nếu phát hiện phim lưu trữ quý hiếm của phía Việt Nam (`Viện Phim VN`) hoặc `TTU`/`LoC` thuộc diện `🔴 PERMISSION REQUIRED`, trình Owner chọn giữa phương án chỉ dùng nguồn `🟢 CLEARED` (như `EP-01`) hay xin phép riêng. **Reverse-Sync về Tầng 1:** Nếu đổi tiêu đề giữa A và B, bỏ hẳn nhánh `VPAF`, hoặc đổi cấu trúc sang niên biểu thuần. |

---

## 7. Đánh giá Cổng `QG-1` (`Group A / B / C` & Trạng thái Đa trị)

<!-- REQUIRED: QG1_EVALUATION_CHECKLIST -->
| Mã tiêu chí | Nhóm | Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`) | Bằng chứng & Lập luận (`Evidence & Reasoning`) | Rủi ro còn mở (`Unresolved Risk`) | Hành động bắt buộc & Tầng phụ trách |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `[QG1-CRIT-01]` Layer 0 Binding & Precedence | A | **PASS** | Đã liên kết đúng `rules/00..02`, `D-215`, `D-216`, khóa `Track EN`, `[SCOPE-MAIN]` (`1955–1975`), `[BAN-01..06]` và `VOICE_PERSONA` Trụ cột `01`; không mượn luật ngách khác. | Không có xung đột quy tắc | Duy trì kiểm tra chéo ở Tầng 2 (`Layer 2`) |
| `[QG1-CRIT-02]` Audience Contract & Starting Point | A/B | **PASS** | Hoàn tất đủ `11` trường `Audience Contract` (`International-EN`, `ESL-friendly`, `Standalone`) và dùng `NO PRIOR MODEL` (`Observable Anchor` `1961` `H-21` $\rightarrow$ `Verified Discovery` $\rightarrow$ `Curiosity Gap`), không bịa niềm tin khán giả. | Giả định nhu cầu thị trường ở mức `Plausible` | Tầng 2 đo thêm bảng đối thủ; Tầng 5 giữ `Function-First` (`Layer 2, 5`) |
| `[QG1-CRIT-03]` Narrative Engine (No Forced Paradox) | B | **PASS** | Chọn `Hybrid: Object Discovery × Comparative Discovery` cùng hai engine `D-190` (*Knowledge* theo 6–7 nhóm vai trò + *Entertainment* từ hình khối tương phản, footage thật và góc nhìn `VPAF`); không ép nghịch lý giả tạo. | Mạch tiến triển cần đối chứng thực tế với các dàn ý ở Tầng 2 | Xuất tối thiểu 2–3 dàn ý cạnh tranh ở Tầng 2 trước khi khóa (`Layer 2`) |
| `[QG1-CRIT-04]` Preliminary Evidence & Assumptions | A/C | **CONDITIONAL** | Đã đọc trực tiếp `SRC-563` (`CMH Pub 90-4`), kiểm mở đầu `MarinesAndHelicopters` (`PRE-SRC-02`), xác minh `DTIC_ADA114903` (`PRE-SRC-03`) và Commons API (`PRE-SRC-05`); tách bạch rõ `PRE-SRC-04` (nhánh VN mới qua tóm tắt tìm kiếm nên giữ nhãn `Hypothesis`). | Chưa đọc toàn văn nguồn Việt Nam cho `Mi-4/6/8`, các chương `CH-46/53` (`USMC`) và `HH-3E/53` (`USAF`) | Tầng 2 tải và đọc trực tiếp toàn văn các nguồn này trước khi cấp `F-nn` (`Layer 2`) |
| `[QG1-CRIT-05]` Angle Trade-off & Complexity | B | **PASS** | So sánh 3 góc thực sự khác nhau (A Thuần chức năng, B Thuần niên biểu, C Hybrid Vai trò + Tiến hóa + Hai phía) kèm đủ chỉ báo độ khó `Research/Prod/Revision` (`MEDIUM / MEDIUM–HIGH`). | Chưa kiểm nghiệm độ hấp dẫn của nhánh `VPAF` trên tư liệu sẵn có | Xác nhận ở dàn ý Tầng 2 (`Layer 2`) |
| `[QG1-CRIT-06]` Packaging Candidate, Value & Takeaway | B/C | **CONDITIONAL** | Lập 2 phương án tiêu đề (`Every Type...` 46 ký tự vs. `The Helicopters...` 44 ký tự), ghi rõ `Factual Promise`, `Performance Confidence: Unvalidated`, đủ 5 `Viewer Value` và `Takeaway Insight` cụ thể. | Chữ `"Every Type"` ở Phương án A có thể gây kỳ vọng liệt kê 100% biến thể nếu không giải thích khéo phạm vi | Tầng 2 kiểm tương thích bằng chứng (`PACKAGING-EVIDENCE-COMPATIBLE`) để chốt A hay B trình Owner tại `HG-1` (`Layer 2 -> Layer 3`) |
| `[QG1-CRIT-07]` Format Fit, Visual & Rights Feasibility | B/C | **CONDITIONAL** | Chốt `DUAL-SPLIT` (`LONG-FIT 16:9` thời lượng tự nhiên `~9–14 phút` + `SHORT 9:16`), đánh giá `VISUAL-ADEQUATE` dựa trên kho `PD-USGov`/`CC BY` và quy định footage `D-216`. | Chưa khóa danh sách clip chuyển động cho các dòng ngoài `UH-1`/`CH-47` và tình trạng ảnh/clip nhánh `VPAF` | Tầng 2 thực hiện `Archival Footage Discovery` (`D-216`) + `MANIFEST.md` (`Layer 2`) |
| `[QG1-CRIT-08]` Scope, Counter-Evidence & Series | A/B | **PASS** | Tách sạch `In-Scope`, `Out-of-Scope`, `Required Context` (5 lực lượng), `3` cụm `Mandatory Counter-Evidence` (hỏng hóc/quá tải piston & bụi laterite, vụ DMZ `1968`, giới hạn hỏa lực mặt đất) và bảng chống trùng lặp với `EP-01` / `EP-02` / `EP-04` / `EP-06`. | Nguy cơ sa đà thành danh mục quá dài (`Overstuffing`) nếu ôm quá 10–12 mẫu | Giữ `Research Budget` tập trung vào mẫu đại diện từng vai trò (`Layer 2, 4`) |
| `[QG1-CRIT-09]` Research Handoff, Separation & Gate | A/C | **PASS** | Hoàn tất `Research Handoff Contract` (`Disconfirmation Criteria`, `Research Budget`, `Stop/Escalation Conditions`); không rò rỉ lời thoại kịch bản, shot list hay thông số animation. | Chờ chạy `check_docs.py` & `status_page.py` + Owner rà soát Tầng 1 | Chạy kiểm tra repo và cập nhật `TRACKING.md` (`Layer 1`) |

- **Quyết định Cổng `QG-1` (`Gate Verdict`):** **`🟡 CONDITIONAL PASS (QG-1)`**
- **Điều kiện bắt buộc (CẤM qua Tầng 3 / `03_DIRECTOR_BLUEPRINT.md` khi chưa giải quyết):**
  1. *Chưa giải quyết:* Toàn văn nguồn Việt Nam chính thống cho `VPAF` (`Mi-4`, `Mi-6`, `Mi-8`) và nguồn gốc `USMC` (`UH-34`, `CH-46`, `CH-53`) + `USAF` (`HH-3E`, `HH-53`) · *Tầng chịu trách nhiệm:* `Layer 2` · *Bằng chứng cần thu:* Trích dẫn trực tiếp văn bản vào `Evidence/` + `02_SOURCE_DOSSIER.md` (`F/I/H/U`) · *Tiêu chí hoàn thành:* Mọi `Essential Claims` đều có nguồn đọc trực tiếp và bảng `Mandatory Counter-Evidence` được kiểm chứng · *Hành động nếu không đạt:* Thu hẹp phạm vi (`PIVOT`) hoặc cập nhật lại góc tiếp cận tại `QG-1`.
  2. *Chưa giải quyết:* Độ phủ hình ảnh + phim lưu trữ (`D-216`) across all 6–7 helicopter role groups và tính tương thích tiêu đề `Every Type` (A) vs. `The Helicopters` (B) · *Tầng chịu trách nhiệm:* `Layer 2` · *Bằng chứng cần thu:* `assets/MANIFEST.md` (đủ `9` trường ảnh + `7` trường footage cả nhánh Mỹ lẫn VN) & mục kiểm `PACKAGING-EVIDENCE-COMPATIBLE` · *Tiêu chí hoàn thành:* `0` thiếu hụt tài sản cốt lõi không có phương án `🟢 CLEARED` thay thế · *Hành động nếu không đạt:* Đổi sang Phương án B hoặc trình Owner quyết định `🔴 Tier C` nếu cần dùng nguồn `PERMISSION REQUIRED`.

---

## 8. Truy vết mục tiêu

| Mã | Áp dụng |
| :--- | :--- |
| O1 | Kênh *Where They Stood: Vietnam War* (`Track EN`), tập `EP-03 / 10` thuộc Series `D-215` (Trụ cột `01 · Military Encyclopedia`). |
| O2 | Ghi giờ làm việc thực tế vào `TRACKING.md` / `Results.md`; dùng lại quy trình `Field Guide` và kho footage `D-216` đã kiểm mà không hạ chuẩn nghệ thuật hay chất lượng lịch sử. |
| O3 | Bám sát `00_PROJECT_CONSTITUTION.md` (`[SCOPE-MAIN]`, `[RED-01..07]`), `Topic-Pool.md` và bảng chống trùng lặp với `EP-01` / `EP-02` / `EP-04` / `EP-06`. |
| O4 | Độc lập cho khán giả mới (`Standalone`, tiếng Anh phổ thông `Function-First`), giải trí từ sự tương phản hình khối và câu chuyện thiết kế–lịch sử có chứng cứ của cả hai phía. |
| O5 | Đo `CTR` theo nguồn traffic, giữ chân `30 s` đầu, `APV` và chuyển đổi subscriber khi phát hành thực tế (`Analytics`); giữ `Performance Confidence: Unvalidated` ở Tầng 1. |
| AC1 | Đóng góp giờ xem công khai hợp lệ cho mục tiêu Chương trình Đối tác YouTube (`YPP` trong `Clarify` / `C8`). |
| AC2 | Đã rút lại trong `Clarify` (giữ nguyên). |
| AC3 | Ghi nhận giờ làm và chi phí thực tế theo từng tầng; không thỏa hiệp chất lượng vì tiết kiệm công sức. |
| AC4 | Tuân thủ bản quyền tư liệu (`PD-USGov`, `CC0`, `CC BY` ghi công đủ, `0` ảnh `C1`, tách rõ nhánh `🔴 PERMISSION REQUIRED` ở `D-216`). |
| AC5 | Phân tầng chứng cứ `F/I/H/U`, phạm vi tiêu đề trung thực (`Every Type` vs. `The Helicopters`), `0` hình thương tích `[BAN-01]`, giữ ranh giới phi thao tác `[BAN-06]`. |
| AC6 | Dùng số đo Analytics thực tế sau loạt tập đầu (`EP-01`, `EP-03`...) để hiệu chỉnh tỷ trọng `4` trụ cột `A44`. |
