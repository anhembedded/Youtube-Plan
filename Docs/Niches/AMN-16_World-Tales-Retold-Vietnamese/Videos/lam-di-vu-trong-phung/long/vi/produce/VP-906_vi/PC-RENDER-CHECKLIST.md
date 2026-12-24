# PC render checklist — VP-906 điện ảnh (bản chốt phát hành)

Owner chốt gu điện ảnh 2026-12-24. VP-906 thay hệ trình bày UI giấy kem của
VP-905 (VP-905 giữ làm fallback). Nội dung/thoại/voice/BGM/SFX/ending là
bản PC main `b575d6b` trở đi: ending 60s nhạc BGM-39 timelapse, SFX-75…85
đủ file trong repo. Tổng **2926,875s (48:46,875)**, 1920×1080@30.

Vidkit chưa biểu diễn đủ lớp cinematic (tiền cảnh procedural, flicker,
grade/grain/vignette/letterbox, typography, fade-black theo beat) nên render
final bằng renderer trong repo `tools/build_vp906.py` (PIL/ffmpeg), hoặc mở
rộng vidkit theo spec `layer.camera/foreground/flicker/grade` trong
`timeline.json` rồi render vidkit. Đừng render VP-905 rồi gọi là bản chốt.

## 1. Pull + assemble asset hình (Drive)

```bash
git pull origin main
cd Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-906_vi
```

Tải hình từ Drive `AMN-16_lam-di-masters` theo `../../insets-manifest.tsv` +
`../VP-905_vi/asset-register.md` (md5/size từng file) về đúng cấu trúc:

```text
assets/img/IMG-001.webp … IMG-528.webp   (Drive insets/vp905-img)
assets/ending/END-*.jpg|png              (Drive ending/, 25 file VA-2009…2027 + UI-923…928)
assets/ui/…                              (chỉ cần nếu render lại VP-905 fallback)
```

Nếu `../VP-905_vi/assets/` đã assemble sẵn trên máy này thì renderer tự
fallback sang đó cho hình, khỏi copy trùng. Audio không cần copy tay:
renderer tự resolve voice → `long/vi/voice/rev5/`, sfx → `long/vi/sfx/`
(gồm SFX-75…85), bgm → `Docs/Resources/Audio/BGM/` (BGM-02/35/36/37/39).
Muốn tự chứa thì copy các file đó vào `assets/voice|sfx|bgm/` — assets
được ưu tiên trước fallback repo.

## 2. Kiểm asset trước khi render (bắt buộc)

```bash
python tools/build_vp906.py --check-assets
# kỳ vọng: used pictures 373, missing 0 / audio clips 398, missing 0
```

Thiếu file nào script liệt kê đúng id + đường dẫn; tải/copy bổ sung rồi
chạy lại. Không render khi còn missing.

## 3. Render

Preview nhanh kiểm gu/timing (854×480@10fps):

```bash
python tools/build_vp906.py --width 854 --height 480 --fps 10 \
  --out build/lam-di-cinematic-vp906-preview.mp4
```

Final phát hành 1920×1080@30fps:

```bash
python tools/build_vp906.py --width 1920 --height 1080 --fps 30 \
  --out build/lam-di-cinematic-vp906-final.mp4
```

Cần: Python ≥3.12 + Pillow + numpy, ffmpeg. Font chữ chương: script tự tìm
Noto Serif/DejaVu (Linux) hoặc Georgia/Times (Windows); ép font khác bằng
biến môi trường `VP906_FONT=<path .ttf>`. Đầu ra kèm `.srt` rời (phụ đề
soft mov_text đã mux trong mp4) và `.build-report.json` (skipped_audio phải
rỗng). Render 1080p30 toàn phim bằng PIL tốn CPU/RAM hơn vidkit: đóng ứng
dụng nặng, chừa đĩa cho file trung gian `.video-only.mp4` cạnh file đích.

## 4. QC sau render

- `ffprobe`: 1920×1080, 30fps, duration ≈ 2926,9s, có audio + subtitle vie.
- Loudness: đo `ffmpeg -i final.mp4 -af loudnorm=print_format=json -f null -`;
  mục tiêu khoảng −16 LUFS integrated cho YouTube, true peak ≤ −1 dBTP.
  Lệch nhiều thì loudnorm hai-pass rồi mux lại, giữ nguyên hình/phụ đề.
- Soi frame: 2s title, SC08/SC22/SC34/SC44/SC55 thẻ chương lower-third,
  một cảnh đêm (bokeh không che mặt), SC45 quiet-hold lặng phẩm giá,
  ending 2870s hiện tại / 2882s đèn đỏ / 2892s lấy chồng / 2901s tân thời /
  2912s áo trắng / 2922s màn đen credits. Nghe điểm nối 2866,875s vào
  ending và giây 2916,875s (BGM-39 giây 50) chuyển màn đen.
- Blank/paper-only frame = 0 ngoài fade-black chủ ý (chương/vùng lặng/kết).

## 5. Còn thiếu / lưu ý

- `credits.png` 854×480 của VP-905 không còn dùng trong VP-906 (credits ở
  màn đen ending END-B10); blocker cũ đó chỉ còn ý nghĩa với fallback.
- Phụ đề: soft mov_text + SRT rời. Muốn burn ASS 1080p thì dùng SRT đầu ra
  làm nguồn, đừng burn cả hai lớp.
- 200 picture khai thừa trong timeline (573 khai / 373 dùng) giữ nguyên để
  khớp VP-905; prune là việc riêng, không chặn render.
- Sửa nội dung/thoại/nhạc sau này: sửa ở VP-905/script/asset PC trước, rồi
  transform lại presentation sang VP-906 (giữ layer cinematic theo clip id),
  đừng sửa lệch hai timeline.
