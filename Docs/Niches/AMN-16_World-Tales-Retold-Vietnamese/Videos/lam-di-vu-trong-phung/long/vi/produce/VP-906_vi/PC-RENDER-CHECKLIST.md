# PC render checklist — VP-906 điện ảnh (vidkit native, bản chốt phát hành)

Owner chốt gu điện ảnh 2026-12-24, rồi bác build Python/PIL + mặt sần texture:
**build bằng vidkit thật**. Vidkit đã có lớp native `cinematic-fullbleed` /
`title-typography` / `chapter-typography`, transition `dissolve`/`fade-black`,
overlay title/chapter chạy qua nhiều beat, và mixer ducking BGM dưới thoại.
`tools/build_vp906.py` chỉ còn là legacy deprecated để đối chiếu, không dùng
để render preview/final nữa. VP-905 giấy kem giữ làm fallback.

Nội dung/thoại/ending là bản PC: ending 60s nhạc BGM-39 timelapse,
SFX-75…85 đủ file trong repo. Tổng **2926,875s (48:46,875)**, 1920×1080@30.

## Chuẩn da mịn (khóa trong vidkit, timeline không phá được)

Mặt/tay mịn sáng phát quang, impasto chỉ ở vải/rèm/nền. Renderer cũ làm mặt
sần vì cộng noise temporal `noise=alls=5` + contrast/saturation/colorbalance
mạnh + crop/zoom cận mặt 1.09–1.16 phóng impasto nguồn. Lớp native khóa cứng:

- grain timeline `0.01`, trần `0.015` (giá trị legacy `5` cũng bị cap);
- zoom trần theo move: mặt/cảnh thường ≤1.06, quiet-hold ≤1.04,
  ending ≤1.05, macro vật chứng ≤1.12; pan trần ±0.03/±0.02;
- grade hổ phách–teal gần trung tính (saturation 1.02, contrast 1.01,
  lift đen nhẹ), không sharpen/clarity/local-contrast, không beauty-filter;
- letterbox mềm 48px/1080, vignette soft, tiền cảnh bokeh/bụi/mưa alpha thấp,
  flicker ≤0.8%.

Ảnh nguồn tự impasto mặt thì renderer không làm nặng thêm; không gen lại hình
trong khâu render.

## Mix âm thanh (2026-12-24)

- Voice: đo LUFS/true-peak từng clip, `gain_db` trong timeline chuẩn hóa
  median từng vai về người dẫn −19,8 LUFS (offset vai đủ + deviation clip
  50% giữ diễn xuất, headroom −3dB, trần true-peak −1,0 trước loudnorm).
  Trước: Huyền −22,5 / Lưu −28,3 / Mẹ −27,5 / Kim −17,2 / Tân −17,1 /
  Khách −11,9 LUFS median. Sau: mọi vai median ≈ −19,8 LUFS.
- BGM: `below_voice_db` 18–21 → **14–16** (ending BGM-39: 12 → **10**),
  mixer sidechain-duck ~6dB khi có thoại (threshold −30dB, ratio 3,
  attack 25ms, release 400ms) nên nhạc rõ ở khoảng lặng/ending mà lời vẫn
  trên. Khoảng trống BGM vùng lặng SC20/21/42/45/56 giữ nguyên theo PC/06b.
- Loudnorm cuối theo pack AMN-16: −14 LUFS, true peak −1,5 dBTP.

## 1. Pull + assemble asset vào `VP-906_vi/assets/`

```bash
git pull origin main
cd Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-906_vi
```

Vidkit resolve đúng path timeline, không fallback ngầm. Assemble đủ:

