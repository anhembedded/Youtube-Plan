# LH-VI-QC-45 — Checklist QC-43 ĐÃ TICK cho video test LH-VI-44

- Mã: `LH-VI-QC-45` (bản tick của `LH-VI-QC-43`)
- Ngày tick: 2026-12-28
- Phạm vi tick: **video test 5 phút LH-VI-44, SC01–07, VO-001..028** — không phải toàn tập 94 cảnh. Mục ngoài phạm vi ghi `N/A test`, không tick khống.
- File kiểm:
  - Ngang `LH-VI-VIDEO-44-TEST-SC01-07-NGANG.mp4` — 1280×720, 307,33s (5:07), 30fps, H.264 High/yuv420p, 30.151.684 byte, SHA-256 `7685c55fc8a45d01e774ccdc8a2d38c182b71dd71b7284b83311cf07945f0018`
  - Dọc `LH-VI-VIDEO-44-TEST-SC01-07-DOC.mp4` — 720×1280, 307,33s, 30fps, H.264 High/yuv420p, 28.500.163 byte, SHA-256 `471e8e491607b027d469f8c5ece5eedce350493ac79f56b2bd5cd06222c6a996`
  - Gói vidkit PC `LH-VI-44-vidkit-package-PC.zip` SHA-256 `688623ba09ddc6d4130069a8cb7a198e8a38f4434e310a003bd3f7eb1ae59100`
- Bằng chứng mắt: `LH-VI-44-QC-sheet-ngang.jpg` (8 khung SC01–07), `LH-VI-44-QC-sheet-doc.jpg` (3 khung SC01/SC03/SC06) trong `LH-VI-44-video-test-qc43-20261228/`
- Cách tick: `[x]` = đã kiểm có bằng chứng; `[ ]` = chưa đạt/chưa kiểm, ghi lý do ngay sau.

## 0. Cổng cứng trước khi dựng

- [x] Kịch bản LH-VI-SCRIPT-35, test lấy SC01–07/VO-001..028 nguyên văn (karaoke `kara-ngang.ass` 217 dòng Dialogue khớp thoại mở đầu “Sáng hôm ấy, tôi đang cầm chén trà…”)
- [x] Hình bám neo: lão khăn đen áo nâu, ông giáo áo dài đen quần trắng không khăn xếp/kính/ria, vợ khăn đen áo nâu, Binh Tư tóc rối áo rách, học trò áo xanh, Cậu Vàng chó vàng — thấy rõ trên QC sheet ngang 8/8 khung
- [x] Giới tính/xưng hô: SC01–07 chưa có bán cá; không lỗi gọi “cô” trong phạm vi test
- [x] Mẫu duyệt trước nhân rộng: owner duyệt layout 42 (👍 + “duyệt” 28/12) rồi mới dựng test 44
- [x] Nhạy cảm hàm ý: thoại/karaoke “cụ Hạc không còn nữa rồi”, “xin gói bột đắng” (kara-ngang.ass 0:14–0:32), không nói thẳng
- [x] Mã PA2 mọi file test 44; SHA-256 ghi ở đầu file này
- [ ] Đọc rule ghi log riêng cho đợt 44 — chưa có file log đọc rule riêng, không tick khống

## 1. Layout — không che mặt, không che Cậu Vàng

