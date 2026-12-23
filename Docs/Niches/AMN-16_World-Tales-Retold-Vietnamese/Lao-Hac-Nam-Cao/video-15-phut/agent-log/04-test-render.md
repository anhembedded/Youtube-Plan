# Agent 4/10 — Ghép TEST ngang + dọc Lão Hạc bản 15 phút

- Ngày: 2026-12-23 (Asia/Saigon)
- Phạm vi: ghép test theo timeline/ASS agent 3; **chưa final, không đăng**.
- Kết luận: **PASS ghép test** (2 bản đủ 915,37s, đúng layout/phụ đề vùng trên/show sau cảnh 27,
  H.264 High/yuv420p/tv/faststart 30fps, −14,0 LUFS) — **nhưng file chưa nằm trong workspace
  vì quota đĩa home/workspace đã đầy** (mục 5). File hoàn chỉnh đang ở `/tmp/lh4-out/`,
  cần giải phóng ≥210MB quota rồi copy vào `video-15-phut/` (lệnh ở mục 5).

## Tài liệu đã đọc (đọc-trước-khi-làm)

1. `~/workspace/custom-skills/narrated_story_video_production/SKILL.md` — khóa hình/sub theo
   duration giọng đo thật, phụ đề vùng trên nền tối, dọc thiết kế lại không cắt ngang,
   test độ phân giải thấp trước final, encode Windows H.264 High/yuv420p/tv/faststart,
   agent tuần tự check chéo, đo loudness ~−14 LUFS, decode-scan + trích khung QC.
2. `agent-log/01-script-check.md` (PASS: 64 cảnh + show 364,084–376,684s, meme cắt từ 33/45,
   nhạy cảm 0, MP3 915,370s), `02-asset-check.md` (FAIL final/PASS test: thiếu thumbnail,
   cảnh dọc 35 chữ giả thư pháp, show ngang 1280×720), `03-timeline-check.md`
   (PASS ghép test: 65 khối, xfade 0,30s kết thúc đúng mốc cảnh mới, 23 overlay,
   ASS karaoke vùng trên màu theo người nói).
3. `timeline.json` + `phu-de-ngang.ass` + `phu-de-doc.ass` trong `video-15-phut/`;
   layout chuẩn test v4 (`03-bo-cuc-chuan-safe-zone.md`, `build_test_v4.py`).

## 1. Cách ghép (script `video-15-phut/build-test.py`, chạy lại được)

- 65 khối SC01→SC27 → **SHOW-MEME 364,084–376,684 (12,600s, hard-cut 2 đầu)** → SC28→SC64.
  Chỉ dùng asset agent 2 cho phép (`SC*.jpg`, `canh-*-doc-1080x1920.jpg`, `inset/raw/*.jpg`,
  badge PNG, show phép thuật); loại contact sheet/thẻ card/`media-generation-*`/show cũ.
- Ảnh tĩnh: canvas safe-zone chuẩn v4 — nền blur cùng tranh, band tối header+phụ đề,
  đường kẻ vàng, ảnh **contain** trong card bo góc (ngang x40–1240/y176–680;
  dọc x36–612/y264–1008), đáy khung trống. Zoom chậm một chiều 3,2% (cảnh ≥45: 2,2%),
  luân phiên in/out theo timeline, bằng crop thu dần trên canvas rồi scale về khung test.
- Chuyển cảnh xfade fade 0,30s, offset = mốc cảnh mới − 0,30 (nằm trong khoảng lặng,
  hình ổn định khi giọng vào); 3 chain SC01–27 / SHOW / SC28–64 rồi concat.
  **Sửa lỗi timeline khi ghép:** SC27 và SC64 bị xfade *vào* ăn 0,3s đầu nhưng
  `render_dur_s` của agent 3 không cộng bù (chỉ cộng cho khối có `xfade_to_next`) —
  bản ghép đầu tiên vì thế ngắn 0,54s và show/toàn bộ phần sau lệch sớm 0,3s so với
  giọng/phụ đề. Đã cộng bù 0,3s cho SC27+SC64 trong `build-test.py` (`eff_dur`) và
  render lại; bản bàn giao dưới đây là bản đã sửa. Agent 3/final cần áp cùng sửa này
  nếu sinh lại timeline.
- Show meme: clip đặt contain trong card trên nền blur từ chính clip, band tối + kẻ vàng
  phủ trên, **tắt tiếng clip** (nhạc 124 BPM + giọng đã duck sẵn trong MP3 chính).
- 23 overlay inset/badge khóa onset→end đúng dòng thoại theo timeline, fade alpha 0,25s;
  ngang inset góc dưới-phải/badge dưới-trái, dọc inset dưới-trái/badge dưới-phải trong card
  (né rail phải + caption đáy); inset dọc dùng bản raw, không thẻ card. Badge chỉ cảnh ≤13.
- Âm thanh: 1 MP3 giọng `giong-15-phut/Lao-Hac-giong-15-phut.mp3` nguyên vẹn
  (không nhạc nền toàn tập, không đổi loudness), AAC 160k/48kHz/stereo.
- Phụ đề ASS agent 3 burn nguyên trạng (karaoke vùng trên, màu theo người nói, header
  "LÃO HẠC — NAM CAO"), font Noto Sans Bold có trên máy ghép.
- Encode: libx264 **profile High, yuv420p, color_range tv, bt709, 30fps, faststart**
  (moov ở đầu file, đã kiểm), CRF20 preset superfast cho bản test này
  (script mặc định CRF18; veryfast chỉ đạt 0,74× trên máy này, ultrafast ra
  Constrained Baseline không đạt chuẩn High nên không dùng).

## 2. Kết quả đo (ffprobe + ebur128 + decode-scan toàn file)

