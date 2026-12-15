# Tầng 0D — Quy chuẩn Phong cách Thị giác & Âm thanh (Visual & Audio Identity)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Ghi đè đồng bộ chuẩn hệ thống `V3` ngày 2026-11-25, đồng bộ *Field Guide*, chống đồng nhất ánh sáng cứng nhắc, cấm *skeletal animation* & cập nhật quy tắc bàn đọc/kết `SRC-588` ngày 2026-12-12, căn cứ [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md))
- **Hồ sơ gốc:** [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/FX-Catalogue.md`](../Channel/FX-Catalogue.md), [`../Channel/Art/`](../Channel/Art/)

---

## 1. Nhận diện Thương hiệu Chung Toàn Kênh (Unified House Style)

Hai trục nội dung (*Military History* và *Human Stories*) **dùng chung một bản sắc thương hiệu duy nhất** ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):

### 1.1. Bảng màu Đồng Chiến Trận & Chuẩn *Strategic Hamlet Editorial Cinema* (`CH-8`, [D-110](../../../Decisions/D-110_amn13-visual-and-technical-pack-properties.md), `BP-02..04`)
- **Màu nền chính bắt buộc (Canvas & Video Bed):** Nền than đêm vi phim lưu trữ `#0E1217` (bản đồ biển đêm `#0E151E -> #090D12`, đất liền `#141B23`). Các khung chữ, biểu đồ và màn hình kết đặt trên **nền video tư liệu `VF-*` cùng lực lượng/chủng loại/sự kiện (`~24–38%` + gradient scrim, nhãn `VIDEO CONTEXT`) HOẶC nền tối điện ảnh mở rộng tự nhiên từ chính ảnh/không gian cảnh (`#0E1217`, dùng bắt buộc khi chưa có clip khớp lực lượng/sự kiện)** — **cấm dùng** footage nền khác lực lượng, khác chủng loại hoặc khác sự kiện chỉ để lấp chuyển động, và tuyệt đối không biến thành PowerPoint slide kem/giấy (`D-215` chỉ áp dụng cho chi tiết nhãn/tài liệu thật).
- **Màu nhấn thương hiệu (Accent Color):** Vàng đồng lịch sử `#D4A34E` / `#DDA950` (đường bờ biển bản đồ `#D2A354`).
- **Màu chữ chính (Primary Text):** Trắng ngà hồ sơ cổ `#F4F1EA` (`SourceSerif4-Semibold` cho tiêu đề/số liệu lớn, `BeVietnamPro` cho thân chữ & phụ đề).
- **Màu chữ phụ & Chú thích (Secondary Text):** Xám bạc kim khí `#B8BEC6` & ghi chú chân trang `#9AA2AC`.
- **Màu nhấn ranh giới / biến cố / tiêu điểm (Alert & Subtitle Highlight):** Đỏ san hô đất nung `#D94B34` (con số cảnh báo/điểm nóng) và cam đất `#D98852` (tô sáng từ neo trên phụ đề không khung viền).
- **Nguyên tắc tôn trọng tư liệu gốc:** Bảng màu và lớp làm tối **chỉ áp dụng cho đồ họa/UI biên tập và video nền ngữ cảnh** — không recolor làm sai màu ảnh/clip lịch sử trình chiếu chính.

- **Bố cục và motif:** Ưu tiên chi tiết vật chất, tương quan không gian và việc đặt hồ sơ cạnh thực tế được ghi nhận. Mỗi lần lặp một hình hoặc âm nên giúp người xem thấy thêm một ý nghĩa. Chọn ký hiệu, ánh sáng và âm sắc phù hợp bản sắc từng chương (không lặp một khuôn hình duy nhất cả tập). Xem CH-7 và [D-167](../../../Decisions/D-167_amn13-investigative-cinematic-identity.md).

### 1.2. Typography, Phụ đề, Vùng an toàn & Nhịp cắt theo Định dạng (`WORKFLOW-06 V3`)
- **Khung hình chuẩn:** `16:9` (`1920×1080`) cho phim dài; `9:16` (`1080×1920`) cho Shorts/Reels.
- **Vùng an toàn `9:16` (Profile A):** Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/nhãn ngoài phụ đề trong khung thoáng **`top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`)** để không bị giao diện Shorts/Reels che khuất.
- **Typography lịch sử:** `SourceSerif4` / `Cinzel` / `Playfair Display` hoặc `Courier New` cho thẻ hồ sơ, tựa đề `editorial-title`, niên biểu và trích dẫn.
- **Phụ đề:** `Be Vietnam Pro` hoặc `Inter`, kích thước `34 px`, đáy `0.89` (trên bản dài `16:9`). Khi phụ đề đã cháy cứng vào `.mp4`, đổi tên file `.srt` rời thành `*_CC_youtube.srt` để không chồng hai lớp phụ đề.
- **Chính tả hiển thị tách khỏi chữ đọc âm TTS (`EPIC-045A`, đo ở `VP-039_en`):** `05b_VOICE_PRODUCTION.md` được phép dùng chính tả đọc âm cho giọng (`"A-K-forty-seven"`, `"M-fourteen"`, `"P-P-Sh-forty-one"`, `"nineteen sixty-two"`), nhưng `"text"` trong `timeline.json` (nguồn của `.srt`) phải là chính tả tiếng Anh chuẩn (`AK-47`, `M14`, `PPSh-41`, `1962`). Cách kiểm nằm ở [`WORKFLOW_08`](../../../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md) Step 2; câu còn dạng đánh vần thì sửa ở `timeline.json`, không sửa `05b`.
- **Nhãn trích dẫn nguồn trên hình (`CH-9`):** `source-tag` đặt nhất quán ở góc trên trái (`y = 56`, chữ rõ khi xem điện thoại) mỗi khi đưa tư liệu lưu trữ, ảnh hiện vật hoặc đồ họa lên khung hình; nhãn `T8` cố định đặt gọn góc không che chủ thể và không chồng lấn phụ đề.
- **Nhịp đổi trạng thái & giới hạn kỹ thuật:** Chọn chuyển động và cú cắt vì chúng giúp thấy hoặc hiểu thêm. Cảnh giữ lâu cần có dụng ý đọc hay quan sát.
  - **Profile A — Short `9:16`:** `1.5–3.5 s` ở cửa mở và `3–5 s` ở thân là mốc tham khảo. Giữ vùng an toàn và độ rõ khi xem trên điện thoại.
  - **Profile B — Long `16:9`:** `4–10 s/shot` là mốc tham khảo. Kiểm theo phân đoạn khi storyboard vượt `80` shot. Giữ kiểm lint `still_seconds: 7.5 s` trong `pack.json`, tránh chuỗi trên hai thẻ chữ. Với văn kiện cần quan sát lâu, duy trì tiến triển bằng bố cục, chi tiết được mở ra hoặc chú thích có mục đích.

