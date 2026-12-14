# 01 — Định hướng Biên tập (Editorial Direction)

<!-- SCHEMA: EDITORIAL_DIRECTION_V4 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained (`every-type-of-vietnam-war-helicopter-explained`) — working title, giữ nguyên slug và mã EP theo Topic Pool.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-14` <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/) · [Quyết định D-215](../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)
- **Phân loại Series:** `EP-03 / 10` trong [Series 10 Video Ưu tiên Thử nghiệm (`D-215`)](../../topic-pool/Topic-Pool.md) · **Trụ cột:** `01 · Military Encyclopedia` (tập thứ 2 theo thứ tự riêng của Trụ cột `01`, tiếp sau [`EP-01`](../weapons-of-the-vietnam-war-explained/TRACKING.md))
- **Quản lý phiên bản & Phụ thuộc (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.1`
  - `UPSTREAM_DEPENDENCIES:` `AMN-13 Layer 0 rules (D-215, D-216), Topic-Pool.md, Advisory.md (SRC-558), EP-01 (01 v1.2, 02 v2.1, 05 v1.3)`
  - `UPSTREAM_VERSIONS:` `rules/00..02 v2026-12-12 (D-215, D-216)`
  - `LAST_VALIDATED:` `2026-12-14` (editorial review trên file v1.0; chưa tái kiểm nguồn, quyền hay repo)
  - `GATE_STATUS:` 🟡 CONDITIONAL PASS (QG-1) <!-- ENUM: "🟡 Draft", "🟢 PASS (QG-1)", "🟡 CONDITIONAL PASS (QG-1)", "🟠 REVISE (QG-1)", "⏸️ HOLD (QG-1)", "🔄 PIVOT (QG-1)", "🔴 REJECT (QG-1)" -->
  - `PACKAGING_STATUS:` `PACKAGING-CANDIDATE`
  - `INVALIDATED_BY:` `None`
  - `REVALIDATION_REQUIRED:` `Yes` (Layer 2: kiểm nguồn Việt Nam, RVNAF, USMC, USAF; đối chiếu footage đúng thời kỳ, phân nhóm vai trò, câu chuyện có chứng cứ và lời hứa title; xem §7).

> **Tóm tắt định hướng (`v1.1` — Director’s Discovery & Moving-Image Pass):** Đây là video thứ hai sản xuất của Military Encyclopedia, mã `EP-03 / 10` giữ nguyên. Tập phim mời người xem khám phá những hình dáng trực thăng rất khác nhau, câu chuyện lịch sử của chúng và những con người đã sử dụng chúng. **Footage-led historical discovery**, không phải slideshow danh mục khí tài. Tổ chức theo vai trò và các phát hiện có chứng cứ; thời gian và lực lượng vận hành là hai trục ngữ cảnh độc lập. Không ép câu chuyện tiến hóa tuyến tính, không ép chương VPAF làm cú twist khi chứng cứ chưa đủ. `The Helicopters of the Vietnam War Explained` là working title ưu tiên; `Every Type` chỉ là challenger có điều kiện. QG-1 giữ `CONDITIONAL PASS`.

---

## 0. Vị trí trong Series & Định hướng Trụ cột `01` (`D-215`)

- **Vị trí:** Tập `EP-03 / 10` của series `D-215`, và là **tập thứ 2 thuộc riêng Trụ cột `01 · Military Encyclopedia`** (sau `EP-01` — *The Weapons of the Vietnam War Explained*).
- **Tư thế kể (`VOICE_PERSONA`):** *Observation-led Discovery & Illustrated Curiosity* (`00_PROJECT_CONSTITUTION.md` §0, `01_EDITORIAL_RULES.md` §1 `[ED-PRIN-04]`) — tò mò, tinh mắt, am hiểu lịch sử, trò chuyện tự nhiên, hóm hỉnh tiết chế trước chi tiết thiết kế/lịch sử phi bạo lực, tôn trọng hậu quả con người và không giảng bài hay đọc bảng thông số khô khan.
- **Ranh giới phi thao tác (`[BAN-06]`):** Chỉ kể về **nhận diện hình dáng, xuất xứ thiết kế, bối cảnh lực lượng, năm tháng, vai trò lịch sử và giới hạn thực tế**; cấm hướng dẫn vận hành bay, tháo lắp bảo trì, chiến thuật xạ kích/né tên lửa hay xếp hạng độ sát thương.
- **Bài học EP-01:** Chất lượng hình ảnh, âm nhạc, nhịp kể và phát hiện lịch sử được đặt trên khả năng tái sử dụng template/asset. Giữ bản sắc Historical Editorial Cinema; cho phép AI gen UI phi chứng cứ theo phê duyệt Owner, không tạo ảnh giả lưu trữ. Không skeletal animation. Không áp quota ảnh/footage hay một layout cho toàn tập.
- **Editorial identity:** Research like a historian. Observe like an explorer. Tell stories like an entertainer. Narrator có thể nhận xét dí dỏm về hình dáng, biệt danh và tình huống phi bạo lực; không mỹ hóa chiến tranh, không gọi khí tài là “sát thủ” để kích thích người xem.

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
| **`Viewer Intent`** | Muốn nhận ra các trực thăng quen thuộc và bất ngờ với những hình dáng, câu chuyện ít biết; được nhìn thấy máy bay thực sự trong bối cảnh lịch sử, hiểu vai trò và con người phía sau. Không cần học thuộc mọi mã hiệu. |
| **`Prior Knowledge Floor & Ceiling`** | **Tối thiểu:** Biết Chiến tranh Việt Nam diễn ra khoảng thập niên 1960–1975 và trực thăng xuất hiện nhiều. **Trần chuyên sâu:** Lịch sử thiết kế, phân loại vai trò, bối cảnh triển khai và giới hạn thực địa ở mức đại chúng; không đi sâu khí động học cánh quạt, quy trình bảo dưỡng hay thông số vũ khí tác chiến (`[BAN-06]`). |
| **`Cultural Sensitivity / Perspective`** | `[RED-02]` & `[ED-PRIN-05]`: Tôn trọng cả `US Army`, `USMC`, `USAF`, `RVNAF`, `VPAF`; các lực lượng không phải hai khối đồng nhất. Không tạo đối xứng giả hoặc dùng nhánh Việt Nam làm twist giật gân. Giữ các giới hạn, hậu quả và bất định có liên quan; mọi chi tiết VPAF, sự cố DMZ, vai trò cụ thể phải kiểm nguồn trước khi kể. |
| **`Standalone Requirement`** | `Standalone` — người xem chưa xem `EP-01` vẫn hiểu trọn vẹn không cần giải thích lại. |
| **`Assumption Status`** | `Plausible` — benchmark `PRE-SRC-06` gợi ý nhu cầu chủ đề, không chứng minh trend, CTR hoặc nhu cầu Browse thực tế của kênh. |

