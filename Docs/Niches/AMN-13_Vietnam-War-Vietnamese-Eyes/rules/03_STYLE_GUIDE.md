# Tầng 0D — Quy chuẩn Phong cách Thị giác & Âm thanh (Visual & Audio Identity)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Ghi đè đồng bộ chuẩn hệ thống `V3` ngày 2026-11-25, đồng bộ *Field Guide* `SRC-586`/`SRC-588`, cập nhật [D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md) `2026-12-14` & [SRC-632](../Sources.md) `2026-12-15` khóa nền **Dark Cinematic** linh hoạt toàn ngách & chống *Container Addiction*, căn cứ [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md))
- **Hồ sơ gốc:** [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/FX-Catalogue.md`](../Channel/FX-Catalogue.md), [`../Channel/Art/`](../Channel/Art/)

---

## 1. Nhận diện Thương hiệu Chung Toàn Kênh (Unified House Style)

Hai trục nội dung (*Military History* và *Human Stories*) **dùng chung một bản sắc thương hiệu duy nhất** ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):

### 1.1. Bảng màu Đồng Chiến Trận (Battlefield Bronze, `CH-8`, [D-110](../../../Decisions/D-110_amn13-visual-and-technical-pack-properties.md)) & Nền Tham Chiếu Dark Cinematic ([D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md))
- **Hệ nền chuẩn toàn ngách (`D-217` — Dark Cinematic):** Nền phim/tư liệu lưu trữ chuyển động phủ tối **Obsidian Scrim `75%`** (mốc tham chiếu `(9, 12, 18)` ở độ mờ 75% — **điều tiết linh hoạt theo độ sáng từng tư liệu để ưu tiên đọc rõ chủ thể, không áp cứng `75%` mọi cảnh**) hoặc nền than `#0F1216`, kết hợp typography `SourceSerif4` / `BeVietnamPro` và bảng màu Đồng Chiến Trận (*trắng ngà `#F2EEE4` / `#F2EFE6`, vàng đồng `#D6A84E`, xám `#969BA3`, đỏ điểm nhấn `#E0523C` / `#c0392b`*). **Khóa làm nền tảng tham chiếu chính thức toàn ngách `AMN-13` (không thiết kế lại từ đầu nữa).**
- **Tôn trọng vật liệu thật của tư liệu (`SRC-586`):** Khi hiển thị hiện vật chụp tại bảo tàng khác nhau hay văn kiện giấy lịch sử gốc, **tuyệt đối không** ép đồng nhất ánh sáng hay chất liệu gỗ/kim loại giả tạo giữa các hiện vật; giữ vật liệu thật sạch sẽ và đảm bảo phụ đề cùng `source-tag` đủ tương phản.
- **Bốn nguyên tắc tiến hóa bắt buộc (`D-217`, mẫu minh họa trong [`Best-Practice-Visuals/README.md`](../Channel/Best-Practice-Visuals/README.md) `BP-01..BP-05`):** (1) **Subject First** — chủ thể lịch sử quan trọng hơn khung chứa, phóng ở tỷ lệ lớn nhất có thể (`BP-05`); (2) **Less UI, More Cinema** — giảm thành phần trang trí không có chức năng; (3) **Visual Choreography** — biên đạo tiết lộ hình ảnh theo thời gian khớp lời dẫn (`Observe` $\rightarrow$ `Investigate` $\rightarrow$ `Discover` $\rightarrow$ `Reflect`); (4) **Visual Variety** — giữ chung bản sắc nhưng không đồng nhất bố cục hay mật độ chữ suốt `8–10` phút.

- **Bố cục và motif:** Ưu tiên chi tiết vật chất, tương quan không gian và việc đặt hồ sơ cạnh thực tế được ghi nhận. Mỗi lần lặp một hình hoặc âm nên giúp người xem thấy thêm một ý nghĩa. Chọn ký hiệu, ánh sáng và âm sắc phù hợp bản sắc từng chương (không lặp một khuôn hình duy nhất cả tập). Xem CH-7 và [D-167](../../../Decisions/D-167_amn13-investigative-cinematic-identity.md).

### 1.2. Typography, Phụ đề, Vùng an toàn & Nhịp cắt theo Định dạng (`WORKFLOW-06 V3`)
- **Khung hình chuẩn:** `16:9` (`1920×1080`) cho phim dài; `9:16` (`1080×1920`) cho Shorts/Reels.
- **Vùng an toàn `9:16` (Profile A):** Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/nhãn ngoài phụ đề trong khung thoáng **`top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`)** để không bị giao diện Shorts/Reels che khuất.
- **Typography lịch sử:** `SourceSerif4` / `Cinzel` / `Playfair Display` hoặc `Courier New` cho thẻ hồ sơ, tựa đề `editorial-title`, niên biểu và trích dẫn.
- **Phụ đề:** `Be Vietnam Pro` hoặc `Inter`. Trên bản dài `16:9` không đốt phụ đề vào `.mkv` (chỉ giao `.srt` rời sạch `<= 40` ký tự/dòng); trên bản ngắn `9:16`, `pack.json` cấu hình `size: 80` ($\approx 45\text{ px}$ thực tế ở `1080×1920`), `bottom: 0.705` ($\approx 1354\text{ px}$ — trên vùng UI đáy `bottom >= 28%` `1382 px`), `max_chars: 33`, và gắn kèm track `*_CC_youtube.srt` để không chồng hai lớp phụ đề.
- **Chính tả hiển thị tách khỏi chữ đọc âm TTS (`EPIC-045A`, đo ở `VP-039_en`):** `05b_VOICE_PRODUCTION.md` được phép dùng chính tả đọc âm cho giọng (`"A-K-forty-seven"`, `"M-fourteen"`, `"P-P-Sh-forty-one"`, `"nineteen sixty-two"`), nhưng `"text"` trong `timeline.json` (nguồn của `.srt`) phải là chính tả tiếng Anh chuẩn (`AK-47`, `M14`, `PPSh-41`, `1962`). Cách kiểm nằm ở [`WORKFLOW_08`](../../../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md) Step 2; câu còn dạng đánh vần thì sửa ở `timeline.json`, không sửa `05b`.
- **Nhãn trích dẫn nguồn trên hình (`CH-9`):** Trên bản dài `16:9` đặt `source-tag` rõ ràng không che chủ thể; trên bản ngắn `9:16` dùng `FX-19` `source-tag` (`panel: false`, `size: 40–42` $\approx 23\text{ px}$, `y: 0.123` $\approx 236\text{ px}$, `x: 0.067` = `72 px`) nằm gọn trong vùng an toàn `top >= 12%` (`>= 230 px`), tách biệt khỏi tiêu đề plate (`y >= 305 px`).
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
- **Vượt qua lặp lời thoại, chống *Container Addiction* & 6 Ngôn ngữ Trải nghiệm (`Visual Purpose`, `Best-Practice-Visuals`, `[D-217]`, `[SRC-632]`, `[SRC-633]`):** Mỗi shot phải gắn nhãn mục đích (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`). **Dark Cinematic là ngôn ngữ biên tập, không phải bộ khung cứng bắt mọi tư liệu chui vào.** Ưu tiên kể bằng chuyển động thật; với ảnh tĩnh khi chuyển sang ý mới, đổi asset, crop dẫn mắt hoặc đồ họa chứng cứ có ý nghĩa (**không** bắt buộc zoom mọi ảnh, **không** giữ hình đứng im thiếu thiết kế). **Tuyệt đối cấm:** (a) dùng hộp chữ `info-card` lặp lại hoặc tóm tắt nguyên ý lời thoại đang đọc; (b) đóng khung hộp chữ nhật trang trí quanh hiện vật đơn lẻ, phủ khung giấy/thẻ quanh mọi tư liệu, hoặc tách màn hình thành nhiều container rời kiểu PowerPoint dashboard; (c) ép chữ nhỏ dày đặc trên thẻ nguồn (`Selected Sources` cần giữ chữ đủ lớn, thoáng để đọc trong thời lượng ngắn). Với hiện vật đơn hoặc đối chiếu cặp vật thể có chú thích, có thể dùng **một canvas thống nhất** (`tiêu đề + 1 đường kẻ mảnh + cutout chủ thể lớn trên nền phù hợp + chú thích gọn`, xem `BP-05` — **không bắt buộc khóa scrim `75%` hay kẻ vàng ở mọi cảnh** khi nền tự nhiên đã đủ rõ chủ thể); **chỉ giữ khung chứa** cho bảng so sánh nhiều cột, văn kiện lưu trữ gốc (`Tracing the Source`) hoặc sơ đồ quan hệ mở dần theo lời dẫn (`Lineage`). Mọi bản dài tiếng Anh tham chiếu [`Channel/Best-Practice-Visuals/`](../Channel/Best-Practice-Visuals/README.md) (`BP-01..BP-05`) và chủ động xen kẽ `6` trải nghiệm (*không ép tỷ lệ % cứng*, chọn theo nội dung): **`Full-frame Archive`**, **`Cinematic Exhibition`**, **`Analytical Editorial`**, **`Archival Discovery`**, **`Visual Montage`**, **`Human Reflection`**.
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
- **Toàn bộ video lưu trữ giữ nguyên tỷ lệ gốc (`footage-clip` `fit: "contain"`):** Không crop ép clip 4:3 / ~3:4 sang 16:9; với nguồn độ phân giải thấp (`320×240`), ưu tiên tải bản master `.mpeg` phân giải cao trước Tầng 6 hoặc mở rộng vùng hình hợp lý trên nền Dark Cinematic, **không ép thu nhỏ vào khung hộp hay upscale giả chi tiết**.
- **Quy chuẩn bản đồ (`CH-12`, `[RULE-06-MAP-SELF-EXPLANATORY]`):** Mọi bản đồ `map-journey` phải **tự hiểu được khi tắt tiếng** (tiêu đề/thẻ mục đích, nhãn có ngữ cảnh, phạm vi/thước tỷ lệ & nguồn, biên giới đất liền nét đứt, Hoàng Sa/Trường Sa & tên biển theo [D-147](../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)) và **bắt buộc có animation** (`descend_from`, push/zoom, tuyến đường chạy, vùng sáng xuất hiện theo nhịp lời).
- **Long-Form Motion Audit tại `QG-6`:** Mọi bản dài `16:9` bắt buộc xuất và duyệt **`60–90 giây` moving storyboard preview** (`1` trích đoạn liên tục hoặc tối đa `2` trích đoạn kiểm thử phần thân giải thích & chuyển tông, tổng `60–90 s`, có lời dẫn nháp/thật và một lớp phụ đề, kèm điểm cắt vào/ra) trước khi sang `QG-7` (`Short 9:16` ghi `N/A — Short`).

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
1. **Không đánh tráo âm thanh thiết kế thành bản ghi lịch sử ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [`SRC-633`](../Sources.md)).** Với phim lưu trữ câm (`-an`, không có track âm gốc), mặc định **không** dựng giả tiếng động cơ, xích xe, súng hay radio đồng bộ như âm thu tại hiện trường; chỉ dùng texture trừu tượng, nhạc nền hoặc âm giấy/không gian tiết chế khi phục vụ nhịp kể.
2. **Ngưỡng Mastering Bắt buộc:** Integrated **`-14.0 LUFS (±1.0 LUFS)`** và True Peak **`≤ -1.0 dBFS`** (`pack.json` đặt mục tiêu `-14.2 LUFS / -2.0 dBTP`).
3. **Nhạc nền & Room Tone:**
   - Giữ nhạc nền dưới giọng đọc trong dải `12–26 dB` ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), [D-138](../../../Decisions/D-138_all-channels-music-range-12-to-26.md); `pack.json` `bed_default_db: 6.0` là mặc định, `VP-016_en` thử nghiệm `below_db: 3` chờ Owner kiểm điện thoại `HG-3`).
   - Kiểm tra âm thanh liền mạch. Room tone khoảng `-36 dB` (`SFX-25`) là một lựa chọn. Nếu chủ ý im lặng, ghi mục đích và vị trí trong Blueprint để phân biệt với lỗi âm thanh.
   - **Profile A (Short `9:16`):** Có thể thử mở âm trong `0–2 s` hoặc khoảng lặng `0.8–1.5 s`. Chọn theo cảnh.
   - **Profile B (Long `16:9`):** Có thể thử đổi sắc thái nhạc sau `~2–3 phút`, pause `1.0–2.5 s` hoặc cue kết `BGM-11` nếu phù hợp. Dùng motif âm để nối ý nghĩa qua các chặng.

---

## 4. Chỉ dẫn Giọng đọc & Chuẩn TTS (`Voice Direction V3`)

### 4.1. Bản sắc Giọng đọc theo Trụ cột & `Synthesis Rule`
- **Trụ cột 02–04 (Battle Timeline, Analysis, Memory):**
  > *"Authoritative, gripping, cinematic, and grounded in the record."*
- **Trụ cột 01 — *Military Encyclopedia* (`D-215`, `D-218`, `SRC-586`, `SRC-593`):**
  > *"Natural Amused Storyteller / Witty Historical Companion (Option C): curious, knowledgeable, conversational, genuinely delighted by historical surprises—using observational humor, dry wit, deadpan delivery, light irony, playful comparisons, humorous callbacks, and occasional natural amusement without a forced joke quota."*
  *(**Tuyệt đối giữ sự tôn trọng** đối với nạn nhân, thương vong, mất mát và đau khổ chiến tranh — không cười, không mỉa mai tại các đoạn như `B09`/`B17`/`B20–B21`; là lối kể chuyện dẫn dắt có lời bình tự nhiên theo mạch suy nghĩ liên tục — **không phải** phim tài liệu quan sát câm không VO, và **không** áp đặt cá tính này lên các ngách khác.)*

- **Quy tắc Tổng hợp với `WORKFLOW_05` (`SRC-588`, `D-218`):** Theo bản sắc [CH-7](../Channel/Editorial-and-Trust.md#12-ch-7--lưỡi-dao-biên-tập--hai-hệ-thống-kể-chuyện), kiểm liên tục qua **Cold Read** (bỏ tag/mã beat) & **Expressive Read** trước khi gắn tag, và kiểm nhịp bằng bàn đọc `1x` với nhạc tạm. Wording tự tạo cơ hội diễn xuất (cho phép *contractions*, câu hỏi tò mò, ngập ngừng tự nhiên, tương phản và *callback*); **không ép tốc độ đọc hay `retime` giọng vừa timecode** (đo take thật trước rồi mới chỉnh thời lượng hình/timeline). Người kể giữ khoảng cách với tư liệu, không nhập vai nhân chứng, không đùa ngay sau nhịp kể hậu quả con người, và chỉ tạo tiếng động môi trường mang tính `designed sound` (không giả âm băng ghi âm lịch sử).
- **Quy chuẩn Hồ sơ Giọng đọc (`05b`), TTS Tag & `video-retime` (`SRC-153`, `SRC-590`):**
  - Mọi `05b_VOICE_PRODUCTION.md` phải cung cấp đủ **mô tả để AI tạo giọng và phối cảnh âm thanh**, không chép rập khuôn từ tập khác: (1) bảng thông số model cụ thể (`Eleven v4` — model đang dùng theo `D-006`/`D-025`, hoặc model khác do Owner chốt — kèm `Speed/WPM`, `Stability`, `Similarity Boost`, `Style/Exaggeration`, `Speaker Boost`) + **Bản mô tả Đạo diễn Giọng & Âm thanh tổng tập (`Brief`)**; (2) cột `/IPA/` + trọng âm viết hoa trong bảng phát âm; (3) cột sắc thái ngắn từng câu trong bảng `§3b` (`D-212` `T01..Tnn`, giữ `100%` chữ sạch không tag `[ ]`) và phần `§4` tách thành **mỗi câu một khung `` ```text `` riêng (`T01..Tnn`) xếp theo từng Beat (`B01..Bnn`)** (kèm `Chỉ dẫn giọng AI` & `Âm thanh nền` ở đầu mỗi Beat, đặt **ngoài** khung `` ```text ``) để gen đúng `1` câu = `1` file và chèn khoảng nghỉ dễ dàng trên timeline (`D-212`).
  - **Ranh giới thẻ diễn xuất & `strip_voice_tags.py`:** Chỉ dùng dấu câu tự nhiên (`—`, `…`, xuống dòng) và Audio Tags hợp lệ của **`Eleven v4`** (`[thoughtfully]`, `[curious]`, `[dryly]`, `[engaging]`, `[intrigued]`, `[lightly amused]`, `[sober]`, `[solemnly]`, `[somber]`, `[reflective]`, `[measured]`, `[conversational]`, `[storytelling]`, `[observant]`, `[warmly]`, cộng `[chuckles]` — **đã audition thực tế trên `Eleven v4` `Chuck Miller` ngày `2026-12-14`**, chỉ dùng khi chi tiết phi bạo lực thực sự xứng đáng như *family tree*, tuyệt đối cấm trong đoạn thương vong/bi kịch); **tuyệt đối cấm** nhúng `<break>` SSML, `[pause x.xs]` hay bất kỳ `BANNED_TAGS` nào trong `.github/scripts/strip_voice_tags.py` (`inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed`). Mọi Audio Tag mới ngoài danh sách trên phải audition qua take thật và kiểm validator trước khi đưa vào allowlist. Giữ `§3b` (`T01..Tnn`) sạch `0` tag làm baseline `D-212`, khai báo rõ danh sách `--allow="..."` ngay trong `05b §3`, và kiểm qua cả `strip_voice_tags.py --markdown --check --allow="..."` lẫn đối khớp `AA-22` từng câu sau khi bóc sạch tag `[...]`. Mọi khoảng lặng `>= 0.8 s` tách ra bảng/ghi chú `video-retime` riêng trong `05b`.

### 4.2. Thông số Nhịp đọc theo Định dạng (`FORMAT VOICE & PACING PROFILES`)

| Thông số Giọng & Nhịp | Profile A: Short `9:16` (`60–130 s`) | Profile B: Long `16:9` (`Natural Runtime` · `D-163`) |
| :--- | :--- | :--- |
| **Độ dài câu** | Ưu tiên câu nói dễ nắm trên feed. | Thay đổi độ dài theo ý và nhịp nghe. |
| **Tốc độ đọc mục tiêu (`WPM`)** | Tiếng Anh: **`160–180 WPM`** · Tiếng Việt: **`150–170 WPM`** (hoặc tốc độ thực của giọng Shorts đã chốt). | Tiếng Anh: **`130–155 WPM`** (mốc đo thực tế giọng *Chuck Miller*: **`~148–150 WPM`**) · Tiếng Việt: **`120–145 WPM`** (hoặc mốc ngách `140–150 WPM`). |
| **Khoảng lặng** | Dùng khi giúp người xem đọc hình hoặc thấy sức nặng của một chi tiết. | Dùng khi giúp quan sát, nghe lời chứng hoặc suy ngẫm. |