### 1.3. CTA và màn hình kết cho phim dài
Để phim khép lại câu hỏi chính rồi mới hiện CTA đăng ký bằng chữ; phim nhiều tập có thể dùng một câu chuyển ngắn trong lời dẫn mà giữ nguyên nhịp lắng của đoạn kết.

- **Chữ trên hình (EN):** **WHERE THEY STOOD** · The Vietnam War, told from where they stood. · **Subscribe for more stories.** (Bản VI chuyển ngữ khẩu hiệu và CTA, giữ tên kênh).
- **Bố cục (`SRC-588`):** **Tách bạch 2 trạng thái** cuối phim dài (`~25 s` tổng: `~10 s` thẻ **`Selected Sources`** sạch gọn $\rightarrow$ **`~15 s` End Screen native** riêng biệt, **tuyệt đối không** nhồi nguồn và CTA/nút End Screen trên cùng một khung hình); giữ chữ kênh bên trái, chừa vùng phải sạch cho nút Subscribe và ô xem tiếp; giữ chuyển động nhẹ và nhạc kết giải quyết tự nhiên (không cắt nhạc hay fade đột ngột).
- **Nhãn danh tính trên khung (`SRC-588`):** Chỉ hiển thị tên mã/hiệu hiện vật khi lời dẫn thực sự gọi tên hoặc giải thích vai trò của nó (không bật nhãn spoil sớm trước `0–3 s` hay khi chưa vào câu).
- **Điểm đến:** Ưu tiên tập kế tiếp đã công khai $\rightarrow$ playlist công khai phù hợp $\rightarrow$ chỉ đặt nút Subscribe (không đặt chữ giữ chỗ *"coming soon"* chiếm vùng nút).

| Bước | Việc cần bàn giao |
| :--- | :--- |
| Tầng 3 · Thiết kế đạo diễn | Ghi hành động chính sau phim, hình thức và điểm đến dự kiến. |
| Tầng 4–5 · Cấu trúc & lời dẫn | Chừa nhịp kết trong thời lượng tập (`SEQ-05 ≤ 50 s`). Ghi CTA bằng chữ hoặc câu chuyển trong kịch bản. |
| Tầng 6 · Storyboard & âm thanh | Ghi bố cục, thời lượng, vùng đặt nút và cách chuyển nhạc kết nếu dùng. |
| Tầng 8 · QC & Publish Pack | Kiểm trên điện thoại và xác nhận nút dẫn tới nội dung đã công khai. |