### 1.2. Bảy Câu hỏi Sàng lọc Chủ đề (`Screening Questions`)
<!-- REQUIRED: SEVEN_SCREENING_QUESTIONS -->
1. **Điểm neo cụ thể (Concrete Anchor):**
   - Neo ưu tiên nghiên cứu: hồ sơ/ảnh H-21 tới Sài Gòn năm 1961 (`PRE-SRC-01`, mốc và tên gọi kiểm lại), đối lập hình dáng với Huey, CH-54 hoặc trực thăng khác có footage hấp dẫn. Mi-6 là ứng viên mở rộng góc nhìn, không mặc định câu chuyện cẩu tiêm kích đã xác minh. Chọn neo bằng sức kể chuyện của tư liệu chứ không khóa sẵn thứ tự mở phim.
2. **Cơ chế Dẫn chuyện & Điểm xuất phát Khán giả (`Narrative Engine` — `RULE-01-NARRATIVE-ENGINE`):**
   - *Cơ chế dẫn chuyện chọn lọc:* **`Hybrid: Object Discovery × Comparative Discovery`** vận hành bằng tư thế *Observation-led Discovery* (`01_EDITORIAL_RULES.md` §3.1).
   - *Trạng thái điểm xuất phát khán giả (`Audience Starting Point`):* **`NO PRIOR MODEL`** (tránh bịa niềm tin giả định về khán giả).
   - *Cấu trúc tò mò:*
     - `Observable Anchor`: H-21 thân cong, Huey quen thuộc, Skycrane có hình dáng khác thường; chọn hai hoặc ba hình ảnh/phim thật tạo tương phản rõ ngay khi xem, không cần mở bằng một bài giảng niên đại.
     - `Discovery Hypothesis` (chưa phải kết luận lịch sử): Các hình dáng và vai trò khác nhau mở ra câu chuyện về vận tải, quan sát, trực thăng vũ trang, cẩu nặng và cứu hộ. Sự hiện diện, vai trò và niên đại của từng mẫu phải xác minh; không đồng nhất năm xuất hiện, năm giao hàng và năm sử dụng tại Việt Nam. Không suy ra mọi thiết kế do chiến tranh Việt Nam tạo ra.
     - `Curiosity Gap`: Những chiếc trực thăng này khác nhau đến mức nào, chúng đã đảm nhiệm những vai trò gì, và câu chuyện nào nằm ngoài hình ảnh Huey quen thuộc? Không dùng giả định tuyệt đối về quyền kiểm soát bầu trời.
3. **Câu hỏi cốt lõi (`Central Question`):**
   > **What helicopters defined the Vietnam War, and what do their different shapes, roles and stories reveal about the people and history behind them?**
4. **Sơ bộ Chứng cứ & Bản quyền (`Evidence & Rights Summary`):**
   - Nhánh Mỹ có các đầu mối sử chính thức (`PRE-SRC-01..03`); nhánh Việt Nam và RVNAF cần mở rộng tài liệu trực tiếp (`PRE-SRC-04`). Quyền và độ phủ clip phải kiểm từng asset, không suy từ tên kho hoặc license metadata. Các nhận xét trong ledger là báo cáo nghiên cứu v1.0 kế thừa, chưa được tái xác minh độc lập tại revision này.
5. **Sức hút Đúng Định dạng & Giá trị Người xem (`Format-Matched Pull & Viewer Value`):**
   - *Theo `DUAL-SPLIT`:*
     - **LONG-FIT (`16:9`):** Lời hứa đa dạng trực thăng qua hình ảnh thật và câu chuyện. Thử mở nhanh bằng footage có sức hút tự thân, tương phản hình dáng/không gian và một phát hiện có chứng cứ; tránh intro logo, bảng tên dài hoặc dựng dàn máy bay lơ lửng. Thời lượng mở tự nhiên, chưa khóa.
     - **SHORT (`9:16`):** Một phát hiện độc lập có footage/hình ảnh đã kiểm quyền, ví dụ hình dáng khác thường của Skycrane, H-21 hoặc một câu chuyện cứu hộ; câu chuyện Mi-6 chỉ cân nhắc nếu nguồn trực tiếp xác nhận. Không mặc định Short phải kể cùng hook Long.
   - *Hai engine trong cùng hành trình (`D-190`):*
     - **Knowledge Engine:** Phân biệt các nhóm vai trò (vận tải/đa dụng, quan sát/trinh sát, trực thăng vũ trang, vận tải nặng/cẩu, cứu hộ); danh mục chỉ là working taxonomy, có thể điều chỉnh sau nghiên cứu. Thế hệ piston/tuabin là trục thời kỳ; VPAF/RVNAF là trục lực lượng, không phải loại chức năng thứ sáu/bảy. Một mẫu có thể đảm nhiệm nhiều vai trò, chỉ có một điểm giới thiệu chính.
     - **Entertainment Engine:** Chọn 3–4 phát hiện chủ lực có tính biểu tượng, bất ngờ, xuất xứ, con người hoặc quy mô; xen các mẫu phụ bằng montage/so sánh trực quan. Ví dụ ứng viên: thân cong H-21, sức nặng thị giác của Skycrane, một câu chuyện cứu hộ, góc nhìn VPAF có nguồn. Không ép mọi mẫu theo cùng format, không đọc specs hay biến phần thiết kế thành hướng dẫn kỹ thuật. Khai thác chuyển động thật, âm thanh hiện trường xác thực khi có quyền, và sự tương phản giữa các nhịp.
     - **Narrative Engine:** Vai trò là xương sống tra cứu, câu chuyện lịch sử và footage quyết định nhịp. Cho phép quay lại những giai đoạn đồng tồn tại; tránh diễn đạt thế hệ sau thay thế toàn bộ thế hệ trước. Nhánh VPAF/RVNAF có thể xuất hiện trong nhóm vai trò tương ứng hoặc thành câu chuyện riêng nếu chứng cứ và footage xứng đáng; không ép chương đối chứng cuối.
   - *Giá trị Người xem (`Viewer Value`):*
     - **Click Promise:** Một tổng quan hấp dẫn về những trực thăng tiêu biểu của Chiến tranh Việt Nam, vượt ra ngoài hình ảnh Huey; không hứa mọi biến thể hoặc mọi lực lượng có độ phủ bằng nhau.
     - **Viewing Value:** Cảnh phim thật khi chuyển động có giá trị kể chuyện, ảnh tĩnh khi cần quan sát, đồ họa khi cần phân loại; hình minh họa CED-01 chỉ trong phạm vi được phê duyệt. Mỗi chương có trải nghiệm riêng, không lặp template.
     - **Payoff Value:** Sau phim, người xem nhận ra trực thăng không phải một loại máy bay đồng nhất; nhiều hình dáng, vai trò, thời kỳ và lực lượng cùng tạo nên bức tranh lịch sử.
     - **Memory Value:** Nhớ một vài hình dáng và câu chuyện thật đáng kể hơn là nhớ 15 mã hiệu. H-21, Huey, Skycrane, cứu hộ và nhánh VPAF là ứng viên nghiên cứu, không phải danh mục bắt buộc.
     - **Channel Value:** Tạo cửa vào tự nhiên cho `EP-02` (các trận đánh lớn), `EP-04` (các quân đội tham chiến) và `EP-05/08` (phân tích chiến thuật/học thuyết cơ động đường không).
