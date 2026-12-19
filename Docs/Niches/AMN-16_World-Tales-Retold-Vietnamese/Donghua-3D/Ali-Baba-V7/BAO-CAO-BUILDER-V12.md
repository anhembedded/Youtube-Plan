# Ali Baba Donghua 3D V7 — báo cáo builder v12 (dựng sạch một pipeline, test thấp + 1080p)

Dựng SẠCH một lần từ base ổn định v10 + 6 clip insert mới (INS-01..05, CHIEF-01),
không vá chồng lên v11 nhiều vòng, không ghi đè source/21 pack gốc.
Script riêng: `out/meme5/v12-work/build_v12.py` (asset trung gian cùng thư mục;
chạy `-0.55 low` cho test thấp, `-0.3 1080` cho bản 1080p).
Không tạo video AI mới. Đây là tự dò của builder, KHÔNG tuyên bố QC độc lập pass.

## File xuất (bản chốt 2026-12-19, thoại thủ lĩnh "Vào hang!")
- `out/Ali-Baba-Donghua-3D-V7-TEST-thap-640x360-v12.mp4`
  901,96s (15:02), 640×360, 25fps, H.264 CRF19 preset medium + AAC 160kbps
  48kHz stereo, 70.775.341 byte, 627.747 bps, **-14,6 LUFS, TP -1,0 dBFS**.
  SHA-256: `cfba6fd09a45f826ee6efc67aa33fe2da77d0604e18bba23c964deba3a253973`
  Decode scan toàn file: sạch (exit 0).
- `out/Ali-Baba-Donghua-3D-V7-1080p-v12.mp4`
  901,97s, 1920×1080, 25fps, H.264 CRF17 preset veryfast + AAC 192kbps
  48kHz stereo, 535.439.510 byte, 4.749.051 bps, **-14,6 LUFS, TP -1,0 dBFS**
  (audio hạ -0,25dB bằng remux copy hình để TP ≤ -1).
  SHA-256: `7dbd2062614680eecb2ccac3eeec51907a51b54dd2d9912b8f3fdc25076aa725`
  Upscale lanczos + unsharp nhẹ (5:5:0.45): insert INS/CHIEF từ nguồn
  1920×1080 gốc, đoạn thay hình cutseg043 từ nguồn 720p, phần base v10
  chỉ tồn tại bản 640×360 nên upscale từ 640 (không phải chi tiết 720/1080
  thật ở phần base; dựng lại toàn bộ từ clip 720p cần áp lại mọi biên tập
  v10 — opening/hook/meme/credits — ngoài pipeline v12).
- Chủ kênh chốt 2026-12-19: KHÔNG tạo CHIEF-02, giữ nguyên đoạn thủ lĩnh
  cải trang thương nhân chợ vải + khách tiệc như nguồn (chấp nhận trang
  phục nguồn lật áo đen đai đỏ), dừng sửa trang phục chợ/tiệc. Chỉ sửa
  thoại/sub "Đi!" thành "Vào hang!".

## 5 insert meme (clip im lặng 1920×1080 thay hình, một lớp giọng duy nhất)
Giọng `meme1–5-narr.mp3` (24000Hz, không pitch-shift) + ASS karaoke timing đã đo của v11,
nhạc nền sạch `music-bed-clean.wav` duck sidechain dưới giọng (stem nhạc đo trong mix
RMS ≈ -35dB, giọng RMS -16,6…-18,8dB), không audio gốc trong insert (concat thay đoạn,
thoại gốc sau insert đẩy lùi nguyên vẹn, không mất câu nào).

| # | Clip | Cắt tại v10 | Insert trong v12 | LUFS insert / 10s trước / 10s sau |
|---|---|---|---|---|
| 1 | INS-01 (0,40–4,92) | 83,75 | 83,75–88,27 | -13,81 / -14,65 / -14,43 |
| 2 | INS-02 (0,60–4,68) | 176,60 | 182,52–186,60 | -13,84 / -15,50 / -13,97 |
| 3 | INS-03 (0,80–4,60) | 321,37* | 331,37–335,17 | -14,72 / -14,86 / -16,16 |
| 4 | INS-04 (0,40–3,72) | 342,85 | 356,65–359,97 | -15,98 / -16,57 / -16,15 |
| 5 | INS-05 (0,40–2,84) | 596,98* | 614,10–616,54 | -14,22 / -14,22 / -12,84 |

\* Lệch điểm cắt được giao, có đo chứng minh: cắt 321,49 rơi giữa onset "Trời đất ơi"
(đo RMS 50ms: lặng tại 321,35, thoại bắt đầu 321,40) nên dời về 321,37 trong khoảng lặng;
cắt 597,20 rơi giữa câu bắt đầu 597,00 (lặng 596,45–597,00) nên dời về 596,98.
Cả hai không mất thoại gốc, tổng thời lượng không đổi.

Giữ sửa vòng 2 quanh insert 3 như `build_qcfix.py`: thay freeze/flash/người lạ
(v10 319,72–321,37) bằng `cutseg043` 0,00–1,65 Cassim trong hang; hình câu mè
(321,37–324,45) bằng `cutseg043` 2,00–5,08 + sub mè cháy lại đúng style Dia,
audio/sub/timing câu mè giữ nguyên. Freezedetect 326–342s trong v12: không freeze.

