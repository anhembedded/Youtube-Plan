# Tầng 0 — Tôn chỉ Kênh & Lằn ranh Đỏ của Ngách (Niche Charter & Red Lines)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật đồng bộ hệ thống `V3` & [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) ngày 2026-11-25; cập nhật tách kênh tiếng Việt độc lập `Đọc Cổ Vật` ngày 2026-11-28 theo [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md))
- **Cơ chế ràng buộc:** Luật tối cao của ngách `AMN-8`; mọi kịch bản, bản thiết kế đạo diễn và quyết định sản xuất ở các tầng `WORKFLOW_01` đến `WORKFLOW_08` phải tuyệt đối tuân thủ. Thứ tự thẩm quyền: **`rules/` (`00..03`) $\succ$ Chuẩn cấp Ngách (`CH-6, CH-7, CH-9..17, AX-1..12`) $\succ$ Hồ sơ từng Kênh (`Channel/` hoặc `Channel-vi/`: `CH-1..CH-5`, giọng `CH-8`)**.
- **Hồ sơ kênh ngang hàng (thuộc Ngách `AMN-8`):**
  - **Kênh Tiếng Anh (`Objects of Asia`):** [`../Channel/README.md`](../Channel/README.md) (`CH-1`..`CH-5`, giọng EN)
  - **Kênh Tiếng Việt (`Đọc Cổ Vật`):** [`../Channel-vi/README.md`](../Channel-vi/README.md) (`CH-1`..`CH-5`, giọng VI)
  - **Chuẩn cấp Ngách dùng chung:** `CH-6`, `CH-7`, `CH-9`..`CH-17`, `AX-1`..`AX-12` (lưu tại [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md) và [`../Channel/README.md`](../Channel/README.md)).

## 0. Khối Biến Ràng buộc Hệ thống (Layer 0 Workflow Binding Block)
| Biến chuẩn hóa (`Layer 0 Key`) | Giá trị Khai báo cho Ngách `AMN-8` | Tầng Sử dụng Chính |
| :--- | :--- | :--- |
| **`TARGET_AUDIENCE`** | `Bilingual (International-EN & Domestic-VN)`: Kênh tiếng Anh quốc tế (khán giả toàn cầu yêu văn hóa/cổ vật châu Á) & Kênh tiếng Việt (khán giả Việt Nam tìm hiểu di sản; áp dụng quy chuẩn Hán-Việt/phiên âm & CTA không xin xỏ lộ liễu theo [`01_EDITORIAL_RULES.md` §4](01_EDITORIAL_RULES.md)) | Tầng 1, 3, 5, 7 (`AUDIENCE-CALIBRATION`) |
| **`SCOPE_BOUNDARIES`** | `[SCOPE-MAIN]`: Hiện vật bảo tàng và di sản văn hóa châu Á (cùng các nền văn hóa bản địa có giao thương/tương tác lịch sử xác thực) có ảnh/tư liệu miền công cộng hoặc giấy phép mở (`CC0` / Public Domain) từ các bảo tàng uy tín, nguồn gốc sạch trước 1970, đủ $\ge 2$ nguồn độc lập (`CH-6`); `[SCOPE-OUT]`: Hiện vật đang tranh chấp pháp lý nhạy cảm, không rõ xuất xứ/bản quyền hoặc thuyết âm mưu huyền bí vô căn cứ | Tầng 0, 1, 2, 7 (`SCOPE-BINDING`) |
| **`DUAL_AXIS_DEFINITION`** | `Macro Axis` (Bối cảnh thời đại, mạng lưới giao thương, lịch sử văn hóa, kỹ nghệ chế tác & hệ tư tưởng `Context` + `Insight`) ↔ `Micro Axis` (Vật chứng hiện vật cụ thể trong tủ kính `Surface` — kích thước, chất liệu, vết mòn, nét chạm — cùng con người/nhóm nghệ nhân tạo tác hoặc sử dụng nó) | Tầng 3, 4, 7 (`DUAL-AXIS`) |
| **`NICHE_HANDOFF_OVERRIDES`** | Lưu trữ nguồn chuẩn tại `Docs/Niches/AMN-8_Museum-Object-Stories/Evidence/`; lập `Episode-Research-Notes.md` truy vết nguồn, thẻ hồ sơ bảo tàng cuối video (`end-card`, không lời đọc và không gắn SFX ở thẻ kết theo [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)), câu hỏi mở neo vào chi tiết hiện vật ở lời kết & bình luận ghim (`CH-12`, `AX-9`) | Tầng 2, 5, 6, 7, 8 (`NICHE-HANDOFF`) |

---

## 1. Sứ mệnh & Mục đích Tồn tại (Mission & Purpose)

