# Tầng 0 — Quy chuẩn Bằng chứng & Đạo đức Học thuật (Evidence Rules & Ethics)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật đồng bộ hệ thống `V3` & [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) ngày 2026-11-25, theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)

---

## 1. Hệ thống Phân loại Bằng chứng & Định danh Nguồn Đọc Tự nhiên (`F / I / H / U`)

Mọi dữ kiện đưa vào hồ sơ `02_SOURCE_DOSSIER.md` và kịch bản ngách `AMN-8` phải phân loại theo chuẩn `WORKFLOW-02/05`, ghi rõ **phạm vi chứng minh (`Entailment` & `Scope Boundary`: dữ kiện cấp nhóm hiện vật/tuyến đường vs. dữ kiện riêng của hiện vật trung tâm)** và chuẩn bị **Định danh nguồn nói tự nhiên (`Spoken Attribution Alias`)**:

1. **`F-n` (Fact — Sự thật vật lý & lịch sử đã xác thực):**
   - Dữ kiện từ hồ sơ bảo tàng chính thức (The Metropolitan Museum of Art, The Cleveland Museum of Art, British Museum, Bảo tàng Cố cung, Bảo tàng Lịch sử Quốc gia...), văn bia, văn bản cổ hoặc chuyên khảo học thuật đã qua phản biện (như Hearn 2008 cho cuộn tranh Nam tuần). Dữ kiện mục lục đơn thuần (`kích thước, chất liệu, mã nhập kho`) hợp lệ từ 1 hồ sơ bảo tàng chính thức; luận điểm lịch sử/tuyến giao lưu phức tạp cần đối chiếu nguồn độc lập hoặc tách rõ giới hạn.
   - Bắt buộc ghi rõ: Mã số lưu trữ hiện vật (`Accession Number`), kích thước thật (`cao × rộng × dày`), chất liệu, niên đại xác thực, nơi trưng bày và đường dẫn lưu trữ tại `Docs/Niches/AMN-8_Museum-Object-Stories/Evidence/`.
2. **`I-n` (Interpretation — Nhận định học thuật / Giám tuyển):**
   - Luận điểm phân tích về ý nghĩa biểu tượng, kỹ thuật chế tác hoặc mục đích sử dụng từ giám tuyển bảo tàng và các nhà nghiên cứu lịch sử nghệ thuật (tách rõ *nhận định giám tuyển* với *kết quả giám định khoa học trực tiếp*).
   - **Quy tắc `Spoken Attribution Alias` (`RULE-02-STORYTELLING-FUEL`, `RULE-05-LEVEL-FREEZING`):**
     - Gợi ý nhãn nói ngắn gọn khoảng **`<= 5 từ`** (ví dụ: *"giám tuyển tại Cleveland"*, *"hồ sơ bảo tàng Met"*, *"nhà sử học Maxwell Hearn"*), nhưng **ưu tiên tính rõ ràng & đúng chủ thể/thời điểm hơn giới hạn số từ cứng** (mở rộng tự nhiên hoặc gắn nguồn theo nhóm câu khi rút ngắn làm nhòe thông tin).
     - Khi viết kịch bản đọc to ở Tầng 5 (`05_SCRIPT.md`), tránh nhồi tên sách, năm xuất bản hay mệnh đề quan hệ lồng ghép kiểu Wikipedia làm gãy nhịp thở câu văn.
     - **Ví dụ chuẩn hóa trong `AMN-8`:**
       - ❌ **SAI (Văn dịch hồ sơ nặng nề):** *"Trên đỉnh chuôi dao là một chiếc đầu chạm khắc có vây nhô ra—một con cá mà các giám tuyển tại Bảo tàng Nghệ thuật Cleveland trong hồ sơ lưu trữ gợi ý có thể là cá hồi hoặc cá bơn."*
       - ✅ **ĐÚNG (Gãy gọn, tự nhiên cho tai nghe):** *"Trên đỉnh chuôi dao là một chiếc đầu cá có vây nhô cao. Giám tuyển tại Cleveland nhận định đó là cá hồi hoặc cá bơn."*
