# Tầng 0D — Quy chuẩn Giọng đọc, Diễn xuất Audio Tags & Phong cách Nghe–Nhìn (`AMN-16`)

- **Mã ngách:** `AMN-16` (`World Tales Retold in Vietnamese`)
- **Ngày ban hành:** 2026-12-16 ([D-212](../../../Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-228](../../../Decisions/D-228_amn16-production-standard.md), [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md))
- **Tài liệu chi tiết:** [`../Channel/Voice-Acting-and-Sound-Direction.md`](../Channel/Voice-Acting-and-Sound-Direction.md) · [`../Workflow/Production-Standard.md`](../Workflow/Production-Standard.md)

---

## 1. Triết lý Diễn xuất Giọng đọc (*Voice Acting = Storytelling*)

Giọng đọc của `AMN-16` là **một phần của nghệ thuật kể chuyện**, không phải máy đọc chữ (`TTS reading`):

1. **Năm yếu tố bắt buộc cho từng đoạn / cụm beat trong `05b_VOICE_PRODUCTION.md`:**
   - **Ý đồ diễn xuất (`Acting Intent`):** Muốn người nghe cảm nhận hoặc chú ý điều gì ở cụm này (gài bẫy, cà khịa nhẹ, bật mí, lắng sâu)?
   - **Trạng thái cảm xúc (`Emotional State`):** Hóm hỉnh, tò mò, hồi hộp, thản nhiên (*deadpan*), hay điềm tĩnh/trầm trọng?
   - **Thái độ người kể (`Narrator Attitude`):** Đồng cảm, châm biếm thân thiện, ngạc nhiên giả bộ, hay khách quan?
   - **Ngữ điệu, nhịp đọc & khoảng ngắt (`Cadence & Pauses`):** Câu nào đọc liền mạch như trò chuyện, từ nào nhấn nhả deadpan, chỗ nào để timeline chèn khoảng thở (`video-retime`)?
   - **Điểm chuyển cảm xúc (`Emotional Transition`):** Mốc ranh giới chuyển từ hài sang hồi hộp/nghiêm túc (và tuyệt đối tuân thủ `[NO-HUMOR ZONE]`).
2. **Cấm tách rời đạo diễn với đầu vào máy:** Không được chỉ viết mô tả diễn xuất đẹp trong bảng ghi chú mà bỏ quên việc chuyển ý đồ đó thành **chỉ dẫn thực thi được cho engine** (Audio Tags tương thích, dấu câu nhịp thở, cài đặt `stability`/`similarity_boost` và khoảng lặng timeline).

---

## 2. Cấu trúc Một Luồng (`Single Source` + Audio Tags) & Đồng bộ `D-212`

Mỗi video `AMN-16` xuất giọng theo chuẩn một file mỗi câu [`D-212`](../../../Decisions/D-212_voice-split-per-line-for-all-niches.md) (`T001..Tnn`) và dùng **một luồng duy nhất theo dạng section & subsection (`§4`)** trong `05b_VOICE_PRODUCTION.md` (không lặp bảng `§3b` hay `TSV` `§4b`):

