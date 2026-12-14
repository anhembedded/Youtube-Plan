# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản dài 16:9)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` · **`REALIZATION_PROFILE`:** `Illustrated Military Field Guide` — Observation-led Discovery / Illustrated Curiosity (`T1/T3/T4/T6` theo luật ngách; `T8` "Technical reconstruction" trong phạm vi [`Q-044` / `SRC-585`](../../../Sources.md) & [`D-184`](../../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md))
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.3` — Owner `HG-1` Approved & Synced (hoàn tất `4` hiệu chỉnh tiền khóa `HG-1` theo `OWNER REVIEW — Director Blueprint v1.2` / `SRC-586`: đồng bộ tài sản loại/có điều kiện tại Module 3 & 4, chốt câu chữ nhãn `Q-044`, khóa **1 thumbnail chính** + giữ phương án thử nghiệm A/B, xác nhận toàn bộ điều kiện thượng nguồn `QG-1`/`QG-2` và bản ngắn `short/03 v1.2`).

> **Trạng thái phê duyệt (`SRC-586`, `2026-12-12`):** Owner đã chấp nhận định hướng sáng tạo `v1.2` (*Observation-led Discovery*, *Illustrated Curiosity*, conversational persona, kiến trúc 6 cụm & *Illustrated Military Field Guide*) và ủy quyền tiến hành Tầng 4 sau khi khóa `4` điểm kiểm trước `HG-1`. Toàn bộ điều kiện thượng nguồn (`QG1-CRIT-01, 03, 04, 06, 07, 09` của `01 v1.2` và `QG-2` của `02 v2.0`) đã được đối chiếu khép kín tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md) & [`../../Sources.md`](../../../Sources.md). Không mở lại định hướng sáng tạo hoặc thêm cổng kiểm mới tại Tầng 4–6; cấm `skeletal animation`, giữ phi thao tác và không hạ chuẩn chất lượng để tận dụng asset.

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Một cuốn bách khoa lịch sử quân sự sống động, đưa khán giả đi qua những hiện vật, xuất xứ, thời kỳ và môi trường khác nhau. Người xem có thể nhận ra một chi tiết trước khi narrator giải thích, nhưng không phải làm bài đoán. Trải nghiệm chuyển linh hoạt giữa khám phá trực quan, kể một chuyện lịch sử ngắn, giải thích trực tiếp và quan sát yên tĩnh. Sự phong phú và cảm giác tiến triển là phần thưởng chính.
- **Định hướng thống nhất:** Content Format = Military Encyclopedia; Storytelling Style = Observation-led Discovery; Creative Identity = Illustrated Curiosity; Narrator = Curious, knowledgeable, observant, conversational, lightly witty, respectful, independent; Research Standard = Historical Documentary. Observation ở đây là tư thế kể bằng quan sát và tò mò, không phải thể loại observational documentary ít lời bình. Không ép tỷ trọng lời dẫn hoặc chu trình Show/Observe/Discover cho từng hiện vật.
- **Điều kiện đầu vào:**
  - [`01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) v1.2 (`DUAL-SPLIT`, `NO PRIOR MODEL`, 6 cụm) — **Đã đóng đủ mọi điều kiện `QG-1`:** `QG1-CRIT-01` (`Q-044` đóng `SRC-585`), `QG1-CRIT-03/04/06/07` (`02 v2.0 PASS`, `assets/MANIFEST.md`, `PACKAGING-LOCKED`), `QG1-CRIT-09` (schema & link kiểm sạch).
  - [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) v2.0 — **Đã đối chiếu trực tiếp:** `QG-2 PASS`, `15 F`, `1 I`, `1 H`, `U-01 / [G-1..4]`, `ART-01..18`, **`42` tệp ảnh thực tế** thuộc dải `VA-01..43` (không có `VA-35`), `SRC-559..585`. Kiểm kê chi tiết tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md) cho thấy: **`31 READY`**, **`6 CONDITIONAL`** (gồm `VA-07`, `VA-16`, `VA-31` cỡ tổng quan, `VA-33`, `VA-37`, `VA-41` khung trang tổng quan), và **`5 EXCLUDED/HOLD/AVOID`** (`VA-06` hậu chiến 1980 tháo rời, `VA-22` Gardiner `NAID 348663397` / `800×587`, `VA-34` biển quảng cáo hiện đại, cùng `VA-42/43` có chú thích cấu tạo thay bằng `VA-27`/`VA-28` sạch hơn).
  - [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md) và [`Q-044`](../../../../../README.md#5-open-question-register) — **Đã xác minh văn bản quyết định:** `Q-044` đã đóng ngày `2026-12-12` ([`SRC-585`](../../../Sources.md), [`00_PROJECT_CONSTITUTION.md` `[RED-04]`](../../../rules/00_PROJECT_CONSTITUTION.md)) với phạm vi ngoại lệ cho phép ảnh màu phục dựng kỹ thuật `T8` gắn nhãn cố định **`"Technical reconstruction"`** (`D-184`, `0.0s -> end`) riêng cho Trụ cột `01` (`D-215` trên `Track EN`), tách khỏi bằng chứng thật `T1/T3/T4/T6` và cấm sao chép ấn phẩm `C1` (*DK/Osprey*). Không suy rộng sang các trụ cột khác hoặc tái hiện sự kiện/con người ngoài `D-189`.
- **Ràng buộc định dạng & ngách:**
  - 16:9, 1920×1080; vùng an toàn ngang `150–1770 px` theo đầu vào; kiểm thêm vùng dọc, chữ nhỏ và mobile-fit khi prototype. Tham khảo 10–15 phút theo D-163/D-215, không quota. English-only cho Track EN; tên Việt giữ dấu khi phù hợp, giải nghĩa ngắn bằng tiếng Anh.
  - Giữ Battlefield Bronze (`#0F1216`, `#F2EFE6`, `#D6A84E`, `#0C0E12`), Editorial Borderless và Field Guide Plates (`03_STYLE_GUIDE.md`, `BP-01..04`). Dùng ánh sáng, chất liệu và phân cấp thị giác để tạo cảm giác triển lãm sống động, không đồng nhất màu gỗ/kim loại giữa nguồn khác nhau, không làm mọi cảnh thành bảng nền than.
  - Lịch sử phi thao tác: nhận diện bên ngoài, xuất xứ, niên đại, lực lượng, vai trò lịch sử tổng quát và câu chuyện con người được chứng thực. Không hướng dẫn chế tạo, cải biến, bảo trì, vận hành, đối phó hoặc sử dụng vũ khí; không khai thác cấu kiện, thông số so sánh hiệu năng, điểm yếu, trình diễn cơ chế hay tái hiện cách đánh. Không thương tích theo BAN-01. Tách Evidence Layer và Visual Layer.
- **Phụ thuộc trọng yếu:**
  - `VA-44/45/46` (`K-50M`, `M16A1`, `M107` màu `T8`) hiện **chưa có file trong `assets/images/`**. Các phương án thật đã xác minh tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md) gồm: `VA-08` + `VA-41` (khung trang tổng quan không zoom controls) + `VA-07` (`contain`), `VA-26` + `VA-02`, và `VA-23` (bối cảnh lao động pháo binh, không mô tả bảo trì); riêng `105mm` (`ART-13`) loại `VA-22` (`HOLD`) & `VA-34` (nền hiện đại), Layer 6 thay bằng `NARA 111-CCV-635-CC56035` / `M102` `PD-USGov` hoặc ghép `ART-14`/`ART-15`.
  - `[TECH-REQUEST]` cho Layer 6/kit: Field Guide Editorial Plate (ảnh lớn, typography độc lập, provenance và mốc thời gian); map-journey chỉ khi địa lý thật sự giúp hiểu lịch sử, dùng điểm địa danh và bối cảnh tổng quan, không sơ đồ tác chiến. Ưu tiên năng lực kit đã có; yêu cầu kỹ thuật không được coi là đã triển khai.
  - `Altered content` CH-5 kiểm tại Layer 8 trên chính bản dựng cuối. Nhãn T8 không thay quyền hình ảnh, kiểm nhận diện hoặc nghĩa vụ khai báo.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng | Điểm tựa | Quan hệ với câu chuyện và bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** — Military Encyclopedia ([`00_PROJECT_CONSTITUTION.md`](../../../rules/00_PROJECT_CONSTITUTION.md) §3) | Danh mục nghiên cứu `ART-01..18`, sáu cụm: Infantry, Beyond the Rifle, Weapons of Necessity, Armor & Anti-Armor, Heavy Arsenal, War in the Sky. | Hiện vật dẫn tới nguồn gốc, lịch sử xuất hiện, sự biến đổi qua thời gian và vai trò lịch sử. `F-01..15`, `I-01`, `H-01` là các ID kế thừa cần kiểm phạm vi từng claim. Không chuyển danh mục nội bộ thành danh sách đọc bắt buộc. |
