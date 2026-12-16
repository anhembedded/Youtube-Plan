# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày phát hành đầu tiên:** [YYYY-MM-DD]
- **Tập hợp bản dựng:** `long/en`, `long/vi`, `short/en`, `short/vi`

---

**Bản QC Long EN hiện tại** `pilot01-long-qc.mp4` tái dựng, 13:03,5, SHA-256 `96a77518f0d8778bc48c43902ecdc52814f6792b7bccb55efa116171596dad2d`. Đã kiểm kỹ thuật ở [Final QC](long/en/08_FINAL_QC.md). Chờ phản biện và nghiệm thu đúng bản trước khi phát hành. [Hồ sơ v2.41 lịch sử](owner-review/qg7-audio-revision/README.md#bản-duyệt-v241--2026-12-14).

## 1. Danh mục Liên kết Xuất bản Công khai (Public URLs)

| Định dạng & Ngôn ngữ | Nền tảng phát hành | Ngày đăng | URL công khai | Ghi chú xuất bản |
| :--- | :--- | :---: | :--- | :--- |
| **Bản dài 16:9 (EN)** | YouTube Main | [YYYY-MM-DD] | [URL] | Kênh chính thức quốc tế |
| **Bản dài 16:9 (VI)** | YouTube Vietnam | [YYYY-MM-DD] | [URL] | Kênh tiếng Việt |
| **Bản ngắn 9:16 (EN)** | YouTube Shorts | [YYYY-MM-DD] | [URL] | Shorts quốc tế |
| **Bản ngắn 9:16 (VI)** | YouTube Shorts | [YYYY-MM-DD] | [URL] | Shorts tiếng Việt |
| **Bản ngắn 9:16 (VI/EN)**| Facebook Reels | [YYYY-MM-DD] | [URL] | Fanpage cộng đồng |

---

## 2. Số đo Hiệu quả theo Từng Biến thể (Variant Analytics Snapshots)

### 2.1 Bản dài 16:9 — Tiếng Anh (`long/en`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 30s (%) | Xem hết (%) | CTR (%) | Lượt bình luận | Lượt chia sẻ | Giờ xem |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — | — |

### 2.2 Bản dài 16:9 — Tiếng Việt (`long/vi`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 30s (%) | Xem hết (%) | CTR (%) | Lượt bình luận | Lượt chia sẻ | Giờ xem |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — | — |

### 2.3 Bản ngắn 9:16 — Tiếng Anh (`short/en`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 3s (%) | Xem hết (%) | Tỉ lệ xem/bỏ qua (Viewed vs Swiped) | Bình luận | Chia sẻ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — |

### 2.4 Bản ngắn 9:16 — Tiếng Việt (`short/vi`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 3s (%) | Xem hết (%) | Tỉ lệ xem/bỏ qua (Viewed vs Swiped) | Bình luận | Chia sẻ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — |

---

## 3. Đánh giá & Rút kinh nghiệm (Post-Mortem Insights)

- **So sánh hiệu quả giữa các biến thể:** [Bản ngôn ngữ nào hoặc định dạng nào giữ chân người xem tốt hơn? Tại sao?]
- **Điểm rơi giữ chân (Retention Drop-off Analysis):** [Đoạn nào trong timeline có tỉ lệ thoát cao nhất? Cơ chế do đâu: nhịp chậm, hình minh họa nhàm chán hay câu chữ trúc trắc?]
- **Bài học cho tập tiếp theo:** [Kinh nghiệm cụ thể ghi nhận vào Sổ quyết định cấp ngách]

## Production Integration Spike — EPIC-042E (`2026-12-05`)

[Ba preview có tiếng](owner-review/epic042e/README.md): Your Turn `15.001 s` (`b59d30ee3d29`), PL `18.378 s` (`ed8dfab3255c`), Notebook/Summary/End `41.583 s` (`0a8f803c6d3e`); `24 fps`, `1920×1080`, âm lượng lần lượt `−14.6/−14.8/−15.0 LUFS`, true peak `−1.5/−1.5/−1.2 dBTP`. Đã xem key plates, mobile sheet và sheet `3 fps`; PDF sáu trang render bằng Poppler, ảnh nhúng khớp RGB `6/6`. Rà độc lập đạt engineering preview, chưa thay HG-2/HG-3 hay KPI-7. Owner art direction accepted; nghe/điện thoại/Studio placement và tập Pilot đầy đủ còn chờ.

## Kiểm bản dựng Pilot 01 v2 & Rà độc lập từng giây — EPIC-042F/G (`2026-12-06`)

- **Main Animated Video v2 (`8` phần):** `long/en/produce/VP-026_en/build/pilot01-weekend-plans.mkv` (`sha256_12: fca566125e24`, `218.80 s` video / `218.92 s` audio, `6564` frames, `30 fps`, `1920×1080`, `BT.709`, `48 kHz`, `48.5 MiB`, `AU-1: -14.3 LUFS PASS`, `AU-2: -1.3 dBTP PASS`, `AU-4: none PASS`, `AU-5: 0.00 s PASS`, `video-sound` `50/50` cảnh `0` khoảng lặng).
- **Passive Listening Companion v2 (`PL-01`):** `long/en/produce/VP-026_en/build/pilot01_passive_listening.mkv` (`sha256_12: 3c6c096396bf`, `124.02 s`, `3718` frames, `30 fps`, `1920×1080`, `BT.709`, `48 kHz`, `15.4 MiB`, `AU-1: -14.6 LUFS PASS`, `AU-2: -2.5 dBTP PASS`, `Intro + Pass 1 (10 lượt) + Pass 2 (10 lượt) + Outro`).
- **Companion Booklet v2 (`BK-01..06`):** `booklet/dist/` (`6` PNG `1200×1700` full-bleed + `booklet.pdf` lossless + `index.html` responsive).
- **Rà độc lập từng giây (`Round 1 -> Fix -> Round 2`):** Round 1 (`166750be`) phát hiện `11` lỗi chặn / `9` lỗi vừa / `3` lỗi nhẹ; đã sửa toàn bộ (thêm giọng `TPL-02/03`, `Pass 1/Pass 2`, `TPL-04` dải dưới, cân bằng `norm_gemma_*` + mép alpha + `cap_speaking/listening` quay vào, `BT.709` + `AU-2`, `fill_blank` đồng bộ `BK-06`). Round 2 (`5fee2380`) soi `100%` (`19` sheet + `3` storyboard Main, `11` sheet PL-01, `6` trang + `index.html` Booklet) -> **`PASS` (`0` lỗi chặn/vừa/nhẹ)**; ghi chú artwork của Owner: `BK-02` Panel 3 đuôi thoại vẫn trỏ sang Gemma (tranh AI gốc), `BK-05` Rio đã được Owner duyệt giữ nguyên (`2026-12-05`). Owner yêu cầu duyệt lại hướng kể chuyện. [Storyboard v2.5](long/06_VISUAL_STORYBOARD.md) quy định thử opening có tiếng trước khi tiếp tục phần truyện. Human Gate vẫn mở.


## Opening Director’s Cut · Review cảm xúc (2026-12-06)

- `pilot01-opening-gemma-foley.mp4` (`sha256_12: 87588aa35d02`, 45.502 s). Review biên tập trên 20 frame có timecode, chuỗi khung 2 fps quanh đoạn nước hoa đến hết, và mốc cue thực. **Verdict: chỉnh nhịp cảm xúc trước lượt duyệt.** Nhịp thử đồ và gag nước hoa thể hiện tính cách Gemma. Đoạn 19.27–29.32 s kéo dài một trạng thái vui qua cười, soi gương và xem giờ. 29.32–31.96 s vẫn giữ nụ cười lớn ở cú ping. 36.73–45.39 s dùng cùng nét mặt Gemma trong split và khung riêng, nên bước hụt hẫng trước “Oh…” chưa đọc rõ bằng hình. Ưu tiên chỉnh ba điểm này. Đã đối chiếu mốc thoại và hiệu ứng, phần diễn giọng và mix cần nghe trực tiếp.

## Kiểm độ rõ mạch truyện Pilot 01 · 2026-12-10

| Phiên bản | SHA-256 rút gọn | Phạm vi và kết luận |
|---|---|---|
| Opening v2.20 và full v2.17 | 4a460787d8f0 / 3e0f525e6e9a | Khung render mỗi giây, cận các điểm đọc vật chứng, caption/timecode. 5 nhóm P1 và 2 nhóm P2 về kể chuyện; sửa rồi xem lại. [Ghi chú trong storyboard](long/06_VISUAL_STORYBOARD.md#rà-độ-rõ-mạch-truyện--v220--v217--2026-12-10) |

## Kiểm bản dựng v2.26 · 2026-12-12

| Bản | SHA-256 (12 ký tự) | Mẫu | Kết luận |
|---|---|---|---|
| Pilot 01 long/en v2.26 | `316ef241cd66` | 1.398 khung ở 2 fps, soi riêng điểm cắt ở 10 fps nguồn | Sửa rồi duyệt lại, 2 chặn / 11 cao / 3 nhẹ. [Báo cáo và 14 bảng ảnh](owner-review/comic-story-replay/review-v226-2fps/REVIEW.md) |

## Kiểm lại bản dựng v2.27 · 2026-12-12

| Bản | SHA-256 (12 ký tự) | Kiểm | Kết luận |
|---|---|---|---|
| [Pilot 01 long/en v2.27](owner-review/comic-story-replay/pilot01-v227-two-viewings.mp4) | `569888c8a61a` | 7.090 frame nguồn, 453 frame Replay đối chiếu master, 75 cue đo auto-fit, −15,2 LUFS và −2,0 dBTP trên AAC cuối | Đã sửa và soi lại 16 điểm v2.26 ở bản review 480p10. [Bằng chứng và mốc](owner-review/comic-story-replay/review-v227/REVIEW.md). QG-6 chờ Owner xem ở tốc độ 1× và kiểm trên điện thoại. |

## Tích hợp S04 vào Pilot 01 v2.28 · 2026-12-12

[Bản ráp toàn tập](owner-review/comic-story-replay/pilot01-v228-two-viewings.mp4) `1b0dbab0266d`, 11:49, 854×480, 10 fps, 7 chapter. Soi 72 frame trong hai lượt và 8 frame sát biên. Toàn bộ PCM trùng bản v2.27. [Bằng chứng](owner-review/s04-v228/README.md#bản-toàn-tập). QG-6 chờ Owner duyệt.

## Rà tiếng cười S04 v2.29 · 2026-12-12

[Bản duyệt toàn tập](owner-review/comic-story-replay/pilot01-v229-two-viewings.mp4) `e9b577aa46be`. Hình và mốc chapter trùng v2.28. Đã đối chiếu hai mốc tiếng cười, mức mix -15.3 LUFS, -2.1 dBTP. [Clip trước/sau](owner-review/s04-v228/README.md#v229--tiếng-cười-của-gemma). QG-6 còn mở.

## Rà camera v2.30 · 2026-12-12

[Toàn tập](owner-review/comic-story-replay/pilot01-v230-two-viewings.mp4) `e45c7adaffef`, 11:49, 7 chapter. Đủ 7,090 frame nguồn, audio PCM trùng v2.29, các cue bubble vẫn ở lượt đầu. [Bản so sánh và vùng chữ](owner-review/camera-v230/README.md). QG-6 còn mở.

## Rà nhịp gương v2.31 · 2026-12-12

[Bản full](owner-review/comic-story-replay/pilot01-v231-two-viewings.mp4) `b75fb283c50d`, 7.090 frame, bảy chapter. Hình và Foley mới vào cùng mốc ở hai lượt. Đo -15.3 LUFS, -1.3 dBTP. [Khung kiểm và so sánh](owner-review/mirror-v231/README.md). QG-6 còn mở.

## Notebook v2.32 · 2026-12-12

[Bản blocking](owner-review/notebook-v232/README.md) 155.1 s, `db67978df1b2`, có năm câu từ truyện, mười tình huống và năm câu chốt. Đã kiểm xuất và khung chữ. Còn 20 pickup và 10 ô artwork để ráp chương final.

**Bổ sung motion v2.32.** [Preview 24 fps](owner-review/notebook-v232/notebook-v232-motion.mp4) `a17ea811adb4`. Cả năm Note đã kiểm vùng mở trước, mở sau và giữ chữ. PCM trùng blocking. Còn 20 pickup và 10 artwork.

**Notebook v2.32 có giọng.** [Bản dựng có 20 pickup](owner-review/notebook-v232/notebook-v232-voiced.mp4) `68d7a6ef0bf7`, 155.0 s, 24 fps. Kiểm ASR khớp 20 câu sau chuẩn hóa, đã canh mốc highlight theo take. Còn artwork cho 10 ô minh họa và QG-6.

## Kiểm đầu vào trước build cuối · 2026-12-13

Đã đối chiếu manifest Notebook v2.32 với kho thực tế. Có 20/20 pickup, thiếu 10/10 ảnh ví dụ NB-01A đến NB-05B. Đã giải mã hết bản full v2.31 (`b75fb283c50d`, 854×480, 10 fps) và bản Notebook có giọng, animation và cue (`a1a99228b61f`, 960×540, 24 fps) mà không lỗi. Hai file là bản duyệt. Release build và QC cuối chờ artwork và bản ráp đúng chất lượng đích. [Brief ảnh](owner-review/notebook-v232/ARTWORK.md). QG-6 đang mở.

## QC kỹ thuật bản full có Notebook v2.32 · 2026-12-13

[Bản duyệt 13:00,5](owner-review/comic-story-replay/pilot01-v232-notebook-full-review.mp4) `af14b2e07601`, 7 chapter, 960×540/24 fps, giải mã đủ 18.732 frame. 41 mẫu hình và 8 mẫu tiếng khớp nguồn. -16.3 LUFS, -2.0 dBTP. [Khung và chi tiết](owner-review/notebook-v232/README.md#bản-duyệt-toàn-tập-và-qc-kỹ-thuật--2026-12-13). Còn 10 ô ảnh và QC cuối ở chất lượng đích.

## QC bản ráp Notebook v2.33 · 2026-12-13

[Bản duyệt toàn tập 13:00,5](owner-review/comic-story-replay/pilot01-v233-notebook-full-review.mp4) `195671421516`. Đủ 10 ô ảnh đã rà tạo hình, 20 pickup và bốn tiếng giấy. Đã giải mã toàn bộ 18.732 frame, kiểm 41 mẫu hình, 8 mẫu tiếng và quét 1.561 mẫu ở 2 fps. −16,3 LUFS, −2,0 dBTP. [Mẫu Comic/Replay và hồ sơ QC](owner-review/notebook-v233/README.md). Còn render nguồn chất lượng đích, xem và nghe trên điện thoại. QG-6 mở.

## QC bản duyệt 1080p v2.34 · 2026-12-13

Bản 1920×1080/30 fps dài 13:00,5, `f4462622c0ca`, đủ bảy chapter và 23.415 frame giải mã. Đã so khung Comic/Replay, 2.265 mẫu Replay và 1.561 mẫu quét gần đen. AAC trùng v2.33. Ba insert ENV dùng nguồn 720p30. [Nguồn, số đo và khung kiểm](owner-review/native-v234/README.md). QG-6 chờ Owner xem 1× trên điện thoại.

## QC chỉnh art và outro v2.35 · 2026-12-13

Bản dựng 1080p30 tích hợp 13 ảnh mở đầu và 8 pose Gemma, cùng thay đổi ở Comic và Replay. End Screen 7 s, toàn tập 12:55,5. [Khung kiểm, số đo và nguồn](owner-review/art-style-v235/README.md). QG-6 chờ duyệt ở tốc độ thật trên điện thoại.

## Build trên Codex Cloud (2026-12-13)

- Dựng bản dài từ commit `215c0e95`, timeline `2f6d1d156c67`, bằng `video-make --quality final --encoder cpu --workers 3`. Máy dùng Python 3.12, Pillow 13, FFmpeg 7.1.5, OpenCV 5.1 và đủ sáu vai trò font AMN-15. Timeline không cần Remotion.
- Bản build có 6.614 khung ở 1920×1080, 30 fps, và 27 cue phụ đề tiếng Anh. QC báo AU-2 ở +0,5 dBTP. Đã tạo MKV riêng từ mix WAV bằng FFmpeg với bộ lọc `loudnorm=I=-14:TP=-1.7:LRA=11,aresample=48000,alimiter=limit=0.72:level=0:latency=1,atrim=end=220.466`, mã hóa AAC 192 kb/s ở 48 kHz và dùng `-copyts -avoid_negative_ts disabled` để giữ thời điểm của hình và phụ đề.
- Bản đã cân tiếng (`SHA-256: 18dc91fd1e2d`, 12 ký tự đầu) đo lại bằng EBU R128 ở −14,3 LUFS và −1,7 dBTP. Đã đối chiếu hash luồng hình và SRT trích xuất với bản build. Vidkit đánh dấu cue 10 và 14 vì dòng dài. File MKV và log nằm trong cloud workspace tại `/workspace/pilot01-build/`.

## Tái lập bản duyệt v2.35 trên Windows (2026-12-14)

- Đã dựng lại từ timeline và các lớp nguồn, qua bản nền v2.34. Bản xuất `pilot01-v235-1080p-review.mp4` lưu ngoài Git trong `Videos/AMN-15/Pilot01-v235/delivery/`. Các bước ghép lại dùng `libx264` vì máy không có NVENC. SHA-256 của bản dựng lại là `b259a0b2ee6bac89c7c69aec3e7aef27611120641d5b7bb49d9353d2270fb83a`.
- Recipe xác nhận MP4 1920×1080, 30 fps, 23.265 frame, 775,5 s và bảy chapter. Giải mã hết file thành công, 1.551 mẫu kiểm không có khung gần đen. Tương quan thấp nhất của tám cửa sổ âm thanh với bản nền là 0.99937. QG-6 chờ Owner xem hình và nghe trên điện thoại ở tốc độ thật.

## Bản duyệt v2.36 · Lỗi Python ở cảnh Cap (2026-12-14)

Đã thay hình ở 00:35,800 và 08:50,400 theo lựa chọn của Owner (chat 2026-12-14). Bản MP4 lưu ngoài Git tại `Videos/AMN-15/Pilot01-v235/delivery/pilot01-v236-1080p-review.mp4`. [Khung, cách dựng và kết quả kiểm](owner-review/cap-code-v236/README.md). QG-6 chờ xem hình và nghe ở tốc độ thật.

## Bản duyệt v2.37 · Thay ba take Cap (2026-12-14)

Đã ghép take B do Owner chọn cho “Your usual”, “So, what did you end up doing?” và “See you”. Luồng hình v2.36 trùng hash, bảy chương giữ nguyên và giải mã toàn file thành công. [Take, recipe và số đo](owner-review/cap-voice-v237/README.md). Owner nghe lại ở QG-6.