3. **`H-n` (Hypothesis — Giả thuyết lịch sử chưa ngã ngũ):**
   - Những phỏng đoán về lai lịch thất lạc, danh tính chủ nhân hoặc công năng chưa có chứng cứ quyết định.
   - Bắt buộc dùng ngữ khí giả định khách quan (*"Một giả thuyết cho rằng..."*, *"Các nhà khảo cổ vẫn để ngỏ khả năng..."*) và tuân thủ Tuyên ngôn Biên tập (`CH-13`).
   - **Lằn ranh chống "Hook Overclaim" (`AX-1`, `[RED-03]`):** Khi hồ sơ bảo tàng chỉ ghi nhận định dè dặt (`I-n` hoặc `H-n`, như *"possibly represents..."*, *"thought to be ceremonial..."*), tuyệt đối không được biến thành lời khẳng định chắc nịch ở câu mở đầu `0–3 s` hoặc tự phong danh xưng giật gân (*"thanh đao chiến binh đẫm máu"*, *"báu vật bị nguyền rủa"*).
4. **`U-n` (Unverified / Myth — Giai thoại dân gian & Tin đồn):**
   - Các truyền thuyết, dã sử truyền miệng quanh hiện vật.
   - Chỉ được nhắc tới nếu cần bóc tách ngộ nhận của công chúng, bắt buộc tuyên bố minh bạch tính chất truyền thuyết, tuyệt đối cấm đánh tráo thành sự thật lịch sử (`[RED-02]`).

---

## 2. Nguyên liệu Kể chuyện (`Storytelling Fuel SF-n`) & Định mức Nghiên cứu theo Định dạng

### 2.1. Nhóm Nguyên liệu Kể chuyện Ưu tiên của `AMN-8` (`Sub-table 2.1: Niche-Adaptive Storytelling Fuel`)
Tầng 2 ưu tiên khai thác những nhóm chất liệu phù hợp với hiện vật đang nghiên cứu (**chỉ lấy những nhóm có căn cứ thật; tuyệt đối không bịa vết mòn, chủ nhân hay trích dẫn nếu hồ sơ bảo tàng để trống — trích dẫn lời nói là TÙY CHỌN, ghi `N/A` nếu hiện vật khuyết danh**):
- **Priority Storytelling Fuel của `AMN-8`:** `Object Biography` (tiểu sử dịch chuyển hiện vật), `Physical Details` (kích thước, chất liệu, kỹ thuật vi mô), `Provenance` (hồ sơ lưu chuyển/nhập kho), `Wear Marks` (dấu mòn, vết sửa chữa, dấu tay sử dụng thực tế), `Craftsmanship` (dấu vết lò gốm/đúc/khảm), `Ownership` (chủ cũ có tài liệu ghi nhận), `Cultural Connections` (giao thoa văn hóa được bảo tàng chứng thực), `Comparative Objects` (hiện vật đối chứng cùng thời — luôn ghi rõ vai trò *Comparative* chứ không phải bằng chứng trực tiếp), `Hidden Function` (công năng ẩn / kết cấu bên trong), `Historical Context`, `Curatorial Uncertainty` (bất định trung thực của bảo tàng), và `Visual Discoveries` (chi tiết lộ ra khi phóng cận).
- **Cặp tương phản vật lý & minh văn (khi có thật):** đối chiếu kích thước/chất liệu/mặt trước-sau để phục vụ Tầng 3–5 mà không áp đặt văn phong.

### 2.2. Tham chiếu Lập kế hoạch & Kiểm tra Độ phân giải (`FORMAT RESEARCH PROFILES — Planning Defaults`)

