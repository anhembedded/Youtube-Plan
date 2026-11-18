# Tầng 0 — Quy chuẩn Bằng chứng & Đạo đức Học thuật (Evidence Rules & Ethics)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật chuẩn hóa theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)

---

## 1. Hệ thống Phân loại Bằng chứng Bắt buộc

Mọi dữ liệu đưa vào kịch bản ngách `AMN-8` phải được phân loại và gán nhãn:
- `F-n` (Fact - Sự thật lịch sử):
  - Dữ kiện phải có hồ sơ bảo tàng chính thức (Metropolitan Museum of Art, Bảo tàng Cố cung, Bảo tàng Lịch sử Quốc gia...), văn bia, văn bản cổ hoặc nghiên cứu chuyên khảo (như Hearn 2008 cho cuộn tranh Nam tuần).
  - Phải ghi rõ mã số hiện vật (Accession Number), kích thước thật, niên đại xác thực và liên kết lưu trữ tại `Docs/Evidence/SRC-nnn.txt`.
- `I-n` (Interpretation - Nhận định học thuật):
  - Luận điểm phân tích của các giám tuyển, nhà nghiên cứu lịch sử nghệ thuật.
  - Phải ghi rõ tên học giả ("Theo nghiên cứu của Maxwell K. Hearn...", "Các chuyên gia bảo tàng nhận định...").
- `H-n` (Hypothesis - Giả thuyết lịch sử):
  - Những phỏng đoán về mục đích sử dụng, lai lịch thất lạc chưa có chứng cứ quyết định.
  - Phải dùng ngữ khí giả định khách quan ("Một giả thuyết cho rằng...", "Giới khảo cổ vẫn đang tranh luận...").
- `U-n` (Unverified / Myth - Giai thoại dân gian):
  - Các truyền thuyết, dã sử truyền miệng quanh hiện vật.
  - Bắt buộc tuyên bố minh bạch tính chất truyền thuyết, tuyệt đối cấm đánh tráo thành sự thật lịch sử.

---

## 2. Tiêu chuẩn Bản quyền Tư liệu & Phân cấp Tự chủ (Copyright Guardrails)

Căn cứ [D-014](../../../Decisions/D-014_allow-cc0-museum-images.md), [D-047](../../../Decisions/D-047_search-supplemental-assets-after-script-approval.md), và [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md):

1. **Tầng tự động sử dụng (`Tier B` — Quyết định, ghi sổ và thực thi):**
   - Hình ảnh hiện vật có gắn nhãn **Open Access / CC0 / Public Domain** từ bảo tàng quốc tế (The Met Open Access, Cleveland Museum of Art, v.v.).
   - Tranh vẽ cổ, bản đồ lịch sử cổ đại đã hết hạn bảo hộ bản quyền tác giả theo luật định (trên 100 năm).
   - Tự động tải về lưu trữ tại `assets/contextual/` và ghi nhật ký nguồn đầy đủ.
2. **Tầng dừng lại hỏi ý kiến (`Tier C` — Dừng lại lập phương án trình Owner):**
   - Ảnh chụp báo chí hiện đại, ảnh chụp hiện vật có bản quyền của nhiếp ảnh gia tư nhân (All Rights Reserved).
   - Tranh ảnh nghệ thuật thế kỷ 20–21 còn bản quyền.
   - Khi phát hiện tư liệu `Tier C`: Bắt buộc dừng lại, cảnh báo đỏ và đề xuất phương án thay thế bằng hiện vật CC0/PD khác.

---

## 3. Năm Dấu hiệu Tin cậy Bắt buộc (`CH-9`, D-033)

1. **0–3 giây đầu:** Hiển thị dòng chú thích ảnh thật góc trên khung hình.
2. **3–4 giây cuối:** Thẻ hiện vật hai lớp:
   - Hồ sơ hiện vật bảo tàng (Tên, chất liệu, kích thước, bảo tàng, số hiệu).
   - Đường kẻ ngăn cách tách bạch với dòng: *"Research & editorial: Objects of Asia"* và *"Narration: AI voice"*.
3. **Mô tả video:** Khối minh bạch nguồn gốc và tuyên bố độc lập (không đại diện cho bảo tàng).
4. **Bình luận ghim:** Nêu nguồn tài liệu chính và giải đáp câu hỏi của khán giả.
5. **Thông số kỹ thuật:** Video xuất không nhúng dữ liệu giả tạo (`c2pa = 0`).