| **`[AXIS-HUM]`** — con người có căn cứ | Thử nghiệm và quyết định trang bị, phản hồi của người lính được ghi nhận, lịch sử quân giới, công việc tại các đơn vị và bối cảnh sử dụng. | `F-01`, `F-04`, `F-05`, `F-09`, `F-10`, `F-13`, `SRC-576` được Blueprint gốc chỉ ra. Dùng trường hợp có nguồn để làm lịch sử cụ thể, không làm công thức bắt buộc cho mỗi hiện vật. Không tái hiện hành vi thao tác vũ khí hay suy diễn tâm lý. |

- **`[HUM-SCHEMA]`:** N/A theo ngoại lệ trụ cột bách khoa được bản gốc dẫn chiếu; không ép nhân vật trung tâm hoặc hồ sơ tiểu sử năm chiều. Vẫn bảo toàn F/I/H/U và RED-03. `U-01 / [G-1..4]` giữ mở cho đến khi Source Dossier xử lý; không thay bằng ước lượng thiếu căn cứ, kể cả dạng "hàng loạt" hoặc "rất phổ biến".
- **Quy tắc chọn hiện vật:** KEEP khi có một phát hiện đáng kể, nguồn và hình đủ mạnh; SUPPORT khi cần cho phân loại/bối cảnh; DROP/DEFER khi chỉ lặp thông tin hoặc không đủ chứng cứ. Không cố đủ 18 mục chỉ vì danh sách nghiên cứu có 18 ID. Layer 4 ghi lý do và reverse-sync nếu thay đổi phạm vi tiêu đề hoặc luận điểm trọng yếu. Một hiện vật có một vị trí kể chính; nhắc lại ở chương khác chỉ khi giúp kết nối.

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Nguồn gốc và cam kết kênh:** [`Niche.md`](../../../Niche.md), D-215, D-095 *Where They Stood*, [`00_PROJECT_CONSTITUTION.md`](../../../rules/00_PROJECT_CONSTITUTION.md), [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md), [`Editorial-and-Trust.md`](../../../Channel/Editorial-and-Trust.md), [`Best-Practice-Visuals/README.md`](../../../Channel/Best-Practice-Visuals/README.md). Giữ F/I/H/U, độc lập sử học, quyền tư liệu, English dễ hiểu, CH-9/CH-12 và RED-01..07.
- **Central Question (khôi phục đúng 01 v1.2):** **What weapons defined the Vietnam War, and what can their stories tell us about how the war changed?** Không thay bằng kết luận rằng hai bên liên tục thích nghi vì một nguyên nhân chung. Không giả định mọi người xem chỉ nghĩ tới hai khẩu súng nổi tiếng.
- **Narrative Engine:** `Observation-led Discovery & Illustrated Curiosity` + `Comparative Discovery × Object Discovery`. Phương án C (*Hybrid Illustrated Field Guide*) được giữ làm cấu trúc làm việc vì `02_SOURCE_DOSSIER.md` §6 đã đối chiếu đủ 3 dàn ý cạnh tranh (`A` thuần chức năng, `B` thuần niên biểu dễ trùng `EP-02`, `C` kết hợp 6 cụm kèm niên biểu nhỏ) và Owner đã chốt chọn `C` qua `SRC-585`. Quyết định ký khóa chính thức toàn bộ cấu hình thuộc `🔴 HG-1`. Nếu prototype cho thấy cần tinh chỉnh tỷ trọng cụm, thực hiện `reverse-sync` theo quy định.
- **Trình tự khán giả:** một hình ảnh cụ thể mở một phát hiện; tiếp đó có thể là chuyện nguồn gốc, bối cảnh hoặc giải thích trực tiếp. Cấu trúc sáu cụm là bản đồ nội dung, không phải sáu mini-documentary tự lặp intro/kết luận. Trục 1955–1975 hiện diện bằng mốc nguồn đã xác minh, giúp khán giả không hiểu rằng mọi hiện vật cùng được sử dụng tại một thời điểm hay địa điểm. Không dùng scale escalation để suy ra tiến bộ công nghệ hoặc giá trị chiến đấu.

