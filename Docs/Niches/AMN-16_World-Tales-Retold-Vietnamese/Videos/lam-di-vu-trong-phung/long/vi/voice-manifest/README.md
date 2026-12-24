# Voice manifest baseline — *Làm Đĩ* AMN-16

Baseline đóng ngày **2026-12-24** từ `../SCRIPT-REVISION-2026-12-24.md`, sau khi sửa audit điểm 14–18. Mục đích: các lượt sửa script sau chỉ gen lại đúng thoại đã đổi, không gen lại toàn bộ 348 câu.

## File

- `voice-manifest-baseline.json` — baseline máy đọc, 348 entry T001–T348.
- `voice-manifest-baseline.csv` — cùng dữ liệu để mở bảng tính/lọc.
- `diff_voice_manifest.py` — parser + diff, chỉ dùng thư viện chuẩn Python 3.

Mỗi entry gồm `scene`, `t_id`, `speaker`, `text` nguyên văn VOICE, `pause_seconds`, `text_hash`, `voice_hash`, `expected_filename`, `status=pending_gen`, `voice_cast/model/settings=unassigned`, `manual_regen=false`, `source_script`, `baseline_date`.

## Quy ước hash và tên file

- Chuẩn hóa text: Unicode **NFC**, gộp mọi khoảng trắng liên tiếp thành một dấu cách. **Giữ nguyên dấu câu và chữ hoa/thường**, vì đổi diễn đạt/dấu câu có thể đổi cách đọc nên phải gen lại.
- `text_hash = SHA-256(text chuẩn hóa)`.
- `voice_hash = SHA-256(speaker chuẩn hóa + "\n" + text chuẩn hóa)`. Speaker gồm nhãn diễn đặc biệt trong dòng T, ví dụ `HUYỀN · ĐỌC NHẬT KÝ`, nên đổi nhãn diễn sẽ đổi `voice_hash`.
- `pause_seconds` **không** nằm trong `voice_hash`: đổi nghỉ chỉ sửa timeline, không gen lại voice.
- `expected_filename = T157_HUYEN_<voice_hash_12>.wav`: mã T, speaker slug không dấu/chữ hoa/gạch dưới, 12 ký tự đầu của `voice_hash`. Ví dụ nhãn đọc nhật ký thành `HUYEN_DOC_NHAT_KY`.

## Chạy diff sau khi sửa script

Từ thư mục này:

```bash
python3 diff_voice_manifest.py
```

Mặc định script đọc `../SCRIPT-REVISION-2026-12-24.md` và so với `voice-manifest-baseline.json` cùng thư mục. Kết quả bảng gồm summary và các T thay đổi: `unchanged`, `text_changed`, `speaker_changed`, `added`, `removed`, `pause_only_changed`, `needs_regen`.

Xuất JSON/CSV để đưa cho PC/section gen voice:

```bash
python3 diff_voice_manifest.py --format json --output /tmp/voice-diff.json
python3 diff_voice_manifest.py --format csv --output /tmp/voice-diff.csv
python3 diff_voice_manifest.py --script /path/to/SCRIPT-REVISION.md --baseline voice-manifest-baseline.json
```

Xem mọi dòng kể cả unchanged:

```bash
python3 diff_voice_manifest.py --show-unchanged
```

Chỉ tạo baseline mới khi owner chốt một mốc thoại mới. Lệnh này ghi đè JSON/CSV trong thư mục đích, nên không chạy tùy tiện sau mỗi lần sửa nhỏ:

```bash
python3 diff_voice_manifest.py --write-baseline-dir .
```

## Quy tắc gen lại

Gen lại khi bất kỳ yếu tố nào sau đây đổi:

- `text` đổi, kể cả dấu câu/chữ hoa thường làm đổi nhịp đọc.
- `speaker` hoặc nhãn diễn đặc biệt đổi, ví dụ `HUYỀN` thành `HUYỀN · ĐỌC NHẬT KÝ`.
- Voice cast, model, settings, tốc độ, cảm xúc chỉ đạo hoặc ngữ cảnh cảm xúc của câu đổi.
- Câu giống chữ nhưng vị trí/ngữ cảnh cảm xúc đổi đến mức cách đọc cũ không còn đúng: đánh dấu `manual_regen=true` trong manifest làm việc của lượt gen đó. Diff sẽ tính là `needs_regen` dù hash không đổi.

Không gen lại chỉ vì:

- `pause_seconds` đổi: cập nhật timeline/ghi nghỉ.
- Block `[HÌNH/ÂM — KHÔNG ĐỌC: ...]`, camera, ambience, Foley, nhạc hoặc thứ tự hình đổi mà thoại/ngữ cảnh đọc không đổi.
- Tên file baseline/CSV được sao chép sang máy khác.

Khi bắt đầu gen thật, cập nhật `status`, `voice_cast`, `model`, `settings` trong manifest làm việc của production; không sửa baseline lịch sử nếu chưa chốt mốc mới. File WAV nên giữ đúng `expected_filename` để diff/hash truy vết được tới từng câu.