- **Sứ mệnh cốt lõi:** *"A new way of seeing"* — Giúp người xem học cách "đọc" hiện vật và di sản văn hóa qua những tầng ý nghĩa lịch sử, kỹ nghệ và nhân bản sâu sắc thường bị bỏ qua khi chỉ lướt qua tủ kính bảo tàng ([CH-6](../Channel/README.md)).
- **Giá trị khác biệt:**
  - Kể câu chuyện lịch sử thông qua **vật chứng cụ thể biết nói** (*Object-Led Narrative*), không giảng giải lý thuyết giáo điều khô khan.
  - Phân tầng giá trị 3 lớp (`CH-7`): `Surface` (Vẻ bề ngoài / Kích thước / Chất liệu / Dấu vết vật lý) $\rightarrow$ `Context` (Bối cảnh lịch sử / Không gian thời đại / Kỹ nghệ chế tác) $\rightarrow$ `Insight` (Một nhận thức nhân bản sâu sắc, độc đáo có thể mang về suy ngẫm hôm nay).

---

## 2. Đối tượng Khán giả Mục tiêu (Target Audience Profile)

- **Hồ sơ khán giả:** Người yêu văn hóa, lịch sử nghệ thuật, khảo cổ và triết học; thích khám phá những nghịch lý vật chất ẩn trong cổ vật thật với nhịp kể sắc gọn, thẩm mỹ cao và chiều sâu suy tưởng.
- **Thị trường mục tiêu:**
  - **Kênh tiếng Anh quốc tế (`en`):** Khán giả toàn cầu quan tâm tới cổ vật bảo tàng và di sản châu Á.
  - **Kênh tiếng Việt (`vi`):** Người Việt muốn thấu hiểu cội nguồn văn hóa và các hiện vật lịch sử tinh hoa qua ngôn ngữ tự nhiên, chuẩn xác thuật ngữ.
- **Phạm vi chủ đề (`[SCOPE-MAIN]` vs. `[SCOPE-OUT]`):**
  - `[SCOPE-MAIN]`: Hiện vật bảo tàng có hồ sơ lưu trữ chính thức (`Accession Number`, kích thước, chất liệu, niên đại), hình ảnh độ phân giải cao thuộc phạm vi công cộng (`CC0` / Public Domain) và đủ ít nhất 2 nguồn học thuật/bảo tàng độc lập ([CH-6](../Channel/Editorial-and-Trust.md)).
  - `[SCOPE-OUT]`: Hiện vật giả mạo, di vật bị cướp bóc đang trong tranh chấp pháp lý quốc tế gay gắt chưa có kết luận học thuật, hoặc các câu chuyện nguyền rủa/ngoài hành tinh phi lịch sử.

---

## 3. Sáu Lằn ranh Đỏ & Nguyên tắc Bất biến (`[RED-01]` đến `[RED-06]`)

Mọi cổng kiểm duyệt (`QG-1` đến `QG-8`) bắt buộc quét và chặn ngay lập tức bất kỳ vi phạm nào đối với 6 Lằn ranh Đỏ sau:

1. **`[RED-01]` — Cấm hiện vật xuất xứ bất hợp pháp hoặc khai thác nhạy cảm vô căn cứ (`CH-6`, `CH-12`):**
   - Chỉ chọn hiện vật có hồ sơ xuất xứ bảo tàng minh bạch; không khai thác các cổ vật đang trong tranh chấp hoàn trả nhạy cảm theo hướng kích động chia rẽ hoặc thiếu ngữ cảnh học thuật trung lập.
2. **`[RED-02]` — Cấm cổ vật giả, truyền thuyết đô thị & thuyết âm mưu phản khoa học (`CH-13`, [D-063](../../../Decisions/D-063_amn8-editorial-interpretation-layer-and-manifesto.md)):**
   - Tuyệt đối không đưa tin đồn, truyền thuyết nguyền rủa hay giai thoại chưa kiểm chứng (`U-n`) lên làm sự thật lịch sử (`F-n`). Câu hỏi nào khảo cổ học chưa có lời giải thì phải để ngỏ trung thực.
3. **`[RED-03]` — Cấm bịa đặt tâm lý & thêu dệt tiểu sử nghệ nhân/chủ nhân khuyết danh (`CH-16`, [D-102](../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md)):**
   - Tuyệt đối không hư cấu cảm xúc, suy nghĩ nội tâm (*"người thợ hẳn đã đau đớn"*, *"vị tướng cảm thấy cô độc"*) hoặc tự gán danh tính chủ nhân/mục đích chiến đấu khi hồ sơ bảo tàng không ghi nhận.
4. **`[RED-04]` — Cấm dùng ảnh AI đóng giả ảnh chụp hiện vật lịch sử có thật (`CH-5`, `CH-9`, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)):**
   - 100% hình ảnh hiện vật chính phải là ảnh chụp thật từ bảo tàng. Nghiêm cấm dùng AI sinh ảnh cổ vật giả để đánh lừa thị giác người xem.