- [x] Tranh full-frame, không card/nền mờ, không chữ “Minh họa do AI vẽ” — QC sheet ngang/dọc
- [x] Vùng trên đặt sub: sub nằm dải trên trên nền trời/lá, không đè mặt — 8/8 khung ngang
- [x] Góc dưới trống cho inset/badge: SC01 badge dưới phải trên sân trống; SC03 inset hai bát dưới trái; SC06 badge dưới phải — QC sheet ngang
- [x] Mặt không bị che: Binh Tư, ông giáo, lão, vợ, học trò rõ mặt 8/8 khung ngang, 3/3 khung dọc
- [x] Cậu Vàng hiện đủ, không bị che ở bản ngang: SC02/SC03/SC04/SC06/SC07 cậu rõ đầu–thân–đuôi
- [ ] Cậu Vàng bản dọc SC06: badge “Phân công rõ ràng” chạm nhẹ phần thân cậu nằm góc dưới trái (QC sheet dọc khung 3) — **chưa đạt tuyệt đối, chờ owner phán dời badge dọc**
- [x] Header “LÃO HẠC • NAM CAO” góc trái trên nhỏ, không che mặt/sub — mọi khung QC
- [x] Ngang inset ≤24% rộng góc dưới (timeline vidkit polygon 24%; QC sheet SC03 inset dưới trái, SC02 inset dưới phải)
- [ ] Badge nền trong suốt không viền trắng: badge SC01/SC06 còn nền giấy trắng của file badge gốc (thấy trên QC sheet) — chưa cắt trong suốt
- [x] Dọc inset bên trái né cột nút phải: SC03 dọc inset trái-giữa, đáy trên caption; badge SC01/SC06 bên trái
- [ ] Credits cuối 2 cột ≥4s khai AI: bản test 5:07 cắt ở SC07, **chưa có credits** — chỉ áp bản dài/final

## 2. Phụ đề karaoke từng từ — không dồn cục

- [x] Karaoke 1 dòng cụm 5 từ: `kara-ngang.ass` mỗi Dialogue 5 từ (vd 0:00,20 “Sáng hôm ấy, tôi đang”), 217 cụm cả hai bản
- [x] Nền đen bo hẹp ôm sát chữ, hộp dài/ngắn theo cụm — QC sheet: hộp đen vừa chữ “cụ Hạc không còn nữa”, “cơm, sòng phẳng đến mức”
- [x] Từ đang đọc vàng, còn lại trắng — thấy trên mọi khung QC (“cụ”, “cơm,”, “Khuyên”, “trông”, “bắt”, “Cả” vàng)
- [x] Sub vùng trên dưới header, không che mặt/Cậu Vàng — 8/8 khung ngang
- [x] Dấu tiếng Việt đầy đủ trong karaoke ASS + khung hình
- [ ] Timing từng từ là ước lượng theo độ dài từ trong VO (chưa align nhận dạng giọng nói) — chưa tick “timing thật từng từ”

## 3. Inset/badge ngách 15

- [x] Mỗi cảnh test có inset/badge riêng vẽ riêng bám neo: SC01 badge, SC02 inset cậu, SC03 inset hai bát, SC05 inset vợ, SC06 badge — QC sheet ngang
- [x] Đúng vị trí góc dưới đối diện mặt, chừa vùng sub trên — QC sheet ngang/dọc
- [x] Không đứng lâu: inset/badge chỉ hiện 4,5s đúng dòng setup rồi tắt trước punchline (timeline vidkit `end = trigger VO +4,8s`)
- [x] Badge chữ đúng nguyên văn: SC01 “Cụ Hạc không còn nữa rồi”, SC06 “Phân công rõ ràng” — đọc rõ trên QC sheet
- [ ] Đủ 94/94 inset: N/A test — toàn tập đã gen 94/94 ở LH-VI-INSET-35 nhưng video test chỉ dùng SC01–07
- [ ] Motif callback/hài giảm sau SC50/cắt từ SC78: N/A test SC01–07

## 4. Chuyển cảnh + slowmotion

- [x] Chuyển cảnh thấy được từng cảnh test: mờ chồng/gạt/trượt/khép vòng 0,45–0,6s + zoom chậm (timeline vidkit transition `crossfade/wipe/soft-open`)
- [x] Chỉ là hiệu ứng truyện tranh, không đổi kịch bản — thoại 406 VO giữ nguyên ở script 35, test không đổi thoại
- [ ] Đủ 94 FX: N/A test — DOC-37 đã thiết kế 94 FX, video test mới áp SC01–07
- [ ] Slowmotion SC34 + SC49: N/A test — ngoài phạm vi SC01–07, chưa kiểm trên video

## 5. Giọng + nhịp

