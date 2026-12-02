# VP-025 — video project `who-controlled-the-village`, language vi

Made by `video-new`. Check: `python3 -m vidkit video-check <this folder>`; build: `python3 -m vidkit video-make <this folder>` (from `tools/vidkit`). Guide: `tools/vidkit/docs/TUTORIAL.md`.

TODO: write `scenes.json` (or share the scenes of another project with `inputs.scenes`), make the voice and the subtitles, then build.

## Pilot CED-01

Bản phúc kiểm pilot 68 giây và kết quả đo ở [Results.md](../../Results.md#phúc-kiểm-pilot-ced-01-vp-025_vi-2026-11-29). Cấu hình 68 giây dùng `timing_68s.srt` để đặt mốc và WAV im lặng để dựng cùng nhạc thử. `video-build --quality sample` tạo tệp trung gian. Đầu ra giao dạng MKV H.264/AAC, ghép bằng FFmpeg với metadata BT.709. Các cue kỹ thuật không đi vào track phụ đề.

## Ghi chú
- Khóa `sounds` ở SC-4 và SC-5 không phải khóa của vidkit nên chưa bao giờ phát tiếng; đã bỏ khỏi `scenes/` ngày 2026-12-02 để hết cảnh báo, mix âm thanh không đổi. Ý định cũ, nếu muốn phát bằng khóa `sfx`, cần owner nghe lại: SC-4: ` "sounds": [ { "id": "SFX-02", "at": 0.5, "below_db": 6 }, { "id": "SFX-04", "at": 6.8, "below_db": 6 } ]`; SC-5: ` "sounds": [ { "id": "SFX-04", "at": 0.3, "below_db": 6 } ]`
