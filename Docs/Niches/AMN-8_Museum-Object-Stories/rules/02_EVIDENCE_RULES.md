# Tầng 0 — Quy chuẩn Bằng chứng & Đạo đức Học thuật (Evidence Rules & Ethics)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật đồng bộ hệ thống `V3` & [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) ngày 2026-11-25, theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)

---

## 1. Hệ thống Phân loại Bằng chứng & Định danh Nguồn Đọc Tự nhiên (`F / I / H / U`)

Mọi dữ kiện đưa vào hồ sơ `02_SOURCE_DOSSIER.md` và kịch bản ngách `AMN-8` phải được phân loại, gán nhãn và chuẩn bị sẵn **Định danh nguồn nói tự nhiên (`Spoken Attribution Alias ≤ 5 từ`)** theo `WORKFLOW-02/05 V3`:

1. **`F-n` (Fact — Sự thật vật lý & lịch sử đã xác thực):**
   - Dữ kiện từ hồ sơ bảo tàng chính thức (The Metropolitan Museum of Art, The Cleveland Museum of Art, British Museum, Bảo tàng Cố cung, Bảo tàng Lịch sử Quốc gia...), văn bia, văn bản cổ hoặc chuyên khảo học thuật đã qua phản biện (như Hearn 2008 cho cuộn tranh Nam tuần).
   - Bắt buộc ghi rõ: Mã số lưu trữ hiện vật (`Accession Number`), kích thước thật (`cao × rộng × dày`), chất liệu, niên đại xác thực, nơi trưng bày và đường dẫn lưu trữ tại `Docs/Niches/AMN-8_Museum-Object-Stories/Evidence/`.
2. **`I-n` (Interpretation — Nhận định học thuật / Giám tuyển):**
   - Luận điểm phân tích về ý nghĩa biểu tượng, kỹ thuật chế tác hoặc mục đích sử dụng từ giám tuyển bảo tàng và các nhà nghiên cứu lịch sử nghệ thuật.
   - **Quy tắc `Spoken Attribution Alias (≤ 5 từ)` (`RULE-02-STORYTELLING-FUEL`, `RULE-05-EVIDENCE-INLINE`):**
     - Trong bảng `02_SOURCE_DOSSIER.md`, bắt buộc tạo cột **Định danh nói ngắn gọn ($\le 5$ từ)** cho mọi mệnh đề `I-n` (ví dụ: *"giám tuyển tại Cleveland"*, *"hồ sơ bảo tàng Met"*, *"nhà sử học Maxwell Hearn"*, *"nhóm khảo cổ học"*).
     - Khi viết kịch bản đọc to ở Tầng 5 (`05_SCRIPT.md`), **cấm nhồi tên sách, năm xuất bản hay mệnh đề quan hệ lồng ghép kiểu Wikipedia** làm gãy nhịp thở câu văn. Chỉ cần đặt alias tự nhiên một lần ở đầu beat/nhóm câu.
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

### 2.1. Bảng Nguyên liệu Kể chuyện Bắt buộc (`Sub-table 2.1: Storytelling Fuel SF-n`)
Để kịch bản Tầng 5 có chất liệu vật lý sống động mà không cần bịa đặt cảm xúc (`[RED-03]`), hồ sơ `02_SOURCE_DOSSIER.md` bắt buộc trích xuất ít nhất `3–5` mục `SF-n` gồm:
- **Trích dẫn nguyên văn ngắn (`Verbatim Quotes`):** Câu chữ thật từ văn bia, minh văn khắc trên hiện vật, nhật ký khai quật hoặc lời bình ngắn đắt giá của giám tuyển.
- **Cặp tương phản vật lý & thị giác (`Physical/Visual Contrasts`):** Sự đối lập nhìn thấy ngay bằng mắt thường (ví dụ: *lưỡi sắt rèn sắc lạnh vs. chuôi gỗ khảm vỏ ốc xà cừ lấp lánh*; *kích thước thật chỉ bằng lòng bàn tay vs. độ chi tiết của hàng trăm nét chạm*; *mặt trước nguyên vẹn vs. mặt sau mòn vẹt vì dấu tay người dùng*). Đây là nguồn đạn chính cho cú Hook `0–3 s` và nhịp Re-hook giữa bài.

### 2.2. Định mức Nghiên cứu & Kiểm tra Độ phân giải (`FORMAT RESEARCH PROFILES`)

| Tham số Nghiên cứu | Short-form `9:16` (`60–120 giây`) | Long-form `16:9` (`8–15 phút`) |
| :--- | :--- | :--- |
| **Số lượng mệnh đề cốt lõi (`F/I/H`)** | **`6–12` mệnh đề** tập trung vào `Central Question`, `Narrative Engine` và 1 `Insight` trung tâm cụ thể (tránh nhồi quá nhiều dữ kiện làm nghẹt kịch bản ngắn). | **`20–35` mệnh đề** (hoặc tỷ lệ theo thời lượng tự nhiên) phủ đủ `Surface`, `Context` đa tầng, đối chứng, và `Insight`. |
| **Định mức Tư liệu Hình ảnh (`Visual Assets`)** | **`4–8` ảnh độ phân giải cao** của hiện vật chính (toàn cảnh + các góc phóng cận macro mặt trước/mặt sau/chi tiết) + `1–2` bản đồ hoặc ảnh bối cảnh bổ trợ. | **`25–40+` tư liệu hình ảnh** (đa góc chụp hiện vật chính, hiện vật đồng đại để đối chiếu, bản đồ lịch sử, tranh vẽ/bản khắc thời kỳ đó). |
| **Cột `Platform Readiness` (Kiểm độ phân giải)** | Ảnh hiện vật chính bắt buộc đạt chiều ngắn **`>= 1080 px`** (khuyến nghị `>= 2000 px`) để khi dựng dọc `9:16` (`1080×1920`) và thực hiện `Macro Push-in` không bị vỡ hạt (`LOW-RES`). | Ảnh đạt chuẩn ngang `16:9` (`>= 1920×1080 px`); tranh cuộn dài cần bản scan gốc siêu phân giải để lia máy liên tục (`AX-12`). |