6. **Thông điệp đọng lại cụ thể (`Takeaway Insight`):**
   > Vietnam War helicopters were more than the familiar Huey. Their different shapes and historical roles tell a much broader story about the war and the people who flew, maintained and depended on them. (Takeaway ứng viên; điều chỉnh theo chứng cứ, không áp đặt kết luận nhân quả thiết kế.)
7. **Kết luận Định dạng, Thời lượng Tự nhiên & Phạm vi Layer 0:**
   - *Format Fit:* `DUAL-SPLIT` (`LONG-FIT 16:9` chủ lực + `SHORT 9:16` phễu `D-088`).
   - *`ESTIMATED_NATURAL_RUNTIME` (`Provisional until Layer 4–5`):* `~9–14 phút` là ước lượng nghiên cứu, không quota (`D-163`); Short `~60–90 s` cũng chỉ tham chiếu. *`Padding Risk`:* `MEDIUM` nếu cố đưa tất cả ứng viên. Ưu tiên câu chuyện và trải nghiệm, không kéo dài vì số nhóm hoặc số mẫu.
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

- **Lưu ý audit nguồn sơ bộ v1.1:** Sáu dòng PRE-SRC dưới/trên là báo cáo kế thừa của v1.0, không phải kết quả tái kiểm của revision này. `Operation-khanjar-part2-DVIDS.ogv` là lead chưa xác nhận thời kỳ; không đưa vào phim như footage Vietnam War nếu không xác minh ngày, địa điểm và nội dung. Không coi footage EP-01 là đủ chỉ vì đã có quyền; kiểm lại sự liên quan, nguồn và license theo cách dùng mới. Metadata bảo tàng không chứng minh triển khai thời chiến.
- **Phân định trạng thái hiện tại:**
  - `Reported Observations (v1.0)`: PRE-SRC-01 báo đã đọc các đoạn của SRC-563; PRE-SRC-02/03 mới đọc phần mở hoặc xác nhận file; PRE-SRC-04 có metadata hiện vật và lead chưa đọc toàn văn; PRE-SRC-05 có metadata và clip ứng viên; PRE-SRC-06 là đo kết quả tìm kiếm tại một thời điểm, không chứng minh nhu cầu Browse hay toàn bộ đối thủ. Giữ mức tiếp cận từng nguồn như ledger; không nâng lead lên F.
  - `Provisional Narrative Hypothesis`: Role-based Discovery kết hợp thời kỳ và lực lượng như ngữ cảnh sẽ giữ tính bách khoa mà không thành catalog. So sánh với montage theo phát hiện và niên biểu có chọn lọc trước khi khóa.
  - `Unknowns`: Nội dung chi tiết từ nguồn Việt Nam chính thống cho `Mi-4`, `Mi-6` (số lần chuyến cẩu `MiG`, mốc năm tiếp nhận) và `Mi-8`; tỷ lệ tổn thất/chi tiết kỹ thuật đã xác minh của `CH-46` & `HH-3E`/`HH-53`; và liệu kho phim `PD-USGov` có đủ clip chuyển động sạch cho các dòng ngoài `UH-1` và `CH-47` hay không.