### 1.4. Kể chuyện bằng hình, Bản đồ `CH-12` & Kiểm tra Chuyển động `QG-6`
- **Vượt qua lặp lời thoại & Chuẩn Video-Bed (`Visual Purpose`, `Master-Frame-First`, `BP-02..04`):** Mỗi shot phải gắn nhãn mục đích (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`). **Tuyệt đối cấm dùng hộp chữ `info-card` lặp lại lời thoại**, cấm công thức slideshow *"pan/zoom + thẻ bo góc + side-blur"*, và **cấm dựng các cảnh chữ/số liệu/bản đồ thành trang slide nền giấy đặc đóng hộp viền** (trên cả Long `16:9` lẫn Short `9:16`). Chữ, cột phân tích (`01/02/03`) và biểu đồ `BP-03/04` phải nổi trực tiếp không viền hộp với đường kẻ mảnh `1px` **trên nền video tư liệu `VF-*` thật đang chuyển động được làm tối mượt (`~24–38%`)** kèm nhãn ngữ cảnh trung thực. Thiết kế phải **dựng Master Frame hoàn chỉnh trước rồi mới tách layer và chọn FX**. Mọi bản dài/ngắn tham chiếu 4 mẫu [`Channel/Best-Practice-Visuals/`](../Channel/Best-Practice-Visuals/README.md) (`BP-01..BP-04`); nếu dùng vật liệu AI theo [`D-217`](../../../Decisions/D-217_all-projects-ai-generated-ui-and-decorative-graphics.md), AI chỉ tạo vật liệu trang trí phụ trợ, không tạo khí tài, con người, ảnh lịch sử hay chữ nguồn giả.
- **Chống lặp tĩnh & đạo diễn Short `9:16`:** Không cắt vụn `1` bức ảnh tĩnh thành nhiều shot lặp bằng mức zoom hay spotlight giả (như dùng `1` ảnh ở `5–6/10` shot chỉ để lấp nhịp cắt mỗi vài giây). Trên bản Short `9:16`, cụm mở đầu có thể giữ **một master frame liên tục (`S01–S03`)**, chỉ lặp ảnh cũ khi có một công việc kể chuyện thực sự mới, và **bắt buộc xuất – kiểm toàn bộ video chuyển động dọc `9:16` (đủ âm thanh & phụ đề)** tại `QG-6` thay vì chỉ soi grid ảnh tĩnh.
- **Kỷ luật Chuyển động, Dựng ghép & Chất lượng (`[NO-SKELETAL-ANIMATION]`, `SRC-586`):**
  1. **Cấm tuyệt đối *skeletal animation*:** Không gắn xương (*bone rigging*), múa rối chi/đầu/người hay uốn cong thân súng trên ảnh tĩnh.
  2. **Không tạo chuyển động máy quay giả gãy phối cảnh:** Không bóp phối cảnh *2.5D parallax* làm méo ảnh phẳng; giữ chuyển động `pan-and-tilt-reveal`, đổi khung sạch, so sánh song song hoặc biến thiên đồ họa rõ ràng.
  3. **Trung thực tỷ lệ khi ghép (*Honest Collage*):** Khi đặt nhiều khí tài chênh lệch kích thước (ví dụ súng cá nhân cạnh xe tăng hay máy bay) trong cùng khung, phải trình bày tường minh như **editorial montage / comparison collage** (hoặc kèm thước/ghi chú quy mô) — không dàn thành một mặt bàn giả vờ đồng tỷ lệ.
  4. **Không hạ chất lượng để tái sử dụng hay giảm chi phí:** Không lặp máy móc cảnh yếu hoặc giữ hình mờ chỉ để tiết kiệm tài sản.
- **Plate biên tập `FX-01` của phim dài `16:9` (`Historical Editorial` / `Field Guide`, `EPIC-045A`). Các con số dưới đây do người dựng đo và sửa tay `15` cảnh ở `VP-039_en`; chúng không phải bảo đảm của `vidkit` và chưa chạy lại ở `EP-02`:**
  1. `dz >= 0`: `dz < 0` làm hở viền xám ở bốn cạnh (cảnh `S49`).
  2. Chữ tiêu đề sát mép: `dz = 0`, hoặc chừa lề `>= 80 px` và có `>= 1` lớp động để đạt `LINT-STILL`; `dz > 0` cắt chữ sát mép trái (cảnh `S28`, `S51`).
  3. Dòng nguồn của plate (ngoại lệ cho nhãn `source-tag` ở `y = 56` ở mục `CH-9` trên, chỉ áp dụng cho plate `FX-01` phim dài; không áp dụng cho Short `9:16` vì `0.955` vượt vùng an toàn `bottom <= 1382 px`): `source_y: 0.955` và `source_column: "left"`; vị trí mặc định của theme (`source_y` ghi trong `pack.json` của ngách) đã đè lên tiêu đề đầu khung hoặc nhãn góc phải `Illustrative AI texture` ở `VP-039_en`.
  4. Cấm `"source": "none"`: chuỗi này in đúng chữ `none` lên màn hình. `LINT-SOURCE-LINE` không bắt lỗi này (với lớp ảnh, `none` là nguồn hợp lệ), nên không truyền nó; sau khi dựng, dùng `video-frame --info` để liệt kê chữ trên khung và chắc không có `none`.
- **Triết lý Bố cục Cốt lõi — `Subject First — Container Last` (`2026-12-14`, bắt buộc cho cả Long `16:9` & Short `9:16`):**
  - **Hình ảnh lịch sử là chủ thể, typography là công cụ kể chuyện, UI chỉ là hỗ trợ (`The audience came to see history, not the container holding it`):** Nghiêm cấm đóng khung ảnh tư liệu vào **tấm card/hộp giấy màu kem hay khung viền trang trí** (`ARCHIVAL DOSSIER` card là phương pháp khám phá sử liệu, **tuyệt đối không** phải template thẻ giấy bọc quanh ảnh). Nếu bỏ một khung viền hoặc nền hộp đi mà bức ảnh trông to, tự nhiên và điện ảnh hơn thì **bắt buộc phải bỏ**. Chất liệu giấy chỉ được phép xuất hiện khi bản thân đối tượng đang kể là một tài liệu giấy lịch sử thật sự hoặc có dụng ý nghệ thuật rõ ràng.
  - **Tối đa hóa diện tích chủ thể theo tỷ lệ gốc & `crop` sạch *baked pillarbox* (giữ nguyên quyền chọn cỡ cảnh của Đạo diễn):**
    - Mọi clip `VF-*` (gồm cả `Opening Title` `S04` và Short `S07/S10`) bị nướng sẵn dải đen hai bên phải được crop bỏ viền đen chết để phủ **`100%` khung màn hình**.
    - **Không diễn giải `Subject First` thành bắt buộc `Wide Shot` / full-screen cho mọi cảnh:** đạo diễn chủ động chọn `CU` (cận chi tiết khám phá), `MS` (trung cảnh siết chủ thể) hoặc `WS` (toàn cảnh/full-screen) theo nhịp kể; `Subject First` chỉ cấm thu nhỏ ảnh vào thẻ hộp hay để viền trang trí thừa.
    - Với **ảnh chân dung dọc (`AR < 1.15`) hoặc ảnh cần giữ chiều cao nguyên bản** (`VA-06`, `VA-08`, `VA-15`, `VA-19`, `VA-27`, `VA-29`) trên khung `16:9`: đặt ở **chiều cao tối đa (`~940–1080 px` không hộp viền)** kết hợp dải chuyển mềm (`gradient feather`) hòa thẳng vào nền tối `#0E1217` hoặc clip cùng bối cảnh (tuyệt đối không dùng clip khác lực lượng/sự kiện làm nền), không thu nhỏ vào hộp thẻ.
    - Trên **Short `9:16` (`1080 px` rộng)**: **mọi ảnh và đoạn phim lưu trữ ngang** (`Flying Banana`, `H-21`, `CH-47`, `AH-1G`, `CH-54`) phải **mở tràn `100%` bề ngang `1080 px`** theo đúng tỷ lệ gốc (giữ nguyên cả hai đầu cánh quạt, tuyệt đối không thu nhỏ thành ô hộp giữa màn hình), phủ gradient tối mượt ở mép dưới để đặt tựa chữ lớn trực tiếp lên rìa khung; **cấm nhét thẻ nằm ngang vào khung dọc** để chừa khoảng trống chết.
  - **Bảo toàn Hình khối Hiện vật & Chống Xén Mất Nhận diện (`Whole-Silhouette & Anti-Overcrop Gate`, `2026-12-15`):**
    - Mọi shot giới thiệu, gọi tên hoặc đối chiếu một phương tiện/hiện vật (`H-21`, `UH-1`, `CH-54`, `CH-53`, `HH-3E`, `Mi-4`, `Mi-6`) bắt buộc **giữ trọn dáng nhận diện đặc trưng** (mũi buồng lái, đỉnh cụm rotor, lưng rỗng `CH-54`, đuôi/càng đáp hoặc toàn bộ khung thiết kế đang nói). Tuyệt đối không dùng `crop_box` cực đoan để né xe cộ/vật thể hiện đại ở rìa nếu vết cắt xén biến máy bay thành một mảng tôn kim loại hay góc cửa trống vô nghĩa; xử lý vật thể thừa ở rìa dưới bằng **chuyển tối mượt (*soft ground feathering*)** và nền tối `#0E1217`.
    - **Cấm `fit_cover` / `crop_l` tùy tiện trên ảnh dọc (`AR < 1.0`) và ảnh siêu rộng (`AR > 2.2`):** Phải bọc qua giường ảnh toàn khung (*aspect-preserving cinema bed*) có rìa chuyển mềm; với ảnh có khoảng trời/công trình thừa ở trên (`VA-06`, `VA-20`, `VA-21`), neo vùng lấy nét đúng vào cụm khí tài (`y` thân máy bay) để không hất khí tài ra khỏi mép dưới hoặc trên.
    - **Cụm mở đầu liệt kê nhanh `>= 3` khí tài (`<= 7 s`):** Thay chuỗi cắt nhảy `1.5–2 s`/cảnh bằng **chia màn hình đối chiếu tiến dần (*3-Screen Progressive Triptych*)**, trong đó mỗi ô cột hiển thị **trọn thân mũi–đuôi** của từng khí tài theo đúng tỷ lệ thay vì cắt đầu/đuôi để nhét vừa cột dọc hẹp.
    - **Quy trình Sửa lỗi Hình & Dựng QC (`Image A/B -> 1 fps QC Review -> Final 30 fps`):** Vì dựng trọn bộ `video-make` ở `30 fps` mất `15–30+ phút`, mọi vòng sửa bố cục/crop sau lỗi hoặc góp ý của Owner **bắt buộc phải xuất và soi `Image A/B` trong vài giây trước**; khi cần xuất video toàn tập chỉ để rà QC hình/chữ/khung hình từng giây, ưu tiên mức **`1 giây / 1 frame (1 fps)`** (`nhanh gấp ~30 lần`, thay vì render đủ `30 fps`) và chỉ chạy `30 fps` ở bước `final` *(ghi chú hiện trạng: `vidkit --quality preview` hiện đang chạy `480p @ 10 fps` chứ chưa có cờ `1 fps` riêng, nên dùng `--quality preview` / ảnh A/B từng giây hoặc bổ sung `--draft-fps 1` vào `vidkit` khi được Owner duyệt)*. Chỉ dựng bản `final` sau khi `100%` ảnh A/B & vòng QC đã đạt.
  - **Typography hòa quyện & không lặp lời dẫn (*Cinematic Typography*):** Tiêu đề & số liệu đặt thẳng trên dải chuyển tối của ảnh/canvas, tiết lộ theo diễn tiến lời dẫn (`Progressive / Layer Reveal`), giảm tối đa các đoạn tóm tắt trên hình lặp lại nguyên ý narrator đang đọc, và không dùng viền vàng, hộp bo góc hay gạch trang trí máy móc.
- **Quy chuẩn bản đồ tối chiến thuật (`CH-12`, `[RULE-06-MAP-SELF-EXPLANATORY]`):** Mọi bản đồ `map-journey` dựng từ dữ liệu vector chuẩn (`Natural Earth ne_50m`) theo **phong cách tối chiến thuật**: biển đêm `#0E151E -> #090D12`, đất liền `#141B23`, bờ biển vàng đồng `#D2A354` phát sáng dịu, lưới kinh–vĩ tuyến `1px` kèm nhãn tọa độ, biên giới nét đứt, vòng xung định vị, thước tỷ lệ `km`, thẻ hồ sơ bán trong suốt tối (`rgba(13,18,24,0.82)`), Hoàng Sa/Trường Sa & tên biển theo [D-147](../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md), tự hiểu khi tắt tiếng và có chuyển động/xung nhẹ (tránh đè phụ đề & vùng an toàn `9:16`). Tuyệt đối không vẽ bản đồ thủ công trên nền kem đặc.
- **Khung kiểm chứng `QG-6`:** Mọi bản dài `16:9` bắt buộc xuất và kiểm **moving preview liên tục `60–90 s`** (cùng clip minh họa diễn tiến cho các cảnh dữ kiện/so sánh/hiện vật trọng điểm nếu nằm ngoài `90 s` đầu, có nhịp đọc/giọng thật & phụ đề). Mọi bản ngắn `9:16` bắt buộc xuất và kiểm **toàn bộ video dọc `~50–65 s`** (cả lúc bật tiếng lẫn tắt tiếng). Không chốt `QG-6` chỉ bằng contact sheet ảnh tĩnh; một khung đẹp đứng im thiếu diễn tiến hợp lý trong chuỗi vẫn **CHƯA ĐẠT `QG-6`**.
- **Biên đạo Diễn tiến Thị giác theo Thời gian (`Visual Choreography & Motion Storyboard`, 2026-12-14):**
  1. **Bốn cấp độ Đạo diễn Chuyển động (*4 Levels of Motion Direction*):**
     - *Level 1 — Static Display:* Hiện ảnh và đứng im hoàn toàn.
     - *Level 2 — Cosmetic Motion:* Pan, zoom, fade, Ken Burns máy móc — chỉ làm đẹp bề mặt hoặc vượt `LINT-STILL`, **không** tự động là kể chuyện và **không** được coi là đạt chất lượng đạo diễn.
     - *Level 3 — Visual Discovery:* Dẫn mắt tới chi tiết, mở rộng ngữ cảnh, tiết lộ dữ kiện đúng lúc theo câu chữ.
     - *Level 4 — Visual Storytelling:* Hình ảnh tự phát triển câu chuyện bằng đối chiếu, phát hiện, chuyển trạng thái và hồi đáp. **Ưu tiên mặc định `Level 3–4`** ở mọi cảnh/chuỗi có cơ hội khám phá.
  2. **Quy trình 5 bước bổ sung bước Biên đạo (*Motion Storyboard*):** `Script & Visual Purpose -> Master Frame (Art Direction) -> Motion Storyboard (Visual Choreography) -> Asset Separation & FX Selection -> Moving Preview Audit`. Sau `Master-Frame-First` và **trước khi chọn FX**, phải thiết kế diễn tiến thời gian của các shot/chuỗi cần phát triển với 5 trạng thái (bỏ qua trạng thái không hợp ý đồ): **Initial State** (người xem thấy gì đầu tiên?) $\rightarrow$ **Visual Development** (gì thay đổi trong lúc kể?) $\rightarrow$ **Discovery** (người xem tự nhận ra thông tin/ý nghĩa mới nào?) $\rightarrow$ **Final State** (kết ở đâu?) $\rightarrow$ **Transition Motivation** (vì sao cắt sang cảnh kế tiếp?).
  3. **9 Ngôn ngữ Diễn tiến (*Motion Must Serve Discovery*):** *Progressive Reveal* (bản đồ/thẻ mở từng lớp theo nhịp kể như `0–3s Establish -> 3–5s Focus -> 5–8s Context -> 8–12s Discovery` thay vì đổ toàn bộ chữ ở giây `0`), *Focus Transfer*, *Spatial Reveal* (từ chi tiết mở ra toàn cảnh hoặc ngược lại để lộ tỷ lệ/hình dáng), *Sequential Comparison* (hiện `A` rồi `B` rồi mới ghép đối chiếu), *Layer Choreography*, *Data Development* (biểu đồ/trục tăng dần theo từng mốc kể), *Footage Montage*, *Match Cut*, và *Motivated Stillness*. **Cấm đổ toàn bộ dữ kiện lên frame `0`** khi có thể khám phá tuần tự, và **không giới hạn thiết kế bởi danh sách FX cũ** (nếu cần tư liệu/góc nhìn đúng hơn cho nhận diện hiện vật, ưu tiên tìm bổ sung thay vì thỏa hiệp bằng ảnh sai trọng tâm).
  4. **Bảo vệ Khoảng lặng Có chủ đích (*Preserve Motivated Stillness*):** Cho phép và khuyến khích đứng yên có chủ đích khi cần thưởng thức hiện vật, đọc văn kiện hoặc lắng nghe trích dẫn nhân văn; **không** ép mọi cảnh phải nhúc nhích liên tục. Vẫn nghiêm cấm tuyệt đối *skeletal animation*, *2.5D warp* và tạo chứng cứ lịch sử giả.

---

## 2. Hai Hướng Triển khai Thị giác theo Trục Nội dung (Visual Direction)

| Hướng triển khai | Hệ thống chất liệu thị giác trọng tâm |
| :--- | :--- |
| **A. Military Documentary** | Bản đồ tác chiến ba cấp ([D-108](../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)), sơ đồ lực lượng/tuyến di chuyển, văn kiện/điện tín giải mật, ảnh/phim phương tiện & chiến trường, đồ họa tương quan lực lượng. |
| **B. Human Documentary** | Ảnh chân dung lịch sử, thư từ, nhật ký, hồ sơ hộ tịch/nhà tù, hình ảnh không gian sống & di tích (`T1`, `T2`, `T6`), trục thời gian đời người và hiện vật cá nhân. |
| **C. Illustrated Military Field Guide (`D-215` Trụ cột 01)** | Ảnh hiện vật bảo tàng rõ nét, bảng đối chiếu chuẩn ngoại hình `T1/T4/T6`, phục dựng màu kỹ thuật `T8` gắn nhãn `"Technical reconstruction"` (`Q-044`), thẻ phân loại & bản đồ nguồn gốc lịch sử — giữ bản sắc trải nghiệm riêng cho từng chương và tuyệt đối phi thao tác. |

---

## 3. Hướng Triển khai Âm thanh theo Định dạng (`Audio Direction V3`)

### 3.1. Ma trận Sử dụng Chất liệu Âm thanh theo Trục Nội dung
| Nhóm chất liệu âm thanh | Phim Tác chiến (*Military*) | Phim Con người (*Human*) |
| :--- | :---: | :---: |
| **Radio VHF, điện tín Morse, teletype, sonar** | **Phù hợp** | Chỉ dùng khi bối cảnh liên quan trực tiếp |
| **Âm thanh cơ giới, tàu chiến, chiến trường** | **Phù hợp** | Chỉ dùng khi bối cảnh cần |
| **Không khí nhà tù, đường phố, làng quê, gia đình** | Tùy dự án | **Phù hợp** |
| **Khoảng lặng room tone `-36 dB`** | **Phù hợp** | **Phù hợp** |
| **Nhạc dây trầm, cello, âm hưởng trầm tư** | **Phù hợp** | **Phù hợp** |
| **Âm thanh thiết kế (*Designed sound*)** | Dùng có kiểm soát | Dùng có kiểm soát |

### 3.2. Chuẩn Kỹ thuật Âm thanh & Nhịp Nhạc/Khoảng lặng (`WORKFLOW-06/08 V3`)
1. **Không đánh tráo âm thanh thiết kế thành bản ghi lịch sử ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)).**
2. **Ngưỡng Mastering Bắt buộc:** Integrated **`-14.0 LUFS (±1.0 LUFS)`** và True Peak **`≤ -1.0 dBFS`** (`pack.json` đặt mục tiêu `-14.2 LUFS / -2.0 dBTP`).
3. **Nhạc nền, Room Tone & Kỷ luật SFX (`Audition First — Sound as Storytelling`):**
   - Nhạc và SFX có sẵn trong kho chỉ là **ứng viên để nghe thử (`audition`), không mặc định đạt chất lượng chỉ vì nằm trong kho**. Nếu nhạc kho không đạt cảm xúc tiết chế, bị lặp cơ khí ở chương dài (`90s` lặp qua `>3 phút`), hoặc thiếu phrase phù hợp, cho phép đề xuất tạo cue mới có điều kiện trong `06b §2b` (`D-100`, `D-039`) để Owner duyệt trước khi sản xuất.
   - **Cấm lạm dụng SFX mặc định (Ban Reflexive SFX):** Không mặc định gắn `SFX-51` (*shutter*) mỗi lần đổi ảnh, `SFX-04` (*tick*) cho mọi thẻ dữ kiện, `SFX-05` (*card-close*) hay `SFX-48` cho mọi điểm chuyển chương, hoặc `SFX-12` (*hit-low*) tạo bi kịch giả (đặc biệt trên tư liệu lịch sử/di tản và câu trích dẫn con người). `SFX-25` (*room tone*) chỉ chèn ở các khoảng nối/lặng cần thiết thay vì phủ máy móc suốt cả phim khi đã có nền nhạc.
   - Giữ nhạc nền dưới giọng đọc trong dải `12–26 dB` ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), [D-138](../../../Decisions/D-138_all-channels-music-range-12-to-26.md); `pack.json` `bed_default_db: 6.0` là mặc định, `VP-016_en` thử nghiệm `below_db: 3` chờ Owner kiểm điện thoại `HG-3`). Mức `dBFS` chỉ là điểm khởi đầu gain staging, **không** đánh đồng thành `LUFS`; chỉnh cuối theo tai nghe mono/loa điện thoại và máy đo `ebur128`.
   - **Profile A (Short `9:16`):** Giữ một mạch nhạc gọn cho cả Short (đổi sắc thái theo nhịp câu thay vì ngắt cue vặt), có thể giữ khoảng lặng mở `0–0.5 s` và lặng kết sạch ở end card.
   - **Profile B (Long `16:9`):** Xây dựng **đường cong năng lượng theo chương**, thêm pause thở/chuyển chương (~`2–3 s` như `VP-039_en` ở nơi phục vụ nhịp nghĩ, **tuyệt đối không** lấp hold thừa hay loop video chỉ để kéo dài giây), và reprise motif âm thanh ở phần kết nếu hợp hòa âm.

