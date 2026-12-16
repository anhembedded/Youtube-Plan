# 05b — Hồ sơ Sản xuất Giọng đọc `AMN-16` (Voice Production Dossier — 2 Profile Song song)

- **Video:** `{{VIDEO_TITLE}}` (`{{VIDEO_SLUG}}`)
- **Định dạng:** `{{FORMAT}}` (`Profile A: Short 9:16` / `Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** `{{YYYY-MM-DD}}`
- **Trạng thái:** 🟡 Draft / 🟢 Pass
- **Kịch bản đối chiếu:** `05_SCRIPT.md` (`{{ARTIFACT_VERSION}}` — đồng bộ `1:1` mọi ID)
- **Nhật ký meme:** [Liên kết tới bảng `MF-nn` đã duyệt]

---

## 1. Phương án & Cấu hình Giọng đọc (Khóa theo Quyết định của Owner)

> **Quy tắc khóa cấu hình:** Không tự ý thay `Voice ID`, `model_id` hoặc tham số `stability`/`similarity_boost` khi đã được Owner chốt. Nếu chưa chốt, đánh dấu rõ `Chưa khóa — chờ Owner qua Scratch A/B`.

| Thông số | Giá trị cấu hình | Vai trò diễn xuất & Giới hạn |
| :--- | :--- | :--- |
| **Kiểu kể (`Style-Menu`)** | `[K1 (1 giọng kể có biến hóa thoại ngắn) / K2 (nhiều giọng)]` | `[Lý do chọn]` |
| **Voice Name / ID** | `[Ví dụ: Trọng Nhân - Warm & Deep Storyteller (suTVCcP9E3x5q1uX2iMu) — Chờ chốt / Đã khóa]` | `[Tính cách giọng: bạn kể chuyện hóm hỉnh, ấm nhưng biết lắng xuống]` |
| **Model & Ngôn ngữ** | `[Ví dụ: eleven_v4 · language_code="vi" · Request Stitching]` | `CLEAN` (`§3b`/`§4`) + `EXPRESSIVE_TAGGED` (`§4b`) |
| **Thông số giọng** | `[stability=0.42 · similarity_boost=0.78]` | `[Đủ linh hoạt cho deadpan & hỏi vặn nhưng giữ ổn định màu giọng]` |
| **Tập Audio Tags đã duyệt** | `[Ví dụ: chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly]` | **0** thẻ thuộc `BANNED_TAGS`; đã qua audition/STT trên đúng model |

### 1b. Chỉ đạo Giọng đọc & Âm thanh Tổng thể (`AI Voice & Audio Direction Brief`)
> `[Mô tả 4–6 dòng riêng cho tập này: vai trò người bạn kể chuyện, chỗ nào deadpan, chỗ nào chuyển nghiêm [NO-HUMOR ZONE], không nhạc lấn lời.]`

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary`)

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Mốc kiểm nghe (`T-ID`) |
| :--- | :--- | :--- | :--- |
| `[Tên riêng / năm / thuật ngữ]` | `[Chữ viết giữ nguyên hoặc đọc trọn số]` | `[Âm tiết /IPA/]` | `[Ví dụ: T009, T169]` |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách khoảng lặng (`D-212`)

- **Đồng bộ hai profile:** `§3b` và `§4` giữ **100% chữ sạch (`0` tag)**; `§4b` giữ **bản có Audio Tags diễn xuất** trên cùng `T001..Tnn`. Không nhúng `<break>`, `[pause]`, thời lượng giây hay tên nhân vật vào văn bản gửi TTS.
- **Khoảng lặng tách ngoài file âm thanh (`video-retime` / `timeline.json`):** Liệt kê các mốc nghỉ `>= 0,5 s` tại đầu/cuối cảnh, sau punchline và trước vùng `[NO-HUMOR ZONE]`.

---

## 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố Bắt buộc)

| Cụm / Cảnh | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Điểm chuyển cảm xúc / `[NO-HUMOR ZONE]` |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | `[Ví dụ: Gài bẫy bí ẩn rồi nháy mắt hook]` | `[Hồi hộp → hóm hỉnh]` | `[Bạn kể có gu]` | `[T005 trầm gấp; T007 bật aside deadpan]` | `[Chuyển sang kể cổ từ T012]` |

---

## 3b. Danh mục Một tệp mỗi câu — `CLEAN` (`D-212` · `0` tag)

| Mã | Cảnh / Beat | Vai đọc | Lời sạch (`CLEAN`) | Tệp dự kiến | Chỉ dẫn sắc thái |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T001` | `SC-01` | Narrator | `[Câu sạch 1]` | `voice/T001_narrator_sc01.wav` | `[Ý đồ & nhịp ngắn]` |

---

## 4. Khối TTS `CLEAN` — Một khung mỗi câu (`0` tag)

*(Kiểm tự động bằng `strip_voice_tags.py <file> --markdown --check --allow=""` đạt `0` tag.)*

### `SC-01`
**`T001`** (`SC-01`) -> `voice/T001_narrator_sc01.wav`
```text
[Câu sạch 1]
```

---

## 4b. Khối TTS `EXPRESSIVE_TAGGED` — Audio Tags diễn xuất trực tiếp (`TSV`)

*(Chỉ gắn tag ở câu thực sự cần sắc thái diễn xuất; không gắn tag máy móc mọi dòng. Kiểm đồng bộ với `05_SCRIPT.md`, `§3b` và `§4` bằng `check_voice_sync.py --require-expressive --clean-sec4`.)*

```tsv
id	text
T001	[tag_nếu_cần] [Câu 1 khớp nguyên văn với §3b/§4 khi bóc tag]
```

---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (`Scratch A/B` → Full Batch)

| Kiểm mục | Phương pháp | Kết quả / Trạng thái | Ghi chú thực tế |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `CLEAN` ↔ `TAGGED` | `check_voice_sync.py` + `strip_voice_tags.py` | `[Chưa chạy / PASS]` | `[Ghi lệnh & output]` |
| Sàng đọc nhầm tag & tên riêng | Scribe STT (`scribe_v2`) trên mẫu đại diện | `[Chưa chạy / 0 tag đọc nhầm]` | `[Liệt kê T-ID đã test]` |
| Nghe thử thực tế `Scratch A/B` | Owner nghe ghép `1×` các cụm đại diện | `[Chờ Owner nghe]` | `[Đường dẫn preview & điểm cần chỉnh]` |
| `8` tiêu chí Voice Quality Gate (`rules/03`) | Đánh giá sau khi nghe audio thật | `[Chờ audio thật]` | `[Cá tính, hài tình huống, meme hợp thời, nhịp punchline, chuyển nghiêm]` |
| Tổng thời lượng & chi phí thật | Đo `.wav` thực tế + credit đã dùng | `[Chưa đo]` | `[Số file, giây raw, tiếng/phút]` |