| Thành phần | Vai trò | Quy tắc kỹ thuật |
| :--- | :--- | :--- |
| **`§4` — Nguồn duy nhất (`Single Source`)** | Dạng section (`### SC-nn`) và từng khối ```` ```text ```` cho từng `T-ID`, chứa lời đọc kèm `[tag]` diễn xuất tại những câu cần chuyển sắc thái để Owner review trực tiếp. | **`0` thẻ thuộc `BANNED_TAGS`**, `0` `<break>` SSML, `0` mã nguồn `[F/E/H/U]`. Khớp `100%` lời với `05_SCRIPT.md` khi bóc `[tag]` (kiểm bằng `check_voice_sync.py`). |
| **Bản `CLEAN` dẫn xuất tự động** | Dùng cho phụ đề `.srt`, đối chiếu chữ hoặc fallback cho model không hỗ trợ Audio Tags. | Tách tự động từ `§4` bằng `strip_voice_tags.py <05b> --markdown` (hoặc `--allow=""`), không lưu trùng lặp bằng tay trong `05b`. |

### Quy định sử dụng Audio Tags
- **Không đóng khung cố định, đối chiếu theo model:** Các tag như `[mischievously]`, `[sarcastic]`, `[curious]`, `[confused]`, `[chuckles]`, `[surprised]`, `[thoughtful]`, `[dryly]`, `[measured]`, `[sober]`, `[warmly]`, `[conversational]`, `[confident]`, `[excited]`, `[sad]` là tập đã thử nghiệm trên `Eleven v4`; với model/engine khác, **bắt buộc đối chiếu tài liệu model và thử âm thanh thật** trước khi đưa vào dùng.
- **Loại bỏ tuyệt đối `BANNED_TAGS`:** Theo [`strip_voice_tags.py`](../../../../.github/scripts/strip_voice_tags.py), các thẻ làm kịch hóa giả tạo hoặc hụt hơi (`inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed`) **bị cấm hoàn toàn**; thay bằng thẻ tự nhiên tiết chế (`[whispers]`/`[quietly]`/`[serious]`/`[firmly]` → `[measured]` hoặc `[sober]`; `[sighs]` → `[dryly]`; `[annoyed]` → `[conversational]`).
- **Không gắn tag máy móc:** Chỉ gắn Audio Tag ở nơi thật sự cần chuyển sắc thái diễn xuất (tỷ lệ tham khảo ~25–45% số câu **chỉ áp cho `Mode A`**; với **`Mode B` tiết chế**, thấp hơn nhiều vẫn đạt — ưu tiên để câu chữ tự cắt; `check_voice_sync.py --max-tag-ratio 0.85` chỉ cảnh báo nếu gắn tràn lan).
- **Sound Descriptors & Cấm SFX giả (`Anti-Fake-SFX`):** Mô tả âm môi trường, EQ nhẹ, hạ nhạc nền hoặc khoảng lặng theo `T-ID` chỉ nằm ở `Audio Cue` (`05`) và `Âm thanh / nhịp cảnh` (`05b`) để bàn giao Tầng 6/timeline — **tuyệt đối không** đẩy vào khối ```` ```text ```` của TTS. Cấm dùng *laugh track*, tiếng cười giả, hiệu ứng *boing/reaction* hay âm thanh trend có bản quyền, và **không** áp quota SFX theo phút. Các khoảng lặng dự kiến chỉ khóa cứng sau khi đo take thật (`D-212`).
- **Xây dựng Không gian Âm thanh theo Bối cảnh (`Sonic World-Building` — `06b`):** Nhạc nền (`BGM`) và không khí nền (`Ambience`) của mỗi tập **bắt buộc** khớp **thời kỳ, địa lý và văn hóa** của tác phẩm (vd: Hà Nội `1930` phải gợi đêm phố ẩm, tiếng *guốc mộc*, xe kéo, âm sắc *đàn nguyệt / đàn tranh / piano cũ* và sự va chạm *Âu hóa* — **cấm** đắp nhạc bảo tàng, tài liệu chiến tranh hay hồ sơ hiện đại lệch bối cảnh chỉ vì có sẵn trong kho). Khi kho `Docs/Resources/Audio/` chưa có âm sắc khớp, lập đề xuất tạo bộ `BGM/SFX` riêng dùng lại được cho cả tập/series, trình Owner duyệt chi phí, tải file `.mp3` local và đăng ký vào `BGM/README.md` & `SFX/README.md`.
- **Khóa cấu hình & Vô hiệu hóa take cũ khi sửa lời (`Re-render`):** Khi Owner đã duyệt `Voice ID`, `model`, `stability`, `similarity_boost` hoặc `K1`/`K2`, **nghiêm cấm** AI tự ý đổi giọng hoặc thông số trong lúc chạy các câu còn lại. Ngược lại, bất kỳ lần sửa lời, sửa Audio Tag hay sửa cue diễn xuất nào đều làm mất hiệu lực `PASS` của các take cũ thuộc `T-ID` đó (và các câu kề trong Request Stitching) — bắt buộc ghi rõ danh sách cần gen/nghe lại tại `05b §5a`.

---

## 3. Cổng Chất lượng Giọng đọc (`Voice Quality Gate` — trước khi gen hàng loạt)

Trước khi Owner phê duyệt tạo toàn bộ bộ câu thoại (và trước Tầng 8), bắt buộc chạy mẫu **Scratch A/B** trên các cảnh đại diện (mở đầu, cảnh hài/meme, cảnh chuyển nghiêm, cảnh tên riêng khó) và xác minh đủ `8` điểm sau trên **audio thực tế** (kèm kiểm Scribe STT nếu dùng Audio Tags):

