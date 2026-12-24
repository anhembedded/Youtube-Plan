# VP-906 — Làm Đĩ bản dựng điện ảnh (owner chốt 2026-12-24)

Bản trình bày **chốt phát hành**. Nền nội dung là VP-905 main `b575d6b`:
thoại, voice, BGM/SFX và ending timing của PC là chuẩn (ending 60s theo
BGM-39 timelapse, SFX-75…85 đã có trong repo). VP-906 chỉ thay **cách dựng**,
học từ đoạn ending lật ngược chân dung owner duyệt: hình tĩnh nhưng có chuyển
động, chiều sâu và ánh sáng sống. Không gen lại hình nào. VP-905 (UI giấy
kem/mực/đỏ) giữ nguyên làm fallback, không xóa.

Tổng thời lượng **2926,875s (48:46,875)**: 575 beat SC01–64 tới 2866,875s +
ending epilogue 60s (`END-B01…B10`, giây 50 của BGM-39 là chuyển sang màn
đen `END-B10`).

## Hệ dựng điện ảnh (thay UI giấy kem của VP-905)

| Lớp | VP-905 cũ (fallback) | VP-906 điện ảnh (chốt) |
|---|---|---|
| Khung hình | Panel lệch/xiên trên giấy kem, viền truyện tranh | Full-bleed toàn khung, letterbox mềm 76px@1080p |
| Camera | Zoom 1.0→1.08 máy móc mọi beat | Grammar theo job: establishing push-in, đối thoại profile-drift/pan, vật chứng macro-push, cuối cảnh pull-back, ký ức memory-pull, vùng lặng quiet-hold |
| Chiều sâu | Phẳng | Tiền cảnh mờ theo địa điểm: bokeh đèn ấm (đêm/đèn đỏ), bokeh nến (cưới), mưa (SC15/16/38/41), bụi nắng (ban ngày), bụi phòng (còn lại); parallax ngược hướng pan |
| Ánh sáng | Tĩnh | Flicker đèn/nến cảnh đêm, grade hổ phách–teal, grain + vignette nhẹ |
| Chuyển cảnh | Wipe/crossfade giấy | Dissolve 0,35s trong cảnh, 0,55s sang cảnh, fade-black 0,7s vào chương lớn + vùng lặng |
| Chữ | Thẻ chương giấy, quote/hook plate | Typography serif mảnh lower-third trên hình tối: title mở phim + 5 chương lớn (SC08/22/34/44/55); chữ ending giữ nguyên plate đã duyệt |
| Phụ đề | Trên dải giấy dưới panel | Soft subtitle (mov_text) + SRT rời, lower-third điện ảnh |
| Vùng lặng SC20/21/42/45/56 | Như cảnh thường | Quiet-hold: zoom vi mô, không tiền cảnh, không flicker, fade-black vào/ra |

Mỗi video clip trong `timeline.json` mang `layer.fx=cinematic-fullbleed` +
`camera/foreground/flicker/grade` + `transition`. Track voice/bgm/sfx và
timing video/overlay END-TEXT **nguyên trạng VP-905 main `b575d6b`** — kiểm
cơ học khi transform: voice/bgm/sfx bằng nhau từng clip, video id/start/end
bằng nhau, pictures bằng nhau.

## PC đã đổi gì từ `ccb484c` (nền bản thử) tới `b575d6b` — đã merge vào VP-906

- `8460f40` BGM-39 timelapse ending 60,03s thay BGM-38: ending retime
  43,1s → 60s, SFX-80…85 dời theo, SFX-75…79 sync file thật vào
  `long/vi/sfx/` (12 clip trong timeline nay đủ file).
- `e9b036b` sửa schema `below_voice_db` của BGM-ENDING, clamp SFX80…85,
  đăng ký BGM-39.
- `b575d6b` dời BGM về `Docs/Resources/Audio/BGM/`, bỏ `long/vi/bgm` trùng.
- `bdf78bb` docs/voice-line checks; `d8f589f` + `b6318c0` vidkit bound
  memory ảnh timeline (không đổi nội dung phim).
- Thoại/voice/beat phim chính không đổi trong 6 commit này; chỉ 22 clip
  ending/audio đổi. Conflict xử lý: nội dung/audio lấy PC, presentation
  lấy VP-906 — transform áp lên timeline PC mới nhất, không ghi đè bằng
  bản thử cũ.

## File

- `timeline.json` — VP-906 (585 video clip gồm ending, 11 overlay,
  236 voice, 146 sfx, 16 bgm, 573 picture khai báo / 373 dùng thật).
- `project.json` — 1920×1080@30.
- `tools/build_vp906.py` — renderer PIL/ffmpeg chạy từ repo (xem checklist).
- `PC-RENDER-CHECKLIST.md` — assemble asset + lệnh render final 1080p + QC.
- Ý đồ/khóa hình: `../../05_SCRIPT.md` mục Đoạn kết + `../VP-905_vi/ENDING.md`
  (asset ending Drive, prompt ElevenLabs provenance).

## Giới hạn kỹ thuật — nói thẳng

Vidkit hiện biểu diễn được full-bleed picture + zoom keys theo focal +
crossfade; **chưa** biểu diễn được tiền cảnh procedural (bokeh/mưa/bụi),
flicker, grade/grain/vignette/letterbox stack, typography vẽ chữ,
fade-black theo beat. Vì vậy render final đi bằng `tools/build_vp906.py`
(PIL/ffmpeg) ở 1920×1080, hoặc mở rộng vidkit theo spec layer trong
timeline rồi render vidkit. Preview thử gu 854×480@10fps owner đã duyệt
2026-12-24 (render trên nền `ccb484c`, ending còn BGM-38/43,1s; bản merge
này đã đồng bộ ending/nhạc PC mới nên tổng dài hơn preview 16,9s).