## Thủ lĩnh hô "Vừng ơi, mở ra! Vào hang!" (CHIEF-01, chủ kênh chốt)
- Dò timestamp trong v10: người dẫn kết thúc 129,95; hô gốc 130,50–132,30; người dẫn
  tiếp 133,00. Thay đoạn v10 130,10–132,80 bằng CHIEF-01 (clip 0,90–5,00 retime
  còn 4,10s, đẩy thoại sau lùi +1,40s), trong v12: **134,62–138,72**. Trang phục
  áo đen/đai đỏ/khăn đen khớp hình thủ lĩnh trước và sau đoạn (kiểm frame hai phía).
- Đo miệng CHIEF-01: khép tới ~1,35; mở rộng 1,6–1,8; khép 2,4–2,9; mở rộng
  3,2–3,5; khép 3,7–4,6; mở tròn lại 4,7–5,00 rồi clip hết. Để đủ thoại
  "Vào hang!" (đo TTS `chief-vaohang-caps.mp3` thoại 0,17–1,02, ~0,85s, cùng
  giọng thủ lĩnh `avocado_v2:qvd_01700`, caps): phần đầu clip 0,90–4,55 tăng
  tốc nhẹ 1,19× (3,65→3,07s), đuôi mở miệng 4,55–5,00 slow-motion
  minterpolate 0,45→1,03s. Tổng đoạn giữ nguyên 4,10s, timeline sau không đổi.
- Lồng tiếng một lớp, khớp miệng: "Vừng ơi," onset 135,02; "mở ra!" onset
  136,37; "Vào hang!" onset 137,77 (miệng bắt đầu mở tròn slow-motion, mở
  rõ ~138,5), đuôi echo fade vào điểm cắt. Nhạc nền sạch duck dưới giọng,
  echo vách đá nhẹ (90/190ms), gain hô +9dB ("Vào hang!" +10dB).
  Sub karaoke `\kf` timing thật theo onset trên, chữ "Vừng ơi, mở ra! Vào hang!"
  + chữ lớn "VỪNG ƠI, MỞ RA!" phía trên. Kiểm frame 134,8/135,3/136,5/137,2/
  138,0/138,5/139,2 ở cả hai bản: sub đúng, một lớp chữ, miệng mở khớp
  "Vào hang!". Chưa nghe kiểm bằng tai người/ASR (không có ASR local).

## Rà câu lệnh cướp khác (cùng giọng caps, thay chỉ câu đó, giữ sub/timing gốc)
| Câu | v10 | v12 | Xử lý | LUFS sau |
|---|---|---|---|---|
| "Vừng ơi, đóng lại!" | cửa sổ 150,10–152,40, onset 150,42 | onset 156,34 | thay `chief-dong-caps` (siết lặng nội bộ 0,50→0,28s), nhạc sạch duck, crossfade 100ms | -11,91 (người dẫn kề -15,46/-14,34) |
| "Đồ vô dụng!" | cửa sổ 516,30–517,70, onset 516,57 | onset 533,69 | thay `chief-dovodung-caps` | -11,84 |
| "Ngươi bị người ta qua mặt rồi!" | 517,95–519,75 | 535,07 | giữ gốc (đã đủ lực, không có TTS tương ứng) | -12,43 |
| "Lần này ta đích thân đi." | ~532,6 | — | giữ gốc (RMS khung -8…-13dB, đủ lực) | — |
| Ali Baba "Vừng ơi, mở ra!" | 164,82 | — | giữ gốc (không phải thủ lĩnh) | — |

## Lõi Morgiana dầu
Nâng ramp +3,2dB như builder v11 (610–612 vào, 612–618 giữ, 618–620 ra, timeline v10).
Đo trong v12: lõi 630,56–638,56 **-15,57 LUFS/TP -2,01**; kề trước -14,80, kề sau -15,01
(trước sửa lõi v10 -18,63). Không cộng thêm +1,1dB vòng hai của v11 vì lõi đã ngang đoạn kề.

## Tự dò builder (không phải QC độc lập)
- Frame hai phía 12 điểm nối + giữa insert/chief: không chồng chữ (clip INS/CHIEF không
  chữ cháy, không audio), sub karaoke chạy đúng dấu tiếng Việt, nhân vật/trang phục đúng
  cảnh (thủ lĩnh áo đen đai đỏ khăn đen suốt đoạn chief và hai phía nối; Cassim áo đỏ;
  Morgiana tạp dề trắng), không người biến mất/lặp sự kiện tại điểm nối.
- Một lớp tiếng trong mọi insert/chief: chỉ giọng mới + nhạc sạch duck; thoại gốc ngoài
  insert giữ nguyên và bị đẩy lùi, không đè.
- Chưa kiểm: nghe tai người, ASR, karaoke pixel-timing độc lập, nhất quán nhân vật toàn
  tập ngoài các đoạn trên (giới hạn nguồn clip đã biết).