- [x] Giọng LH-MP3-26 (LH-17 mỗi nhân vật một giọng, ông giáo GM-1230) khóa timing VO thật cho hình/sub/inset
- [x] Loudnorm −14 LUFS khi render test 44
- [x] Hook nói giây đầu, không thẻ tiêu đề im lặng: karaoke bắt đầu 0:00,20 “Sáng hôm ấy…”
- [x] Giới thiệu tác phẩm sớm: header “LÃO HẠC • NAM CAO” suốt video + cảnh 02 trong script
- [ ] QC nghe bằng tai người: **chưa** — owner nghe duyệt mới chốt
- [ ] Nhạc nền: bản test không nhạc (không lấp punchline), chưa quyết nhạc bản dài

## 6. Hình ảnh QC từng cảnh

- [x] Đếm người đúng, không mặt lạ thừa trong 8 khung QC ngang + 3 khung dọc
- [x] Neo khớp SC01–07 (xem mục 0)
- [ ] Ngang 94/94 + dọc 94/94 trên video: N/A test — hình toàn tập LH-VI-HINH-34 đã đủ 94/94 mỗi hướng, video test chỉ SC01–07

## 7. Video + đóng gói

- [x] Test ghi rõ test 720p: ngang 1280×720, dọc 720×1280, 30fps, H.264 High/yuv420p (ffprobe 28/12)
- [x] Decode-scan sạch cả hai bản (`ffmpeg -f null` ngang + dọc OK 28/12); trích frame QC đầu/giữa/cuối test: QC sheet ngang 8 khung + dọc 3 khung
- [x] Manifest/SHA-256 ghi đầu file; Drive folder test https://drive.google.com/drive/folders/1e7u3OrCeye6S9DKJEvo5B4Mfk6ZZzCp6 ; GitHub document anhembedded PR #90 merged, không media, không VoTaTuan
- [x] Chưa đăng, chờ owner duyệt
- [ ] Vidkit chạy thật trên PC owner: **chưa** — Muse không có kênh terminal PC; bản MP4 là render tương đương, gói vidkit để Desktop PC owner tự chạy lệnh trong README-44. `video-check` ngang+dọc complete, `video-build --lint-only` đạt không FLAG (kiểm bằng vidkit nguồn repo)
- [ ] QC độc lập ≥2 vòng: bản tick này là 1 vòng kiểm chứng lại sau render; chưa đủ 2 vòng độc lập
- [ ] Setup đăng/thumbnail final: chưa, chỉ sau duyệt final

## Bảng chấm nhanh (phạm vi test 44)

| Cảnh | Mặt/Cậu Vàng không che | Sub bo hẹp từng từ | Inset đúng dòng/vị trí/không lâu | FX thấy được | Neo khớp | Kết luận |
|---|---|---|---|---|---|---|
| SC01 | [x] | [x] | [x] badge dưới, 4,5s | [x] | [x] | Đạt test |
| SC03 | [x] | [x] | [x] inset hai bát dưới trái | [x] | [x] | Đạt test |
| SC06 ngang | [x] | [x] | [x] badge dưới phải | [x] | [x] | Đạt test |
| SC06 dọc | [ ] badge chạm thân cậu | [x] | [x] | [x] | [x] | Chờ owner phán dời badge |
| SC08 | N/A | N/A | N/A | N/A | N/A | Ngoài test 5p (SC01–08 = 6:20) |
| SC34/SC49 slowmotion | N/A | N/A | N/A | N/A | N/A | Chưa tới cảnh |
| SC78–94 bi | N/A | N/A | N/A | N/A | N/A | Chưa tới cảnh |

**Kết luận QC test 44:** [x] PASS giao owner duyệt bản test — kèm 4 điểm chưa đạt ghi rõ: (1) badge dọc SC06 chạm thân Cậu Vàng, (2) badge còn nền trắng chưa trong suốt, (3) vidkit chưa chạy thật trên PC owner (render tương đương), (4) chưa QC tai người + chưa đủ 2 vòng QC độc lập. Chưa đăng.
