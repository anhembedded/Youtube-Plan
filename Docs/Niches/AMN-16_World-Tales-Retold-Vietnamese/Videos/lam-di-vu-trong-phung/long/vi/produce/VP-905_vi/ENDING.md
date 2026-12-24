# ENDING — Đoạn kết lật ngược chân dung (sau Cảnh 64)

Nguồn ý đồ: `../../05_SCRIPT.md` mục "Đoạn kết (Epilogue)". File này là đặc tả
dựng lại cho PC: asset, căn hình, chữ, nhạc/SFX prompt ElevenLabs, cách gắn vào
timeline và render 1080p. Người khác chỉ đọc `05_SCRIPT.md` + file này
phải dựng lại được đoạn kết đúng ý đồ.

> **Cập nhật 2026-12-24:** bản trình bày chốt toàn phim là **VP-906 điện ảnh**
> (`../VP-906_vi/`), VP-905 giấy kem là fallback. Ending trong cả hai timeline
> đã theo nhạc PC **BGM-39 timelapse 60s** (tổng phim 2926,875s), thay bản
> BGM-38/43,1s ghi ở các mục dưới nếu còn sót số cũ. Render final + checklist:
> `../VP-906_vi/PC-RENDER-CHECKLIST.md`.

## 1. Vị trí trong phim

- Timeline VP-905 chính kết thúc 2866,875s (Cảnh 64, câu credits T232).
- Đoạn kết đã gắn thẳng vào timeline VP-905: clip video `END-B01…B10` +
  overlay chữ `END-TEXT-1…5` + `BGM-ENDING` + `SFX80…85-ENDING`, bắt đầu
  2866,875s, transition crossfade 0,8s vào khung hiện tại. Tổng thời lượng
  timeline mới: **2926,875s (48:46,875)**. PC pull về render vidkit là có
  đoạn kết, không cần nối segment thủ công.
- Năm khung giai đoạn trong timeline là stage still 1920×1080
  VA-2023…2027 (chân dung đã căn đồng bộ, feather-blend trên bối cảnh, tiền
  cảnh/grain đã nướng vào still bằng `tools/build_ending.py`); chuyển động
  push/pull bằng zoom keys neo focal điểm mắt [0,615, 0,412]. Script
  `build_ending.py` vẫn giữ để dựng lại still/segment preview tham chiếu
  (parallax động đầy đủ), nhưng bản phát hành đi theo timeline.
- Thẻ credits hình UI-922 đã gỡ khỏi overlay timeline VP-905 (hai clip
  `UI-CREDITS-P1/P2`) vì credits xuất hiện ở màn đen cuối đoạn kết. Câu thoại
  credits T232 giữ nguyên. Credits chỉ một lần.
- Thoại/BGM/SFX toàn phim giữ nguyên bản PC; đoạn kết không lời thoại.

## 2. Asset hình (Drive)

Drive: `AMN-16_lam-di-masters/ending/` folder id
`1Ua8y-IkfwzHbXkWdfbi9-MUpG4fnJ0-M`. Tải 14 file về
`produce/VP-905_vi/assets/ending/` đúng tên dưới đây, verify md5/size.