1. Người kể có rõ cá tính và chính kiến của một người bạn kể chuyện không?
2. Tiếng cười có nảy ra từ tình huống truyện hay đang nhồi tiếng lóng?
3. Các meme sử dụng có còn hợp văn hóa và thời điểm sản xuất không (đối chiếu `MF-nn`)?
4. Giọng đọc thật có truyền tải đúng ý đồ diễn xuất của từng cụm beat không?
5. Nhịp *punchline*, ngắt chữ và độ trễ có vừa tai, không vấp/không nuốt chữ không?
6. TTS có đọc nhầm tên Audio Tag thành chữ tiếng Anh (hoặc tạo tiếng cười/thở giả) không?
7. Chuyển đổi từ hài sang nghiêm (`[NO-HUMOR ZONE]`) có tự nhiên, mượt mà không?
8. `05_SCRIPT.md` và `§4` của `05b_VOICE_PRODUCTION.md` (khi bóc `[tag]`) có khớp `100%` ID, lời và tên file (`check_voice_sync.py` pass) không?

> **Ranh giới bắt buộc:** Kiểm tra văn bản & STT chỉ chứng minh phần kỹ thuật sạch lỗi; **nghe thử bằng audio thực tế và xác nhận của Owner là bước không thể thay thế**.

### Kiểm tra tự động tầng diễn xuất (`Common` + Profile `AMN-16`)

- **Tầng `Common` (`VA-C01..VA-C06`, dùng chung mọi ngách):** xem nguồn gốc duy nhất tại [`GUIDE_VOICE_ACTING_QA.md`](../../../Documentary-System/common/guides/GUIDE_VOICE_ACTING_QA.md) (nhất quán bảng Vai/Voice ID, sạch `BANNED_TAGS`/SSML/`[pause]`, tách VO–SFX, khớp header tags, báo cáo số liệu không quota cứng, bảo vệ `[NO-HUMOR ZONE]`).
- **Tầng Ngách `AMN-16` (`--profile amn16`, chỉ áp dụng cho `AMN-16`):**

| Mã | Kiểm tra riêng `AMN-16` | Căn cứ | Mức |
| :--- | :--- | :--- | :---: |
| `VA-N16-01` | Đối chiếu tag thực dùng với tập `15` tag đã thử STT trên `eleven_v4` VI (`D-237`; tag mới phải audition & kiểm Scribe STT trước khi khóa) | `Channel/Voice-Acting-and-Sound-Direction.md §3` | `WARN` |
| `VA-N16-02` | Báo cáo tỷ lệ tag theo dải tham khảo **đo từ các tập `Mode A`**: **Long** (`≥ 60` câu) ~`25–50%` (thực đo `38.0–38.7%`); **Short** (`< 60` câu) ~`50–85%` (thực đo `63.6–80.0%`) — **chỉ tư vấn cho `Mode A`, không áp cho `Mode B` tiết chế và không áp quota cứng** | Đo thực nghiệm 5 tệp `05b` của `AMN-16` (`2026-12-22`) | `WARN` |
| `VA-N16-03` | Cảnh báo tư vấn khi tag hài (`chuckles`, `sarcastic`, `mischievously`, `excited`) chuyển thẳng sang `[sad]` trong vòng `2` câu mà thiếu đệm (`sober`/`measured`/`thoughtful`/`dryly`) — người duyệt tự cân nhắc bằng tai | Heuristic biên tập `[ED-PRIN-06]` (không phải giới hạn engine) | `WARN` |

```powershell
python .github/scripts/check_voice_acting.py <path/to/05b_VOICE_PRODUCTION.md> --script <path/to/05_SCRIPT.md> --profile amn16
```

---

## 4. Đạo diễn Cảnh truyện Chuyển động (`CH-8`), Visual QA & QC Bản dựng (`Production-Standard`)