| Tham số Nghiên cứu | Short-form `9:16` (`60–120 giây`) | Long-form `16:9` (`Natural Runtime` — [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) |
| :--- | :--- | :--- |
| **Phạm vi mệnh đề (`F/I/H/U`)** | Gợi ý lập kế hoạch: **`6–12` mệnh đề** tập trung vào `Central Question`, `Narrative Engine`, đối chứng bắt buộc và `Insight` (tránh dữ kiện rìa). | Đủ độ sâu cho `Central Question`, `Mandatory Counter-Evidence` và `Insight` trong `Research Budget`. |
| **Độ phủ Hình ảnh (`Visual Storytelling Coverage`)** | Gợi ý lập kế hoạch: **`4–8` tư liệu hình** (toàn cảnh + cận chi tiết + `1–2` bản đồ/so sánh `T4`), chấm đạt theo độ phủ kể chuyện hơn đếm số lượng cứng. | Phủ trọn các nhịp chính bằng ảnh đa góc hiện vật, hiện vật đối chứng, bản đồ/sơ đồ `T4`/`T5` (tham chiếu phổ biến **`25–40+`** cảnh với bài 8–12 phút). |
| **Độ phân giải hiệu dụng (`Platform Readiness`)** | Vùng cắt `9:16` hiệu dụng sau zoom/pan giữ **`>= 1080 px` chiều ngang** (hoặc gắn cờ `LOW-RES` dùng khung `contain` / `T3-RESTORED`, không phóng vỡ ảnh ngang). | Đạt khung `16:9` (`>= 1920×1080 px` hiệu dụng); tranh cuộn dài cần bản scan độ phân giải cao để lia (`AX-12`). |

---

## 3. Tiêu chuẩn Bản quyền Tư liệu 5 Trạng thái (`CH-6`, [D-014](../../../Decisions/D-014_allow-cc0-museum-images.md), [D-047](../../../Decisions/D-047_search-supplemental-assets-after-script-approval.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md))

1. **`🟢 CLEARED` & `🟢 CLEARED WITH CONDITIONS` — Tư liệu Mở xác thực (`Tier B`):**
   - Hình ảnh hiện vật gắn nhãn **Open Access / CC0 / Public Domain** (`CLEARED`) hoặc `CC BY` / tái bản kèm ghi công (`CLEARED WITH CONDITIONS`) từ kho bảo tàng uy tín (The Met, Cleveland, Smithsonian, Art Institute of Chicago, Rijksmuseum, Wikimedia PD-Art rõ nguồn gốc) và tranh/bản đồ cổ hết hạn bảo hộ. Tự động tải lưu về thư mục tập phim kèm giấy phép, vai trò (`Direct / Comparative / Contextual / Explanatory`) và ngày kiểm tra.
2. **`🔴 UNVERIFIED` / `🔴 PERMISSION REQUIRED` / `🔴 BLOCKED` — Hàng rào Đỏ (`Tier C`, `[RED-05]`):**
   - Ảnh giữ bản quyền (`All Rights Reserved`, `CC BY-NC`, `CC BY-ND`), ảnh báo chí hiện đại, `Use Restriction: Undetermined`, hoặc ảnh dính watermark. Tách khỏi quyền đọc nghiên cứu: cấm đưa vào cut chính thức; gắn cờ đỏ trong `02_SOURCE_DOSSIER.md` và đề xuất ảnh `CC0 / Public Domain` hoặc đồ họa `T4/T5` thay thế cho Owner quyết định.

---

## 4. Năm Dấu hiệu Tin cậy Bắt buộc (`CH-9`, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))

1. **`0–3` giây đầu:** Hiển thị dòng chú thích ảnh thật nhỏ, chữ trơn không hộp ở góc trên vùng an toàn khung hình (ví dụ: `Real museum photograph · Public Domain`).
2. **`3–4` giây cuối (`end-card` — Thẻ hồ sơ bảo tàng hai lớp, im lặng):**
   - **Lớp trên:** Hồ sơ hiện vật bảo tàng (Tên hiện vật, loại hình & chất liệu, kích thước `cao × rộng`, tên bảo tàng lưu giữ, mã số hiệu `Accession Number`).
   - **Lớp dưới (ngăn cách bằng đường kẻ ngang mảnh):** `"Research & editorial: Objects of Asia"` (`"Nghiên cứu & biên tập: Objects of Asia"`) và `"Narration: AI voice"` (`"Giọng đọc: AI"`), kèm dòng mời theo dõi ngắn gọn ([D-066](../../../Decisions/D-066_amn8-closing-line-follow-only.md)).
   - **Quy tắc âm thanh thẻ kết ([D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)):** Thẻ `end-card` hiển thị trong `3–4 s` cuối **không có lời đọc thuyết minh và không gắn tiếng động SFX (`SFX-05`, `SFX-07`)**; chỉ giữ nhạc nền hạ êm và room tone (`SFX-25`).
3. **Mô tả video (`Publish-Pack.md`):** Khối minh bạch nguồn gốc ở đầu mô tả, danh mục nguồn học thuật/bảo tàng đã quy đổi sang tên nguồn sạch cho khán giả đọc (không để mã nội bộ `[SRC-nn]` thô trong khối copy-paste công khai theo `RULE-08-PACKAGING-CONTINUITY`), và tuyên bố độc lập không đại diện cho bảo tàng.
4. **Bình luận ghim (`AX-9`, `CH-12`):** Lặp lại câu hỏi mở gắn với chi tiết hiện vật ở đoạn 1 và tóm tắt nguồn bảo tàng/sử liệu chính ở đoạn 2.
5. **Thông số kỹ thuật & Nhãn nền tảng (`CH-5`):** Video xuất bằng `vidkit`/FFmpeg không nhúng siêu dữ liệu C2PA giả tạo (`c2pa = 0`); cấu hình nhãn AI trên từng nền tảng tuân thủ đúng `CH-5` ([D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md)).