| ID | File Drive | Đích trong project | Drive file id | md5 | bytes |
|---|---|---|---|---|---|
| `VA-2009` | `END-portrait-present.jpg` | `assets/ending/END-portrait-present.jpg` | `1vSluBNaBeqOKDkQtzNeWv0vaMLcu-uKK` | `56a3771c9c89a6a810be7968728da445` | 448651 |
| `VA-2010` | `END-portrait-red.jpg` | `assets/ending/END-portrait-red.jpg` | `1434AypYi8Cl580BIaddQcf8P4tU8rnK_` | `9903228f9c555d4ef9183e161bef5f20` | 143175 |
| `VA-2011` | `END-portrait-bride.jpg` | `assets/ending/END-portrait-bride.jpg` | `10p2tiwaRPZVRMV5ULoCGSy9yS7Vr5uEL` | `0814d0159f2a0795be8c1d23645c23a5` | 152232 |
| `VA-2012` | `END-portrait-modern.jpg` | `assets/ending/END-portrait-modern.jpg` | `1IHYHnDVijT8hIRWca317xEsgryar4nw3` | `428fd791c4eed76839d897f195bbb39d` | 144656 |
| `VA-2013` | `END-portrait-school.jpg` | `assets/ending/END-portrait-school.jpg` | `1NQ4iDGs08xR-NY-eKnZvNVe9hLsqJJq0` | `88d81d65e28e52436f76d5989c5ef40b` | 157749 |
| `VA-2014` | `END-bg-present.jpg` | `assets/ending/END-bg-present.jpg` | `1rQvsycIzltk2QyqZvPPgL0Qy94GWkMSa` | `4e6b095fae78712af7f11b3a0485e6aa` | 144743 |
| `VA-2015` | `END-bg-red.jpg` | `assets/ending/END-bg-red.jpg` | `1KY0Zp_2II7tnNADX1IH3sn9bwv1Ij_lv` | `365dd33a18f75a3f15da93848dd14d42` | 112162 |
| `VA-2016` | `END-bg-bride.jpg` | `assets/ending/END-bg-bride.jpg` | `1XtWjm5hIVxgdEtNOEpw7iOc3M65IP88U` | `f4f69766f7bcbad1d3987175acd51213` | 111863 |
| `VA-2017` | `END-bg-modern.jpg` | `assets/ending/END-bg-modern.jpg` | `1Is_NXso_UafYBx02Dysdjp7L6FErPNhj` | `7a84318cb2923549b6fc85f8ddd4cef7` | 151408 |
| `VA-2018` | `END-bg-school.jpg` | `assets/ending/END-bg-school.jpg` | `13yr3Ahqcs4_I1HeKzokhZ3YtM69_Yqi_` | `4fb630c8a5856da652615aa3bfe85f14` | 169356 |
| `VA-2019` | `END-insert-diary.jpg` | `assets/ending/END-insert-diary.jpg` | `1lHREfqoUy4nj5Huut7OMVO_IgBnUX7OM` | `d0ff21dce70b45cd755d2419b90f12b3` | 69388 |
| `VA-2020` | `END-insert-ledger.jpg` | `assets/ending/END-insert-ledger.jpg` | `1gPyS1bJbk8GQdFc3VhHB8b5bvjnVtNe5` | `ee1ab42bb7ad5795273794fb8d4efa65` | 99167 |
| `VA-2021` | `END-insert-ring.jpg` | `assets/ending/END-insert-ring.jpg` | `18syBkqIA7OnrEuWrKdFClNb4TDsVSIKA` | `6f7835897b63a5f3e81fcaf7160c0c82` | 87824 |
| `VA-2022` | `END-insert-chair.jpg` | `assets/ending/END-insert-chair.jpg` | `1vXLZruuzzl6SUvEsuuitwYaBwzanpNVX` | `291bbfe60fc8a8e24cf67fe8e3440c8e` | 115758 |

Chân dung VA-2009…2013 là bộ owner chốt (dấu vết trưởng thành tự nhiên),
**không gen lại mặt, không gen HD lại** theo chốt owner 2026-12-24. Chỉ
crop/scale/align khi dựng.

## 3. Căn đồng bộ chân dung (khóa cứng)

Năm chân dung gốc lệch góc đứng/tỉ lệ đầu (hiện tại mặt nhỏ hơn hẳn). Căn
theo landmark đo trên ảnh gốc (tỉ lệ theo chiều rộng/cao ảnh):

| Giai đoạn | eye_x | eye_y | đỉnh đầu y | cằm y |
|---|---:|---:|---:|---:|
| Hiện tại | 0,545 | 0,245 | 0,055 | 0,365 |
| Phố đèn đỏ | 0,495 | 0,335 | 0,075 | 0,495 |
| Lấy chồng | 0,500 | 0,335 | 0,075 | 0,490 |
| Tân thời | 0,525 | 0,335 | 0,085 | 0,495 |
| Áo trắng | 0,555 | 0,325 | 0,055 | 0,475 |

Đích chung ở khung 854×480: chiều cao đầu đỉnh→cằm 252px, đường mắt y=198,
tâm mặt x=525. Render 1920×1080 nhân mọi số đo với 1920/854 ≈ 2,248
(`build_ending.py` tự scale theo biến môi trường `ENDING_W/ENDING_H/ENDING_FPS`).
Push-in/pull-back neo tại điểm mắt, drift ngang tối đa ±5px ở 854 (tỉ lệ theo
khung), để dissolve không nhảy vị trí/kích thước mặt.

## 4. Cấu trúc hình + chữ nguyên văn

