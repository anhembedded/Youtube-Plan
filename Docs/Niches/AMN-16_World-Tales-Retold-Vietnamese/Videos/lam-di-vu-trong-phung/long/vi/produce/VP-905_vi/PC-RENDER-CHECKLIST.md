# PC RENDER CHECKLIST — Làm Đĩ VP-905 (1920×1080 / 30fps)

Audit 2026-12-23 ~23:50 VN. Nguồn đối chiếu: timeline/project local
`full-ui/VP-905_vi/`, `full-redo/asset-register.md` + `insets-manifest.tsv`,
repo `anhembedded/Youtube-Plan` main @ `398e1eb` (PR #68 "VP-905 full-film UI"),
Drive folder `AMN-16_lam-di-masters` (`19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`).

Path repo đầy đủ (mọi path dưới đây rút gọn từ đây):
`Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/`
gọi tắt là `<vi>/`. Project: `<vi>/produce/VP-905_vi/`.
Composition trong `project.json`: 1920×1080, 30fps. Thời lượng timeline:
2866.875s = 47m46.9s (~86.006 frame @30fps). 575 video beat SC01–64.

> **CẬP NHẬT 2026-12-23 khuya — Blocker 1 ĐÃ XỬ LÝ, Blocker 2 ĐÃ MERGE.**
> 528 file `IMG-001.webp`…`IMG-528.webp` đã upload đúng tên lên Drive
> `AMN-16_lam-di-masters/insets/vp905-img/` (folder id `1NVuecHcKGkoosIWz6iGdxAnetiatWB8F`),
> verify md5+size khớp local 528/528. Map tải nằm ở `insets-manifest.tsv`
> dòng VA-1001…VA-1528 (`timeline_path = assets/img/IMG-###.webp`) và mục
> "VP-905 IMG inset/crop" cuối `produce/VP-905_vi/asset-register.md`.
> Timeline + manifest 558 + register GEN1080/UI đã merge ở PR #69
> (main `91ab9a5`). Phần audit gốc dưới đây giữ làm lịch sử; còn mở:
> Blocker 3 (chốt đường phụ đề + script) và Blocker 4 (credits 1920×1080).

---

## 0. KẾT LUẬN TRƯỚC: merge xong CHƯA render được ngay trên PC

Main hiện tại (#68) **chưa đủ** để PC pull về render bản local mới nhất.
Còn 4 blocker, theo thứ tự nặng:

### BLOCKER 1 — 528 ảnh `IMG-001..528.webp` không có đường tải/rename từ Drive
- Timeline trỏ `assets/img/IMG-001.webp … IMG-528.webp` (VA-1001…VA-1528).
- `insets-manifest.tsv` trên main (528 dòng) là **inset gốc** tên kiểu
  `IN01-establishing.webp`, `SC63-IN02.webp`, `timeline_path =
  images/insets/scXX-YY/<tên>.webp`, ID VA-401…VA-928. **Không có bảng map**
  VA-1001… ↔ VA-401… / IMG-### ↔ tên inset ở bất cứ đâu đã kiểm
  (asset-register VP-905 chỉ ghi "Drive AMN-16_lam-di-masters/insets";
  search code `IMG-001.webp` trên repo = 0 kết quả).
- Đo md5 thật: chỉ **455/528** IMG trùng byte-for-byte với một inset trong
  manifest; **73 IMG là bản crop panel** (kích thước lẻ, không file nào
  2048×1152) **không có trong manifest/Drive dưới tên IMG**, và
  `CROP-COORDINATES-REAL.md` là tọa độ crop từ master PG, không tái tạo
  được 73 crop này. Trong 73 crop đó, **46 file đang được clip dùng thật**
  (IMG-073, 077, 079, 097, 101, 177, 182, 184, 188, 193, 203, 247, 250,
  253, 256, 258, 263, 266, 272, 274, 276, 279, 281, 287, 290, 292, 295,
  310, 312, 316, 317, 325, 326, 328, 330, 334, 337, 351, 360, 373, 389,
  392, 405, 408, 412, 415).
- Thứ tự cũng không phải 1-1 theo số: chỉ 297/528 IMG-i trùng md5 với
  dòng manifest thứ i → **cấm rename theo thứ tự dòng**.
- Cần một trong hai, trước khi PC render:
  - (a) Upload đúng 528 file `IMG-###.webp` (hoặc tối thiểu 350 IMG đang
    dùng + giữ nguyên tên) lên Drive và thêm dòng manifest với
    `timeline_path = assets/img/IMG-###.webp`, md5/size; hoặc
  - (b) Bổ sung cột map `IMG-### ↔ drive_file_id` cho 455 file trùng +
    upload riêng 73 crop. Cách (a) sạch hơn.
- Ghi chú giảm tải: timeline khai 558 pictures nhưng clip chỉ dùng
  **376** (350 IMG + 18 UI + 8 GEN1080); 178 IMG + 4 UI
  (`chapter-1`, `quote-4/5/6`) khai mà không dùng. Chưa verify vidkit có
  load hết picture khai báo không (UI-SYSTEM.md ghi `video-make` OOM vì
  load 528 ảnh full-size trên máy này). Prune 182 picture thừa khỏi
  timeline trước khi merge sẽ giảm RAM/tải, nhưng không thay được map ở trên.

### BLOCKER 2 — Timeline local mới + manifest 558 chưa lên main
- Local `VP-905_vi/timeline.json` (1.110.435 byte, blob `43dab62…`) khác
  main (1.110.666 byte, blob `b2b1d15…`). Bản local có thêm 8 GEN1080
  (VA-2001…2008) + `credits.png` (UI-922) và bỏ quote overlay SC34/44/55
  (comment: "quote spoil removed"); search code `GEN1080`/`UI-922` trên
  main = 0. `project.json` + `asset-register.md` local thì trùng main.
- Upload song song **đã xong trong lúc audit** (~23:51 VN):
  `full-redo/insets-manifest.tsv` local nay **558 dòng** = 528 inset cũ +
  8 GEN1080 (Drive folder `1rYDdFK9XBqFfPic6uOnrUPbqHB6y9Nyd`) + 22 UI
  plates (folder `16ZyhulaXJ-3320v2rOosNojjo4tLb5th`), đủ `drive_file_id`,
  md5/size khớp 30/30 file local. Nhưng bản 558 này **chưa có trên main**
  (main vẫn 528 dòng, blob `c8c006e…`) → PC pull main chưa thấy GEN/UI.
- Cần 1 PR merge gồm: `timeline.json` local (chốt là canonical),
  `insets-manifest.tsv` 558 dòng, và sửa `asset-register.md` VP-905:
  register hiện 798 dòng, **thiếu 9 dòng** VA-2001…2008 + UI-922, thừa
  BGM-35/36 (có trong register, timeline không dùng) → lint register của
  vidkit có thể flag cả hai chiều.

### BLOCKER 3 — Đường phụ đề chưa chốt, script/ASS chỉ có local
- `generate_plates.py`, `make_ass.py`, `qc_blank.py`, `render_preview.py`,
  `chunks/chunk0–5.ass` **chỉ ở local `full-ui/`**, không có trong repo
  (đã probe từng path trong `produce/VP-905_vi/` → không tồn tại).
  Trong repo VP-905_vi hiện chỉ có: `project.json`, `timeline.json`,
  `asset-register.md`, `UI-SYSTEM.md`. Không có `assets/` nào.
- ASS hiện tại: PlayRes **854×480**, style `Paper,Noto Sans,16,Bold`,
  margin L/R 70, V 7, outline 2. Burn lên 1080p libass sẽ scale ×2.25
  (~36px) nhưng chưa test thật ở 1080. Muốn chắc: regen ASS PlayRes
  1920×1080, font 36, margin L/R ~158, V ~16, outline 4–5.
- Vidkit tự sinh caption FX-14 từ `text` của voice clip (236/236 clip có
  text). **Phải chọn một đường**: (i) caption native vidkit và không burn
  ASS, hoặc (ii) tắt caption vidkit (`subtitle: false` / pack) rồi burn
  ASS ở bước ffmpeg. Burn cả hai = phụ đề đôi. Chưa verify font caption
  native trong pack AMN-16 — kiểm bằng `video-frame` 1080p trước khi render full.

### BLOCKER 4 — Chất lượng/độ phân giải vài plate
- `credits.png` chỉ **854×480** (21 UI còn lại 1920×1080, `paper.webp`
  1920×1080) → overlay credits cuối phim sẽ upscale mờ ở 1080p. Nên
  regen 1920×1080 rồi upload lại + cập nhật md5 manifest (hiện
  `8c454c01…`, 17.493 byte).
- 139/536 ảnh trong `assets/img` rộng <1920px (73 crop + inset nhỏ
  1024×576, 1280×720…): panel hiển thị tối đa ~92% khung 1920 nên một số
  beat sẽ upscale nhẹ. Chấp nhận được nếu owner duyệt preview, ghi nhận
  chứ không phải blocker cứng. 8 GEN1080 đều 2048×1152, tốt.

**Tóm lại:** audio đủ 100% trên repo; GEN1080 + UI plates đã lên Drive
(chờ merge manifest+timeline); thiếu cứng là **đường lấy 528 IMG đúng tên**
(blocker 1) và **merge bản local** (blocker 2). Xong hai cái đó + chốt
phụ đề là PC render được.

---

## 1. Kiểm kê asset timeline trỏ tới (đếm thật từ timeline local)

| Nhóm | Clip/event | File duy nhất | Đang dùng thật | Ghi chú |
|---|---|---|---|---|
| Pictures khai báo | 1.168 lượt ref | **558** | **376** | 528 IMG + 22 UI + 8 GEN1080; thừa 178 IMG + 4 UI |
| — IMG cũ | | 528 | 350 | `assets/img/IMG-001..528.webp`, ~385MB cả thư mục img |
| — UI plates | overlay 18 clip | 22 | 18 | paper/title/hook/quote-sc03/chapter-2..7/chapter-big-2..6/quote-2/3/credits |
| — GEN1080 | | 8 | 8 | SC20-luu, SC21-measure, SC28-touch, SC41-facade, SC45-mirror, SC50-plain, SC51-trunk, SC52-pen; 2048×1152 |
| Voice | 236 clip | **236** | 236 | T001…T232 + T135.1/.2, T142.1, T180.1; ~64MB |
| SFX | 128 clip | **9 file** | 9 | SFX-25×29, 73×26, 28×24, 69×17, 37×11, 32×9, 71×8, 72×3, 74×1 |
| BGM | 5 clip | **2 file** | 2 | BGM-02×2, BGM-37×3. BGM-35/36 chỉ có trong register/local, timeline không trỏ |
| Overlay plates | 18 clip | (trong 22 UI) | 18 | title 0–1.45s, hook ×2, chapter nhỏ SC02–07, quote-sc03, chapter-big+quote SC08/22, chapter-big SC34/44/55 (không quote), credits 2856.8–2864.9s |
| Font plate | — | 3 | — | Noto Sans Bold (kicker), Noto Serif Bold (title/seal), Noto Serif Italic (quote) — chỉ cần nếu regen plate |
| Font phụ đề ASS | — | 1 | — | **Noto Sans Bold**, style `Paper` (xem blocker 3) |

Local lưu ý: `VP-905_vi/assets/{img,voice,sfx,bgm}` là **symlink** sang
`full-film/VP-902_vi` (img/sfx/bgm) và `VP-903_vi` (voice); chỉ `assets/ui`
là thư mục thật. PC không có các symlink này — phải dựng thư mục thật
theo mục 3.

## 2. Cái nào đã có ở đâu

### Đã có trên repo main @398e1eb (pull là có)
- `<vi>/produce/VP-905_vi/{project.json, timeline.json (bản cũ chưa GEN/credits), asset-register.md, UI-SYSTEM.md}`
- Voice rev5: `<vi>/voice/rev5/` — spot-check T001/T232/T135.1 tồn tại;
  blob T001 (`2dd88e4…`) và T232 (`1b702c9…`) trùng file local đang dùng.
- SFX 9/9 + BGM-02/35/36/37: `Docs/Resources/Audio/SFX/`, `Docs/Resources/Audio/BGM/`
  (blob SFX-69, BGM-02 trùng local; BGM-37 đúng size 1.458.322 byte).
- `<vi>/insets-manifest.tsv` bản 528 dòng; `<vi>/asset-register.md`
  (master/anchor), `<vi>/beats/` (vd `timeline-sc01-07.json` — nguồn beat,
  không cần cho render VP-905 vì timeline đã đóng gói đủ).
- `tools/vidkit/` (chạy `python -m vidkit` từ `tools/vidkit/`, Python ≥3.12, Pillow).

### Đã có trên Drive (theo manifest/register, chưa tải kiểm chứng từng file)
- Insets 528: 6 folder chương — sc01-07 `177lgJJaA8eQp3YQ4OIHOLUtPRi5F_I2f` (70),
  sc08-21 `1EJBevjaybsyrZ1BVvdMwQrb3x1mtvcdh` (170),
  sc22-33 `1YdKZ8KH4JQ1lRfAPqGSRMtat0bJQHejx` (100),
  sc34-43 `1CV59w5l7TRlSBZpFMy5YH6oCjJ84Kw7o` (81),
  sc44-54 `1bv-dX8V40awR711J-Mb2362h-BW0DdXO` (59),
  sc55-64 `13jEFmPicI7tCkmy7c8HgLP9gpoPYGh_C` (48). Tổng ~390MB, đủ
  `drive_file_id` + md5 + size từng dòng.
- GEN1080 8 file: folder `1rYDdFK9XBqFfPic6uOnrUPbqHB6y9Nyd` *(mới upload,
  manifest 558 local — chờ merge, xem blocker 2)*.
- UI plates 22 file: folder `16ZyhulaXJ-3320v2rOosNojjo4tLb5th` *(như trên)*.
- Masters PG01–PG64: **69 trang** trong `AMN-16_lam-di-masters`
  (`19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), register ghi file-id/md5/sha256
  từng trang, đích tải `images/PGxx.webp` dưới `<vi>/`.
  **Không cần cho render VP-905** (timeline dùng inset/IMG, không dùng master);
  chỉ cần nếu regen/crop lại.
- Anchors: **15 dòng** VA-301…315 trong cùng folder masters, đích
  `../../assets/anchors/…`. Reference, không vào timeline, không cần render.

### Chỉ có local (máy này), chưa repo/Drive-theo-tên-timeline
- 528 `IMG-###.webp` đúng tên timeline (385MB, qua symlink VP-902) — blocker 1.
- Timeline local mới (GEN1080+credits), manifest 558 — blocker 2.
- `full-ui/{generate_plates.py, make_ass.py, qc_blank.py, render_preview.py,
  build_timeline.py}`, `chunks/*.ass`, preview mp4 — blocker 3.
- `gen1080/` gốc 8 file + 3 file json prompt (bản trong `assets/img` đã
  đổi tên `GEN1080-…` và đã lên Drive theo manifest mới).

### Thiếu hẳn / chưa tồn tại ở đâu
- Bảng map IMG-### ↔ inset Drive; 73 crop IMG trên Drive (blocker 1).
- ASS bản 1080p; quyết định caption native vs ASS (blocker 3).
- `credits.png` bản 1920×1080 (blocker 4).
- Font đóng gói kèm repo: không có file .ttf nào trong gói — PC phải tự cài (mục 3.4).

---

## 3. Checklist PC (làm sau khi blocker 1+2 đã merge)

### 3.1 Pull + dựng cây thư mục
```powershell
git pull origin main   # phải thấy timeline có GEN1080 + manifest 558 dòng
cd <repo>\Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lam-di-vu-trong-phung\long\vi\produce\VP-905_vi
mkdir assets\img, assets\ui, assets\voice, assets\sfx, assets\bgm
```
Kiểm nhanh: `findstr GEN1080 timeline.json` phải có 8 dòng;
`insets-manifest.tsv` ở `<vi>\` phải 559 dòng kể cả header.

### 3.2 Audio từ repo (không tải Drive)
```powershell
copy ..\..\..\voice\rev5\*.mp3 assets\voice\          # đúng 236 file
copy <repo>\Docs\Resources\Audio\SFX\SFX-{25,28,32,37,69,71,72,73,74}_*.mp3 assets\sfx\
copy <repo>\Docs\Resources\Audio\BGM\BGM-02_*.mp3 assets\bgm\
copy <repo>\Docs\Resources\Audio\BGM\BGM-37_*.mp3 assets\bgm\
# BGM-35/36: chỉ copy nếu lint register đòi đủ 798 dòng register
```
Đếm: voice 236, sfx 9, bgm 2 (hoặc 4). Tên file phải khớp từng ký tự
timeline, gồm `T135.1_narrator_sc31.mp3` v.v.

### 3.3 Ảnh từ Drive theo manifest
Tải theo `drive_file_id` từng dòng `insets-manifest.tsv`, đặt đúng
`timeline_path`, rồi **verify md5 + size** từng file (manifest có đủ hai cột):
- 8 GEN1080 → `assets/img/GEN1080-*.webp` (đường dẫn trong manifest đã đúng chỗ).
- 22 UI → `assets/ui/*.png|webp` (đã đúng chỗ; gồm cả 4 file thừa, tải luôn cho khớp register).
- 528 IMG → **theo giải pháp blocker 1 đã merge** (file `IMG-###.webp`
  thẳng vào `assets/img/`). Nếu vẫn chỉ có inset gốc thì DỪNG, đừng rename
  theo thứ tự dòng (sai 231/528 vị trí, thiếu 73 crop).
- Masters 69 + anchors 15: bỏ qua, không cần cho render này.
Đếm cuối: `assets/img` 536 file (528+8), `assets/ui` 22 file.
Tổng tải ~400MB; chừa đĩa cho build + file final 47m47s 1080p30.

### 3.4 Font cần cài trên PC
- **Bắt buộc cho phụ đề ASS: Noto Sans (Bold)** — tên family trong ASS là
  `Noto Sans`, cờ Bold. Cài bản Google Fonts có subset Vietnamese;
  test glyph bằng cue đầu "Đừng kết tội em khi chưa đọc hết" (chữ Đ/ế/ộ)
  trước khi render full, tránh tofu/thay font âm thầm của libass.
- Chỉ khi regen plate bằng `generate_plates.py`: thêm **Noto Serif Bold +
  Noto Serif Italic**, và sửa 3 đường dẫn font hardcode
  `/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf` (v.v.) trong script
  sang path Windows + cài Pillow. Dùng plate PNG có sẵn thì không cần.
- Nếu chọn caption native vidkit: verify font caption trong pack bằng
  `video-frame` (mục 3.5) thay cho ASS.

### 3.5 Kiểm tra trước render (vidkit, chạy từ `tools/vidkit/`)
```powershell
cd <repo>\tools\vidkit
python -m vidkit video-doctor
python -m vidkit video-check <đường-dẫn>\produce\VP-905_vi
python -m vidkit video-timeline <đường-dẫn>\produce\VP-905_vi
python -m vidkit video-build <đường-dẫn>\produce\VP-905_vi --lint-only
python -m vidkit video-frame <đường-dẫn>\produce\VP-905_vi --at 0 --info   # frame 0: title+tranh, không giấy trống
python -m vidkit video-frame <đường-dẫn>\produce\VP-905_vi --at 324 --info # thẻ chương SC08 + phụ đề
python -m vidkit video-make <đường-dẫn>\produce\VP-905_vi --estimate-only
```
Mọi `LINT-*`/`FLAG` phải sạch trước khi render (đặc biệt register thiếu
VA-2001…2008/UI-922 nếu PR merge chưa sửa — xem blocker 2).
Thêm `--json` khi chạy bằng AI/agent.

### 3.6 Render final 1920×1080/30fps
Composition đã khóa trong `project.json` (1920×1080, fps 30) nên không
truyền size/fps ở CLI:
```powershell
python -m vidkit video-make <đường-dẫn>\produce\VP-905_vi --quality final --scene-cache on
# máy yếu/OOM: thêm --workers 2 ; có GPU: --encoder nvenc (hoặc amf/qsv)
```
- **Chunk:** vidkit `video-make` không có flag `--start/--end` trong docs
  đã kiểm (capabilities chỉ có quality/workers/scene-cache/encoder) →
  render **một lệnh full** là đường chính. 6 mốc chunk dưới đây là mốc
  ASS/QC có sẵn từ `make_ass.py`, dùng để QC từng đoạn và để cắt kiểm tra,
  không phải lệnh render riêng:
  chunk0 0–322.49 · chunk1 322.49–1182.42 · chunk2 1182.42–1876.464 ·
  chunk3 1876.464–2263.564 · chunk4 2263.564–2645.125 · chunk5 2645.125–2866.875.
- Nếu full render OOM thật trên PC: ưu tiên `--scene-cache on` + giảm
  `--workers`, prune 182 picture thừa (blocker 1), rồi mới tính chuyện
  tách timeline theo 6 mốc trên thành 6 project con (phải dịch start của
  voice/sfx/bgm/overlay theo mốc — việc riêng, chưa có script).
  `render_preview.py` local là renderer preview **854×480/6fps**, tuyệt đối
  không dùng làm final 1080p.
- Ghép (chỉ khi đã render chunk rời bằng cùng codec/params):
```powershell
# concat.txt: file 'chunk0.mp4' ... file 'chunk5.mp4'
ffmpeg -f concat -safe 0 -i concat.txt -c copy lam-di-VP905-1080p30.mp4
```
  Kiểm mối nối tại 5 mốc chunk (hình + tiếng, nhất là BGM/SFX vắt qua mốc).

### 3.7 Phụ đề (theo quyết định blocker 3)
- Đường ASS: regen ASS 1080p bằng `make_ass.py` đã sửa PlayRes/font/margin
  (cần voice thật trong `assets/voice` để ffprobe đo duration; script đọc
  `VP-905_vi/timeline.json` cạnh nó — đặt script/ASS vào đúng cây), tắt
  caption native vidkit, rồi burn:
```powershell
ffmpeg -i <final-khong-sub>.mp4 -vf "subtitles=chunk-full.ass" -c:a copy lam-di-VP905-1080p30-sub.mp4
```
  (ASS hiện chia 6 chunk theo mốc trên; burn từng chunk thì dùng
  `chunks/chunkN.ass` tương ứng, hoặc gộp 1 ASS full trước khi burn.)
- Đường caption native: bỏ qua ASS, kiểm frame phụ đề ở 3.5 là đủ.

### 3.8 QC sau render (bắt buộc)
```powershell
ffprobe -v error -show_entries stream=width,height,r_frame_rate,codec_name -show_entries format=duration <final>.mp4
# kỳ vọng: 1920x1080, 30fps, duration ~2866.9s
python qc_blank.py <final>.mp4        # script local full-ui, cần numpy+ffmpeg
# kỳ vọng: "blank/paper-only 0" và "TOTAL BLANK 0", exit 0
python -m vidkit video-sound <đường-dẫn>\produce\VP-905_vi
python -m vidkit video-review <đường-dẫn>\produce\VP-905_vi
```
- `qc_blank.py` sample 2fps, flag frame >97% màu giấy kem; chạy thêm
  từng chunk nếu render rời. Blank >0 → soi đúng timestamp nó in ra
  (anti-blank contract: frame 0 có title+tranh, transition chồng tranh cũ,
  không hở giấy >0.3s).
- Soi mắt tối thiểu: frame 0 (title), hook 1.6s/5.7s, thẻ chương
  SC08/22/34/44/55, quote SC08/22, credits 2857s (độ mờ upscale),
  1 beat GEN1080 (vd SC20/SC45), phụ đề dấu tiếng Việt không tofu,
  không phụ đề đôi.
- Xong mới coi là built: `video-make` exit 0 + có `build-manifest.json`
  trong `build/` của project.

---

## 4. Việc còn thiếu — checklist đóng gói trước khi giao PC

- [x] **Blocker 1 (xong 2026-12-23):** upload 528 `IMG-###.webp` đúng tên lên Drive (hoặc map + 73 crop), thêm dòng manifest `assets/img/IMG-###.webp` + md5/size.
- [x] **Blocker 2 (merge PR #69, main `91ab9a5`):** PR merge timeline local + manifest 558 + register bổ sung VA-2001…2008, UI-922 (và quyết BGM-35/36 giữ/bỏ khỏi register).
- [ ] Cân nhắc prune 182 picture khai-thừa khỏi timeline (giảm OOM/tải).
- [ ] **Blocker 3:** chốt caption native vs ASS; đưa script (`make_ass.py` bản 1080, `qc_blank.py`, `generate_plates.py` nếu cần regen) vào repo cạnh project.
- [ ] **Blocker 4:** regen `credits.png` 1920×1080, upload lại, cập nhật md5/size manifest + register.
- [ ] PC: cài Noto Sans Bold (Vietnamese), ffmpeg, Python ≥3.12 + Pillow (+numpy cho qc_blank).
- [ ] Sau render: ffprobe + `qc_blank.py` = 0 + soi frame mục 3.8.

*Audit chỉ đọc, không push/upload/render. Trạng thái GEN1080/UI "đã lên
Drive" dựa trên manifest local 558 dòng vừa được agent upload song song
ghi lúc 23:51 VN (md5 khớp file local 30/30); chưa tải ngược từ Drive để
verify độc lập.*

---

## CẬP NHẬT 2026-12-24 — PC thoại/BGM + regen 28 ảnh style/Lưu

- Main PC `c04ea52` là canonical cho thoại/BGM/timeline/audio: script đổi
  "cuốn vở" → "cuốn nhật ký", siết hook T012, regen 13 voice rev5
  (T002/T008/T012/T070/T071/T134/T184/T204/T210/T217/T218/T221/T222),
  timeline VP-905 thêm track BGM 15 clip BGM-02/35/36/37 theo chặng cảnh
  (vẫn chừa khoảng lặng quanh SC20–21/42/45/56), sửa vidkit
  `ffmpeg_sound_mixer` WinError 206 trên Windows. Tổng VO 2730,284s;
  timeline kết thúc 2866,875s. Preview v4 local render trước commit PC nên
  lệch bản PC ở 13 câu thoại/voice trên + toàn bộ BGM blanket mới; hình
  28 tấm regen thì khớp.
- 28 IMG regen lệch phong cách + sai nét Lưu (IMG-004/020/337/215/265/427/
  231/488/323/162/174/340/490/107/312/515/509/495/233/120/153/156/203/149/
  141/158/186/202) đã owner duyệt, update Drive tại chỗ giữ nguyên file id
  trong `insets/vp905-img`, verify md5+size 28/28. `insets-manifest.tsv`
  VA tương ứng + `asset-register.md` đã cập nhật md5/bytes mới; timeline
  không đổi tham chiếu `assets/img/IMG-###.webp` nên PC pull main + tải
  Drive theo manifest là render 1080p khớp hình preview v4 + thoại/BGM PC.
- Minor chưa xử lý: Lưu hơi trẻ/đẹp hơn anchor một nấc (~21–23), IMG-107
  bạn gái chưa plain hẳn, IMG-202 gói khăn không lộ tờ tiền, IMG-233 đèn
  dầu lẫn vệt nắng, IMG-340 kệ thờ thêm khuôn mặt nhỏ, IMG-427 sàn họa
  tiết hơi giống thảm loang; credits.png còn 854×480, chốt phụ đề
  native/burn ASS vẫn mở.


---

## Cập nhật 2026-12-24 — Ending epilogue đã vào timeline

- Timeline VP-905 nay dài **2909,975s**: phim chính tới 2866,875s + đoạn kết
  lật ngược chân dung `END-B01…B10` 43,1s. Overlay credits UI-922 đã gỡ,
  credits chỉ ở khung đen cuối `END-B10`. Ý đồ/bảng dựng: `05_SCRIPT.md`
  mục Đoạn kết + `ENDING.md` cùng thư mục này.
- PC pull main mới nhất, tải Drive `AMN-16_lam-di-masters/ending/`
  (folder `1Ua8y-IkfwzHbXkWdfbi9-MUpG4fnJ0-M`, 25 file VA-2009…2027 +
  UI-923…928, verify md5/size trong `asset-register.md` mục Ending và
  `insets-manifest.tsv` dòng chapter=ending) về
  `produce/VP-905_vi/assets/ending/` đúng tên `END-*.jpg/png`.
- Copy nhạc/SFX PC đã có trong repo: `Docs/Resources/Audio/BGM/BGM-39_*.mp3` (hoặc `BGM-38`) →
  `assets/bgm/`, `long/vi/sfx/SFX-80…85_*.mp3` → `assets/sfx/`.
  BGM-38 45,024s/−17,29 LUFS, timeline trim 43,1s + fade_out 4,2s.
- Render 1080p: `python -m vidkit video-make <...>/produce/VP-905_vi
  --quality final` từ `tools/vidkit` (asset img/ui/voice/sfx/bgm dựng theo
  các mục trên; ending thêm `assets/ending/`). Kiểm frame ở 2870s (hiện
  tại), 2877s (đèn đỏ), 2895s (tân thời), 2902s (áo trắng), 2908s (màn đen
  credits) và nghe điểm nối 2866,875s.
- `SFX-75…79` đã có file thật trong `Docs/Resources/Audio/SFX/` và đã copy
  đủ vào `long/vi/sfx/` + `VP-905_vi/assets/sfx/` (đồng bộ 2026-12-24).