### 2.2. Đánh giá Khả thi Hình ảnh Cấp Chiến lược (`Visual Feasibility`)
| Hạng mục | Đánh giá sơ bộ (không viết shot list hay áp đặt animation lên Tầng 3) |
| :--- | :--- |
| **Hero Visual & Availability** | Có nhiều ảnh ứng viên theo PRE-SRC-05; chưa xác nhận bộ clip đủ sức kể chuyện. Hero ưu tiên footage đã xem trực tiếp và có quyền, hoặc ảnh thật có bố cục/giá trị khám phá mạnh. |
| **Primary / Comparative / Contextual Visuals** | `Historical Footage` là một nguồn kể chuyện chủ lực theo D-216. Các VF của EP-01 và lead mới chỉ là điểm xuất phát tìm kiếm; xem nội dung, ngày, địa điểm, vai trò và quyền từng đoạn. Ảnh lưu trữ để quan sát, UI để phân loại, CED-01 có điều kiện. Không gán film khác thời kỳ cho chiến tranh Việt Nam. |
| **Visual Diversity / Repetition / Resolution Risks** | Nguy cơ chính là **lệch mật độ động/tĩnh giữa hai phía**: phía Mỹ có nhiều phim lưu trữ `PD-USGov`, trong khi phía Bắc Việt Nam (`Mi-4`, `Mi-6`, `Mi-8`) khả năng cao chỉ có ảnh bảo tàng ngang dài (`5472×1560`) hoặc ảnh lưu trữ cần kiểm quyền, còn phim của Viện Phim VN thuộc `Tier C` cần xin phép. |
| **Rights Risk & Public vs Commercial Distinction** | Kiểm chứng quyền từng file/đoạn và mọi điều kiện ghi công/chia sẻ tương tự/biến đổi. Tên kho NARA/USMC/USAF hoặc metadata Commons không tự động chứng minh quyền xuất bản thương mại. Lead chưa rõ quyền tách khỏi asset dùng sản xuất. |
| **Reconstruction / AI Illustration Dependency** | Không mặc định cần tái hiện. AI UI phi chứng cứ được Owner cho phép; T8 chỉ trong phạm vi phê duyệt Q-044/SRC-585 được tái kiểm. Không tạo cảnh lịch sử giả, không dựng lại chi tiết thao tác/vũ khí, không giả ảnh lưu trữ. |
| **Missing Critical Assets** | Cần tìm ở Tầng 2: ảnh/clip `PD-USGov` cho `AH-1G Cobra` bay (footage), `OH-6A Cayuse` / `OH-58A`, `CH-54 Skycrane`, `CH-46 Sea Knight`, `HH-3E` / `HH-53` thực địa, và ảnh sạch quyền cho `Mi-8` (`VPAF`) hoặc `UH-1` thu giữ sau `1975`. |
| **Visual Feasibility Verdict** | `VISUAL-ADEQUATE` sơ bộ, footage coverage chưa xác minh. Chỉ nâng `VISUAL-RICH` khi các phát hiện chủ lực có tư liệu phù hợp, rõ quyền, đủ chất lượng kể chuyện; không dùng số ID thay cho chất lượng. |

- **Research Complexity:** `MEDIUM` (nguồn chính thức `US Army`/`USMC`/`USAF` rất dồi dào, phần cần đầu tư thêm là nguồn sử liệu Việt Nam chính xác cho `VPAF` và lọc footage `D-216`).
- **Production Complexity:** `MEDIUM–HIGH` — phim lưu trữ, editorial UI, ảnh và nhịp âm nhạc phải phục vụ câu chuyện; không dùng một FX lặp đi lặp lại để bù footage.
- **Revision Risk:** `MEDIUM` — phụ thuộc câu chuyện có chứng cứ, độ phủ VPAF/RVNAF và lời hứa title; giảm bằng nghiên cứu phim trước Director Blueprint.

### 2.3. Creative direction — footage-led, not template-led (định hướng, không phải shot list)

- **Historical Footage:** Tìm phim theo kho, lực lượng, thời kỳ và nội dung có sức kể; xem trực tiếp đoạn ứng viên thay vì chỉ lấy metadata. Ưu tiên những khoảnh khắc người xem có thể tự quan sát sự chuyển động, quy mô, sinh hoạt và con người. Footage là nguồn kể chuyện, không chỉ B-roll phủ lời đọc. Không áp tỷ lệ thời lượng cứng và không mặc định footage sẽ luôn tốt hơn ảnh.
- **Historical Editorial Cinema:** Giữ CED-01 và hệ parchment/olive/charcoal/bronze tiết chế. Dùng Editorial Magazine cho phân loại, Archival Discovery cho xuất xứ, Full-frame Documentary cho tư liệu tự kể, Cinematic Exhibition cho khoảnh khắc tập trung. AI-generated UI/texture phi chứng cứ được phép; tách ảnh thật, text động và UI. Không background blur mặc định, grid kỹ thuật, label nổi, vật thể lơ lửng hay thẻ thông tin trùng narration. Không giả lập tài liệu lịch sử.
- **Sound identity:** Historical Adventure & Discovery, không hành khúc/nhạc chiến thắng xuyên suốt. Tương phản nhịp tò mò, quan sát, quy mô và khoảng lặng con người. Âm thanh phim gốc khi được xác minh quyền và bối cảnh; sound design minh họa không giả làm âm thanh gốc. Giữ giọng kể tự nhiên, không cường điệu hay glorification. Không khóa voice configuration ở Tầng 1.
- **Director acceptance intent:** Khán giả phải cảm thấy đang khám phá một bộ phim hàng không lịch sử, không xem ảnh máy bay luân phiên. Tầng 3 chọn hình ảnh đặc sắc từ nghiên cứu rồi Tầng 4–5 phát triển mạch kể; không khóa storyboard/animation tại đây. Không thỏa hiệp chất lượng vì tái sử dụng hay chi phí.


---

## 3. Đóng gói Thử nghiệm (`PACKAGING-CANDIDATE` — `RULE-01-PACKAGING-AND-VALUE`)

<!-- REQUIRED: PACKAGING_STRESS_TEST -->
- **Trạng thái đóng gói:** `PACKAGING-CANDIDATE` *(Chờ Tầng 2 kiểm tương thích bằng chứng & độ phủ hình ảnh → `PACKAGING-EVIDENCE-COMPATIBLE`; khóa chính thức tại Tầng 3/`HG-1` → `PACKAGING-LOCKED`)*
- **Độ tin cậy dự báo hiệu quả (`Performance Confidence`):** `Unvalidated` *(Chưa có dữ liệu Analytics của kênh; mọi nhận định là `EDITORIAL ESTIMATE` dựa trên `PRE-SRC-06`)*