```text
assets/img/IMG-001.webp … IMG-528.webp + GEN1080-*.webp  (Drive insets/vp905-img + insets/gen1080)
assets/ending/END-*.jpg|png                              (Drive ending/, VA-2019…2027 + UI-923…928 dùng thật)
assets/ui/…                                              (plate khai trong timeline)
assets/voice/T*.mp3                                      (copy/symlink từ ../../voice/rev5, bản PC mới nhất)
assets/sfx/SFX-*.mp3                                     (copy/symlink từ ../../sfx, gồm SFX-75…85)
assets/bgm/BGM-*.mp3                                     (COPY THẬT từ Docs/Resources/Audio/BGM: BGM-02/35/36/37/38/39;
                                                          symlink ra ngoài thư mục video bị PROJECT-ASSET chặn)
```

`asset-register.md` của VP-906 (cạnh timeline) là register vidkit kiểm;
bảng Drive md5/size chi tiết giữ ở `../VP-905_vi/asset-register.md`.
`assets/` + `build/` đã gitignore trong thư mục này.

## 2. Kiểm + render bằng vidkit (từ `tools/vidkit`)

```bash
cd <repo>/tools/vidkit
P=../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-906_vi

# kiểm timeline/register/asset trước khi render
python -m vidkit video-check "$P"
python -m vidkit video-frame "$P" --at 2 334 324 2870 2920 --scale 0.4444 --out /tmp/vp906-frames

# FULL preview toàn phim 854×480@10fps
python -m vidkit video-make "$P" --quality preview --workers 2

# FINAL phát hành 1920×1080@30fps
python -m vidkit video-make "$P" --quality final --workers 1
```

Máy RAM ít giữ `--workers 1–2` (585 beat, ảnh full-size; vidkit đã bound
memory ảnh timeline). Đầu ra trong `VP-906_vi/build/` kèm phụ đề/manifest
theo vidkit; đừng burn thêm lớp phụ đề thứ hai.

## 3. QC sau render

- `ffprobe`: preview 854×480@10 / final 1920×1080@30, duration ≈ 2926,9s,
  có audio + phụ đề.
- Loudness: `ffmpeg -i <file> -af loudnorm=print_format=json -f null -`;
  kỳ vọng ≈ −14 LUFS integrated, true peak ≤ −1,5 dBTP. Nghe thoại Huyền/
  Lưu/Mẹ ngang người dẫn, BGM rõ ở khoảng lặng + ending nhưng không át lời.
- Soi frame: 2s title, ~05:34 (334s) bữa cơm mặt mịn không sần,
  SC08/SC22/SC34/SC44/SC55 thẻ chương lower-third, cảnh đêm bokeh không che
  mặt, SC45 quiet-hold, ending 2870/2882/2892/2901/2912/2922s; nghe điểm
  nối 2866,875s vào ending và 2916,875s chuyển màn đen.
- Blank/paper-only frame = 0 ngoài fade-black chủ ý (chương/vùng lặng/kết).

## 4. Lưu ý

- Không render bằng `tools/build_vp906.py` nữa (legacy deprecated; grain/
  grade/zoom của nó là nguyên nhân mặt sần owner đã bác).
- 200 picture khai thừa trong timeline (573 khai / 373 dùng) giữ nguyên để
  khớp VP-905; prune là việc riêng, không chặn render.
- Sửa nội dung/thoại/nhạc sau này: sửa script/asset PC trước, transform lại
  presentation sang VP-906 theo clip id, đừng sửa lệch hai timeline.
  Đổi voice file thì đo lại LUFS và cập nhật `gain_db` clip đó.


> Cập nhật 2026-12-24: 31 IMG mặt/tay sần đã gen lại và update Drive tại chỗ (md5 mới trong insets-manifest.tsv). Sau đó 6 minor IMG-058, IMG-077, IMG-223 (bản v2 trẻ đầu 20), IMG-274, IMG-311, IMG-415 đã sửa tiếp và update Drive tại chỗ, verify md5/size 6/6. PC pull main mới nhất và tải lại 31 IMG + đặc biệt 6 IMG minor này từ Drive trước render final; không dùng bản img cũ trên máy, kể cả bản 31-regen trước minor-fix.