- **Hình ảnh & Đạo diễn:** Áp dụng trọn bộ [`Channel/Visual-Storytelling-Direction.md`](../Channel/Visual-Storytelling-Direction.md) (kế thừa từ `AMN-15` `pilot01-weekend-plans` & `ZUP-01 §4` trên chất sơn dầu người lớn `D-226`, `D-228`): **không** dựng slideshow tĩnh đơn điệu; rà `10` phương diện đạo diễn, phối hợp `2×4`, `ACTING_SHEET` (`2×2`), `COMIC_PAGE` (`1→2→3` / `Split` / `Inset`), **không** overlay chữ khai AI trên khung hình (khai ở mô tả và màn cuối), khai `Altered content = Yes`.
- **Chuyển động, hệ FX `AMN-15` & khoảng lặng:** Chủ động tận dụng trọn bộ FX dựng truyện của `AMN-15` trong `vidkit` cho tranh tĩnh (`comic-motion`, `comic-panel` `split_keys`/`inset`, `comic-fx`, `comic-manpu`, `comic-sfx`, `warp`, `particles`, `effect`, `adjust`), `J/L-cut` chuyển `ENV`, chống *split-attention* trên câu đinh; `30 fps`; khoảng lặng đặt ở `timeline.json` (`D-212`).
- **Visual QA & Motion QC (`§6–§7`):** Mọi ảnh AI qua `10` tiêu chí Visual QA trước khi vào dựng; bản dựng kiểm `video-check` + `--lint-only`, contact sheet `2 fps`, `video-sound` (`0` lặng ngoài ý đồ), `-14.0 LUFS / ≤ -1.0 dBTP`, SHA-256 và duyệt `1×` trên điện thoại.
- **Phụ đề & Màn cuối:** Theo [`Style-Menu.md`](../Workflow/Style-Menu.md) (`P1` chữ trơn cho `K1` hoặc `P2` phân màu không hộp nền đen cho `K2`); màn cuối ghi công & nguồn thật theo [`Production-Standard §8`](../Workflow/Production-Standard.md#8-ghi-công-và-nguồn-ở-màn-cuối-mọi-video-amn-16).

---

## 5. Hình ảnh tĩnh comic-panel (2026-12-21)

### Nguyên tắc
Ảnh tĩnh nhưng không slideshow buồn ngủ: chuyển động đến từ cắt cảnh, đổi bố cục, đổi cỡ cảnh và panel kể chuyện. **Mọi hồ sơ Tầng 6 của `AMN-16`** bắt buộc lập đủ bộ ba: **`06_VISUAL_STORYBOARD.md`**, **`06_COMIC_PAGE_DIRECTION.md`** (theo chuẩn đạo diễn trang truyện `opening → settled`, thứ tự mắt đọc, `crop` truy về ảnh gốc và phản biện `6` điểm mù), và **`06b_AUDIO_DESIGN.md`** (kèm nguyên tắc `Sonic World-Building` đúng thời kỳ/văn hóa) — không giao bản liệt kê tái sử dụng ảnh rời thiếu đạo diễn trang.

### Bắt buộc
1. Xoay bố cục liên tục: full khung → comic 2 panel phản ứng → 3 panel hành động → insert vật phẩm/bàn tay → thẻ chương → thẻ đúc kết.
2. Panel 3 nhịp cho hành động: gõ cửa → cửa mở → nhân vật phản ứng; không cần animation.
3. Đổi cỡ cảnh mỗi nhịp: toàn cảnh, trung cảnh thoại, cận mặt, insert vật phép, toàn cảnh sau lưng lúc rời đi/kết.
4. Cắt hoặc đổi layout mỗi 4–8 giây ở đoạn thoại/hành động; thẻ đúc kết giữ lâu hơn để đọc.
5. Nhân vật có dấu hiệu nhận diện cố định: dáng tóc, trang phục, màu chủ đạo, một phụ kiện riêng; giữ nguyên 3 ngôn ngữ, chỉ đổi giọng/chữ.
6. Chừa vùng sub sạch ở 15–20% dưới khung hoặc dải nền bán trong suốt cố định; bong bóng thoại, banner và sub không tranh cùng một vùng.
7. Một lớp chữ chính tại một thời điểm: sub mang thoại; chữ trên hình chỉ là tên chương, từ phép, mốc tiến độ hoặc câu đúc kết. Không lặp nguyên sub trong bong bóng.
8. Master hình không chữ đọc được trên biển hiệu/sách/vật phẩm; xuất lớp chữ riêng cho VI/JA/EN, kiểm độ dài dòng từng ngôn ngữ.
9. Mốc tiến độ trong truyện: “Thử thách 1/3”, “Điều ước thứ hai”, biểu tượng chìa khóa/sao/lông vũ đầy dần.
10. Thẻ câu hỏi 3–5 giây trước đoạn lộ diện/cao trào để khán giả đoán, rồi mới mở.
11. Tái dùng hình khóa ở cao trào/tổng kết bằng crop gần hơn, chia panel khác hoặc đổi tông màu; ý nghĩa/framing phải khác lần đầu.
12. Bảng màu mỗi truyện: nền ấm thống nhất của kênh + một màu nhấn theo bối cảnh (rừng xanh, hoàng cung tím, biển teal, nguy hiểm đỏ).
13. Kết: thẻ đúc kết sạch + tease hình tập sau 3 giây; logo kênh nhỏ, cố định vị trí.
14. Chuyển động ảnh tĩnh: zoom một chiều chậm 102–108%, chuyển panel trượt/lật trang, hiệu ứng sáng/lấp lánh cho phép thuật.
15. Kiểm bản final với caption nền tảng bật, ở kích thước điện thoại; caption không được che chữ khóa/sub cháy.

### Cấm
- Giữ một trung cảnh lâu chỉ thay sub.
- Sub cháy + caption + bong bóng chồng nhau.
- Nhân vật đổi tóc/trang phục/màu giữa các cảnh không có lý do truyện.