| Phương án Đóng gói | Tiêu đề ứng viên (mục tiêu `≤ 55` ký tự) | Số ký tự | Lời hứa nội dung thực tế (`Factual Promise`) | Ý tưởng Hình ảnh (`Thumbnail 16:9` / `0–3 s Hook 9:16`) | Kiểm tra `[RED-*]` |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **A — Coverage challenger (Topic Pool)** | `Every Type of Vietnam War Helicopter Explained` | `46` | Chỉ dùng nếu taxonomy, phạm vi và nguồn thực sự hỗ trợ lời hứa Every Type; không thu hẹp bằng disclaimer để chữa overclaim. | **Variety:** 2–3 silhouette/hình minh họa khác biệt, bố cục editorial liền mạch, chữ `VIETNAM WAR HELICOPTERS`. | Conditional |
| **B — Control / working title ưu tiên** | `The Helicopters of the Vietnam War Explained` | `44` | Tổng quan trực thăng tiêu biểu, nguồn gốc, vai trò và bối cảnh lịch sử, không hứa mọi biến thể. | **Beyond Huey:** một hình trực thăng chủ đạo và một hình đối trọng, bố cục có điểm nhìn, chữ `BEYOND THE HUEY`. | Pass về framing; chờ nguồn |
| **C — Story hook challenger** | `Vietnam War Helicopters: Beyond the Huey` | `40` | Khám phá các trực thăng ngoài hình ảnh Huey quen thuộc; vẫn dành chỗ xứng đáng cho Huey. | **Scale / human perspective:** trực thăng có hình dáng đặc biệt trong bố cục điện ảnh, ít chữ `MORE THAN THE HUEY` hoặc tên chủ đề ngắn. | Conditional |

- **Authenticity-led Packaging:** có thể thử hậu tố `Archive-Based Documentary` ở vòng test title riêng nếu phim thực sự dựa trên nguồn lưu trữ. Không dùng `NO AI`, không hứa footage thuần, không tuyên bố CTR. Khi test title giữ cùng thumbnail; khi test thumbnail giữ cùng title.
- Thumbnail A/B/C phải khác nhau về điểm nhìn, bố cục và giả thuyết click; không mặc định ghép từng title với từng ảnh. Chỉ dùng ảnh thật đã kiểm quyền hoặc minh họa rõ chất vẽ, không gắn mã kho giả; chừa vùng duration badge. Không làm bìa catalog nhiều ô nhỏ.

---

## 4. So sánh Góc Tiếp cận & Độ Phức tạp Sản xuất (`RULE-01-TRADE-OFF`)

<!-- REQUIRED: ANGLE_COMPARISON_TABLE -->
- **Góc tiếp cận đề xuất ưu tiên (`Phương án C`):** *Role-based Discovery Field Guide* — vai trò giúp khán giả định hướng; những phát hiện lịch sử và footage dẫn nhịp, thời kỳ và lực lượng là ngữ cảnh. Không ép tiến hóa tuyến tính hay VPAF làm chương kết. A/B vẫn là phương án đối chứng thực sự, chỉ chọn sau Layer 2.
- **Thông điệp đọng lại:** Không chỉ Huey; các hình dáng và câu chuyện khác nhau mở rộng cách nhìn về lịch sử trực thăng trong chiến tranh Việt Nam. Đây là takeaway ứng viên, không phải kết luận nhân quả đã xác minh.

| Phương án | Lăng kính & Cơ chế dẫn chuyện | Sức hút & Độ sâu (`Audience Appeal / Narrative`) | Tin cậy Bằng chứng & Hình/Quyền (`Evidence / Visual / Rights`) | Độ khó Nghiên cứu, Sản xuất & Rủi ro Sửa lại (`LOW/MED/HIGH/UNKNOWN`) | Tiềm năng Lâu bền & Hợp kênh (`Evergreen / Channel Fit`) | Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **A — Functional Taxonomy** | Vai trò làm trục chính, câu chuyện chọn lọc | Dễ hiểu/tra cứu, rủi ro catalog nếu mỗi mẫu cùng nhịp | Cần kiểm vai trò và phạm vi phân loại | Research: `LOW–MED` · Prod: `MEDIUM` · Revision: `LOW` | Tốt cho lời hứa encyclopedia | ⚪ Đối chứng |
| **B — Selected Chronology / archival discoveries** | Các mốc lịch sử được kể qua tư liệu đặc sắc, không niên biểu từng năm | Cảm giác lịch sử tiến triển; có thể thiếu tính hệ thống | Cần đủ clip và nguồn cho các mốc | Research: `MEDIUM–HIGH` · Prod: `MEDIUM` · Revision: `MEDIUM` | Tránh lấn sân EP-02 bằng trọng tâm máy bay | ⚪ Đối chứng |
| **C — Role-based Discovery Field Guide** | Vai trò × câu chuyện × footage, thời kỳ/lực lượng là ngữ cảnh | Niềm vui khám phá, đổi nhịp bằng phát hiện và quy mô, không ép thứ tự thay thế | Cần nguồn Việt Nam/RVNAF và clip chủ lực, chưa xác minh | Research: `MEDIUM` · Prod: `MEDIUM–HIGH` · Revision: `MEDIUM` | Phù hợp định vị Entertainment-first | 🟢 Ưu tiên nghiên cứu |

### 4.1. Các trải nghiệm chương ứng viên (không khóa thứ tự, số chương hay runtime)

| Nhịp khám phá | Trải nghiệm mong muốn | Hạt giống nghiên cứu |
| :--- | :--- | :--- |
| Unexpected beginnings | Tò mò, nhận diện hình dáng | H-21, UH-34; kiểm mốc và bối cảnh |
| The familiar workhorse | Gần gũi, con người, chuyển động | Huey, các mẫu vận tải khác; không biến thành list biến thể |
| Different jobs, different shapes | Khám phá và tương phản | Quan sát/trinh sát và trực thăng vũ trang ở mức vai trò lịch sử; có thể tách chương |
| Machines that lift | Quy mô, niềm vui quan sát | Skycrane, Chinook, Sea Stallion; chọn footage mạnh |
| Bringing people home | Chậm lại, góc nhìn con người | SAR/CSAR, HH-43/HH-3E/HH-53 là lead; chọn câu chuyện xác minh |
| Beyond familiar archives | Mở rộng góc nhìn, không đối xứng giả | RVNAF, VPAF; có thể phân bổ xuyên chương, chỉ làm chương riêng khi đủ chất liệu |
| Finale | Callback và cảm giác trọn vẹn | Nhận diện lại hình dáng/câu chuyện mở phim, không tổng kết thông số |

