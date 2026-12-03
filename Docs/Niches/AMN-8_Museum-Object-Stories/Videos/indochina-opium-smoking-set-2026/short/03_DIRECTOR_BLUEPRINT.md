# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Định dạng:** Bản ngắn 9:16
- **Hồ sơ Đạo diễn Khóa theo Định dạng (`ACTIVE_DIRECTING_PROFILE`):** **`Profile A: Short 9:16`** *(3 chặng nén · đổi trạng thái hình `1.5–3.5 s` đầu / `3–5 s` thân bài · tối đa `1` khoảng lặng `0.8–1.5 s` ở cú lật cuối)*
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../rules/01_EDITORIAL_RULES.md), [Quy chuẩn bằng chứng](../../../rules/02_EVIDENCE_RULES.md), [Quy chuẩn thị giác & âm thanh](../../../rules/03_STYLE_GUIDE.md), [`Channel/Editorial-and-Trust.md`](../../../Channel/Editorial-and-Trust.md).
- **Cổng chất lượng:** `QG-3` — 🔴 **HUMAN GATE 1 (Owner Review)**
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn, Tính khả thi Tư liệu & Điểm mới (Director Statement & Feasibility)

<!-- REQUIRED: VISION, CREATIVE_FEASIBILITY, NOVELTY -->
- **Tầm nhìn trải nghiệm người xem:** Áp dụng ngoại lệ giọng kể riêng cho tập TikTok VN này theo chỉ đạo Owner ([`VD-03`](../DECISIONS.md)): thay vì giọng trưng bày ấm áp mặc định (`CH-8`), người kể giữ thái độ **tỉnh táo, sắc lạnh, có chút ngạo nghễ của người nắm hồ sơ thật, biết mỉa mai và khiêu khích thẳng vào những nghịch lý lịch sử người ta thường nói né** — đặt người xem đối diện ngay với sự đánh lừa thị giác của bộ khay sứ – bạc, rồi bóc từng lớp chứng cứ để lộ sự trớ trêu lạnh lẽo: cùng một món hàng bị cấm tại chính quốc Pháp lại trở thành trụ cột thu ngân sách hợp pháp ở Đông Dương. Giữ văn phong trần, gãy gọn, tạo dư âm **ám ảnh** bằng sự thật và hình ảnh thật chứ **không cố gọt mọi câu thành danh ngôn**; vẫn tuân thủ tuyệt đối chuẩn không thêm dữ kiện ngoài nguồn (`CH-16`, [D-102](../../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md)).
- **Bám sát tư liệu thật & Yêu cầu kỹ thuật (`[RULE-03-CREATIVE-FEASIBILITY]`):**
  - *Tư liệu nền (`T1–T6` từ `02_SOURCE_DOSSIER.md`):* Toàn bộ trường đoạn neo vào `5` tư liệu sạch hoàn toàn gồm `VA-01` (`2560×1707 px`), `VA-02` (`2560×1707 px`), `VA-03` (`1280×1726 px`), `VA-05` (`1280×1726 px`) và gói đồ họa dữ liệu/bản đồ/thẻ hồ sơ `VA-06` (`T4`). **Tuân thủ tuyệt đối rào chắn TikTok (`Out-of-Scope` §5 `01_EDITORIAL_DIRECTION.md`):** loại hoàn toàn `VA-04` (chứa người cầm tẩu), chỉ sử dụng khung hình cận vật thể và không gian sập gỗ không có người ở `VA-03`, `VA-05`.
  - *Yêu cầu kỹ thuật mới (`[TECH-REQUEST]`):* `Không — Dùng năng lực dựng hiện có của vidkit` (chú ý ở Tầng 6 kiểm chặt vùng an toàn `9:16` và chú thích phân biệt ảnh bảo tàng `T1` với ảnh màu `1914–1917` `T2`).