| | test-ngang.mp4 | test-doc.mp4 |
|---|---|---|
| Kích thước khung | 1280×720 | 720×1280 |
| Duration format / video / audio | 915,400 / 915,400 / 915,370s | 915,400 / 915,400 / 915,370s |
| Frame hình | 27.462 @30fps | 27.462 @30fps |
| Codec | H.264 **High** L3.1, yuv420p, tv, bt709 | H.264 **High** L3.1, yuv420p, tv, bt709 |
| Audio | AAC-LC 48kHz stereo | AAC-LC 48kHz stereo |
| Loudness tích hợp / true peak | **−14,0 LUFS / −1,3 dBFS** (LRA 2,5 LU) | **−14,0 LUFS / −1,3 dBFS** (LRA 2,5 LU) |
| Dung lượng / bitrate tổng | 116.042.428 byte / ~1.014 kbps | 94.132.994 byte / ~823 kbps |
| SHA-256 | `a8a40880cccbb1e8ece78e6494a9c818cbda23853a69cdb5bc2102141bbdd52e` | `353dadeb62f526d9ff8f9eab372ddcf48361b529746db30a44561a1f368c6d9f` |
| Decode-scan toàn file | OK, 0 lỗi | OK, 0 lỗi |
| Faststart | moov trước mdat | moov trước mdat |

Duration khớp timeline/MP3 915,370s (video dài hơn 0,03s = 1 frame đệm cuối, không cắt giọng).

## 3. QC trực quan khung trích (3s / 50s / 368s show / 622s / 910s, cả 2 hướng)

- Phụ đề nằm vùng trên dưới header, nền tối, đủ dấu, karaoke đổi màu theo tiến trình,
  màu đúng người nói (vd 50s Lão Hạc xanh nhạt, 368s người dẫn vàng); không chữ ở đáy.
- 50s (cảnh 05): inset IN01 hai suất cơm + badge "SUẤT CỦA CẬU VÀNG" đúng góc, không che mặt,
  không chồng nhau ở cả ngang lẫn dọc; dọc né rail phải.
- 368s (show): meme Cậu Vàng trong card, phụ đề VO-062 vẫn ở band trên, chữ pill meme đọc được;
  show bắt đầu đúng cửa sổ sau cảnh 27 (đã sửa lệch 0,3s ở mục 1).
- Card ảnh không lấn band phụ đề; đáy ngang 680–720 và đáy dọc 1020–1280 trống.

Chưa QC: nghe bằng tai người (giọng/luyến láy/tách-tạch), xem toàn tập chuyển động zoom
(khung trích + đo máy không thay xem hết), karaoke từng từ vẫn là ước lượng của agent 3.

## 4. Giới hạn bản test (nói rõ, không phải final)

1. Canvas zoom ở 1× khung test (crop bước 2px) để render kịp trên máy 1,5 CPU —
   final phải render từ asset gốc với canvas lớn hơn (≥1,5–2×) cho zoom mượt, không upscale bản test.
2. CRF20/superfast: đủ duyệt nội dung/nhịp/layout; final 1920×1080 + 1080×1920 encode lại từ gốc.
3. Show contain trong card nên nhỏ hơn full-frame, nền blur quanh clip hơi sáng/nhạt —
   owner xem test quyết giữ card hay cho show tràn khung ở final.
4. Credits cảnh 64 vẫn là nền trống (chưa chữ credits 2 cột/tên giọng — chờ owner chốt, agent 3).
5. Blocker final của agent 2/3 giữ nguyên: thiếu thumbnail ngang + bìa dọc;
   `canh-doc-64/canh-35-doc-1080x1920.jpg` chữ giả thư pháp; show ngang mới 1280×720
   (render lại 1920×1080); chưa nhạc nền toàn tập; trạng thái duyệt script/MP3 của owner
   cần xác nhận chính thức.

## 5. BLOCKER bàn giao file — quota đĩa đầy

- Khi render lần đầu vào `video-15-phut/test-ngang.mp4`, ffmpeg chết ở 52MB:
  `Disk quota exceeded`. Kiểm tra: toàn bộ home/workspace không ghi thêm được
  (`dd` 100KB cũng fail), workspace đang ~108GB. Agent 4 **không tự xóa file của user**
  để lấy chỗ (chỉ xóa bản render dở của chính mình).
- Hai bản test hoàn chỉnh hiện ở **`/tmp/lh4-out/test-ngang.mp4`** và
  **`/tmp/lh4-out/test-doc.mp4`** (SHA-256 mục 2). `/tmp` là tmpfs, mất khi máy restart —
  cần copy sớm sau khi giải phóng ≥210MB quota:
  `cp /tmp/lh4-out/test-ngang.mp4 /tmp/lh4-out/test-doc.mp4 ~/workspace/your_files/Lao-Hac/video-15-phut/`
  rồi đối chiếu SHA-256 ở mục 2. Thử copy lại lúc 23:18 vẫn `Disk quota exceeded`
  (bản copy dở đã xóa).
- Script ghép + log này đã ghi được vào workspace (file nhỏ, dùng phần quota vừa giải phóng
  từ bản dở). Nếu quota chưa giải phóng mà `/tmp` bị xóa, chạy lại:
  `OUTDIR=/tmp/lh4-out python3 video-15-phut/build-test.py ngang doc`
  (canvas/overlay cache ở `/tmp/lh4-build/`; mỗi bản render ~12–15 phút trên máy này).

**Kết luận cổng 4 (ghép test): PASS về nội dung/kỹ thuật, CHƯA bàn giao được vào workspace
do quota** — agent 5/10 QC độc lập trên file ở `/tmp/lh4-out/` (hoặc bản đã copy) được ngay;
final chỉ render sau khi owner duyệt test + xử lý blocker mục 4–5.