Không phải mỗi nhịp một chương. L2 đề xuất KEEP / SUPPORT / DROP / DEFER cho từng họ máy bay và câu chuyện; không mặc định 3–4 phát hiện chủ lực là quota. L3 quyết định theo giá trị kể chuyện thực tế.

---

## 5. Phạm vi Biên tập, Bằng chứng Trái chiều & Chống Trùng lặp Series (`RULE-01-RAZOR-AND-COUNTER`, `RULE-01-SERIES-BOUNDARY`)

<!-- REQUIRED: SCOPE_BOUNDARIES -->
- **Tập trung vào (`In-Scope` — candidate pool, không phải checklist narration):**
  1. **Thế hệ mở đường:** H-21/CH-21C và UH-34/CH-34 là ứng viên; xác minh tên gọi tại thời điểm, mốc tới Việt Nam, lực lượng và phạm vi thời gian. Piston là thế hệ, không phải một vai trò riêng.
  2. **Đa dụng, vận tải & quan sát:** UH-1, CH-46, OH-13, OH-6A, OH-58A là ứng viên; tách họ máy bay, vai trò và biến thể, không đọc mọi mã hiệu.
  3. **Trực thăng vũ trang:** UH-1 và AH-1G ở mức vai trò, lịch sử xuất hiện và hình dáng tổng quan đã kiểm nguồn; không phân tích cách sử dụng, tối ưu chiến đấu hoặc điểm yếu.
  4. **Vận tải nặng & cứu hộ:** CH-47, CH-54, CH-53, HH-43, HH-3E, HH-53 là pool nghiên cứu; chọn đại diện có giá trị kể chuyện và bằng chứng, không khóa số mẫu.
  5. **Góc nhìn lực lượng Việt Nam:** RVNAF và VPAF xuất hiện đúng bối cảnh, không coi là nhóm vai trò riêng. Mi-4, Mi-6, Mi-8 và tiếp quản năm 1975 là lead cần chứng minh thời gian, vai trò và sự liên quan trong phạm vi 1955–1975; không kể chi tiết sau mốc nếu không phục vụ câu chuyện. Mi-6 cẩu tiêm kích là giả thuyết nghiên cứu, không phải lời hứa công khai.
- **Loại trừ (`Out-of-Scope`):**
  - Chi tiết kỹ thuật buồng lái, quy trình điều khiển bay, bảo dưỡng động cơ, vũ khí xạ kích và phân tích điểm yếu để bắn hạ (`[BAN-06]`).
  - Các nguyên mẫu không triển khai chiến đấu đại trà tại Việt Nam (ví dụ `AH-56 Cheyenne` chỉ cần nhắc thoáng tối đa 1 câu bối cảnh nếu liên quan hoặc bỏ hẳn để giữ gọn, không làm phim riêng như *Found And Explained*).
  - Máy bay cánh cố định (`B-52`, `A-1 Skyraider`, `C-130`, `OV-1 Mohawk`) — chỉ xuất hiện với tư cách bối cảnh phụ nếu cần giải thích nhiệm vụ phối hợp (ví dụ `Mi-6` cẩu `MiG`, `HH-3E` cứu phi công), không biến thành phim về toàn bộ không quân.
- **Bối cảnh Bắt buộc (`Required Context`):**
  - Phân biệt `U.S. Army`, `USMC`, `USAF`, `RVNAF`, `VPAF` theo tư liệu trực tiếp; không quy giản nhiệm vụ từng lực lượng, không gộp mọi nguồn Mỹ/VNCH thành một phía đồng nhất. Có thể bổ sung lực lượng đồng minh/khác nếu nghiên cứu chứng minh liên quan; không tuyên bố toàn diện trước khi kiểm.
  - Tách bạch năm giao hàng đầu tiên (`First delivery` trong `SRC-563`) với năm thực sự triển khai rộng tại Việt Nam.
- **Bằng chứng Trái chiều Bắt buộc (`Mandatory Counter-Evidence` — CẤM đẩy sang Out-of-Scope):**
  1. **Giới hạn thực tế:** Kiểm chứng những nhận định về H-21/UH-34 và sự cố CH-46 trong PRE-SRC-02, tách nguyên nhân, thời điểm và loại sự cố; không coi mô tả v1.0 là F khi chương nguồn chưa đọc.
  2. **Bất định lịch sử:** Vụ báo động “Enemy Helicopters?” năm 1968 là lead có locator SRC-563 tr.194–196; kiểm nguyên văn và bối cảnh trước khi gọi là báo động giả hoặc suy ra quyền kiểm soát bầu trời. Dùng trong phim chỉ nếu có giá trị với chủ đề, không ép thành cao trào.
  3. **Con người và giới hạn:** Nghiên cứu hậu cần, bảo trì ở mức lịch sử, công sức, cứu hộ và hậu quả con người có nguồn; không hướng dẫn thao tác hay khai thác điểm yếu. Counter-evidence bắt buộc kiểm trong dossier, không phải mọi mục đều bắt buộc xuất hiện trong narration.

