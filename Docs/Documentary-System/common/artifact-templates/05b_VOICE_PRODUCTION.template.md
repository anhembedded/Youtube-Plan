# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** {{LANG}} (Tiếng Anh / Tiếng Việt)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Trạng thái:** 🟡 Draft / 🟢 Pass
- **Phiên bản kịch bản đối chiếu:** [Phiên bản `05_SCRIPT.md` đã dùng để chuẩn bị lời đọc]

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [ ] Giọng đọc AI (Theo nhà cung cấp đã được duyệt trong danh mục công cụ của dự án).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho AI Voice (ElevenLabs / Công cụ đã duyệt):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | [Tên giọng đọc] | [Giọng kể đã duyệt] |
| **Engine / Model & Ngôn ngữ** | [`Eleven v4` (chính thức theo `D-006`/`D-025`: dùng Audio Tags `§4` thuộc allowlist hoặc chữ sạch `§3b`); không dùng `<break>` SSML] | [Phân tách `§3b` sạch `D-212` vs `§4` có tag cho `Eleven v4`] |
| **Tốc độ đọc (Speed / WPM)** | [Ví dụ: `0.95 - 1.0` (`~148 WPM`)] | Theo nhịp nghe và giọng kể đã duyệt |
| **Stability / Similarity / Style** | [Stability `0.xx–0.xx` · Similarity `0.xx–0.xx` · Style `0.xx–0.xx` · Speaker Boost `On/Off`] | [Điều chỉnh độ mở diễn xuất vs độ ổn định giữa các file `D-212`] |
| **Sắc thái biểu cảm** | [Theo Blueprint & tính chất tập] | [Tác dụng mong muốn, ranh giới tránh kịch tính quá đà] |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `<80Hz`, đích `-14.0 LUFS (±1.0)` | Đảm bảo âm thanh sạch trước khi đưa vào bộ trộn |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Viết riêng theo đặc thù của từng tập để AI / người thu hiểu đúng vai kể, nhịp đổi tông và ranh giới âm thanh — không sao chép mẫu từ tập khác; không đưa khối này vào văn bản TTS):*
> `[Mô tả ngắn gọn 4–6 dòng bằng ngôn ngữ sản xuất về persona, tốc độ, các bước chuyển sắc thái chính (mở / khám phá / trầm nghiêm / kết) và những điều tuyệt đối tránh.]`

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Rà tên, địa danh, số, mã và thuật ngữ dễ nhầm. Ghi cách đọc cho các trường hợp có rủi ro. Chỉ dùng cú pháp máy đã xác nhận hỗ trợ trong đúng model và ngôn ngữ. Kiểm trên âm thanh khi có bản thu.

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` cho người | Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| [Tên, số, mã hoặc thuật ngữ] | [Chữ đọc đã chuẩn hóa trong TTS] | [Cách đọc nhấn âm tiết + `/IPA/`] | [Vị trí beat cần nghe lại khi có take] |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi model đã cấu hình & Quy tắc Allowlist Tag:**
  - Nếu gen từng câu sạch (`D-212` `§3b`), giữ `100%` khối văn bản sạch `0` tag `[ ]`; chạy `.github/scripts/strip_voice_tags.py <file> --markdown --check --allow=""`.
  - Nếu bật Audio Tags (`Eleven v4`) cho các khối theo Beat ở mục `§4`: giữ **`§3b` (`T01..Tnn`) 100% chữ sạch làm baseline**, khai báo rõ danh sách `--allow="..."` ngay tại đây, **tuyệt đối không dùng** `<break>` SSML, `[pause x.xs]` hay `BANNED_TAGS` trong `strip_voice_tags.py` (`inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed` — không dùng thẻ thì thầm hoặc ra lệnh cứng trên giọng documentary; thay `[serious]`/`[quietly]`/`[firmly]` bằng `[sober]`, `[somber]`, `[solemnly]`, `[measured]`, `[conversational]`, `[reflective]` hoặc `[thoughtfully]`), và kiểm đối khớp `AA-22` sau khi bóc tag `[...]` so với `§3b` và `05_SCRIPT.md`. Lưu ý `1` ký tự tag = `1` credit trên `Eleven v4` (`D-006`), lỗi câu nào chỉ gen lại câu đó (`TR-11`).
  - Dấu phẩy `,` / gạch ngang `—`: Ngắt nhịp ngắn giữa các vế câu (`—` sắc hơn `,`; độ dài theo ngữ cảnh giọng, không phải đồng hồ giây cứng).
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Dấu ba chấm `…` / xuống dòng đôi: Tăng độ ngân, tạo khoảng thở chuyển ý.
- **Chuẩn Khoảng lặng chính xác cho Tầng 8 (`video-retime`):** Khoảng lặng đo theo giây theo Bản đồ khoảng lặng đã duyệt ghi thành chú thích cho khâu dựng **ngoài** phần text TTS, tách chính xác bằng `vidkit video-retime` hoặc chia clip thu âm:
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [X.Xs] sau Beat [Bnn].`