| Creative tool | Cách áp dụng | Không biến thành |
| :--- | :--- | :--- |
| Show / Observe | Cho ảnh đủ rõ để nhận ra xuất xứ, niên đại, hình dáng ngoài hoặc dấu vết bảo tàng; narrator chỉ hướng chú ý khi cần. | Lướt cận mọi cấu kiện hoặc lời hướng dẫn. |
| Discover | Một phát hiện lịch sử cụ thể: nguồn gốc bất ngờ, sự cùng tồn tại của nhiều thế hệ, câu chuyện hiện vật. | Mọi mục đều phải gây sốc hay có twist. |
| Connect | Liên hệ qua thời kỳ, nguồn cung, thiết chế hoặc người sử dụng khi nguồn cho phép. | Suy diễn nhân quả từ hình dáng hoặc gán một triết lý chung cho cả phía. |
| Explain directly | Nêu tên, nhóm, thời kỳ và vai trò lịch sử ngay khi người xem cần. | Lời vòng vo hoặc câu hỏi tu từ liên tục. |
| Move on | Kết thúc phát hiện khi đã đủ; chuyển sang cái mới bằng hình hoặc âm thanh có động cơ. | Tóm tắt và nhạc hiệu sau mọi mục. |

- **Knowledge Engine:** Bức tranh rõ ràng về nhóm trang bị đại diện, lịch sử xuất xứ, lực lượng, niên đại; phân biệt vật phẩm thiết kế ở đâu, được sản xuất khi nào và chứng cứ nào cho thấy có mặt trong cuộc chiến. Không suy ra tính phổ biến hoặc ưu thế từ một ảnh bảo tàng.
- **Entertainment Engine:** nhận diện → bất ngờ → khám phá → liên kết → cảm giác bộ sưu tập dần đầy lên. Mỗi cụm có một điểm thú vị nổi bật riêng, không bắt mọi hiện vật cùng một mẫu. Cho phép những câu kể ngắn, dí dỏm nhẹ về sự đa dạng lịch sử hoặc tình huống phi bạo lực; không gượng meme hoặc biến khí tài thành vật phẩm game.
- **Supported Payoff:** Khán giả có thể gọi tên các nhóm lớn và nhận ra kho hiện vật phản ánh nhiều thời kỳ, nguồn gốc và lực lượng. `I-01` chỉ giữ mức diễn giải có căn cứ; không khóa kết luận về bên nào vượt trội hay về nguyên nhân chiến thắng. Chuyển `H-01` (khác biệt số liệu cuối năm 1972) thành nhánh giải thích nguồn nếu thật sự cần, không biến thành cao trào/luận đề mới.
- **Dấu ấn:** Battlefield Bronze + ảnh thật có provenance + Field Guide + CED-01 trong phạm vi T8 đã duyệt. Khán giả xem một tập có cá tính riêng của Where They Stood, không phải video review sản phẩm quân sự hoặc bài giảng kỹ thuật.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-LOCKED` tại `HG-1`):**
  - **Tiêu đề chính thức:** **`The Weapons of the Vietnam War Explained`** (`Title A`, `40` ký tự — không dùng *"Every Weapon"*). Dự phòng A/B: `Title B` (`Every Major Weapon Type of the Vietnam War`, `42` ký tự).
  - **Thumbnail CHÍNH đã chọn (`Primary`):** **`Concept A — Arsenal Diversity`** (`VA-25 M14`, `VA-27 AK-47`, `VA-29 M79`, `VA-32 B40/B41` hoặc `VA-39 UH-1`, `VA-31 M72` cỡ tổng quan): `1` focal point lớn + `3–4` hình khối thuộc nhiều nhóm khí tài khác nhau (không chỉ bộ binh), rõ ở kích thước điện thoại, chạy ngay bằng ảnh thật sạch bản quyền đã kiểm ở `assets/MANIFEST.md`. Không biến thumbnail thành bảng thông số hay hình đe dọa.
  - **Phương án thử nghiệm A/B giữ lại (`Retained Alternatives`):** **`Concept C — Evolution`** (đối chiếu thời kỳ `1955–1975` kèm nhãn bảo tàng/phục dựng đúng chuẩn, không phụ thuộc bắt buộc vào `VA-44/45`) và **`Concept B — Two-Sided Comparison`** (`02_SOURCE_DOSSIER.md` §7.3) để test CTR nếu cần.
  - **Opening — The collection comes into focus:** ngay đầu hình cho thấy phạm vi đa dạng và ít nhất một chi tiết đáng quan tâm. Vào phát hiện đầu tiên sớm, không dành một đoạn mở dài để tuyên bố những gì sắp xem. Thử bản mở gọn khoảng `12–20` giây trước khi vào nội dung và bản dài hơn nếu câu chuyện thực sự cần; đây là cửa sổ thử, không timecode khóa. Không dựng một mặt bàn chứa vật phẩm khác kích thước như ảnh chụp chung; nếu là collage, thể hiện rõ đây là montage biên tập với tỷ lệ minh họa.
- **Nhịp & cầu nối:**
  - Xen kẽ nhịp nhanh khi nhận diện, nhịp vừa cho chuyện lịch sử, nhịp chậm khi có ảnh hoặc tài liệu cần quan sát. Không cộng mặc định SILENT SHOW 1.5–2.5s cho từng vật phẩm. Một hold có thể đồng thời là reaction của người xem, nhạc chuyển và thời gian đọc nhãn.
  - Re-hook bằng thay đổi phạm vi nhìn, nguồn gốc, thời kỳ, bối cảnh hoặc phát hiện cụ thể. Không lặp trang chapter title, câu hỏi và hiệu ứng lật giấy ở mọi ranh giới. Không dùng chuyển động để che thiếu nội dung.
  - Cầu nối các cụm: liên hệ nhóm cá nhân với các nhóm hỗ trợ; từ sự đa dạng sang câu chuyện xuất xứ; mở rộng sang thiết giáp, pháo và hàng không. Đây là trình tự editorial, không phải mô hình chiến thuật hay mô phỏng chiến trường. Mỗi liên hệ lịch sử phải có nguồn.
  - Standalone: giới thiệu đủ nhóm thiết giáp và hàng không để Title A không hụt lời hứa. EP-03/06 đi sâu đối tượng riêng; không khóa 40–60s hoặc cài teaser ở giữa mỗi chương. CTA sang tập khác ưu tiên cuối tập nếu tập đích đã tồn tại.
- **Kết:** collection reveal toàn bộ các nhóm đã khám phá, cùng trục thời gian gọn nếu đủ nguồn. Kết bằng một nhận xét có căn cứ hoặc khoảnh khắc hình ảnh đáng nhớ, không bắt narrator giảng bài học đạo đức. Nếu H-01 không cần cho câu chuyện chính, đưa chi tiết vào Episode Research Notes; nếu nhắc, xử lý ngay tại cụm Sky với định nghĩa/phạm vi nguồn, không đem số liệu chưa tương thích lên làm kết luận.
- **Selected Sources & End Screen:** CH-9/CH-12, `03_STYLE_GUIDE.md` §1.3. Chỉ liệt kê nguồn thực sự sử dụng, đủ thông tin định danh để truy lại, không chỉ tên tổ chức chung. Có nguồn Việt Nam và Mỹ/quốc tế theo nội dung thực tế; Research Notes chứa nguồn đầy đủ và giới hạn. Giữ thời gian đọc và vùng native end-screen, tham khảo 15–20s nếu phù hợp; không hứa tập kế tiếp chưa phát hành, không kéo dài CTA sáo rỗng.

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

**Kiến trúc làm việc (không phải beat sheet):** Sáu cụm của phương án C được giữ, nhưng thiết kế lại chức năng của mỗi cụm. Các ví dụ bên dưới là nguyên liệu từ Blueprint đầu vào; không phải sự kiện được xác minh mới. Tầng 4 chọn hero/support và thứ tự theo nguồn thực tế, không áp cùng thời lượng hoặc nhịp lời cho cả sáu chương.

| Chặng | Người xem học gì / phát hiện chính | Giá trị giải trí và lý do đi tiếp | Bằng chứng, cấp thông tin và giới hạn |
| :--- | :--- | :--- | :--- |
| **0 · Opening — The Collection** | Nhận ra sự đa dạng về hình dáng, nguồn gốc và thời kỳ của hiện vật. Chốt lời hứa tổng quan chứ không giới thiệu cuộc chiến từ đầu. | Montage có focal point, hình ảnh mở ra một câu chuyện cụ thể; không spoil toàn bộ các hiện vật thú vị. | `I-01`, `VA-25..28`, `VA-39..40` (kiểm niên đại và provenance). Thiết yếu. |
| **1 · The Infantry Arsenal** | Những biểu tượng quen thuộc và lịch sử trang bị qua các giai đoạn; các hiện vật như M14, M16, SKS, AK/Type 56 là điểm neo của đầu vào. Phản hồi về quá trình đưa trang bị mới vào sử dụng có thể là một câu chuyện ngắn nếu nguồn rõ. | Quen thuộc để khởi đầu dễ hiểu, thêm một chi tiết xuất xứ hoặc câu chuyện lịch sử bất ngờ. So sánh ngoại hình/niên đại, không đối chiếu thông số hiệu năng. | `F-01..04`, `F-06`, `VA-25..28`, `VA-01..05` *(tránh callouts `VA-42/43`; `VA-43` chỉ dùng văn bản đối chiếu)*. Thiết yếu; kiểm tên biến thể, phạm vi thử nghiệm, không suy diễn nguyên nhân kỹ thuật. |
| **2 · Beyond the Rifle** | Các nhóm trang bị bộ binh khác nhau và sự đa dạng của kho hiện vật. M79, RPD, M60 và hiện vật mìn là ứng viên nhận diện lịch sử; có thể bỏ hiện vật nếu không đem lại giá trị ngoài mô tả cơ chế. | Đổi nhịp bằng nhiều hình khối và kiểu hiện vật; không dồn vào thẻ kỹ thuật hay cách sử dụng. Nếu nguồn nói về hậu quả chiến tranh, nêu ngắn, có bối cảnh và không làm spectacle. | `F-07`, `F-08`, `F-11`, `VA-29..30`, `VA-36`, `VA-38`, `VA-09..11,13` *(ưu tiên `VA-36` hơn `VA-37` có bảng chữ)*. Thiết yếu cấp nhóm; loại chi tiết hướng dẫn, dấu chỉ cách sử dụng và tỷ lệ không rõ mẫu số. |
| **3 · Weapons of Necessity** | Một case về lịch sử quân giới và nguồn gốc của K-50M (liên hệ với di sản PPSh-41/Type 50 và MAT-49 nếu nguồn thực sự chứng minh). Đây là câu chuyện xuất xứ xuyên nhóm, không phải taxonomy chức năng. | Midpoint đổi từ giới thiệu nhiều hiện vật sang một micro-story về lịch sử sản xuất, con người và dấu ấn nhiều thời kỳ. Không trình diễn cải biến hoặc ghép cấu kiện. | `F-05`, `U-01/[G-3]`, `VA-08`, `VA-41` *(khung trang tổng quan, không zoom controls)*, `VA-07` *(`contain`)*, `SRC-582/583`, `VA-44` tùy chọn. Thiết yếu nếu nguồn và hình đủ; không đoán sản lượng, không mô tả quy trình. |
| **4 · Armor & Anti-Armor** | Giới thiệu đại diện thiết giáp và các nhóm trang bị liên quan trong lịch sử chiến tranh, phân biệt lực lượng và giai đoạn. | Đổi quy mô thị giác, từ hiện vật bảo tàng nhỏ sang phương tiện trong ảnh thật. Một câu chuyện về lịch sử trang bị hoặc chuyển giao nếu đủ nguồn. | `F-09`, `F-10`, `F-12`, `VA-31` *(cỡ tổng quan, cấm zoom tem hướng dẫn)*, `VA-32` *(thay `VA-33`)*, `VA-12, 14, 16` *(cắt viền trắng)*, `VA-17..18`. Thiết yếu cấp phạm vi, chi tiết từng mẫu là bổ trợ. Không phân tích cách đối đầu, yếu điểm hay cải tiến thực chiến. |
| **5 · The Heavy Arsenal** | Vai trò lịch sử của pháo và nguồn lực công nghiệp, công việc duy trì trang bị qua một ảnh tư liệu (VA-23 là ứng viên đầu vào), giới thiệu đại diện khi có nguồn. | Một khoảnh khắc thay đổi cách nhìn: ngoài hiện vật, còn có con người, cơ sở vật chất và sức nặng công nghiệp. Hình tư liệu đủ mạnh có thể tự đứng. | `F-13`, `F-14`, `U-01/[G-4]`, `VA-23`, `VA-24`, `VA-46` tùy chọn *(đã loại `VA-22` `HOLD` & `VA-34` nền hiện đại; `105mm` dùng ảnh sạch `NARA 111-CCV-635-CC56035` / `M102` ở Tầng 6 hoặc gộp gọn)*. Thiết yếu cấp nhóm; không làm sơ đồ vận hành, thông số bắn hay tái hiện quy trình bảo trì. |
| **6 · The War in the Sky** | Hàng không, trực thăng và phòng không ở cấp tổng quan lịch sử, từ ảnh bảo tàng và ảnh tư liệu được ghi rõ thời kỳ. | Mở rộng không gian, một cao điểm thị giác rồi trở lại toàn bộ bộ sưu tập. Tránh biến đoạn cuối thành tranh luận ai thắng hoặc đếm thành tích. | `F-15`, `H-01`, `I-01`, `VA-19..21`, `VA-39..40`. Thiết yếu cấp nhóm. H-01 chỉ dùng nếu phạm vi và định nghĩa các nguồn được giải thích; nếu không giữ trong Research Notes. |
| **7 · Collection payoff / Closure** | Nhìn lại các nhóm, thấy rõ sự đa dạng và mốc thời kỳ được xác minh. | Thỏa mãn lời hứa tổng quan, kết gọn, để lại sự tò mò cho video chuyên biệt. | Chỉ các claim đã được dùng và kiểm chứng ở chương trước; không thêm dữ kiện hay luận đề mới vào kết. |

- **Chronological thread:** mốc 1955–1964, 1965–1968, 1969–1973, 1973–1975 từ Editorial Direction là ứng viên phân kỳ, không mặc định áp cho mọi hiện vật. Layer 4 lập bảng nhóm × thời kỳ × lực lượng theo dossier, phân biệt năm thiết kế/sản xuất, năm triển khai được chứng minh và ngày chụp ảnh. Không dựng một đường timeline liên tục nếu nguồn chỉ xác nhận một mốc riêng lẻ.
- **Điều phối mật độ:** không ép danh mục 18 hiện vật thành 18 beat. Chọn một hoặc vài điểm nổi bật mỗi cụm, gom mục phụ thành collection strip khi đủ rõ. Chỉ dùng số liệu nếu thực sự cần cho phát hiện lịch sử và có phạm vi nguồn; không xây bảng thông số chiến đấu. Các mốc thời lượng thuộc Layer 4–6 sau bàn đọc.
- **Điểm cắt:** khi câu chuyện hiện vật không có phát hiện riêng, gộp hoặc bỏ. Khi một bức ảnh/hiện vật mở ra câu chuyện mạnh hơn, cho phép thêm thời lượng. Khi chronology không đủ, giữ niên đại từng vật thay vì bịa xu hướng. Khi không đủ phạm vi cho title, reverse-sync thay vì dùng teaser che lấp.

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Visual grammar:** kết hợp ảnh tư liệu nguyên gốc, hiện vật trưng bày, đồ họa biên tập và T8 trong phạm vi được duyệt. T1/T3/T4/T6 giữ theo taxonomy thật của ngách; không đổi loại nguồn khi chỉ tách nền hoặc thêm nhãn. Tách treatment (crop, noBG, restore, graphic) khỏi nguồn gốc của ảnh. `noBG` là thao tác trình bày, không phải loại bằng chứng.
- **Sáu hình thức trình bày:** giữ hệ mỹ thuật Battlefield Bronze, chữ rõ và ít nhãn, nhưng đa dạng chức năng. Không áp quota mỗi dạng hoặc dùng cả sáu dạng cho mỗi hiện vật.

| Mode | Chức năng đạo diễn | Điều kiện chất lượng |
| :--- | :--- | :--- |
| Hero Artifact Reveal | Hiện vật nguyên vẹn, ánh sáng/bố cục nhấn focal point. | Không giả tỷ lệ, không tái tạo cơ chế bên trong, ghi nguồn và loại hình. |
| Comparative Exhibition | Đối chiếu ngoài hình dáng, niên đại, xuất xứ có ý nghĩa. | Tỷ lệ nếu được xác minh; nếu không ghi rõ montage không cùng tỷ lệ. Không làm thước/bảng hiệu năng chiến đấu. |
| Archival Reality | Ảnh thật lớn, có thời gian/địa điểm khi biết, cho thấy con người và bối cảnh. | Crop không làm sai nội dung; không biến ảnh hậu chiến thành ảnh đương thời. |
| Historical Context | Chuyển từ hiện vật sang môi trường thời kỳ hoặc hồ sơ sự kiện bằng nguồn phù hợp. | Không dựng giả nhân chứng hoặc hành động; minh họa mới chỉ trong phạm vi Q-044/D-184 thực sự cho phép. |
| Evolution / Provenance | Timeline, mốc nguồn gốc, nhóm/lực lượng và sự thay đổi theo thời kỳ. | Không nối mốc không có chứng cứ, không bản đồ tuyến chi viện hay sơ đồ tác chiến. |
| Collection Reveal | Gom các vật đã khám phá thành một tổng quan dễ đọc. | Không gamify vũ khí; không phải checklist thu thập vật phẩm hay danh sách thiếu nhãn. |

- **Cinematic editing:** ưu tiên thay đổi điểm nhìn có động cơ, full-bleed ảnh thật, masking, match cut hình dáng, ánh sáng trên đồ họa hoặc lớp trưng bày và foreground occlusion nếu hợp cảnh. Không bịa camera chuyển động trong ảnh tư liệu, không giả parallax khi phá phối cảnh. Không skeletal animation. Không lạm dụng pan/zoom, chữ pop, lật giấy hoặc hiệu ứng glow; chuyển cảnh phải mang thông tin hay làm rõ quan hệ.
- **Typography & mobile:** chỉ một focal point mỗi trạng thái; tên nhóm/hiện vật, mốc thời kỳ, nhãn nguồn có phân cấp. `source-tag y=56` giữ chuẩn đầu vào nhưng kiểm crop, contrast và legibility thực tế. Tách chữ dịch/biên tập khỏi chữ gốc; không làm mờ nhãn nguồn hoặc dấu hiệu nhận diện có ý nghĩa chứng cứ. Tránh hộp tối PowerPoint lặp lại. Không dùng ảnh bảo tàng đã chỉnh làm "chứng cứ mới".
- **Map CH-12 / D-147:** nếu địa danh cần cho hiểu bối cảnh, dùng bản đồ tổng quan có nhãn địa điểm và niên đại, chuyển động định hướng nhẹ, tự hiểu khi mute. Tối đa ba vùng chính theo quy tắc nguồn. Không thêm mũi tên/bố trí hỏa lực hoặc tuyến di chuyển tác chiến chỉ để làm map động. Biên giới/quần đảo theo luật ngách sau khi đối chiếu nguồn, không tự phát minh dữ liệu địa lý. Bỏ map nếu chỉ làm tăng tải nhận thức.
- **T8 — chuẩn nhãn đã chốt theo `Q-044` (`SRC-585`) & `D-184`:** `VA-44/45/46` là đề xuất hình bên ngoài nguyên vẹn của hiện vật (không phục dựng cấu kiện, mặt cắt hay hoạt động thao tác). Khi đưa vào bản dựng Trụ cột `01` trên `Track EN`, **bắt buộc hiển thị cố định nhãn chữ gọn `"Technical reconstruction"` từ `0.0 s` đến hết cảnh** (không hộp xám lớn che hình, không fade mất ở đầu/cuối cảnh — tách biệt với `"Illustrative reconstruction"` của `D-189` và `"Minh họa tái hiện"` của `Channel-vi/`). Đặt ảnh nguồn thật (`VA-08`/`VA-41`, `VA-26`, `VA-23`) gần về trình bày với nhãn provenance riêng. Không dùng `T8` để chứng minh sự tồn tại hay độ phổ biến; không dùng `T8` ngoài phạm vi Trụ cột `01` của `D-215`.

**Visual Payoff & Coverage Matrix — kế thừa ID từ Blueprint đầu vào, không xác nhận quyền mới:**

| Phát hiện / nhóm | Hình và claim để đối chiếu | Sẵn sàng / quyền / nhãn | Phụ trách và phương án |
| :--- | :--- | :--- | :--- |
| 1. Infantry — đối chiếu lịch sử | `VA-25..28`, `VA-01..05` (`F-01..04, F-06`); tùy chọn `VA-45` *(tránh callouts `VA-42/43`)* | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-25..28` (`CC BY-SA 2.0/3.0/4.0` cần ghi công), `VA-01..05` (`PD-USGov`). `VA-42/43` tránh dùng callouts. `T8` chưa tạo file. | Dùng ảnh ngoài nguyên vẹn + mốc nguồn (`VA-25, 26, 27, 28`); nếu chưa có `VA-45`, dùng `VA-26` + `VA-02` hoặc chọn ảnh sạch khác. |
| 2. Beyond the Rifle — đa dạng hiện vật | `VA-29..30`, `VA-36..38`, `VA-09..11,13` (`F-07, F-08, F-11`) | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-29, 09..11, 13` (`PD`), `VA-38` (`CC0`), `VA-30/36` (`CC BY-SA`), `VA-37` (`CC BY 3.0`, cắt bảng tên nhỏ hoặc ưu tiên `VA-36`). | Trưng bày nguyên vẹn, không zoom chỉ dẫn sử dụng/cơ chế cài đặt. |
| 3. Necessity — câu chuyện xuất xứ | `VA-08`, `VA-41`, `VA-07` (`F-05`, `U-01/[G-3]`); tùy chọn `VA-44` | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-08` (`CC0`), `VA-41` (`PD-USGov`, khung trang tổng quan), `VA-07` (`PD`, `1066×323` `contain`). `VA-44` chưa tạo file. | Timeline xuất xứ và ảnh ngoài; **không** mô tả các bước cải biến, **không** zoom vào chú giải controls (`STOCK CATCH`/`SELECTOR`) trên `VA-41`. |
| 4. Armor — quy mô và thời kỳ | `VA-31..32`, `VA-12,14,16..18` (`F-09, F-10, F-12`) *(ưu tiên `VA-32` thay `VA-33`)* | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-31` (`CC0` — **cấm zoom vào tem hướng dẫn tiếng Phần Lan**, chỉ cỡ tổng quan), `VA-32` (`CC BY 2.0`), `VA-18` (`CC BY-SA 4.0`), `VA-12,14,16,17` (`PD`, `VA-16` cắt viền trắng). | Ảnh phương tiện, bảo tàng và bối cảnh, không callout điểm yếu/khả năng đối phó. |
| 5. Heavy Arsenal — con người và công nghiệp | `VA-23`, `VA-24` (`F-13, F-14`, `U-01/[G-4]`); tùy chọn `VA-46`; *(`VA-22` `HOLD` & `VA-34` `EXCLUDED`)* | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-24` (`CC BY 2.0`), `VA-23` (`PD-USGov` `1140×1092`). Loại `VA-22` (Gardiner/thấp) & `VA-34` (biển quảng cáo hiện đại). `VA-46` chưa tạo file. | Dùng `VA-23` ở mức bối cảnh lao động công nghiệp (không trình diễn bảo trì) + `VA-24` bảo tàng Hà Nội; Layer 6 bổ sung `105mm NARA 111-CCV-635-CC56035` / `M102` `PD-USGov` hoặc ghép gọn cùng `M107/M-46`. |
| 6. Sky — hàng không và phòng không | `VA-19..21`, `VA-39..40` (`F-15, H-01, I-01`) | **Đã kiểm [`../assets/MANIFEST.md`](../assets/MANIFEST.md):** `VA-39` (`CC0`), `VA-21` (`CC BY 2.0`), `VA-40` (`CC BY-SA 2.0`), `VA-19..20` (`PD-USGov`). Phân biệt rõ ảnh bảo tàng (`VA-21, 39, 40`) và ảnh thời chiến (`VA-19, 20`). | Full-bleed triển lãm/ảnh thật, mốc thời kỳ; `H-01` chỉ dùng khi giải thích đúng định nghĩa/phạm vi công bố mỗi phía. |