- **Điểm khác biệt so với 2 video gần nhất của kênh (`[RULE-03-NOVELTY]`):**
  1. Khác với `queen-trinh-thi-ngoc-truc-2026` (điêu khắc gỗ sơn son thếp vàng thế kỷ 17 giải mã thân phận một Hoàng hậu cụ thể kèm chuông đồng `SFX-08_bowl`) và `tlingit-warrior-dagger-2026` (vũ khí bản địa Bắc Mỹ trên bảng màu xám thép – vỏ bào ngư nhấn mạnh khoảng trống danh tính), tập này xử lý **hiện vật cận đại Việt Nam thế kỷ 20 gắn với chuỗi cung ứng công nghiệp và cơ chế tài chính thuộc địa**, **lần đầu ghép song song hiện vật trong tủ kính với ảnh màu thực địa `1914–1917` (`VA-03`, `VA-05`)** để chứng minh món đồ từng hiện diện công khai bên ấm trà.
  2. Lớp âm thanh và giọng đọc chuyển hẳn sang nền nhạc mộc trầm lạnh (bỏ chuông đồng thiền và âm kim loại vũ khí), đi cùng **ngoại lệ giọng kể sắc lạnh – châm biếm – không danh ngôn (`VD-03`)** thay cho giọng trưng bày ấm áp mặc định ở hai tập trước.
- **Ranh giới bất biến (`[RULE-03-SEPARATION]`):** Không viết câu thoại lời dẫn, câu trích dẫn hoàn chỉnh hay bảng chia shot chi tiết ở tầng này.

---

## 2. Đan cài Hai Trục Nội dung & Điểm tựa Con người (`RULE-03-DUAL-AXIS` & `RULE-03-HUMAN-SCHEMA`)

