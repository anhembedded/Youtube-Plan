# D-188 — `vidkit`: mỗi beat một thư mục có ảnh xem trước, và đệm khung theo beat để lần dựng sau chỉ vẽ lại beat đã đổi

**Scope:** [EPIC-033](../../Tasks/epics/EPIC-033_vidkit-per-beat-build/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** Owner, trong chat ngày 2026-11-29: *"Bạn tao epic luôn đi, ko cần propossal"* (lập epic luôn, không cần proposal; [SRC-526](../README.md#7-source-register)), sau khi đưa cấu trúc thư mục theo beat và yêu cầu *"build những beat nào cần thay đổi thôi, khi nào full mới gộp các beat"*. Thiết kế dưới đây do trợ lý viết trong phạm vi đó.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🟢 Owner decision | decided by the owner; quoted, then translated |
| 🤖 Assistant decision | inside approved scope, decided and recorded by the assistant, reported to the owner |
| ⚠️ Estimate | an estimate, not a measurement |

## 1. Context
- 🟢 Owner muốn: (1) mỗi beat một tệp JSON trong thư mục riêng kèm `preview.png`; (2) chỉ dựng lại beat đã đổi; (3) khi dựng đủ thì mới ghép các beat lại.
- ✅ Fact (`main` `bf8938bc`, 2026-11-29): `include` đã có (`VK-99`, EPIC-029F), nhưng `video-scenes-split` ghi phẳng `scenes/<tên>.json`. `video-scene` dựng riêng từng cảnh ra clip để xem, còn `video-build` vẽ lại mọi khung. `motion_cache` chỉ đệm chuỗi Remotion.
- ✅ Fact (mã): `scene/impl/sequential_scene.py`: cảnh `k` chiếm `slots[k]` (khung nguyên); chuyển cảnh `joins[k-1]` phủ `joins[k-1].frames` khung đầu của `slots[k]` và trộn cảnh `k-1` với cảnh `k`. Vậy **khung thuần của cảnh `k`** là `[slots[k].start + joins[k-1].frames, slots[k].start + slots[k].frames)`; khung chỉ phụ thuộc cảnh `k` (khung là hàm thuần của `t`, `VK-01`). `render/impl/frame_scene_renderer.py` đưa byte RGB từng khung vào `Encoder.encode`.
- ✅ Fact (EPIC-028F, `VP-022_en`, preview 480p, đệm chuyển động ấm): cả lần dựng 49,4 s, trong đó vẽ khung và mã hóa 29,3 s. Bản final 1080p khi đệm ấm **chưa đo**; vẽ khung 1080p tốn hơn 480p khoảng (1080 × 1920) / (480 × 854) ≈ 5 lần điểm ảnh (⚠️ ước lượng tỉ lệ, không phải số đo).
- Nối các tệp `.mp4` của từng beat là sai: làm gãy chuyển cảnh FX-11..13, camera `through`, nhạc chạy qua nhiều cảnh và mức LUFS chung.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ như cũ | Không đổi | Sửa một beat vẫn dựng lại cả video |
| B. Dựng mỗi beat ra MP4 rồi nối | Đơn giản | Hỏng chuyển cảnh, nhạc, LUFS (§1) |
| **C. Đệm khung thuần của từng beat ở dạng không suy hao; mỗi lần dựng: beat có khóa trùng thì đọc lại khung từ đệm, beat đổi và mọi vùng chuyển cảnh thì vẽ mới; âm thanh vẫn trộn một lần, mã hóa một lần cho cả video** | Kết quả đúng từng byte như dựng lại hết; chuyển cảnh và âm thanh không đổi | Tốn đĩa; khóa phải đủ để không dùng đệm cũ (§3.3) |

## 3. Decision
🤖 Chọn **C**, làm theo hai phần: phần 1 (thư mục theo beat, không cần đo) và phần 2 (đệm khung, **chỉ làm khi số đo ở §3.6 đạt**).

### 3.1 Thư mục theo beat (`VK-102`)
```text
produce/VP-nnn_<ngôn ngữ>/          # giữ như cũ: một dự án mỗi ngôn ngữ/bản (D-080)
├── project.json
├── scenes.json                     # khóa chung (pictures, clips, motions, phrases...) + danh sách include
├── scenes/
│   ├── SC-1/
│   │   ├── scene.json              # một cảnh, trong Git
│   │   └── preview.png             # sinh ra, Git bỏ qua
│   └── ...
└── build/                          # như cũ, Git bỏ qua (thêm build/frame_cache/)
```
- Tên thư mục là tên cảnh của kịch bản (`SC-1`, ...), không đặt `S001` (bộ khớp lời và kịch bản dùng `SC-n`).
- `video-scenes-split` nhận `--layout flat|folders` (mặc định `flat`, giữ hành vi cũ); `folders` ghi `scenes/<tên>/scene.json`.
- `video-storyboard` nhận `--only SC-n [SC-m ...]` (chỉ những cảnh đó) và `--previews`: ghi khung ở giữa khoảng khung thuần của mỗi cảnh (giữa slot nếu khoảng thuần rỗng) ra `scenes/<tên>/preview.png` cạnh `scene.json` (chỉ khi thư mục cảnh đó có; dự án tách phẳng hay chưa tách thì báo lỗi có `fix`).
- `.gitignore` của repo thêm `Docs/Niches/*/Videos/*/produce/*/scenes/*/preview.png`.
- Thư mục tài liệu cấp video (05 đến 10, `long/en/`...) **không đổi** trong epic này: đó là quy trình 8 tầng, đổi nó cần quyết định riêng.

### 3.2 Đệm đoạn khung (`VK-103`)
- Mô hình `render.Segment(name: str, first: int, count: int, key: str | None)` (frozen dataclass, `render/models/segment.py`): một khoảng khung liên tiếp; `key` là `None` khi không đệm được. Nằm ở `render` để `render` không phải nhập `project` (test hướng phụ thuộc: `render` chỉ nhập `core`, `scene`).
- Cổng `render.SegmentCache` (`render/contracts/segment_cache.py`): `get(key) -> Path | None`; `put(key, frames: Iterator[bytes], composition, count) -> Iterator[bytes]` (trả lại từng khung trong khi ghi; chỉ đổi tên tệp `.part` thành tệp thật khi đã ghi đủ `count` khung; khi generator bị đóng sớm (`GeneratorExit`) hay lỗi thì dừng ffmpeg và xóa `.part`); `read(path, composition, count) -> list[bytes] | None` (`None` khi đọc ra số khung khác `count`: coi như trượt đệm); `prune(max_bytes, pinned) -> int`.
- Cài đặt `media.LosslessSegmentCache(folder)` (`media/impl/lossless_segment_cache.py`): mỗi đoạn là `<folder>/<key>.nut` (không dùng `.mkv` để không lẫn với tệp giao MKV của D-186). Ghi: `ffmpeg -f rawvideo -pix_fmt rgb24 -s WxH -r FPS -i - -c:v libx264rgb -qp 0 -preset veryfast -f nut <key>.nut.part`. Đọc: `ffmpeg -i <key>.nut -fps_mode passthrough -f rawvideo -pix_fmt rgb24 -`, đếm khung, khác `count` thì trả `None`. `qp 0` của `libx264rgb` không suy hao nên byte đọc lại bằng byte đã vẽ (test bắt buộc). `read` đọc cả đoạn vào bộ nhớ chỉ khi đoạn ngắn; cài đặt được phép trả một iterator đã kiểm số khung bằng cách đọc trước một lượt (chọn cách đọc hai lượt nếu đoạn lớn hơn 1 GiB thô).
- Thư mục: `build/frame_cache/<quality>/` (mỗi `RenderProfile.quality` một thư mục con, để bản preview không đẩy đoạn final ra). Trần mỗi thư mục 20 GiB (`--frame-cache-gb`). Chỉ dọn sau lần dựng có `profile.delivers` (như `motion_cache`, VK-95), ghim mọi đoạn của lần đó.

### 3.3 Khóa
`project/impl/beat_keys.py`: `beat_segments(built, project, pack, profile, sampler_name, blender_name) -> tuple[Segment, ...]` trả, theo thứ tự khung: với mỗi cảnh `k`, một `Segment` cho vùng chuyển cảnh trước nó (nếu `joins[k-1].frames > 0`, tên `"<cảnh trước>><cảnh k>"`) và một `Segment` cho khung thuần của nó (tên là tên cảnh). Tổng `count` bằng số khung của video.

Khóa của khung thuần cảnh `k` là SHA-256 (32 ký tự hex đầu) của JSON (`sort_keys=True`, `ensure_ascii=False`) gồm:
1. `scene`: JSON cảnh `k` sau `scene_file_guard.localize` (lấy từ `BuiltVideo.scene_specs`, §3.4);
2. `shared`: các khóa cấp tệp của `scenes.json` trừ `scenes` và trừ các khóa chỉ về âm thanh (`sound_levels`, `voice_mean_db`, `music_below_db`, `loudness`);
3. `project`: `project.json` bỏ trường đường dẫn đầu ra (`output`), vì cấu hình giao như D-186 có thể đổi hình (phụ đề in lên hình);
4. `files`: băm nội dung 12 ký tự của: các tệp ảnh và clip cảnh dùng (theo `pictures`, `clips`); mọi chuỗi trong JSON của cảnh trỏ tới một tệp có thật trong thư mục ảnh, thư mục dự án hay `tools/vidkit/cache/` (ví dụ tệp `.geojson`); và tên các thư mục đệm chuyển động mà `layer.footage_clips()` của cảnh trả về (tên đó đã là khóa nội dung);
5. `timing` (tương đối, không có vị trí tuyệt đối): `slots[k].frames`, `joins[k-1].frames`, `joins[k].frames`, số khung của composition riêng của cảnh, `span.start` và `span.end` (số thực) của cảnh, lời của cảnh trong kịch bản, `tail`, và các cue phụ đề chồng lên `[span.start, span.end)` với mốc đã trừ `span.start` (đúng cách `project_scene_builder.py` làm khi dựng cảnh). Nhờ không có vị trí tuyệt đối, sửa độ dài một beat không làm mất đệm của các beat sau;
6. `render`: khổ, fps, `RenderProfile` (quality, scale), tên bộ lấy mẫu và tên bộ trộn (`make_blender`), backend GL;
7. `pack`: băm `pack.json` của ngách và các tệp phông gói khai;
8. `code`: băm mọi tệp `.py` dưới `tools/vidkit/vidkit/` (sắp theo đường dẫn), phiên bản Python, Pillow, numpy, opencv (nếu có) và dòng đầu `ffmpeg -version`.

Khóa của vùng chuyển cảnh giữa `k-1` và `k`: SHA-256 của `(khóa thuần k-1, khóa thuần k, joins[k-1].frames, JSON của mục join)`; một trong hai khóa là `None` thì `None`. Thiếu dữ liệu nào thì khóa là `None` (không đệm).

### 3.4 Dựng có đệm
- `BuiltVideo` có thêm `scene_specs: tuple[tuple[str, dict], ...] = ()` (tên cảnh, JSON đã `localize`), do `ProjectVideoBuilder.build` điền.
- `FrameSceneRenderer` và `ParallelSceneRenderer` có thêm `raw_plan(scene, ctx, ranges: Sequence[tuple[int, int]]) -> Iterator[bytes]`: vẽ **chỉ** các khoảng đã nêu, theo thứ tự, trong **một** nhóm tiến trình và một lần chia sẻ ảnh cho cả lần dựng (không mở nhóm mới mỗi khoảng).
- `render.CachedSegmentRenderer(inner, cache, segments, reporter)` (cài `FrameSceneRenderer`): kiểm trước mọi đoạn có trong đệm bằng `read` (đúng số khung); gom mọi khoảng phải vẽ (trượt đệm hay khóa `None`) vào **một** lần `inner.raw_plan`; rồi trả khung theo đúng thứ tự: khoảng có đệm lấy từ `read`, khoảng phải vẽ lấy từ `raw_plan` và nếu có khóa thì cho qua `put`. In mỗi đoạn `cached` hay `rendered`.
- `video-build`: dựng `CachedSegmentRenderer` **sau** `compose_video` (lúc đã có `built`); áp dụng khi dựng cả video ở mọi `--quality`, trừ khi `--no-frame-cache`; `--audio-only` và `--lint-only` không đụng đệm; `video-scene` không dùng. Manifest thêm khóa `frame_cache: {"cached": n, "rendered": m}` (giản đồ 1, chỉ thêm khóa). `--verify-frame-cache`: dựng không đệm, so từng khung với đoạn trong đệm, in đoạn và khung khác đầu tiên, thoát 1 nếu có khác.

### 3.5 Không thay đổi
Không có đệm (lần đầu hay `--no-frame-cache`) thì video ra như hiện nay. Có đệm thì **byte RGB đưa vào `Encoder.encode`** giống hệt khi không đệm (test bằng bộ mã hóa giả ghi lại byte; không so tệp video, vì bộ mã hóa phần cứng có thể ra byte khác).

### 3.6 Điều kiện để làm phần 2
Phần 2 chỉ làm khi task đo (EPIC-033A) cho thấy, trên `VP-022_en --quality final` với đệm chuyển động đã ấm: **thời gian vẽ khung ≥ 60 s**; **ước lượng tiết kiệm khi sửa một beat ≥ 50 % pha vẽ khung và mã hóa**; **đệm cả video ≤ 25 GiB**; ffmpeg có `libx264rgb` và đọc lại đúng byte, đúng số khung. Không đạt thì dừng sau phần 1, ghi số đo và báo owner.

### 3.7 Danh sách ngoại lệ `VK-49`
Lớp dữ liệu mới: `render.Segment`. 🟢 Owner đã duyệt ngày 2026-11-29: *"Duyệt Q-043"* ([SRC-527](../README.md#7-source-register)). Thêm trường vào `SplitOptions`, `StoryboardOptions`, `BuildOptions`, `BuiltVideo` không cần mục mới.

## 3a. Phạm vi và hoàn tác
Mọi tính năng là tùy chọn hoặc tắt được (`--no-frame-cache`); xóa `build/frame_cache/` là về như cũ. Không thêm gói (ffmpeg đã có `libx264rgb` trong bản dựng thường của ffmpeg; task A kiểm).

## 4. Consequences
- `SPEC.md` thêm `VK-102`, `VK-103` khi task triển khai có test (hàng ở khối dưới). `CONTRACTS.md`, `USAGE.md`, `modules/render.md`, `modules/media.md`, `modules/project.md`, hướng dẫn `use-vidkit` đổi trong task.
- Đĩa: đệm khung có thể tới hàng chục GiB một video (⚠️ ước lượng; task A đo).

Hàng SPEC (task triển khai thêm vào `tools/vidkit/docs/SPEC.md` cùng commit với test của nó):
```text
| VK-102 | Mỗi beat một thư mục `scenes/<tên cảnh>/scene.json` (`video-scenes-split --layout folders`), ảnh `preview.png` sinh cạnh nó (`video-storyboard --previews`, Git bỏ qua); `video-storyboard --only` dựng riêng các cảnh đã nêu | D-188 | Test: tách theo thư mục cho cùng `SceneFileSpec`; ảnh xem trước nằm đúng thư mục; `--only` chỉ vẽ cảnh đã nêu | M4 · B |
| VK-103 | `video-build` đệm khung thuần của từng beat ở dạng không suy hao theo khóa nội dung; lần dựng sau chỉ vẽ lại beat có khóa đổi và mọi vùng chuyển cảnh; khung trước mã hóa giống hệt khi không đệm; `--no-frame-cache`, `--frame-cache-gb`, `--verify-frame-cache` | D-188 | Test: đoạn đọc lại đúng byte và đúng số khung; đổi một cảnh chỉ vẽ lại cảnh đó và hai vùng chuyển cảnh kề; byte đưa vào bộ mã hóa có đệm và không đệm giống hệt | M4 · B |
```

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-043 | Thêm `render.Segment` (lớp dữ liệu đông cứng) vào danh sách ngoại lệ `VK-49`? | `EPIC-033D` | 2026-11-29 |

## 6. Review log (rà thiết kế)
- **2026-11-29, vòng 1** (phiên có ngữ cảnh riêng, cùng loại model): FAIL. Chặn: `render` sẽ nhập `project` (`BeatSegment`); mỗi khoảng mở một nhóm tiến trình; đọc MKV có thể thêm hay bớt khung; khóa thiếu `project.json`, bộ trộn, phiên bản thư viện, dữ liệu bản đồ, mốc thời gian thực. Cần sửa: vị trí tuyệt đối trong khóa; dọn đệm ở mọi chất lượng; thiếu JSON cảnh trong `BuiltVideo`; so byte trên tệp video; dọn khi `put` bị hủy; đuôi `.mkv` lẫn với D-186. Nhỏ: khóa âm thanh trong `shared`; đường `--audio-only`, manifest, mã thoát của lệnh kiểm; khung xem trước. Đã sửa tất cả ở §3.1 đến §3.7. Đã xác nhận đúng: `built.scene` là `SequentialScene` trần, không lớp chung nào vẽ đè; khoảng khung thuần không lệch một; `Encoder` chỉ nhận byte RGB. Chưa rà lại.