### Chống Trùng lặp Series (`[RULE-01-SERIES-BOUNDARY]`)
| Nội dung | `EP-01` — Weapons (đã làm `05 v1.3`) | `EP-03` — Helicopters (tập này) | `EP-02` / `EP-04` / `EP-06` (tập sau) |
| :--- | :--- | :--- | :--- |
| **Trực thăng (`H-21`, `UH-1`, `AH-1G`, `CH-47`)** | Giới thiệu ngắn ở `B19` và cảnh cẩu pháo `B16` theo báo cáo gốc | **Trọng tâm:** Những họ trực thăng tiêu biểu, vai trò, câu chuyện và hình ảnh chuyển động; không lặp catalog EP-01 | `EP-02` chỉ dùng như bối cảnh trận đánh; `EP-04` xét cơ cấu lực lượng |
| **Vũ khí bộ binh, pháo, tăng, `B-52`/`SAM-2`** | Trọng tâm chính của `EP-01` (`B02..B18`, `B20`) | **Cấm lặp lại:** Chỉ nhắc tên khí tài khác khi nó là *hàng hóa* hoặc *đối tượng* giúp giải thích vai trò của chiếc trực thăng (ví dụ `CH-54` cẩu máy ủi/pháo, `Mi-6` cẩu `MiG`) | `EP-06` đi sâu xe tăng/thiết giáp |
| **Bối cảnh độc lập tối thiểu (`Standalone`)** | Giải thích bối cảnh `1955–1975` cho vũ khí | Giữ `1–2` câu định vị nhanh thời điểm `1961` và sự khác biệt không phận Bắc–Nam để khán giả chưa xem `EP-01` hiểu ngay | Các tập sau giữ cầu nối độc lập tương tự |

---

## 6. Hợp đồng Bàn giao Nghiên cứu sang Tầng 2 (`Research Handoff Contract` — `RULE-01-HANDOFF-AND-GATE`)

<!-- REQUIRED: RESEARCH_HANDOFF_CONTRACT -->
| Hạng mục Bàn giao | Nội dung ràng buộc cho Tầng 2 (`WORKFLOW_02`) |
| :--- | :--- |
| **`CENTRAL QUESTION`** | *What helicopters defined the Vietnam War, and what do their different shapes, roles and stories reveal about the people and history behind them?* |
| **`WORKING NARRATIVE HYPOTHESIS`** | Phương án C — Role-based Discovery Field Guide; so với A và B dựa trên nguồn đã xem và câu chuyện đủ mạnh. Thời kỳ/lực lượng là ngữ cảnh, không nhóm vai trò. |
| **`VERIFIED OBSERVATIONS` & `PRE-SRC` MAP** | Giữ nguyên PRE-SRC-01..06 và báo cáo access v1.0; L2 tái kiểm từng claim/asset, đọc nguồn gốc USMC/USAF/VN/RVNAF, xác minh footage và market benchmark. Không nâng metadata/search snippet lên F. |
| **`ESSENTIAL CLAIMS`** | Xác minh mốc, vai trò, lực lượng và câu chuyện của các họ máy bay được KEEP; phân biệt giao hàng/triển khai, mẫu/biến thể. Kiểm các nguồn VPAF/RVNAF, cứu hộ, cẩu nặng và counter-evidence §5; ghi F/I/H/U. Không ép nguồn chứng minh một thesis hay con số chưa có. |
| **`OPEN QUESTIONS` & `ALTERNATIVE EXPLANATIONS`** | Câu chuyện/clip nào có sức hút nhất? Có chứng cứ trực tiếp nào cho từng lead Việt Nam? Taxonomy nào nhất quán và đủ phạm vi? Title B có phù hợp nhất hay A/C có thể bảo vệ? Tập trung khám phá các câu chuyện chứ không chỉ thu thông số. |
| **`DISCONFIRMATION CRITERIA`** | `REVISE` nếu footage không đúng thời kỳ, quyền chưa rõ, câu chuyện chủ lực yếu hoặc title vượt chứng cứ. Thiếu chứng cứ một mẫu VPAF không tự động buộc bỏ toàn tập: hạ cấp/drop lead, thu hẹp lời hứa và ghi khoảng trống. `PIVOT` chỉ khi phạm vi/chủ đề chính không còn khả thi. |
| **`MINIMUM VISUAL & RIGHTS REQUIREMENTS`** | D-216: ảnh và footage discovery theo manifest hiện hành (9/7 trường theo báo cáo gốc); xem clip thực, xác minh ngày/nơi/đối tượng, in/out, nội dung, quyền và chất lượng. Tìm độc lập kho Mỹ/quốc tế, Việt Nam/RVNAF. Lập footage shortlist gắn với phát hiện/câu chuyện; nêu cảnh nào footage tốt hơn ảnh và khoảng trống có thể xử lý. Không quota footage; thiếu film quý có thể dùng ảnh mạnh đã kiểm quyền. 0 T7, 0 ảnh C1/ảnh thương tích. |
| **`OUT-OF-SCOPE`** | Mục §5: cấm thông số vận hành/xạ kích `[BAN-06]`, cấm biến thành tập chiến dịch (`EP-02`) hay tập máy bay cánh cố định (`B-52`, `F-4`, `A-1`). |
| **`RESEARCH BUDGET` & `STOP CONDITIONS`** | Pool rộng rồi KEEP/SUPPORT/DROP/DEFER; ~8–12 họ chỉ là ước lượng, không cap/quota. Dừng khi câu hỏi chính, phát hiện chủ lực, taxonomy, nguồn đối chứng, footage discovery và quyền đủ bảo vệ packaging. Số nguồn không thay thế chất lượng. Bàn giao 2–3 outline cạnh tranh, shortlist câu chuyện + clip, bảng phạm vi và title compatibility. |
| **`ESCALATION CONDITIONS` & `REVERSE-SYNC TRIGGERS`** | Trình Owner khi cần xin quyền clip, mở phạm vi T8, đổi lời hứa/title, bỏ một nhánh lực lượng hoặc pivot; không mặc định bỏ clip vì chi phí hay ép dùng kho cũ. Không tự mở rộng phạm vi phi thao tác. |

---

## 7. Đánh giá Cổng `QG-1` (`Group A / B / C` & Trạng thái Đa trị)