| Mốc | Hình | Chữ trên hình |
|---|---|---|
| 0,0–8,0s | Hiện tại: VA-2009 trên VA-2014, bụi sáng, push-in | `HIỆN TẠI` / “Cuốn nhật ký còn ở đây.” |
| 8,0–10,0s | Insert VA-2019 tay đóng nhật ký | — |
| 10,0–19,5s | Phố đèn đỏ: VA-2010 trên VA-2015, bokeh đèn lồng + flicker, pull-back | `PHỐ ĐÈN ĐỎ` / “Tên thật nằm trong sổ nợ.” |
| 19,5–21,5s | Insert VA-2020 sổ nợ | — |
| 21,5–29,0s | Lấy chồng: VA-2011 trên VA-2016, bokeh nến + flicker, push-in | `LẤY CHỒNG` / “Đám cưới không chú rể.” |
| 29,0–31,0s | Insert VA-2021 nhẫn + hoa héo | — |
| 31,0–38,5s | Tân thời: VA-2012 trên VA-2017, bokeh quán, pull-back | `TÂN THỜI` / “Người chịu nghe đã đến.” |
| 38,5–40,5s | Insert VA-2022 tay vịn ghế | — |
| 40,5–50,0s | Áo trắng: VA-2013 trên VA-2018, vệt nắng lá, push-in chậm nhất, giữ lâu | `ÁO TRẮNG` / “Câu hỏi mẹ không trả lời.” |
| 50,0s | Giây 50 BGM-39: chuyển màn đen END-B10 | — |
| 50,0–60,0s | Màn đen | “Đừng kết tội em khi chưa đọc hết.” + `LÀM ĐĨ · Vũ Trọng Phụng · 1936–1939` |

Typography: tiêu đề sans bold chữ hoa mảnh + gạch đỏ ngắn, câu serif italic,
góc dưới trái vùng tối có scrim mờ, hiện mờ dần, không plate/khung viền,
không che mặt. Dissolve giữa các đoạn 0,55s. Grain + vignette nhẹ, letterbox
34px ở 854×480 vào/ra mềm (scale theo khung).

## 5. Nhạc — prompt ElevenLabs cho PC

File phát hành hiện tại là nhạc PC **BGM-39 timelapse** (commit `8460f40`,
đăng ký `e9b036b`, dời về thư mục trung tâm `b575d6b`):
`Docs/Resources/Audio/BGM/BGM-39_hanoi-1930-timelapse-memory-ending.mp3` —
60,03s, mean −16,6dB / max −0,8dB. Timeline clip `BGM-ENDING` trỏ
`assets/bgm/BGM-39_hanoi-1930-timelapse-memory-ending.mp3`, start 2866,875s,
end 2926,875s, fade_in 0,25s, fade_out 2,0s, below_voice_db 12; giây 50,0
của nhạc = chuyển sang màn đen `END-B10`. Ending đã retime 43,1s → 60s
theo file này, SFX-80…85 dời theo (mục 6). BGM-38 (45,024s, commit
`3153f05`) là bản nhạc trước, giữ trong thư mục BGM trung tâm làm dự phòng.

Prompt gốc bản BGM-38 đã dùng để gen (lưu provenance, gen lại khi cần):

```text
43-second instrumental film epilogue, no vocals, no lyrics. A fragile
four-note motif A-F-D-E repeats and never resolves, ending on a hanging E
followed by complete silence for the last 4 seconds. 1930s Hanoi literary
drama, intimate and restrained, never sentimental or triumphant.
0-7s: felt piano, solo cello and a low warm pad, sparse and mature.
7-15s: a distant muted jazz reed and soft brush pulse enter underneath,
restless, like music through a curtain in a red-light street at night.
15-22s: warm strings join the piano, slow and constrained, a wedding
without joy. 22-30s: the piano pulse quickens gently, brighter, a young
woman walking into a modern city that is not as free as it looks.
30-39s: everything strips away to solo felt piano and one distant school
bell, innocent morning light, the motif slows and hangs unresolved on E.
39-43s: silence. Natural room reverb, close-miked piano, no drums kit,
no pop, no EDM, no trailer swell, no happy resolution, no choir.
```

Negative prompt / tránh: vocals, lyrics, pop ballad, epic orchestra, trailer
hits, happy ending cadence, lo-fi beat, modern synth pads.

## 6. SFX — prompt ElevenLabs cho PC