---

## 4. Chỉ dẫn Giọng đọc & Chuẩn TTS (`Voice Direction V3`)

### 4.1. Bản sắc Giọng đọc theo Trụ cột & `Synthesis Rule`
- **Trụ cột 02–04 (Battle Timeline, Analysis, Memory):**
  > *"Authoritative, gripping, cinematic, and grounded in the record."*
- **Trụ cột 01 — *Military Encyclopedia* (`D-215`, `SRC-586`):**
  > *"Curious, knowledgeable, observant, conversational, lightly witty, respectful, and historically independent."*
  *(Hóm hỉnh nhẹ nhàng trước sự kỳ lạ trong thiết kế/quy trình; **tuyệt đối không** đùa cợt trên thương vong, đau khổ hay bi kịch con người; là lối kể chuyện dẫn dắt có lời bình tự nhiên — **không phải** phim tài liệu quan sát câm không VO.)*

- **Quy tắc Tổng hợp với `WORKFLOW_05` (`SRC-588`):** Theo bản sắc [CH-7](../Channel/Editorial-and-Trust.md#12-ch-7--lưỡi-dao-biên-tập--hai-hệ-thống-kể-chuyện) và kiểm nhịp bằng bàn đọc `1x` với nhạc tạm. Biến thiên độ dài câu tự nhiên theo suy nghĩ; **không ép tốc độ đọc hay `retime` giọng vừa timecode** (đo take thật trước rồi mới chỉnh thời lượng hình/timeline). Người kể giữ khoảng cách với tư liệu, không nhập vai nhân chứng, không đùa ngay sau nhịp kể hậu quả con người, và chỉ tạo tiếng động môi trường mang tính `designed sound` (không giả âm băng ghi âm lịch sử).
- **Quy chuẩn Hồ sơ Giọng đọc (`05b`), TTS Tag & `video-retime` (`SRC-153`, `SRC-590`):**
  - Mọi `05b_VOICE_PRODUCTION.md` phải cung cấp đủ **mô tả để AI tạo giọng và phối cảnh âm thanh**, không chép rập khuôn từ tập khác: (1) bảng thông số model cụ thể (`Eleven v4` — model đang dùng theo `D-006`/`D-025`, hoặc model khác do Owner chốt — kèm `Speed/WPM`, `Stability`, `Similarity Boost`, `Style/Exaggeration`, `Speaker Boost`) + **Bản mô tả Đạo diễn Giọng & Âm thanh tổng tập (`Brief`)**; (2) cột `/IPA/` + trọng âm viết hoa trong bảng phát âm; (3) cột sắc thái ngắn từng câu trong bảng `§3b` (`D-212` `T01..Tnn`, giữ `100%` chữ sạch không tag `[ ]`) và phần `§4` tách thành **mỗi câu một khung `` ```text `` riêng (`T01..Tnn`) xếp theo từng Beat (`B01..Bnn`)** (kèm `Chỉ dẫn giọng AI` & `Âm thanh nền` ở đầu mỗi Beat, đặt **ngoài** khung `` ```text ``) để gen đúng `1` câu = `1` file và chèn khoảng nghỉ dễ dàng trên timeline (`D-212`).
  - **Ranh giới thẻ diễn xuất & `strip_voice_tags.py`:** Chỉ dùng dấu câu tự nhiên (`—`, `…`, xuống dòng) và Audio Tags hợp lệ của **`Eleven v4`** (`[thoughtfully]`, `[quietly]`, `[curious]`, `[sober]`, `[solemnly]`, `[somber]`, `[measured]`, `[conversational]`, `[warmly]`...); **tuyệt đối cấm** nhúng `<break>` SSML, `[pause x.xs]` hay bất kỳ `BANNED_TAGS` nào trong `.github/scripts/strip_voice_tags.py` (`inhales deeply`, `sighs`, `annoyed`, `serious` — thay `[serious]` bằng `[sober]` / `[solemnly]` / `[quietly]`). Nếu các khung câu rời `§4` gắn Audio Tags trực tiếp cho `Eleven v4`, bắt buộc giữ `§3b` (`T01..Tnn`) sạch `0` tag làm baseline `D-212`, khai báo rõ danh sách `--allow="..."` ngay trong `05b §3`, và kiểm qua cả `strip_voice_tags.py --markdown --check --allow="..."` lẫn đối khớp `AA-22` từng câu sau khi bóc sạch tag `[...]`. Mọi khoảng lặng `>= 0.8 s` tách ra bảng/ghi chú `video-retime` riêng trong `05b`.

### 4.2. Thông số Nhịp đọc theo Định dạng (`FORMAT VOICE & PACING PROFILES`)

| Thông số Giọng & Nhịp | Profile A: Short `9:16` (`60–130 s`) | Profile B: Long `16:9` (`Natural Runtime` · `D-163`) |
| :--- | :--- | :--- |
| **Độ dài câu** | Ưu tiên câu nói dễ nắm trên feed. | Thay đổi độ dài theo ý và nhịp nghe. |
| **Tốc độ đọc mục tiêu (`WPM`)** | Tiếng Anh: **`160–180 WPM`** · Tiếng Việt: **`150–170 WPM`** (hoặc tốc độ thực của giọng Shorts đã chốt). | Tiếng Anh: **`130–155 WPM`** (mốc đo thực tế giọng *Chuck Miller*: **`~148–150 WPM`**) · Tiếng Việt: **`120–145 WPM`** (hoặc mốc ngách `140–150 WPM`). |
| **Khoảng lặng** | Dùng khi giúp người xem đọc hình hoặc thấy sức nặng của một chi tiết. | Dùng khi giúp quan sát, nghe lời chứng hoặc suy ngẫm. |