---

## 3. Tiêu chuẩn Bản quyền Tư liệu 3 Tầng (`CH-6`, [D-014](../../../Decisions/D-014_allow-cc0-museum-images.md), [D-047](../../../Decisions/D-047_search-supplemental-assets-after-script-approval.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md))

1. **🟢 Tự do sử dụng — Tư liệu Mở xác thực (Quyết định, ghi sổ nguồn và tải về lưu trữ):**
   - Hình ảnh hiện vật gắn nhãn **Open Access / CC0 / Public Domain** từ các bảo tàng quốc tế uy tín (The Met Open Access, Cleveland Museum of Art Open Access, Smithsonian Open Access, Art Institute of Chicago, Rijksmuseum, Wikimedia Commons PD-Art có nguồn gốc bảo tàng rõ ràng).
   - Tranh vẽ cổ, bản đồ lịch sử cổ đại đã hết thời hạn bảo hộ quyền tác giả theo luật định (tác giả mất trên 100 năm / xuất bản trước 1929).
   - Được phép tự động tải về lưu trữ tại thư mục `assets/` của tập phim và ghi đầy đủ giấy phép, đường dẫn, ngày kiểm tra vào `02_SOURCE_DOSSIER.md` cùng `Episode-Research-Notes.md`.
2. **🔴 Dừng lại xin phê duyệt của Owner — Tư liệu có Bản quyền hoặc Chưa rõ Pháp lý (`[RED-05]`):**
   - Ảnh hiện vật thuộc các bảo tàng giữ bản quyền ảnh chụp (`All Rights Reserved`, chỉ cho phép xem phi thương mại `CC BY-NC` hoặc cấm phái sinh `CC BY-ND`), ảnh báo chí hiện đại, ảnh chụp của nhiếp ảnh gia tư nhân, hoặc tranh nghệ thuật thế kỷ 20–21 còn thời hạn bảo hộ.
   - **Quy tắc xử lý bắt buộc:** Tuyệt đối không tự ý tải về đưa vào bản dựng. Phải dừng lại, gắn cờ cảnh báo đỏ trong `02_SOURCE_DOSSIER.md`, trình bày rõ rủi ro bản quyền và đề xuất phương án thay thế bằng tư liệu `CC0 / Public Domain` tương đương để Owner quyết định.

---

## 4. Năm Dấu hiệu Tin cậy Bắt buộc (`CH-9`, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))

1. **`0–3` giây đầu:** Hiển thị dòng chú thích ảnh thật nhỏ, chữ trơn không hộp ở góc trên vùng an toàn khung hình (ví dụ: `Real museum photograph · Public Domain`).
2. **`3–4` giây cuối (`FX-21` — Thẻ hồ sơ bảo tàng hai lớp, im lặng):**
   - **Lớp trên:** Hồ sơ hiện vật bảo tàng (Tên hiện vật, loại hình & chất liệu, kích thước `cao × rộng`, tên bảo tàng lưu giữ, mã số hiệu `Accession Number`).
   - **Lớp dưới (ngăn cách bằng đường kẻ ngang mảnh):** `"Research & editorial: Objects of Asia"` (`"Nghiên cứu & biên tập: Objects of Asia"`) và `"Narration: AI voice"` (`"Giọng đọc: AI"`), kèm dòng mời theo dõi ngắn gọn ([D-066](../../../Decisions/D-066_amn8-closing-line-follow-only.md)).
   - **Quy tắc âm thanh thẻ kết ([D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)):** Thẻ `FX-21` hiển thị trong `3–4 s` cuối **không có lời đọc thuyết minh và không gắn tiếng động SFX (`SFX-05`, `SFX-07`)**; chỉ giữ nhạc nền hạ êm và room tone (`SFX-25`).
3. **Mô tả video (`Publish-Pack.md`):** Khối minh bạch nguồn gốc ở đầu mô tả, danh mục nguồn học thuật/bảo tàng đã quy đổi sang tên nguồn sạch cho khán giả đọc (không để mã nội bộ `[SRC-nn]` thô trong khối copy-paste công khai theo `RULE-08-PACKAGING-CONTINUITY`), và tuyên bố độc lập không đại diện cho bảo tàng.
4. **Bình luận ghim (`AX-9`, `CH-12`):** Lặp lại câu hỏi mở gắn với chi tiết hiện vật ở đoạn 1 và tóm tắt nguồn bảo tàng/sử liệu chính ở đoạn 2.
5. **Thông số kỹ thuật & Nhãn nền tảng (`CH-5`):** Video xuất bằng `vidkit`/FFmpeg không nhúng siêu dữ liệu C2PA giả tạo (`c2pa = 0`); cấu hình nhãn AI trên từng nền tảng tuân thủ đúng `CH-5` ([D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md)).