5. **`[RED-05]` — Cấm sử dụng hình ảnh vướng bản quyền đóng khi chưa có phê duyệt của Owner (`CH-6`, [D-014](../../../Decisions/D-014_allow-cc0-museum-images.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)):**
   - Chỉ tự động sử dụng ảnh `CC0` / `Public Domain`. Mọi hình ảnh giữ bản quyền (`All Rights Reserved`, `CC BY-NC/ND`, ảnh chụp báo chí hiện đại) phải dừng lại báo cáo đỏ và xin quyết định của Owner.
6. **`[RED-06]` — Cấm giọng thuyết giảng bảo tàng khô cứng & cấm giật gân hóa sai lệch hồ sơ (`AX-1`, `CH-8`, `CH-15`):**
   - Cấm mở đầu video kiểu đọc nhãn tủ kính bảo tàng (*"Đây là hiện vật X tại bảo tàng Y..."*), cấm sao chép kịch bản kênh khác (100% kịch bản là sáng tác mới), và cấm dùng từ ngữ clickbait rẻ tiền phản bội giá trị thật của hiện vật.

---

## 4. Quyền Đạo diễn & Ba Cổng Kiểm duyệt Bất khả Xâm phạm của Owner

- **Không bóp cổ Đạo diễn (`RULE-03-CREATIVE-FEASIBILITY`):** Biên kịch và Đạo diễn được toàn quyền kiến tạo trải nghiệm thị giác và cảm xúc chạm tới người xem trong phạm vi dữ kiện thật; khi một ý tưởng vượt quá công cụ dựng sẵn có, phải gắn cờ `[TECH-REQUEST]` để nâng cấp công cụ hoặc trình Owner tại cổng duyệt.
- **Ba Cổng Phê duyệt của Owner (`Human Gates`):**
  - 🔴 **Human Gate 1 (`HG-1` — Sau Tầng 3):** Duyệt Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi xây dựng cấu trúc và viết kịch bản chi tiết.
  - 🔴 **Human Gate 2 (`HG-2` — Sau Tầng 7):** Duyệt gói tiền kỳ đã qua kiểm định độc lập 5 vai (`05_SCRIPT.md`, `06_VISUAL_STORYBOARD.md`, `07_REVIEW_REPORT.md`) trước khi thu giọng và kết xuất hoàn chỉnh.
  - 🔴 **Human Gate 3 (`HG-3` — Sau Tầng 8):** Nghiệm thu bản video `.mp4` thực tế trên thiết bị di động (`08_FINAL_QC.md`, `Publish-Pack.md`) trước khi xuất bản.

---

## 5. Mô hình Kinh doanh, Nền tảng & Chính sách Song ngữ (`D-172`)

- **Hai kênh ngang hàng trên 3 nền tảng:**
  - **Kênh EN (`Objects of Asia`, [`Channel/`](../Channel/README.md)):** YouTube (Long `16:9` & Shorts `9:16`), Facebook Reels và TikTok (tùy chiến lược phát hành).
  - **Kênh VI (`Đọc Cổ Vật`, [`Channel-vi/`](../Channel-vi/README.md)):** YouTube (Long `16:9` & Shorts `9:16`), Facebook Reels và TikTok.
  - Video dài `16:9` áp dụng **thời lượng tự nhiên theo nội dung & bằng chứng** ([D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md) — bỏ trần/sàn `8–15 phút`, giữ ghi chú `≥ 8 phút` cho *mid-roll ads*); Shorts `9:16` trung bình ~2 phút ([D-114](../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)).
- **Ba phạm vi đề tài & Nguyên tắc `Shared by default, override when necessary` ([D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md)):**
  - Mỗi video được gắn phạm vi thị trường ngay từ Tầng 1: **`Dual-market`** (EN + VI), **`Vietnamese-first`** (ưu tiên/chỉ VI), hoặc **`International-first`** (ưu tiên/chỉ EN). Không bắt buộc mọi video EN phải có bản VI và ngược lại.
  - Dùng chung mặc định `02_SOURCE_DOSSIER.md`, `assets/`, `BGM/`, `SFX/` và cấu trúc `01`/`03`/`04`/`06`/`06b`; khi một kênh cần Hook hoặc nhịp khác, chỉ ghi phần **override kèm lý do biên tập & phạm vi ảnh hưởng** thay vì nhân bản toàn tệp.
- **Tuân thủ chính sách:** Đầy đủ 5 dấu hiệu tin cậy (`CH-9`, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)), khai báo AI minh bạch theo thực tế giọng đọc ([D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)), kiểm tra bản quyền nội dung 100% trước khi xuất bản; lưu ý kiểm tra chính sách *Inauthentic / Reused Content* cho kênh VI ([`Q-036`](../../../README.md#5-open-question-register)).