**Điều kiện quyền và provenance (đã lập manifest gốc):** Toàn bộ `42` tệp (`VA-01..43`, bỏ `VA-35`) đã được đối chiếu `URL / tác giả / ngày / giấy phép / điều kiện` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md). Khi đưa vào bản dựng, không gộp mọi ảnh thành `PD`: mọi ảnh `CC BY` (`VA-21, 24, 32, 37`) và `CC BY-SA` (`VA-18, 25..28, 30, 33, 36, 40`) bắt buộc ghi công tác giả + giấy phép trong `Selected Sources`/mô tả; tách riêng `noBG` là thao tác trình bày, không làm đổi lớp nguồn gốc `T6`/`T1`.

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **VOICE_PERSONA (đồng bộ 01 v1.2):** như người bạn am hiểu lịch sử đang khám phá một triển lãm cùng người xem. Tò mò thật, sắc gọn, nói tự nhiên, đôi lúc dí dỏm nhẹ; điềm tĩnh khi nói về hậu quả chiến tranh. Không giọng giảng bài, không đọc danh mục, không rao bán, không gồng giọng trailer. Tôn trọng cả khán giả mới và người có kiến thức. Không bắt đầu mọi mục bằng "Look at this", "Did you know", "Here's something interesting". Lời nói phải mang thông tin mà hình không tự truyền được; đôi lúc để hình kể.
- **Narration rhythm:** thay đổi độ dài câu, stress và khoảng nghỉ theo phát hiện. Tên riêng/mã hiệu chỉ khi có ích, giải thích vai trò trước thuật ngữ. Bàn đọc một đoạn observation và một đoạn direct explanation để kiểm sự tự nhiên. Không thay cấu hình voice đã được duyệt nếu chưa có lý do/Owner approval. Không ép tốc độ đọc đồng nhất hay thêm hold sau mọi câu.
- **BGM (`CH-11`, `D-100`, `D-138`):** một motif khám phá chủ đạo với biến thể về phối khí, không sáu bài nhạc rời hoặc một loop chạy suốt. Mốc đầu vào `-14.0 LUFS ±1.0` và nhạc dưới giọng `-12 đến -26 dB` cần kiểm đúng quy chuẩn hiện hành khi mix; không xem thông số là musical direction, không cố giữ ducking khi không có thoại. Nhạc có thể nổi ở montage phi thoại và lùi khi đọc nguồn. Chọn track thực tế ở Layer 6, kiểm quyền nhạc.

