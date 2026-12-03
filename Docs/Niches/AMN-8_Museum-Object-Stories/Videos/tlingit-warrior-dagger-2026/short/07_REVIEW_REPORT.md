# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm nội bộ ngoài phạm vi châu Á — [`VD-02`](../DECISIONS.md))*
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (Hội đồng phản biện độc lập thẩm tra gói tiền kỳ trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->
- **Tính độc lập của phiên phản biện:** Thực hiện qua phiên phản biện riêng biệt chỉ đọc (`read-only`), **độc lập về ngữ cảnh (context), cùng mô hình (not independent in model)**. Gói tiền kỳ hiện đang ở giai đoạn Ý tưởng (*Idea Stage* — `chờ giọng`, `chờ dựng`): chưa tổng hợp `voice.mp3` hay xuất `.mp4` (chỉ có 18 khung tĩnh `short/preview/S01_preview.jpg`–`S18_preview.jpg`).

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Đã đối chiếu toàn bộ `B01`–`B10` trong [`en/05_SCRIPT.md`](en/05_SCRIPT.md), `S01`–`S18` trong [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md), [`en/publish/Episode-Research-Notes.md`](en/publish/Episode-Research-Notes.md) và 4 ảnh hiện vật `VA-01`/`VA-01b`/`VA-02`/`VA-02b` với [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`) cùng bản lưu sơ cấp `SRC-472`..`SRC-475`. Sau khi khắc phục `ERR-04`, `ERR-06` và `ERR-07`: `B01`/`Opening A` thống nhất `"blue-green shell"`, `S18` ghi đúng vật liệu `Ivory, fiber, leather, steel, shell` theo `SRC-472`, `S10` đổi dòng chân thành `"Tlingit crest imagery reflects coastal wildlife & lineage"` (`F-06`, `I-02`), `B05` rào đúng `"may be a salmon"` (`H-01`), và `B07`–`B08` tách bạch hoàn toàn khoảng trống trước `1916` (`U-01`). Không có lỗi thổi phồng mở bài (*Hook Overclaim*).
- **Điểm rủi ro & Bất định:** `U-01` (không rõ nghệ nhân, thị tộc cụ thể hay chủ sở hữu cá nhân trước khi bảo tàng CMA mua lại năm `1916`) và `H-01` (mô tả gấu và cá hồi là phỏng đoán giám tuyển; `1916.720` chưa chắc có hàm ý chuyển đổi từ vũ khí sang biểu tượng địa vị) được khóa bằng ngôn ngữ rào đón chuẩn mực, không suy diễn vượt nguồn.
- **Kiểm tra ranh giới tâm lý `[RED-03]`:** **Đạt (`0` vi phạm).** Toàn bộ lời thoại hướng sự chú ý về vật liệu, dấu vết gia công và bằng chứng giám tuyển; không gán ý nghĩ hay cảm xúc chủ quan cho chủ nhân vô danh của con dao.

### Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Nhịp mở `B01` (`S01`–`S02`) giữ chuẩn *Quiet Pattern Interrupt* với đối lập vật liệu 3 chất (`Ivory, blue-green shell, and nineteen centimeters of steel`), vượt qua bài kiểm *Museum-Label Opening* (`0–3s`) và đạt `NR-10 PASS` (không dùng *AI-Cliché Opener*). Cấu trúc `5 Pha` (`0–21 / 21–44 / 44–78 / 78–107 / 107–120`) mở khóa dần theo chuỗi *Tò mò vật liệu $\rightarrow$ Đọc hai mặt dao $\rightarrow$ So sánh hiện vật đối chứng + Bản đồ + Bối cảnh súng đạn $\rightarrow$ Giới hạn bằng chứng bật thành Insight $\rightarrow$ Câu hỏi kết không thúc đẩy bình luận giả tạo*. Theo `[ED-PRIN-06]` của ngách `AMN-8`, số thuật ngữ khóa ở đúng `2` (*Tlingit*, *gwálaa*), kèm bản đồ Đông Nam Alaska tại `S10` để giải tỏa định kiến vùng thảo nguyên cho khán giả quốc tế.
- **Kiểm tra *Ear-Readiness & TTS Prosody*:** Sau chỉnh sửa `ERR-06`, [`en/05_SCRIPT.md`](en/05_SCRIPT.md) dài `244` từ (`19` câu, nhịp `~136 WPM`), công cụ kiểm tra lời đọc `check_narration.py` chấm `Total REVIEW rows: 0` (`NR-1`..`NR-10 PASS`). Các dấu rào học thuật ở `B05`/`B07` được giữ đúng vị trí cần thiết nhưng ngắt nhịp tự nhiên trên tai.
- **Điểm rủi ro (`chờ giọng`):** Mức tự nhiên phát âm TTS cho 2 từ riêng *Tlingit* (`/ˈklɪŋ.kɪt/`) và *gwálaa* (`/ˈɡwɑːlɑː/`) cùng cụm `neck sheaths` vẫn thuộc phạm vi `chờ giọng` — phải kiểm ở bước `audio_dry_run.mp3` đầu Tầng 8 như đã khóa tại [`en/05b_VOICE_PRODUCTION.md`](en/05b_VOICE_PRODUCTION.md) §3 (`[pause]` tách bằng `video-retime`, không đưa chữ thẻ `[pause]` vào TTS).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Kịch bản và Storyboard trung thành với 6 mô-đun trong [`03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) đã duyệt `HG-1`: hai khoảng lặng chiến lược tại `S04` (`0.8–1.0s` ghép lật mặt `VA-01b`) và `S16` (`1.5s` đặt ngay sau câu Insight `B08`), bảng màu đất đá – xanh đồng – xám tro, và lộ trình 3 lần chạm toàn cảnh từ `S01` $\rightarrow$ `S14` $\rightarrow$ `S17`.
- **Thẩm định tay nghề điện ảnh (`craft_signals.py` & `M-1`..`M-6`):** Công cụ kiểm tín hiệu `craft_signals.py` chỉ gắn cờ `1/12` tín hiệu là `CR-08` (lặp `VA-01`/`VA-01b` qua nhiều shot). Đánh giá **`JUSTIFIED`**: video tập trung soi vi mô một hiện vật đơn lẻ với 2 góc chụp bảo tàng chính thức (`F-01`..`F-04`) và biến đổi liên tục khung cận cảnh/đại cảnh/lật mặt/đối chứng theo đúng `OPT-4A`. Cả `7/7` khung ảnh vừa xuất lại (`S01`, `S03`, `S09`, `S10`, `S11`, `S17`, `S18`) đều đạt trọn `F-1`..`F-4` sau khi xử lý dứt điểm `ERR-01` (mất mảng xám đáy `S11`) và `ERR-02` (xóa lặp phụ đề tại `S17`).
- **Điểm rủi ro (`chờ dựng`):** Khi dựng chuyển động `.mp4` thật ở Tầng 8, cần giữ `S10` không chạm đáy 3 dòng phụ đề, kiểm góc trên phải `loupe-inset` (`S07`), độ rõ viền `spotlight` (`S06`) và hạn mức chuyển động `AX-12` (`<= 12–15%`).

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Toàn bộ 4 ảnh `VA-01`, `VA-01b`, `VA-02`, `VA-02b` có sẵn cục bộ, dung lượng dưới `50 MiB` (`D-028`), không ảnh nào thuộc loại `T7`. Lệnh kiểm kho `check_stock.py` trả về `27 codes, 0 missing and not declared new` (exit `0`). Trang duyệt [`en/06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html) xuất sạch `18 shots, 1 without a real asset yet [S10 `map-journey` map spec], 0 named files missing, 0 SPILL`.
- **Kiểm tra *Silent-Scroll 0–3s* & Vùng an toàn 9:16:** Trên [`S01_preview.jpg`](preview/S01_preview.jpg), 3 giây đầu tắt tiếng vẫn truyền đạt ngay ý tưởng cốt lõi qua cận cảnh chạm gấu khảm vỏ xanh trên nền tối và dòng chữ trắng sắc nét `"Ivory, blue-green shell, and nineteen centimeters of steel."`. Toàn bộ chữ trên khung (`S03`, `S11`, `S12`, `S13`, `S17`, `S18`) đứng gọn ngoài vùng tay cầm/chạm khắc và ngoài vùng giao diện Shorts/Reels.
- **Đề xuất kỹ thuật cho Tầng 8 (`chờ dựng`):** Lưu sẵn thiết lập `split-compare` (`margin: 1.0`, hộp cắt `y=1600..3360`) từ cấu hình dựng nháp `VP-900` làm mẫu chuẩn để dựng `.mp4` cho `S11` không bị hồi quy khoảng trống đáy; áp dụng `subtitles: false` cho đoạn `B09` (`S17`) khi gọi `vidkit`.

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Đánh giá tổng quan:** **PASS.**
  - **Minh bạch AI & chống *Inauthentic / Slideshow Content* (`SRC-189`):** Video công bố rõ `Narration: AI voice` ở thẻ cuối `S18`, giữ dấu `Real museum photograph` ở `S01`–`S02`, và đi theo kịch bản đối chứng vật liệu gốc kết hợp bản đồ/so sánh chứ không phải slideshow đọc tóm tắt bách khoa. Theo cấu hình [`pack.json`](../../../pack.json), xuất cuối ở Tầng 8 không gắn cờ `c2pa` (`c2pa: 0`) cho khung hiện vật bảo tàng thật, đồng thời khai báo nhãn nội dung AI giọng nói đúng quy định nền tảng khi đăng (nếu sau này được Owner mở cổng đăng tải).
  - **Khả năng truy vết nguồn (`[QG7-CRIT-6]`):** [`en/publish/Episode-Research-Notes.md`](en/publish/Episode-Research-Notes.md) ghi đủ nguồn `SRC-472`..`SRC-475`, loại/giới hạn nguồn `SRC-474`, ghi chú biên tập `Southeast Alaska` & câu kết, cùng bảng *Visual Provenance* dẫn trực tiếp URL `CC0` của bảo tàng Cleveland (`1916.720`, `1916.719`) và nguồn bản đồ `Natural Earth` (`D-022`).
  - **Ranh giới thử nghiệm nội bộ (`VD-02`):** Duy trì khóa **chỉ Owner được quyết định đăng tải** — không xuất bản lên kênh `@objectsofasia` và không nhắc tên `Objects of Asia` trong lời đọc/thẻ kết (`S18` ghi `Independent experimental draft`).
- **Tình trạng phân loại tư liệu (T1–T6) `[RED-04]`:** **100% hợp lệ (`0` ảnh `T7`, `0` tư liệu có vướng mắc bản quyền cần Owner duyệt riêng).** Bốn ảnh bảo tàng `VA-01`, `VA-01b`, `VA-02`, `VA-02b` đều là `T1-ARCHIVE` (`Cleveland Museum of Art Open Access CC0`, hiện vật trước 1970); bản đồ `map-journey` (`S10`) là `T2-DESIGN` từ `Natural Earth` Public Domain (`D-022`); thẻ đọc `end-card` (`S18`) là `T4-TEXTCARD`. Toàn bộ âm thanh (`BGM-02`, `BGM-12`, `SFX-01/04/05/07/25/48`) khớp kho nội bộ.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

Mọi khuyết tật phát hiện trong vòng phản biện Tầng 7 đều đã được ghi đủ 6 trường, khắc phục tại `VD-11` và **tái kiểm trực tiếp** trên từng tệp cùng 7 ảnh preview xuất lại bởi subagent độc lập:

| Mã lỗi | Vị trí & Biến thể (Shot / Phân đoạn / Ngôn ngữ) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | `S11` (`S11_preview.jpg`, `06_VISUAL_STORYBOARD.md` d.46) [`short/en`] | Vision Guardian & Production Engineer | Major | ``split-compare` Split Compare` đặt `margin` mặc định kèm vùng cắt quá cao làm hai cột lưỡi dao chỉ chiếm nửa trên khung hình, để lại mảng xám trống lớn ở đáy và nhãn nguồn bị đẩy sát đỉnh khung. Cơ chế: dùng thông số cắt tổng thể thay vì vùng cắt chuyên biệt cho hai thân lưỡi dao (`y=1620–3340`). | Khung so sánh `1916.719` vs `1916.720` mất lực thị giác trên màn hình điện thoại và mâu thuẫn mô tả `S11` của Storyboard (`F-4`). | Khóa `margin: 1.0`, đặt vùng cắt thân lưỡi `y=1600..3360`, đồng bộ mô tả `S11` ở `06_VISUAL_STORYBOARD.md` chỉ giữ 2 nhãn nguồn sạch `CMA 1916.719 (CC0)` / `CMA 1916.720 (CC0)` ở đỉnh khung và xuất lại `S11_preview.jpg`. | Loại bỏ hai nhãn chữ phụ trên lưỡi dao nhưng đổi lại giữ 100% chiều cao hai thân thép không bị hở đáy. | 🟢 Đã sửa |
| `ERR-02` | `S17` (`S17_preview.jpg`, `en/05_SCRIPT.md` `B09`, `06_VISUAL_STORYBOARD.md` d.52) [`short/en`] | Vision Guardian & Production Engineer | Major | Khung `S17_preview.jpg` chồng hai lớp chữ giống hệt nhau (câu hỏi đồ họa của shot + phụ đề đốt cứng từ VO `B09`), trong đó khối trên đè sát phần chuôi gấu/cổ ngà của `1916.720`. Cơ chế: chưa khóa `subtitles: false` cho beat `B09` đã có câu hỏi hiển thị toàn màn hình. | Chữ lặp đôi gây rối mắt, phá hỏng độ tĩnh của cảnh kết `S17` và vi phạm bố cục sạch của `AX-9`. | Tắt phụ đề VO cho `B09` (`subtitles: false` trong `05_SCRIPT.md` & `06_VISUAL_STORYBOARD.md`), giữ duy nhất 1 khối câu hỏi trơn không viền tại `y=0.78` và xuất lại `S17_preview.jpg`. | Khán giả tắt tiếng vẫn đọc đủ câu hỏi qua đồ họa chữ lớn; cảnh kết hoàn toàn thoáng chuôi gấu. | 🟢 Đã sửa |
| `ERR-03` | `S03` (`S03_preview.jpg`) [`short/en`] | Production Engineer & Vision Guardian | Minor | Nhãn kích thước `19.1 CM / 7.5 IN STEEL BLADE` của `scale-bracket` nằm hơi sát mép dây quấn tay cầm. Cơ chế: căn nhãn ở bên trái vạch thước thay vì vùng nền trống bên phải. | Làm chật vùng quấn dây tay cầm và giảm độ rõ khi xem trên điện thoại. | Dời nhãn kích thước sang khoảng trống nền xám bên phải vạch thước `scale-bracket` (`y=1620..3165`) và xuất lại `S03_preview.jpg`. | Tốn 1 lần xuất lại khung `preview`, đổi lại 0% chữ đè lên chi tiết vật. | 🟢 Đã sửa |
| `ERR-04` | `S10`, `S18`, `05_SCRIPT.md` `B01`/`B10` (`S10_preview.jpg`, `S18_preview.jpg`) [`short/en`] | Fact Auditor & Policy Specialist | Minor | Ba điểm sai lệch thuật ngữ/thuộc tính nhỏ: (1) `05_SCRIPT.md` & `S18` dùng *"abalone shell"* / *"shell inlay"* thay vì `"shell"` như `SRC-472` CMA `1916.720`; (2) dòng chân `S10` tóm lược vượt phạm vi nguồn gốc thị tộc trong `SRC-473`; (3) lời nhắc cuối `S18` thiếu nhãn minh bạch AI Voice chuẩn. Cơ chế: chép thuật ngữ diễn giải từ nháp cũ khi lắp thẻ. | Dễ bị người xem kỹ đối chiếu hồ sơ CMA bắt lỗi sai chữ nguyên bản vật liệu hoặc thiếu rõ ràng vai trò giọng AI. | Đổi `S18` thành `Ivory, fiber, leather, steel, shell` và `Research & editorial: Independent experimental draft · Narration: AI voice`; đổi dòng chân `S10` thành `TLINGIT CREST IMAGERY REFLECTS COASTAL WILDLIFE & LINEAGE`; xuất lại `S10_preview.jpg` & `S18_preview.jpg`. | Giảm tính hoa mỹ của chữ *abalone* trên thẻ/mở bài nhưng bảo toàn 100% đối chứng trực tiếp với `SRC-472` & `SRC-473`. | 🟢 Đã sửa |
| `ERR-05` | `S09` (`S09_preview.jpg`) [`short/en`] | Production Engineer & Policy Specialist | Minor | Dòng nguồn đối chứng `Companion example: Tlingit Dagger (1916.719) · Cleveland Museum of Art (CC0)` ở đỉnh `S09_preview.jpg` có độ sáng/tương phản thấp, mờ trên nền tối. Cơ chế: đặt độ mờ chữ phụ quá thấp (`alpha`) khi xuất bản nháp. | Dòng ghi nguồn `1916.719` khó đọc trên màn hình điện thoại ngoài trời. | Tăng độ sáng chữ nguồn lên trắng rõ (`[255,255,255]`, opacity cao) và xuất lại `S09_preview.jpg`. | Nổi rõ dòng nguồn hơn một chút ở mép trên nhưng vẫn không tranh chấp với hiện vật trung tâm. | 🟢 Đã sửa |
| `ERR-06` | `05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `06_VISUAL_STORYBOARD.md`, `S01_preview.jpg` [`short/en`] | Narrative Critic & Production Engineer | Minor | (1) `Pass C`/`Opening A`/`B01`/`05b`/`S01_preview.jpg` chưa đồng bộ cụm `"blue-green shell"` (`244` từ); (2) tiêu đề `PH-3` trong `05_SCRIPT.md` vẫn ghi mốc cũ; (3) cue SFX ở `B03`/`B05` lệch mã với `06b`; (4) `05b` §3 chưa tách rõ cách xử lý `[pause]` khỏi `CH-8`. Cơ chế: biên tập nhiều lượt chưa chạy đối chiếu liên tệp cuối cùng. | Lệch thông số đọc `05`/`05b` khi sang Tầng 8 và dễ khiến nhân viên/tool thu âm nhầm thẻ `[pause]` thành chữ đọc. | Đồng bộ toàn bộ sang `"blue-green shell"` (`244` từ, `~136 WPM`), xuất lại `S01_preview.jpg`, sửa mốc `PH-3` thành `0:44 – 1:18`, đồng bộ `SFX-48`/`SFX-01`/`SFX-04`, bổ sung quy tắc `video-retime` cho `[pause]` tại `05b` §3. | Không đáng kể (`1` lần cập nhật đồng bộ 4 tệp). | 🟢 Đã sửa |
| `ERR-07` | `04_STORY_ARCHITECTURE.md`, `en/publish/Publish-Pack.md`, `en/publish/Episode-Research-Notes.md` [`short/en`] | Fact Auditor & Policy Specialist | Minor | (1) Dòng tổng kết `[QG4-CRIT-1]` ở `04` giữ mốc pha cũ; (2) dòng 3 `Publish-Pack.md` còn từ `"Warrior"`; (3) `Episode-Research-Notes.md` thiếu phân loại giới hạn `SRC-474`, ghi chú biên tập `Southeast Alaska` + câu kết, và danh sách *Visual Provenance* (`URL CC0` từng ảnh). Cơ chế: cập nhật bổ sung sau `HG-1` chưa lan sang tệp phụ trợ. | Sai lệch nhỏ khi kiểm chéo truy vết nguồn xuất bản (`[QG7-CRIT-6]`) và không nhất quán tiêu đề bỏ từ `"Warrior"` (`VD-03`). | Sửa `[QG4-CRIT-1]` thành `0–21 / 21–44 / 44–78 / 78–107 / 107–120`, bỏ `"Warrior"` ở `Publish-Pack.md`, bổ sung đủ `SRC-474`, ghi chú biên tập và `Visual Provenance` (`VA-01..VA-02b` + `Natural Earth`) vào `Episode-Research-Notes.md`. | Chỉ tăng độ dài hồ sơ nghiên cứu công khai thêm 10 dòng, đổi lại truy vết 100%. | 🟢 Đã sửa |

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui (Toàn bộ 7 khuyết tật `ERR-01`..`ERR-07` đã được sửa chữa cục bộ, ghi nhận tại [`VD-11`](../DECISIONS.md) và tái kiểm đạt `🟢 PASS (QG-7)`).
- [ ] **Quay lui về Tầng 2 (QG-2):** Cần bổ sung nguồn tư liệu hoặc kiểm chứng lại dữ kiện khi phát hiện sự kiện thiếu bằng chứng.
- [ ] **Quay lui về Tầng 3 (QG-3):** Cần làm rõ lại tầm nhìn đạo diễn khi kịch bản đi chệch khỏi tinh thần cốt lõi.
- [ ] **Quay lui về Tầng 4 (QG-4):** Cần tái cấu trúc lại nhịp phân đoạn do vỡ mạch cảm xúc hoặc phân bổ thời lượng sai lệch.
- [ ] **Quay lui về Tầng 5 (QG-5):** Cần nén câu chữ hoặc điều chỉnh giọng đọc khi phát hiện lỗi hành văn.

---

## 4. Quyết định Cổng QG-7

<!-- REQUIRED: BOARD_VERDICT -->
- **Ma trận Nghiệm thu Tầng 7 (`[QG7-CRIT-1]`..`[QG7-CRIT-8]`):**
  - `[QG7-CRIT-1]` Đủ 5 vai phản biện độc lập bám sát `02`–`06b`: **PASS**
  - `[QG7-CRIT-2]` Mọi lỗi đủ 6 trường + Trade-off & đã xác minh lại: **PASS** (`7/7 🟢 Đã sửa`)
  - `[QG7-CRIT-3]` Không còn lỗi `Critical`/`Major` mở & 0 vi phạm `[RED-01]`..`[RED-07]`: **PASS**
  - `[QG7-CRIT-4]` 100% tài sản `T1`–`T6` (`0` `T7`, `100%` `CC0`/Public Domain/stock nội bộ): **PASS**
  - `[QG7-CRIT-5]` Phê duyệt của Owner tại Cổng cứng `🔴 HG-2`: **Chờ Owner ký ở §5**
  - `[QG7-CRIT-6]` Truy vết đầy đủ tại `en/publish/Episode-Research-Notes.md`: **PASS**
  - `[QG7-CRIT-7]` *Moving preview check* cho bản dài theo chuẩn ngách: **N/A** *(Bản ngắn 9:16 của ngách `AMN-8`; kiểm tra chuyển động `AX-12` sẽ thực hiện khi dựng `.mp4` ở Tầng 8)*
  - `[QG7-CRIT-8]` Tuân thủ `[RULE-07-NO-RUBBER-STAMP]`, *Silent-Scroll 0–3s*, *Ear-Readiness* (`NR-1`..`NR-10 PASS`, `0 REVIEW`), minh bạch AI & chống *Slideshow Content*: **PASS**
- **Kết luận của Hội đồng:** 🟢 PASS — Đủ điều kiện trình Owner phê duyệt Cổng cứng **`🔴 HG-2`** qua [`06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html) và báo cáo này trước khi bước vào Tầng 8 (*audio dry-run* giọng `Nichalia Schwartz` và dựng `.mp4` bằng `vidkit`). Lưu ý thực thi ở Tầng 8 (`chờ dựng` / `chờ giọng`): kiểm phát âm *Tlingit*, *gwálaa*, *salmon*, *neck sheaths* trên `audio_dry_run.mp3`, tránh chạm vùng phụ đề 3 dòng dưới bản đồ `S10`, giữ thông số `loupe-inset` (`S07`) / `spotlight` (`S06`) / `AX-12` và `c2pa: 0`.
- **Đại diện Hội đồng phản biện:** Phiên Phản biện Độc lập 5 Vai (context độc lập, cùng mô hình)
- **Ngày ra quyết định:** 2026-11-25

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh) để chuyển sang Quy trình 3 (Sản xuất Kỹ thuật & Thu âm — Owner trực tiếp tạo file giọng đọc AI theo hồ sơ `05b` trước khi dựng `.mp4`; vẫn giữ khóa thử nghiệm nội bộ `VD-02` không đăng công khai lên `@objectsofasia`).
- **Ý kiến chỉ đạo của Owner:** *"OK,, nhung voice tui se gen ban AI"* (Owner duyệt `HG-2` ngày `2026-11-25` và trực tiếp tạo giọng đọc AI để bàn giao cho bước dựng `vidkit`, xem [`VD-12`](../DECISIONS.md)).
- **Ngày duyệt:** 2026-11-25
- **Chữ ký Owner:** Nathan Tran
