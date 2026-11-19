# VP-011 — video project `gulf-of-tonkin-1964`, language en

Made by `video-new`. Check: `python3 -m vidkit video-check <this folder>`; build: `python3 -m vidkit video-make <this folder>` (from `tools/vidkit`). Guide: `tools/vidkit/docs/TUTORIAL.md`.

TODO: write `scenes.json` (or share the scenes of another project with `inputs.scenes`), make the voice and the subtitles, then build.

## Giọng AI
Sáu tệp giọng `SC-1.mp3` đến `SC-6.mp3` nằm ở [`voice/`](voice/README.md) (có bảng index: tệp gốc, giờ tạo, độ dài thật). Chưa ghép và chưa gắn vào `project.json` (`inputs.voice` vẫn là giọng giả).

## Âm thanh
SFX (25 tệp) và hai bản nhạc nền của Owner nằm ở [`sound/`](sound/README.md) (index: mã, take, giây, loop, mức, cảnh dùng). Chưa khai vào `scenes.json`.

**Bản thử (chất lượng mẫu):** `video-make` ghi `build-manifest.json` cạnh dự án; manifest của bản thử **không** commit (guard `check_docs.py` coi manifest là bản dựng cuối và đòi `Publish-Pack.md` đã điền). Commit manifest cùng `Publish-Pack.md` khi dựng bản cuối.