| Chặng | Musical function | Sound design / nhịp |
| :--- | :--- | :--- |
| Opening | Motif tò mò, nhịp gọn, có pickup dẫn vào hiện vật đầu. | Hơi không gian, tiếng giấy/vật liệu tối giản; không logo dài. |
| Infantry / Beyond | Nhịp khám phá nhẹ và biến thể; tránh mỗi vật một stinger. | Đối chiếu hình có nhịp dựng; cho lời nói rõ; không âm thao tác vũ khí. |
| Necessity | Đổi màu nhạc/nhịp để nhấn micro-story lịch sử, có thể dùng nhạc ít hơn. | Khoảng lặng vừa đủ cho ảnh/tài liệu, không tạo cảm giác trình diễn chế tạo. |
| Armor / Heavy | Mở rộng texture nhạc và không gian, không nhạc hùng tráng ca ngợi hỏa lực. | Âm chất liệu/ambience có nguồn và chức năng; không mô phỏng bắn, tác chiến hay bảo trì. |
| Sky / Collection | Mở phối khí rồi trở lại motif mở đầu; kết câu nhạc trọn vẹn. | Không biến thống kê thành cao trào. Nhạc cho người xem thưởng thức tổng quan và chuyển End Screen. |

- **Designed sound:** giấy, không gian triển lãm, môi trường phi bạo lực, âm chuyển nhẹ; phân biệt âm thanh thiết kế với thu âm lịch sử. Không gán tiếng động giả cho ảnh gốc như thể được thu tại sự kiện. Không lặp tiếng kim loại, whoosh, nhạc hiệu hoặc hiệu ứng chiến đấu để giả năng lượng.
- **Silence Map (`AX-4`, `AX-5`):** là cơ hội quan sát, không quota ba điểm hoặc khoảng dừng cố định. Thử một nhịp yên cho ảnh có câu chuyện nguồn gốc (cụm 3), một nhịp để nhìn ảnh tư liệu quy mô lớn (cụm 5) và một nhịp ở collection payoff. Dùng room tone/nhạc nhẹ khi thích hợp. Không hold trên chữ hướng dẫn hoặc bộ phận vũ khí; không dành khoảng lặng để biến số liệu tranh luận thành cao trào cảm xúc. Dùng J/L-cut ambience và musical phrase khi chuyển cụm; không để hai câu narrator chồng nhau.
- **Acceptance khi dựng:** nghe audio-only để kiểm giọng có tự nhiên và musical arc có rõ; xem mute để kiểm hình/nhãn; xem audiovisual 1× để kiểm thông tin, điểm rơi reveal, đoạn lặp và độ mệt. Không giảm chất lượng vì tận dụng asset hoặc track có sẵn.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **[ED-PRIN-01..06], SF-n:** con người và bối cảnh có thật làm cho hiện vật bớt vô danh. Dùng hồ sơ thử nghiệm, lời chứng, lịch sử sản xuất, ảnh người và môi trường theo F/I/H/U đã xác minh. Không gán ý định, cảm xúc hay câu nói cho người thật nếu nguồn không có; không biến nguồn về thiết kế thành chứng cứ triển khai, độ phổ biến hoặc hiệu quả. Không dựng một đối lập Việt–Mỹ đơn giản. Đối chiếu lực lượng riêng, thời kỳ riêng khi quan trọng.
- **Level Freezing:** H-01 là giả thuyết/điểm cần giải thích theo dossier, U-01 và [G-1..4] chưa giải quyết; không hợp thức hóa bằng từ mơ hồ. Nếu so sánh số liệu, kiểm định nghĩa, phạm vi, thời gian và cách đếm của từng nguồn, nói rõ nếu không thể đối chiếu. Không chọn một con số vì tiện kể. Không dùng nguồn có trạng thái chưa đọc như fact; trả vấn đề về Layer 2 khi claim sai mức chắc chắn. `F-01..15`, `I-01`, `H-01` giữ nguyên ID, không tự sửa nội dung fact ledger.
- **Audience Contract:** Track EN International-EN, NO PRIOR MODEL; Function-First ở mức tên nhóm/vai trò lịch sử. Không cần biết trước ký hiệu, đơn vị, thuật ngữ quân sự. Hạn chế dày tên riêng và số liệu. Nhãn nguồn/niên đại rõ hơn số lượng thông tin. Địa danh dùng khi cần cho hiểu bối cảnh; giữ Toponym Budget <=3 vùng chính theo đầu vào.
- **Prototype (trong quy trình Layer 3–6, không gate mới):**
  1. Thử opening và đoạn đầu vào hiện vật, so bản mở gọn với bản dài hơn nếu cần; đánh giá người mới hiểu title và nhận được phát hiện đầu tiên nhanh hay không.
  2. Một micro-story nguồn gốc (cụm 3 nếu đủ nguồn), một đoạn direct explanation và một đoạn collection/ảnh tư liệu; tối thiểu 2–3 dạng màn hình khác nhau. Không dùng bản vẽ kỹ thuật hoặc cảnh thao tác làm trọng tâm demo.
  3. Thử đối chiếu T1/T6 và T8 đã được phép, kiểm nhận diện, màu, label, crop, quyền; nếu T8 chưa đạt, thử nguồn thật khác. Chưa cần gen hàng loạt trước test look.
  4. Bàn đọc hai cách diễn trên cùng nội dung đã xác minh; nghe nhạc và Foley thật, xem ở 1× và mobile-fit. Hỏi: người xem nhớ gì, có muốn biết hiện vật kế tiếp không, có đoạn nào chỉ lặp tên/thẻ, có nhầm hình minh họa với chứng cứ không?