<!-- REQUIRED: MACRO_AXIS, MICRO_AXIS, HUMAN_ANCHOR -->
| Trục nội dung (theo `00_PROJECT_CONSTITUTION.md` của ngách) | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm (dẫn mã `F/I/H/U`) |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`Macro Axis` — Hệ thống tài chính & pháp lý thuộc địa)** | Phải luôn neo vào vật chứng hữu hình và hệ quả con người cụ thể | Cơ chế độc quyền nhà nước (*Régie générale de l'opium*, `1898`) thu mua nguyên liệu từ Ấn Độ/Vân Nam, nấu tập trung ở Nhà máy thuốc phiện Sài Gòn và đóng góp `~20%–25%` (đỉnh `>30%`) Ngân sách Chung Đông Dương dù chính quốc Pháp cấm theo *Loi du 12 juillet 1916* (`F-04`..`F-07`, `I-01`). |
| **Trục Vi mô (`Micro Axis` — Bộ hiện vật `LSb.38536` / `372 CR Bis`)** | Phải phản chiếu được cơ chế tài chính – chính trị đứng sau nó | Giải phẫu trực tiếp khay chạm hoa, đôi chén sứ trắng, hộp tròn, tiêm nạo, ống trúc bịt ngà và chụp đèn thủy tinh tại Bảo tàng Lịch sử Quốc gia (`F-01`, `F-02`), đối chiếu với bộ bàn đèn đang thắp cạnh ấm trà ở Hà Nội `1914–1917` (`F-03`, `U-01`). |

### Hồ sơ Con người (`Collective Human Anchor` cho hiện vật khuyết danh / `U-01`)
<!-- SCHEMA: CHARACTER_OR_COLLECTIVE_ANCHOR -->
- **Chế độ áp dụng:** `Điểm tựa tập thể xác thực (Collective Human Anchor)` — vì hồ sơ bảo tàng không ghi tên chủ nhân cá nhân trước khi hiện vật `LSb.38536` nhập kho (`U-01`), cấm suy diễn tiểu sử hay tâm lý cá nhân vô danh (`[RED-03]`).
1. **Bối cảnh & Vai trò (Context / Role):** Tầng lớp cư dân đô thị trung lưu và khá giả tại Hà Nội đầu thế kỷ 20, xuất hiện trong bối cảnh sinh hoạt được nhiếp ảnh gia Léon Busy ghi lại bằng ảnh màu giai đoạn `1914–1917` (`F-03`).
2. **Biến cố / Trải nghiệm thực tế (Lived Event):** Trong khi triều Nguyễn trước đó từng nghiêm cấm thuốc phiện (`F-04`), bộ máy cai trị Đông Dương hợp pháp hóa mạng lưới chế biến và bán lẻ qua các tiệm có môn bài từ sau `1898` (`F-05`), khiến bộ bàn đèn trở thành vật dụng bày công khai cạnh ấm trà trong không gian tiếp khách (`F-03`).
3. **Lựa chọn & Hành động (Decision / Action):** Việc đặt mua và sử dụng diễn ra ngay trong vòng kiểm soát thuế – tem độc quyền của chính quyền thuộc địa, biến nhu cầu tiêu thụ của cư dân bản xứ thành nguồn thu trực tiếp cho ngân sách công (`F-05`, `F-06`, `I-01`).
4. **Cái giá & Hệ quả (Cost / Consequence):** Về tài chính, nguồn thu thuốc phiện gánh `~20%–25%` (có lúc vượt `>30%`) Ngân sách Chung Đông Dương (`F-06`); về xã hội, tác hại gây suy nhược cộng đồng bị lên án trực diện trong văn bản lịch sử năm `1945` (`I-02`, `H-01`).
5. **Tiếng nói trực tiếp (Direct Verified Voice):** Trích dẫn sơ cấp `SF-04` từ *Tuyên ngôn Độc lập* `02/09/1945` (`I-02`) và nhãn trưng bày bảo tàng `SF-03` (`F-01`, `H-01`); không hư cấu lời kể cá nhân của chủ nhân ẩn danh (`U-01`).

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: CENTRAL_IDEA, DRAMATIC_QUESTION, COGNITIVE_EPIPHANY, MODULE1_ALTERNATIVES -->
| Phương án | Ý niệm trung tâm & Câu hỏi kịch tính | Điểm bùng nổ nhận thức (Cognitive Epiphany + mã `F/I`) | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A** | **Ngộ nhận "bộ đồ trà" → Độc quyền ngân sách (*Tea-Set Illusion → Fiscal Monopoly*):** Mở bằng vẻ thanh nhã đánh lừa thị giác của khay bạc và chén sứ; hỏi vì sao thứ bị cấm ở nước Pháp lại trở thành nguồn thu nuôi bộ máy cai trị ngay trên chiếc bàn tiếp khách ở Việt Nam. | Khi đối chiếu lệnh cấm tại chính quốc Pháp ngày `12/07/1916` (`F-07`) với tỷ trọng `~20%–25%` (đỉnh `>30%`) Ngân sách Chung Đông Dương (`F-06`) và chuỗi nhập – nấu Sài Gòn (`F-05`): bộ đồ mỹ nghệ chính là đầu cuối của một cỗ máy thu thuế hợp pháp. | Đòi hỏi nén khéo 3 nhịp chuyển từ vật chứng sang thể chế trong `~100 s`; bù lại bám chặt *Object-First* (`CH-6`) và né hoàn toàn bẫy giảng đạo đức. | 🟢 **Khuyến nghị** |
| **Phương án 1B** | **Đối đầu hai chính sách (*Minh Mạng cấm vs. Toàn quyền bán*):** Đặt sắc lệnh nghiêm cấm thời Nguyễn (`F-04`) đối diện với hệ thống *Régie* của Paul Doumer (`F-05`). | Sự đảo ngược hoàn toàn vị thế pháp lý của cùng một chất liệu qua hai thời kỳ lịch sử. | Đẩy câu chuyện về hướng so sánh thể chế chính trị ngay từ đầu, làm loãng sức hút thị giác của bộ hiện vật `LSb.38536` trên TikTok. | ⚪ Dự phòng |

### Module 2: Chuyển hóa Khán giả, Cầu nối Đóng gói & Đường cong Nhịp điệu (`Packaging Bridge & Pacing Arc`)
<!-- REQUIRED: PACKAGING_BRIDGE, AUDIENCE_TRANSFORMATION, ARC_MAPPING, CTA_PLAN -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge`, `[RULE-03-OPENING-HOOK]`):**
  - *Đóng gói đã chọn từ Tầng 1:* Tiêu đề A `Bộ đồ tưởng để pha trà này từng nuôi 1/4 ngân sách` *(đã khóa phạm vi Ngân sách Chung Đông Dương tại `QG-2`)* và Tiêu đề B `Đồ khảm ngà, chén sứ trắng nhưng không để pha trà` (`49` ký tự).
  - *Cách xác nhận ngay ở `0–3 s` đầu:* Cận cảnh đôi chén sứ trắng và khay chạm hoa trên `VA-01` (khớp ngay hình dung "bộ đồ trà" ở tiêu đề) rồi kéo lộ ống trúc bịt ngà và ngọn đèn thủy tinh; **không** đọc mã `LSb.38536` hay tên bảo tàng trong `0–15 s` đầu, lùi định danh nhanh hiện vật về `5–10 s`.
- **Sự chuyển hóa của người xem (Before → After):**
  - *Trước khi xem (`Default Viewer Belief`):* Tưởng bộ đồ trà cổ đẹp mắt, hoặc mặc định thuốc phiện thời xưa chỉ là tệ nạn buôn lậu tự phát của cá nhân.
  - *Sau khi xem (`Takeaway Insight`):* Thấy rõ cách một chính quyền biến mặt hàng bị cấm ở quê nhà thành độc quyền công nghiệp thu ngân sách tại thuộc địa, biến vật dụng mỹ nghệ trong tủ kính thành chứng tích tài chính.
- **Đường cong Nhịp điệu theo `Profile A — Short 9:16` (3 chặng nén, mục tiêu `~95–110 s`):**
  1. `Chặng 1 (0–15 s)`: `0–3 s` Ngắt mẫu thị giác "đồ trà cổ" (`VA-01`, `SF-01`) → `5–10 s` Định danh nhanh đây là bộ bàn đèn thời Pháp thuộc tại bảo tàng (`F-01`, `F-02`) → `10–15 s` Lock-in đặt câu hỏi vì sao thứ này lại từng được bán công khai để thu thuế.
  2. `Chặng 2 (15 s – ~80%)`: Chứng minh hiện diện công khai qua ảnh màu Hà Nội `1914–1917` đặt đèn cạnh ấm trà (`VA-03`, `VA-05`, `F-03`, `SF-02`) → vén chuỗi nhập Ấn Độ/Vân Nam và nấu ở Nhà máy Sài Gòn (`F-05`) → **Mid-Shift Re-hook (`45–60%`)**: lật nghịch lý Luật ngày `12/07/1916` cấm ở chính quốc Pháp nhưng bỏ ngỏ ở Đông Dương (`F-07`, `I-01`).
  3. `Chặng 3 (~80% – 100%)`: **Late Climax + `1` khoảng lặng duy nhất (`1.0 s`)** ngay tại điểm rơi số liệu `~20%–25%` (đỉnh `>30%`) Ngân sách Chung Đông Dương (`F-06`) và đối chứng `1945` (`I-02`, `SF-04`) → chốt Insight và thoát gọn trong `<= 8–14 s` gồm câu hỏi kết neo vật lý + thẻ `end-card` im lặng (`3–4 s`, `D-156`).
- **Cầu nối Series & Hành động sau câu chuyện (`CTA Plan`, `[QG3-CRIT-7]`):**
  - *Series Bridge:* `N/A — Standalone`.
  - *Post-Story Action:* Đặt ở `~88–96%` trước thẻ kết `end-card` im lặng (`D-156`): **1 câu hỏi gợi xem lại chi tiết** neo thẳng vào khay hiện vật (kiểu *Rewatch Detail Pointer* theo `packaging-and-hooks.md` §3 — hỏi xem chi tiết nào trên khay dễ khiến người xem lướt qua tưởng nhầm là đồ trà nhất, **không** dùng mẫu khảo sát hai vế đối xứng và **không** phán xét đạo đức cá nhân), đi kèm dòng mời theo dõi ngắn gọn bằng chữ trên thẻ `end-card` (`D-066`) và bình luận ghim tóm nguồn sạch không mã nội bộ.

### Module 3: Kiến trúc Phơi bày Thông tin & Bảng Mốc Giữ chân (`Open Loops & Retention Checkpoints`)
<!-- REQUIRED: PLANTING_INFO, DELAYED_REVEAL, RETENTION_CHECKPOINT_TABLE, MODULE3_ALTERNATIVES -->
| Phương án Phơi bày | Trình tự Gieo thông tin (`Plants`) → Trì hoãn (`Delayed Reveal`) → Cú lật (`Twist`) | Đánh đổi giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án 3A** | **Gieo vật lý (chén sứ/khay bạc) → Chứng cứ thực địa (`1914–1917`) → Bẻ góc pháp lý (`1916`) → Nổ con số ngân sách (`~80%`)**: giữ con số tỷ trọng ngân sách tới cuối Chặng 2–3 mới thả toàn bộ quy mô. | Giữ được lực hút liên tục tới `85%` thời lượng mà không bị hụt hơi sau giây 30; buộc Chặng 1 phải đặt câu hỏi đủ mạnh để người xem chờ lời giải. | 🟢 **Khuyến nghị** |
| **Phương án 3B** | **Mở thẳng con số `1/4 ngân sách` ở giây 10**, sau đó giải thích quy trình sản xuất và luật `1916`. | Thẳng thắn theo tiêu đề nhưng dễ làm khán giả thỏa mãn tò mò sớm ở giây 25 và vuốt bỏ ở nửa sau. | ⚪ Dự phòng |

#### Bảng Mốc Giữ chân Bắt buộc (`Retention Checkpoint Table` — `Profile A: Short 9:16`)
| Mốc thời gian / Điểm chết Retention | Cơ chế Giữ chân | Dữ kiện & Tư liệu neo (`F/I/H/U`, `VA-nn`, `SF-nn`) | Câu hỏi mở giữ người xem đi tiếp (không phải lời thoại) |
| :--- | :--- | :---: | :--- |
| **Mốc 1: `0–3 s` (Visual Interrupt)** | Ngắt mẫu thị giác: từ đôi chén sứ trắng/khay chạm hoa quen mắt kéo lộ ống tẩu bịt ngà và đèn thủy tinh | `F-02`, `VA-01`, `SF-01` | Thứ nhìn như bộ đồ trà cổ này thực chất là dụng cụ gì? |
| **Mốc 2: `10–15 s` (Lock-in sau định danh)** | Khóa xung đột ngay khi lộ đó là bàn đèn thời thuộc địa: không phải món lén lút mà được hợp pháp hóa | `F-01`, `F-03`, `VA-02`, `VA-03` | Vì sao một món gây nghiện từng bị triều Nguyễn cấm (`F-04`) lại nằm công khai cạnh ấm trà nhà dân? |
| **Mốc 3: `45–60%` (`Mid-Shift Re-hook`)** | Bẻ góc nhận thức giữa bài: từ dây chuyền nhập–nấu tại Sài Gòn (`F-05`) sang luật cấm ngay tại chính quốc Pháp `1916` | `F-05`, `F-07`, `I-01`, `VA-05`, `VA-06` | Nếu chính nước Pháp đã ra luật cấm ở quê nhà năm `1916`, tại sao Đông Dương vẫn mở cửa bán công khai? |
| **Mốc 4: `~80–100%` (`Late Climax` & Exit)** | Thả con số tỷ trọng ngân sách (`20%–25%`, đỉnh `>30%`) kèm khoảng lặng `1.0 s`, đối chứng `1945` và chốt câu hỏi xem lại chi tiết | `F-06`, `I-02`, `SF-04`, `VA-01`, `VA-06` | Khi lợi ích ngân sách thắng y tế công, một bộ đồ mỹ nghệ trên sập gụ trở thành công cụ gì — và chi tiết nào trên khay dễ đánh lừa mắt người xem nhất? |

### Module 4: Ngữ pháp Thị giác & Bảng màu (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: PALETTE, CAMERA_GRAMMAR, VISUAL_MOTIFS, ASSET_CLASSES, MODULE4_ALTERNATIVES -->
| Phương án Thị giác | Ngữ pháp khung hình, Nhịp đổi trạng thái hình & Motif chủ đạo | Ánh xạ lớp tư liệu (`T1–T6`) & Vùng an toàn (`9:16`) | Đánh đổi sản xuất | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 4A** | **Đối chiếu Bảo tàng ↔ Ảnh màu Hà Nội `1914–1917` + Đồ họa `T4` tối giản:** đổi trạng thái thị giác mỗi `1.5–3.5 s` trong `15 s` đầu và `3–5 s` ở thân bài; cắt từ cận macro chén sứ/ống tẩu (`VA-01`/`02`) sang khung đứng ảnh màu đèn đặt cạnh ấm trà (`VA-03`/`05`) rồi sang bản đồ/số liệu `VA-06`; **tuyệt đối không dùng khung có người cầm tẩu (`VA-04` loại)**. | `T1-ARCHIVE` (`VA-01`, `VA-02`), `T2-ILLUSTRATIVE` (`VA-03`, `VA-05` có nhãn *"Hà Nội, 1914–1917"*), `T4-EXPLANATORY` (`VA-06` tự hiểu khi tắt tiếng). Vùng an toàn `9:16`: `top >= 12%`, `bottom >= 28%`, `right >= 15%`. | Đòi hỏi giữ đúng nhãn phân biệt ảnh bảo tàng và ảnh `1914–1917` ở mọi cảnh để không nhập nhằng niên đại; bù lại tối đa hóa độ tin cậy và chiều sâu thị giác. | 🟢 **Khuyến nghị** |
| **Phương án 4B** | **Thuần macro hiện vật bảo tàng (`VA-01`, `VA-02`) + chữ số liệu `T4`:** không đưa ảnh màu thực địa `1914–1917`, chỉ xoay chuyển góc cắt trên hai ảnh tủ kính. | Chỉ dùng `T1-ARCHIVE` (`VA-01`, `VA-02`) và `T4` (`VA-06`). | An toàn tuyệt đối khỏi mọi hình ảnh bối cảnh sử dụng, nhưng dễ lặp lại góc ảnh ở nửa sau video và mất đi bằng chứng đắt giá về sự hiện diện công khai bên ấm trà. | ⚪ Dự phòng |

- **Bảng màu & Tỷ lệ cỡ cảnh (`03_STYLE_GUIDE.md`):**
  - *Bảng màu:* Nền tối bảo tàng `#111215` / `#1A1B1E`, bảo toàn trọn vẹn màu gốc trắng ngà của sứ, ánh bạc xỉn của khay, nâu gỗ ống tẩu và sắc ảnh màu `1914–1917` (cấm áp filter u tối); chữ trơn `Be Vietnam Pro` trắng `#EDEDED` và nhấn vàng đồng `#C5A059` (không hộp chữ trừ thẻ kết `end-card`).
  - *Tỷ lệ cỡ cảnh:* `~55%` Macro/ECU vào từng món chi tiết (`AX-6`), `~25%` khung trung/đứng `VA-03`/`VA-05`, `~20%` đồ họa `T4` (`VA-06`) và thẻ hồ sơ `end-card`. Chuyển động một hướng thẳng, dứt khoát (cấm zoom-out giật ngược).

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng theo Định dạng (`Format-Safe Silence Map`)
<!-- REQUIRED: BGM_CHARACTER, FOLEY_AMBIENCE, SILENCE_MAPPING -->
- **Nhạc nền chủ đạo (BGM Character):** Âm hưởng mộc trầm lạnh kết hợp cello/piano tối giản, giữ mức ngang chuẩn kênh (`bed_default_db: 6.0` theo `D-156`) để rõ nét trên loa điện thoại; chuyển sắc thái căng – lạnh hơn tại cú bẻ góc Luật `1916` (`45–60%`) và lắng ám ảnh ở đoạn kết thay vì ấm áp ru ngủ.
- **Tiếng động & Không gian nền (SFX & Ambience):**
  - *Sonic Hook (`0–2 s`):* Tiếng chạm khẽ của sứ/kim loại thật để bật nhịp ngay từ khung hình đầu (`03_STYLE_GUIDE.md` §2.1).
  - *Thân bài:* Chỉ dùng tiếng chuyển cảnh êm (`SFX-01`) hoặc điểm nhấn dữ kiện nhẹ (`SFX-02`); **cấm** dùng âm thanh quân sự hoặc tiếng rít lửa thuốc phiện; **cấm** gắn bất kỳ SFX nào ở thẻ kết `end-card` (`D-156`).
- **Bản đồ Khoảng lặng (`Silence Mapping` — tuân thủ trần `Profile A: Short 9:16`):**
  - *Khoảng lặng 1 (duy nhất — `1.0 s`, giữ nền phòng `-36 dB`):* Đặt đúng tại điểm rơi cú lật số liệu `~20%–25%` (đỉnh `>30%`) Ngân sách Chung Đông Dương (`~80–85%` thời lượng), tạo một nhịp khựng nhận thức trước khi khép lại bằng Insight và câu hỏi kết. Các nhịp nối còn lại giữ liền mạch `0.25–0.5 s` để không bị tưởng video đơ trên feed TikTok.

### Module 6: Góc nhìn Tác giả, Điểm neo Giác quan (`SF-n`) & Giải mã Khán giả (`RULE-03-AUDIENCE-CALIBRATION`)
<!-- REQUIRED: AUTHORIAL_STANCE, SENSORY_ANCHORS, AUDIENCE_CALIBRATION -->
- **Góc nhìn tác giả (Authorial Stance — `VD-03`):** Thực thi đúng 5 trục giọng kể theo chỉ đạo của Owner trên nền kỷ luật chứng cứ của ngách (`CH-13`, `CH-16`, `[RED-03]`, `[RED-06]`):
  1. **Có chút ngạo nghễ có cơ sở:** Nói thẳng như người đã cầm hồ sơ gốc trên tay, không rào trước đón sau hay xin phép người xem; mọi câu khẳng định đứng vững nhờ `F-01..F-07`.
  2. **Châm biếm & mỉa mai từ chính sự thật đối lập:** Không dùng tính từ chửi bới hay khẩu hiệu; tạo độ mỉa mai bằng cách đặt trực diện hai sự thật cạnh nhau (bộ khay thanh nhã như trà đạo ↔ bàn đèn; lệnh cấm ở Paris năm `1916` ↔ cửa hàng hợp pháp ở Đông Dương).
  3. **Khiêu khích thẳng vào điều người ta hay né tránh:** Chọc trực diện vào thói quen gọi nó là "tệ nạn tự phát" hay nói vòng vo lịch sử, chỉ thẳng vào mối quan hệ giữa cơn nghiện và nguồn thu ngân sách nhà nước.
  4. **Ám ảnh từ chứng cứ trần:** Dư âm lạnh đến từ con số thật và hình ảnh ngọn đèn đặt ngay cạnh ấm trà `1914–1917`, giữ nguyên khoảng trống chưa biết `U-01`.
  5. **Không cố làm mọi câu thành danh ngôn:** Giữ `80%+` mạch nói trần, sắc, đời thường để giữ tốc độ TikTok; chỉ dành tối đa một nhịp chốt thật gọn ở cuối bài, tránh văn hoa mỹ triết lý rỗng.
- **3 Điểm neo Giác quan rút từ `02_SOURCE_DOSSIER.md` §2.1 (`SF-n`):**
  1. **Tương phản vật lý bộ hiện vật (`SF-01`, `F-02`):** Khay kim loại chạm hoa, hai chén sứ trắng nhỏ và các hộp tròn trông như đồ trà, đối lập với ống trúc bịt ngà và chụp đèn thủy tinh cao cổ.
  2. **Bối cảnh sinh hoạt đồng đại (`SF-02`, `F-03`):** Ngọn đèn thủy tinh đang thắp sáng đặt ngay sát ấm trà sứ hoa lam và bốn chén trà trên sập gỗ Hà Nội `1914–1917`.
  3. **Tiếng nói sơ cấp phía Việt Nam (`SF-04`, `I-02`):** Câu trích nguyên văn từ *Tuyên ngôn Độc lập* `02/09/1945` đối chứng với số liệu ngân sách thuộc địa.
- **Giải mã Trải nghiệm cho Khán giả `Domestic-VN` (`[RULE-03-AUDIENCE-CALIBRATION]`):**
  - *Bỏ qua giải thích thừa:* Không giảng lại bối cảnh cơ bản về Pháp thuộc hay địa danh Hà Nội/Sài Gòn.
  - *Giải mã 4 điểm mù Tầng 1 bằng hình ảnh/chức năng:* (1) Bóc tách từng món trên khay `VA-01` để xóa ngộ nhận "đồ trà"; (2) Dùng `VA-03`/`VA-05` chứng minh đây từng là sản phẩm tiêu dùng hợp pháp có môn bài; (3) Dùng sơ đồ bản đồ `<= 3` cụm vùng (`Ấn Độ / Vân Nam` → `Sài Gòn / Hà Nội` ↔ `Pháp chính quốc`) trên `VA-06` để giải mã đồng thời chuỗi nhập – nấu tinh chế tại Nhà máy Sài Gòn và sự đối lập giữa lệnh cấm ở Pháp năm `1916` với thuộc địa.

---

## 4. Rà soát Cổng QG-3 & Phê duyệt của Owner (`🔴 HG-1`)

<!-- REQUIRED: QG3_EVALUATION_CHECKLIST, OWNER_APPROVAL_BLOCK -->
- [x] `[QG3-CRIT-1]` (`[RULE-03-CREATIVE-FEASIBILITY]`, `[RULE-03-FACT-BASED]`, `[RULE-03-SEPARATION]`): Đủ 6 module; mọi điểm nhấn bám sát `F-01..F-07`, `I-01..I-02`, `H-01`, `U-01`, `SF-01..SF-04` và `5` tư liệu sạch `T1/T2/T4` (loại `VA-04` khỏi khung TikTok); không cần kỹ thuật dựng mới; không lọt lời thoại hay bảng chia shot.
- [x] `[QG3-CRIT-2]` (`[RULE-03-OPENING-HOOK]`): Cầu nối đóng gói ở Module 2 nối thẳng `0–3 s` ngộ nhận đồ trà (`VA-01`) vào Tiêu đề A/B; đủ 4 mốc giữ chân Short (`0–3 s`, `10–15 s`, `45–60%`, `80–100%`) đúng `Profile A`.
- [x] `[QG3-CRIT-3]` (`[RULE-03-DUAL-AXIS]`, `[RULE-03-HUMAN-SCHEMA]`): Đan cài chặt Trục Vĩ mô (*Régie*, Luật `1916`, ngân sách) với Trục Vi mô (`LSb.38536`); áp dụng *Collective Human Anchor* cho cư dân Hà Nội `1914–1917` (không bịa danh tính chủ nhân `U-01`).
- [x] `[QG3-CRIT-4]` (Module 5 Silence Map): Chỉ dùng duy nhất `1` khoảng lặng `1.0 s` (`-36 dB`) tại điểm rơi số liệu ngân sách `~80–85%`, tuân thủ trần `Profile A`.
- [x] `[QG3-CRIT-5]` (`[RULE-03-AUDIENCE-CALIBRATION]`): Giải mã đủ 4 điểm mù `Domestic-VN` bằng hình ảnh/chức năng, bản đồ gọn `<= 3` vùng.
- [x] `[QG3-CRIT-6]` (`[RULE-03-ALTERNATIVES]`, `[RULE-03-NOVELTY]`): Đủ `>= 2` phương án khác biệt rõ ở Module 1, 3, 4; đã nêu rõ điểm mới so với `queen-trinh-thi-ngoc-truc-2026` và `tlingit-warrior-dagger-2026`.
- [x] `[QG3-CRIT-7]` (Module 2 CTA Plan): Đã khóa kế hoạch câu hỏi xem lại chi tiết neo vào hiện vật + dòng theo dõi nhẹ trên thẻ `end-card` im lặng + bình luận ghim nguồn sạch.
- [x] `[QG3-CRIT-8]` (`[RULE-03-HUMAN-GATE]`): Đã ghi nhận phê duyệt chính thức của Owner (`PASS 🔴 HG-1`, 2026-11-25) để mở Tầng 4 (`architect-story`) và Tầng 5 (`write-script`).

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)
- [x] Phê duyệt Bản thiết kế đạo diễn để mở khóa Tầng 4 (Cấu trúc chuyện kể) và Tầng 5 (Kịch bản).
- **Phương án Owner chọn (Module 1 / 3 / 4) & Chỉ đạo:** *"Duyệt, next nào"* (*"Approved, let's proceed"* — chat ngày 2026-11-25, chốt gói khuyến nghị `1A + 3A + 4A` và ngoại lệ giọng kể `VD-03` sắc lạnh, có ngạo nghễ – châm biếm – khiêu khích, không cố làm mọi câu thành danh ngôn).
- **Ngày duyệt:** 2026-11-25
- **Người duyệt:** Nathan Tran (Owner)