---

## 3b. Một tệp mỗi câu (D-212 — Chữ sạch `0` tag)

- Mỗi câu thoại hoặc lời dẫn có một mã câu ổn định (`T01`, `R01`) và xuất thành **một tệp âm thanh** đặt tên theo mã đó (`T01_<người>_<ý>.mp3`), tuyệt đối **không** nhúng `[ ]` vào bảng chữ sạch này.
- Khoảng nghỉ giữa các câu **không** nhúng vào tệp: ghi bằng giây ở storyboard và đặt bằng `start` trên track `voice` của `timeline.json`.
- Bảng mã câu: `| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |`. Video làm trước D-212 giữ một tệp giọng liền (D-211).

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..Tnn` · `AA-22`)

*(Theo `D-212`, mỗi câu `T01..Tnn` phải có **1 khung `` ```text `` riêng** xếp dưới tiêu đề Beat để copy gen đúng `1` tệp `.mp3` mỗi câu và chèn khoảng nghỉ dễ dàng trên timeline — **không** gộp nhiều câu vào chung 1 khung text trừ video trước `D-212`. Đặt `Chỉ dẫn giọng AI / Diễn xuất` và `Âm thanh nền đi kèm` ngay dưới tiêu đề Beat, ngoài khung text.)*

### `B01` (`[0:00–0:20]` · `[X]` đơn vị lời ≈ `[Y]s` · `VO avail=[Z]s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** `[Mô tả sắc thái, nhịp nhấn và chỗ nghỉ đặc thù cho beat này]`
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** `[Mô tả nhạc nền, texture/designed sound và điều cấm — VD: 0 tiếng nổ/giả băng]`

**`T01`** -> `T01_<speaker>_<slug>.mp3` *(`[Chú thích sắc thái ngắn]`)*
```text
[tag] [Câu 1 khớp 1:1 với T01 trong §3b và 05_SCRIPT.md]
```

**`T02`** -> `T02_<speaker>_<slug>.mp3` *(`[Chú thích sắc thái ngắn]`)*
```text
[tag] [Câu 2 khớp 1:1 với T02 trong §3b và 05_SCRIPT.md]
```

*(Đặt beat chỉ có hình ở ngoài khung text hoặc ghi `VO=N/A`.)*

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | [Tạm tính theo `05` và `AA-23`] | [Phiên bản, số đơn vị, tốc độ và cửa sổ beat] |
| Giọng thử | [Chưa đo / số giây đo] | [Giọng, model, tệp và đoạn đo nếu có] |
| Giọng đúng cấu hình | [Chưa đo / số giây đo] | [Giọng, model, tệp và đoạn đo nếu có] |
| Nghe kiểm tra | [Chưa nghe / người nghe và kết quả] | [Tệp hoặc take đã nghe và các điểm về phát âm, độ rõ, nhịp, diễn xuất] |

**Bàn giao phụ thuộc được phép:** [Hạng mục, tầng chịu trách nhiệm, kết quả cần xác minh và cách xử lý nếu không đạt. Giữ các cổng Owner hiện hành.]