- **Storytelling fuel cho Layer 4:** lập shortlist discovery cards nội bộ gồm ART/VA/F-I, phát hiện lịch sử, điều nhìn thấy, điều phải giải thích, giới hạn claim, mode thị giác, vai trò KEEP/SUPPORT/DROP/DEFER và cầu nối. Không đưa tất cả cột vào narration. Cấp thông tin thiết yếu theo lời hứa nhóm, không theo quota 18 vật. Bản Blueprint này không khóa shot list, prompt, track, thoại hoàn chỉnh hoặc timecode từng shot.

---

## 4. QG-3 & 🔴 HG-1

**Đánh giá cổng `QG-3` (sau khi hoàn tất đối chiếu `02_SOURCE_DOSSIER.md` + `42` tệp [`../assets/MANIFEST.md`](../assets/MANIFEST.md) + `SRC-585`/`D-138` + đồng bộ [`../short/03_DIRECTOR_BLUEPRINT.md`](../short/03_DIRECTOR_BLUEPRINT.md)):**

| Mã | Kết quả và bằng chứng tại Blueprint `v1.2` |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Giữ định vị `D-215`, `AXIS-MIL/AXIS-HUM` và ngoại lệ `HUM-SCHEMA`; *Observation-led Discovery* & `Central Question` đồng bộ `100%` với `01 v1.2`, không ép nhân vật hay luận đề. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Đã kiểm `SRC-585` / `Q-044` đóng và `00_PROJECT_CONSTITUTION.md` `[RED-04]`: tách rạch ròi `Track EN` (`T1/T3/T4/T6`), `T8` `"Technical reconstruction"` cho riêng Trụ cột 01 `D-215`, `Toponym Budget <= 3` và `Function-First Terminology`. |
| `[QG3-CRIT-3]` | **🟢 PASS** — `Title A` (`40` ký tự), `Thumbnail Concept A` (`T4/T6` sạch bản quyền) hoặc `Concept C`, và cửa mở nhanh `12–20 s` nối thẳng lời hứa tổng quan đa nhóm khí tài; kiểm tra mobile-fit tiếp tục tại prototype Layer 6. |
| `[QG3-CRIT-4]` | **🟢 PASS** — Đã đối chiếu `3` dàn ý cạnh tranh trong `02 v2.0` §6 (`C` được chọn qua `SRC-585`), bảng `ART-01..18` kèm quy tắc `KEEP/SUPPORT/DROP/DEFER`, giữ nguyên bất định `H-01` & `U-01/[G-1..4]`. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Đã kiểm kê từng tệp trong [`../assets/MANIFEST.md`](../assets/MANIFEST.md) (`42` tệp: `31 READY`, `6 CONDITIONAL`, `5 EXCLUDED/AVOID` gồm `VA-06`, `VA-22`, `VA-34`, `VA-42`, `VA-43`), rõ ràng điều kiện ghi công `CC BY`/`CC BY-SA`, không dùng chú giải cấu tạo/tem hướng dẫn (`VA-31`, `VA-41`), và khóa phương án không chặn cho `VA-44..46`. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Đã đối chiếu `CH-11`, `D-100`, `D-138` (`bed_below_db` `[12, 26]`), persona *Curious/Observant*, musical arc, designed sound và `Silence Map` phi quota; kiểm nghe & mix thực tế ở Layer 5–8. |
| `[QG3-CRIT-7]` | **🟢 PASS** — Tuân thủ `[RULE-03-SEPARATION]`: không kịch bản hoàn chỉnh, không bảng beat Layer 4, không shot list/timecode Layer 6 và `100%` phi thao tác. |
| `[QG3-CRIT-8]` | **🟢 PASS — Đã duyệt tại `HG-1` (`2026-12-12`, [`SRC-586`](../../../Sources.md))**: Owner chấp thuận định hướng `v1.2`, khóa 4 điểm hiệu chỉnh trước `HG-1` (`v1.3`), đồng bộ bản ngắn `short/03 v1.2` và cho phép tiến hành Tầng 4 (`04_STORY_ARCHITECTURE.md`). |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-12` — `OWNER REVIEW — Director Blueprint v1.2` ([`SRC-586`](../../../Sources.md)): chấp thuận định hướng sáng tạo và mở khóa `HG-1` vào Layer 4 ngay sau khi hoàn tất đồng bộ tài sản loại/có điều kiện, chuẩn hóa câu chữ `Q-044`, chốt 1 thumbnail chính + giữ phương án thử nghiệm A/B, và xác nhận `short/03` + các điều kiện thượng nguồn `QG-1`/`QG-2`.
- **Hướng được duyệt, phiên bản và điều kiện:** `long/03_DIRECTOR_BLUEPRINT.md` **`v1.3`** (`Title A`, **Thumbnail Chính: `Concept A — Arsenal Diversity`** + giữ **`Concept C / B`** để thử nghiệm A/B, Phương án C `6` cụm *Observation-led Discovery & Illustrated Curiosity*, `T8` nhãn cố định `"Technical reconstruction"`, danh mục `ART` dùng linh hoạt `KEEP/SUPPORT/DROP/DEFER` không ép quota `18` mục, không `skeletal animation`, phi thao tác `100%`, không giảm chất lượng vì chi phí/tái sử dụng) và [`../short/03_DIRECTOR_BLUEPRINT.md`](../short/03_DIRECTOR_BLUEPRINT.md) **`v1.2`**.
- **Packaging và `REVALIDATION_SCOPE`:** **`PACKAGING-LOCKED`** (`Title A`: *The Weapons of the Vietnam War Explained* + Primary Thumbnail `Concept A`). Nếu Layer 4–6 đổi tiêu đề, thêm trụ cột/ngôn ngữ khác hoặc thu hẹp phạm vi khiến không đáp ứng lời hứa `Title A`, thực hiện `reverse-sync` trong phạm vi bị ảnh hưởng mà không mở lại toàn bộ định hướng đã duyệt.

---

## 5. Revision log & lưu ý tích hợp

- **v1.3 (2026-12-12 — `HG-1 LOCKED`):** Hoàn tất `4` hiệu chỉnh trước khóa của Owner (`SRC-586`): đồng bộ loại bỏ `VA-06/22/34` & quy tắc `VA-31/33/37/41/42/43` tại Module 3, chuẩn hóa câu chữ dứt khoát `"Technical reconstruction"` cho `Q-044`/`D-184`, khóa **Thumbnail Chính = `Concept A`** + giữ **`Concept C/B`** cho test, xác nhận đóng các điều kiện `QG-1/QG-2` và khóa `HG-1` chuyển sang Layer 4.
- **v1.1 (2026-12-12):** Bản hiệu chỉnh của Owner: đồng bộ `Central Question` và `Narrator Persona` với `01 v1.2`; giữ Phương án C làm cấu trúc làm việc; bỏ công thức quan sát lặp, quota `18` vật, ép thời lượng nhóm và trọng tâm thông số/cấu kiện; làm rõ `chronology`, `visual grammar` 6 dạng, opening nhanh, musical arc và `collection payoff`.