<!-- REQUIRED: QG1_EVALUATION_CHECKLIST -->
| Mã tiêu chí | Nhóm | Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`) | Bằng chứng & Lập luận (`Evidence & Reasoning`) | Rủi ro còn mở (`Unresolved Risk`) | Hành động bắt buộc & Tầng phụ trách |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `[QG1-CRIT-01]` Layer 0 Binding & Precedence | A | **PASS** | Đã liên kết đúng `rules/00..02`, `D-215`, `D-216`, khóa `Track EN`, `[SCOPE-MAIN]` (`1955–1975`), `[BAN-01..06]` và `VOICE_PERSONA` Trụ cột `01`; không mượn luật ngách khác. | Không có xung đột quy tắc | Duy trì kiểm tra chéo ở Tầng 2 (`Layer 2`) |
| `[QG1-CRIT-02]` Audience Contract & Starting Point | A/B | **PASS** | Hoàn tất đủ `11` trường `Audience Contract` (`International-EN`, `ESL-friendly`, `Standalone`) và dùng `NO PRIOR MODEL` (`Observable Anchor` `1961` `H-21` $\rightarrow$ `Verified Discovery` $\rightarrow$ `Curiosity Gap`), không bịa niềm tin khán giả. | Giả định nhu cầu thị trường ở mức `Plausible` | Tầng 2 đo thêm bảng đối thủ; Tầng 5 giữ `Function-First` (`Layer 2, 5`) |
| `[QG1-CRIT-03]` Narrative Engine (No Forced Paradox) | B | **PASS** | Role-based Discovery; Knowledge và Entertainment riêng, không ép tuyến tính hay mọi mẫu cùng format. | Cần chọn phát hiện chủ lực dựa trên tư liệu | So sánh outline L2 trước L3 |
| `[QG1-CRIT-04]` Preliminary Evidence & Assumptions | A/C | **CONDITIONAL** | Đã đọc trực tiếp `SRC-563` (`CMH Pub 90-4`), kiểm mở đầu `MarinesAndHelicopters` (`PRE-SRC-02`), xác minh `DTIC_ADA114903` (`PRE-SRC-03`) và Commons API (`PRE-SRC-05`); tách bạch rõ `PRE-SRC-04` (nhánh VN mới qua tóm tắt tìm kiếm nên giữ nhãn `Hypothesis`). | Chưa đọc toàn văn nguồn Việt Nam cho `Mi-4/6/8`, các chương `CH-46/53` (`USMC`) và `HH-3E/53` (`USAF`) | Tầng 2 tải và đọc trực tiếp toàn văn các nguồn này trước khi cấp `F-nn` (`Layer 2`) |
| `[QG1-CRIT-05]` Angle Trade-off & Complexity | B | **PASS** | Ba góc cạnh tranh A/B/C, C ưu tiên chưa khóa. | Chưa xem footage, nhánh Việt Nam còn lead | L2 kiểm sức kể chuyện |
| `[QG1-CRIT-06]` Packaging Candidate, Value & Takeaway | B/C | **CONDITIONAL** | B là working title; A/C challenger, authenticity là giả thuyết, không overclaim. | Every Type chưa được chứng minh; chưa có Analytics | L2 kiểm scope/packaging, HG-1 chọn |
| `[QG1-CRIT-07]` Format Fit, Visual & Rights Feasibility | B/C | **CONDITIONAL** | DUAL-SPLIT, VISUAL-ADEQUATE sơ bộ; footage-led theo D-216. | Chưa xem clip và xác minh quyền/độ phủ | L2 footage shortlist và manifest |
| `[QG1-CRIT-08]` Scope, Counter-Evidence & Series | A/B | **PASS** | Candidate pool, giới hạn phi thao tác, taxonomy tách thời kỳ/lực lượng, counter-evidence cần kiểm. | Overstuffing nếu cố kể mọi mẫu | L2/4 chọn KEEP/SUPPORT/DROP/DEFER |
| `[QG1-CRIT-09]` Research Handoff, Separation & Gate | A/C | **PASS** | Hoàn tất `Research Handoff Contract` (`Disconfirmation Criteria`, `Research Budget`, `Stop/Escalation Conditions`); không rò rỉ lời thoại kịch bản, shot list hay thông số animation. | Chờ chạy `check_docs.py` & `status_page.py` + Owner rà soát Tầng 1 | Chạy kiểm tra repo và cập nhật `TRACKING.md` (`Layer 1`) |

- **Quyết định Cổng `QG-1` (`Gate Verdict`):** **`🟡 CONDITIONAL PASS (QG-1)`**
- **Điều kiện bắt buộc (CẤM qua Tầng 3 / `03_DIRECTOR_BLUEPRINT.md` khi chưa giải quyết):**
  1. *Chưa giải quyết:* Nguồn trực tiếp USMC/USAF/RVNAF/VPAF và các phát hiện chính; phân biệt mốc/biến thể/role, counter-evidence. L2 ghi F/I/H/U, giữ nguyên mức bất định, xử lý lead không đạt bằng thu hẹp hoặc drop. Không khóa chuyện Mi-6 hoặc DMZ trước khi đủ nguồn.
  2. *Chưa giải quyết:* Dedicated footage discovery (D-216), kiểm đúng thời kỳ và quyền, manifest, shortlist phát hiện/clip, 2–3 outline và `PACKAGING-EVIDENCE-COMPATIBLE`. L2 trình kết quả để chốt cấu trúc và title ở L3/HG-1; không tự duyệt rights/Owner. Không dùng tỷ lệ footage cứng làm cổng mới.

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
| AC5 | Phân tầng F/I/H/U, phạm vi title trung thực, 0 hình thương tích `[BAN-01]`, giữ ranh giới phi thao tác `[BAN-06]`. |
| AC6 | Dùng số đo Analytics thực tế sau loạt tập đầu (`EP-01`, `EP-03`...) để hiệu chỉnh tỷ trọng `4` trụ cột `A44`. |

---

## 9. Revision log — v1.1

- Editorial review: giữ EP-03, slug, schema, upstream references, toàn bộ PRE-SRC-01..06 và mã QG1-CRIT-01..09. Sửa narrative, title, taxonomy, footage discovery, creative identity và handoff. Working title B là đề xuất biên tập, chưa được Owner khóa.
- Không tái kiểm độc lập nguồn gốc, license, số liệu thị trường, Q-044 hoặc D-216; không chạy check_docs.py/status_page.py và chưa thay đổi repo. QG-1 CONDITIONAL PASS theo đánh giá biên tập, chưa là ký duyệt Owner.
- Thay file canonical `01_EDITORIAL_DIRECTION.md` sau Owner review; đồng bộ Topic Pool/TRACKING nếu chốt title mới. Không đổi slug.
