# VP-025 — video project `who-controlled-the-village`, language vi

Made by `video-new`. Check: `python3 -m vidkit video-check <this folder>`; build: `python3 -m vidkit video-make <this folder>` (from `tools/vidkit`). Guide: `tools/vidkit/docs/TUTORIAL.md`.

TODO: write `scenes.json` (or share the scenes of another project with `inputs.scenes`), make the voice and the subtitles, then build.

## Pilot CED-01

Bản phúc kiểm pilot 68 giây và kết quả đo ở [Results.md](../../Results.md#phúc-kiểm-pilot-ced-01-vp-025_vi-2026-11-29). Cấu hình 68 giây dùng `timing_68s.srt` để đặt mốc và WAV im lặng để dựng cùng nhạc thử. `video-build --quality sample` tạo tệp trung gian. Đầu ra giao dạng MKV H.264/AAC, ghép bằng FFmpeg với metadata BT.709. Các cue kỹ thuật không đi vào track phụ đề.