File thật PC đã push (commit `3153f05`) trong `long/vi/sfx/`, PC copy vào
`produce/VP-905_vi/assets/sfx/`. Timeline đã trỏ sẵn 6 clip
`SFX80…85-ENDING`. Đo thật: SFX-80 3,0s/−38,69 LUFS, SFX-81 6,0s/−38,49,
SFX-82 3,0s/−38,43, SFX-83 5,0s/−46,20, SFX-84 6,0s/−38,38,
SFX-85 7,0s/−38,95 — đều rất nhỏ nên gain timeline đặt −16…−20dB (tương
đối hệ gain SFX của pack) để nằm dưới nhạc mà vẫn nghe được. Không có file
ghế gỗ riêng: insert tay vịn ghế giữ im lặng dưới nhạc. Prompt gốc lưu
provenance ở bảng dưới (tên file đích trong bảng là tên prompt dự kiến;
tên file thật PC ở cột đầu đã sửa theo repo).

| File đích | Mốc | Prompt (ElevenLabs Sound Effects, dán nguyên văn) |
|---|---|---|
| `SFX-80_diary-pages-turn-close.mp3` (7,2s, gain −16) | 8,0s, 2s | `Close-up sound of an old cloth-bound diary being gently closed on a wooden desk, soft paper rustle, one muted thud, quiet room, no music, no voices` |
| `SFX-81_hanoi-1930-red-light-street-night.mp3` (10,5s, gain −20) | 10,0s, 9,5s | `Distant 1930s Hanoi red-light street at night heard through a curtain, muffled wooden clogs on wet stone, faint faraway parlor music, soft rain, no voices, no traffic` |
| `SFX-82_fountain-pen-debt-ledger-turn.mp3` (18,8s, gain −16) | 19,5s, 2s | `Fountain pen nib scratching slowly on thick ledger paper, one page turned, close and dry, quiet room, no music, no voices` |
| `SFX-83_vintage-wedding-room-quiet.mp3` (22,0s, gain −18) | 21,5s, 7,5s | `Quiet old wedding room ambience, candle flame flickering softly, silk veil fabric moving gently, distant muffled celebration behind a wall, no firecrackers, no voices, no music` |
| `SFX-84_hanoi-1930-cafe-after-rain-tram.mp3` (31,5s, gain −20) | 31,0s, 7,5s | `1930s Hanoi cafe ambience far away, porcelain cups and spoons, rain on awning, one distant electric tram bell passing once, no voices, no music` |
| `SFX-85_hanoi-1930-morning-schoolyard-bell.mp3` (41,0s, gain −20) | 40,5s, 9,5s | `Peaceful old schoolyard morning, gentle wind through leaves, one distant bronze school bell, faint birds, warm sunlight feeling, no children shouting, no voices, no music` |

Register mục Ending đã ghi md5/size file thật. Không SFX nào sau mốc 50,0s
màn đen (SFX-85 kết thúc 48,0s của segment).

## 7. Dựng lại / render

```text
# 1. Tải 25 ảnh Drive mục 2 (+ stage still/text plate trong register)
#    về produce/VP-905_vi/assets/ending/ đúng tên END-*.jpg/png
# 2. Nhạc/SFX PC đã trong repo: BGM-39 ở Docs/Resources/Audio/BGM/,
#    SFX-80..85 ở long/vi/sfx/ (renderer VP-906 tự resolve, hoặc copy vào assets/).
# 3. Render final bản chốt VP-906 điện ảnh theo ../VP-906_vi/PC-RENDER-CHECKLIST.md
#    (tools/build_vp906.py 1920x1080; vidkit chưa biểu diễn đủ lớp cinematic).
#    Timeline đã gồm đoạn kết 2866,875-2926,875s, không nối tay.
#    Phụ đề soft/SRT giữ nguyên, đoạn kết không có cue phụ đề mới.
# (Tham chiếu) Dựng lại stage still/segment preview động:
ENDING_W=1920 ENDING_H=1080 ENDING_FPS=30 python produce/VP-905_vi/tools/build_ending.py
```

Font cần khi dựng lại still/plate: Noto Serif Italic + Noto Sans Bold
(tiếng Việt). Nhạc/SFX phát hành là file PC BGM-39/SFX-80…85 trong timeline;
nhạc synth trong script chỉ còn là fallback khi thiếu file.

## 8. Lưu ý asset còn thiếu ngoài đoạn kết

Đã đóng 2026-12-24: PC sync file thật `SFX-75…79` vào `long/vi/sfx/`
(commit `8460f40`), 12 clip trong timeline nay đủ file trên máy sạch.
Kiểm bằng `produce/VP-906_vi/tools/build_vp906.py --check-assets`
(missing 0 khi asset hình Drive đã assemble).
