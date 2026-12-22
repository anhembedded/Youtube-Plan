# 05b — Hồ sơ Sản xuất Giọng đọc `AMN-16` (Single-Stream · Audio Tags)

- **Video:** `{{VIDEO_TITLE}}` (`{{VIDEO_SLUG}}`)
- **Định dạng:** `{{FORMAT}}` (`Profile A: Short 9:16` / `Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** `{{YYYY-MM-DD}}`
- **Trạng thái:** 🟡 Draft / 🟢 Pass
- **Kịch bản đối chiếu:** `05_SCRIPT.md` (`{{ARTIFACT_VERSION}}` — đồng bộ `1:1` mọi `T-ID`)
- **Nhật ký meme:** [Liên kết tới bảng `MF-nn` đã duyệt]

---

## 1. Phương án & Cấu hình Giọng đọc (Khóa theo Quyết định của Owner)

> **Quy tắc khóa cấu hình:** Không tự ý thay `Voice ID`, `model_id` hoặc tham số `stability`/`similarity_boost` khi đã được Owner chốt. Nếu chưa chốt, đánh dấu rõ `Chưa khóa — chờ Owner qua Scratch A/B`.

| Thông số | Giá trị cấu hình | Vai trò diễn xuất & Giới hạn |
| :--- | :--- | :--- |
| **Kiểu kể (`Style-Menu`)** | `[K1 (1 giọng kể có biến hóa thoại ngắn) / K2 (nhiều giọng)]` | `[Lý do chọn]` |
| **Voice Name / ID** | `[Ví dụ: Trọng Nhân - Warm & Deep Storyteller (suTVCcP9E3x5q1uX2iMu) — Chờ chốt / Đã khóa]` | `[Tính cách giọng: bạn kể chuyện hóm hỉnh, ấm nhưng biết lắng xuống]` |
| **Model & Ngôn ngữ** | `[Ví dụ: eleven_v4 · language_code="vi" · Request Stitching]` | 1 luồng duy nhất trong `§4` (Audio Tags trực tiếp; rút `CLEAN` tự động qua `strip_voice_tags.py --markdown`). Không nhúng IPA `"/.../"` trong TTS tiếng Việt; từ tiếng Anh/ngoại ngữ luôn dùng phiên âm Việt (`§2`). |
| **Phương thức sinh audio** | `Scratch A/B (≤ 10 take): MCP` · `Full batch (> 10 câu): .github/scripts/gen_elevenlabs_tts.py` | Full batch dùng Request Stitching (`previous_text`/`next_text`), mặc định `--dry-run`, chỉ `--execute` sau khi Owner duyệt `Tier C`; xuất `manifest.json` + `durations.json` |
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

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **Quy tắc 1 luồng (`D-212` + `D-237`):** `§4` là nguồn chữ duy nhất dưới dạng section/subsection để Owner review trực tiếp cùng Audio Tags. Không lặp lại bảng `CLEAN` hay `TSV`; khi cần chữ sạch cho phụ đề `.srt` hoặc fallback model không hỗ trợ tag, tách tự động bằng `strip_voice_tags.py <file> --markdown`. Không nhúng `<break>`, `[pause]`, thời lượng giây hay tên nhân vật vào khối ```` ```text ````.
- **Sound Descriptors & Anti-Fake-SFX:** Mô tả âm thanh nền/EQ/nhạc/khoảng lặng theo `T-ID` đặt ở dòng `- **Âm thanh / nhịp cảnh:**` dưới mỗi cảnh để bàn giao mix/timeline; **không** dùng *laugh track*, cười giả hay SFX trend bản quyền; khoảng lặng đề xuất chỉ khóa cứng theo take đo thật.
- **Khoảng lặng tách ngoài file âm thanh (`video-retime` / `timeline.json`):** Liệt kê các mốc nghỉ `>= 0,5 s` tại đầu/cuối cảnh, sau punchline và trước `[NO-HUMOR ZONE]`.

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố Bắt buộc)

| Cụm / Cảnh | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Điểm chuyển cảm xúc / `[NO-HUMOR ZONE]` |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | `[Ví dụ: Gài bẫy bí ẩn rồi nháy mắt hook]` | `[Hồi hộp → hóm hỉnh]` | `[Bạn kể có gu]` | `[T005 trầm gấp; T007 bật aside deadpan]` | `[Chuyển sang kể cổ từ T012]` |

---

## 4. Kịch bản Giọng đọc theo Cảnh (`D-212` · Single Source + Audio Tags)

*(Dạng section & subsection để review trực tiếp: mỗi câu là một khối ```` ```text ```` gắn đúng tên file `.wav`; chỉ gắn `[tag]` ở câu thật sự cần sắc thái, chỉ thêm ghi chú `*(`...`)*` ở câu có lưu ý diễn xuất riêng ngoài `§3a`. Kiểm tự động bằng `check_voice_sync.py <05b> --script <05> --max-tag-ratio 0.85`.)*

### `SC-01` (`00:00–01:00` · `[N]` tiếng) — `[Tên cảnh]` · `T001–T012`
- **Diễn xuất:** `[Tóm tắt ngắn nhịp nối và sắc thái chính của cảnh]`
- **Âm thanh / nhịp cảnh:** `[Mô tả ambience/EQ/ducking theo T-ID và đề xuất khoảng lặng; không dùng laugh track hay SFX bản quyền]`

**`T001`** (`Narrator`) -> `voice/T001_narrator_sc01.wav`
```text
[Câu 1 mở cảnh — không cần tag nếu đọc tự nhiên theo nhịp cảnh]
```

**`T002`** (`Narrator`) -> `voice/T002_narrator_sc01.wav` *(`aside deadpan`)*
```text
[mischievously] [Câu 2 có Audio Tag diễn xuất trực tiếp]
```

---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (`Scratch A/B` → Full Batch)

| Kiểm mục | Phương pháp | Kết quả / Trạng thái | Ghi chú thực tế |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` & Diễn xuất | `check_voice_sync.py` + `strip_voice_tags.py` + `check_voice_acting.py --profile amn16` | `[Chưa chạy / PASS]` | `[Ghi lệnh & output]` |
| Sàng đọc nhầm tag & tên riêng | Scribe STT (`scribe_v2`) trên mẫu đại diện | `[Chưa chạy / 0 tag đọc nhầm]` | `[Liệt kê T-ID đã test]` |
| Nghe thử thực tế `Scratch A/B` | Owner nghe ghép `1×` mẫu **phủ đủ mọi nhóm tag (`VA-C07`: `--audition-ids`)** + từ ngoại ngữ | `[Chờ Owner nghe]` | `[Đường dẫn preview, danh sách T-ID đã test & điểm cần chỉnh]` |
| `8` tiêu chí Voice Quality Gate (`rules/03`) | Đánh giá sau khi nghe audio thật | `[Chờ audio thật]` | `[Cá tính, hài tình huống, meme hợp thời, nhịp punchline, chuyển nghiêm]` |
| Tổng thời lượng & chi phí thật | Đo `.wav` thực tế + credit đã dùng | `[Chưa đo]` | `[Số file, giây raw, tiếng/phút]` |

### 5a. Danh sách Re-render / Kiểm lại *(nếu chỉnh sửa sau khi đã có scratch/full WAV)*
- **ID đổi lời / payload / cue:** `[Liệt kê T-ID đổi lời, T-ID đổi Tag/cue và take cũ bị ảnh hưởng (kèm hàng xóm Request Stitching) — không kế thừa PASS từ bản cũ.]`
