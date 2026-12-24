# vidkit — Hợp đồng chung

**Trạng thái:** v0.3, đã sửa theo hai lượt rà soát độc lập (§12); hết hai vòng nên không có lượt ba. **Task:** EPIC-009A. **Kiến trúc:** [SAD](SAD.md). **Đặc tả:** [SPEC](SPEC.md). **Skeleton đã chạy:** [SKELETON](SKELETON.md). **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md).

> **Cập nhật 2026-11-12 (cross-review EPIC-009L):** mọi hợp đồng "đích" của tài liệu này đã có mã (EPIC-009N đến V) và các chỗ ghi "đích" hay "chưa có mã" đã đổi thành "đã cài". Khác với bản viết đầu: `Cue` nằm ở `audio` (không ở `core`); `SceneError`, `RenderError`, `AudioError` đều là con của `VidkitError` (cây lỗi §4 có thêm ba lớp này, `niche` và `project` dùng `VidkitError` trực tiếp); `Layer.bounds` nhận `(t, ctx, size)`; kiểu chung thêm `SoundCue` và `Loudness` (`core/models/sound.py`). **Chỉ mục cổng đầy đủ** (khoảng 50 cổng) không chép ở đây: mỗi mô-đun liệt kê cổng của mình ở mục 3 của `modules/<mô-đun>.md`, và test `test_dependencies.py` giữ chiều phụ thuộc.


## At a glance
- **Việc của tài liệu:** chốt những điều mà mọi mô-đun dùng chung, một lần, để mười thiết kế mô-đun (EPIC-009B đến K) không tự định nghĩa lệch nhau: quy ước, mô hình thời gian, kiểu dùng chung, `Ctx`, cây lỗi, hợp đồng của từng cổng, sổ đăng ký, giản đồ có số phiên bản, quy tắc đổi hợp đồng.
- **Không làm:** thiết kế bên trong từng mô-đun (việc của B đến K), hiệu ứng, âm thanh, quy trình dựng.
- **Nguồn:** mã skeleton đã chạy trên Linux và Windows (EPIC-009Y, EPIC-009Z). Mục nào là **hợp đồng đích** (mã chưa có, task nào cài đặt) được ghi rõ.
- **Truy vết:** phục vụ R-14 (video không thành trình chiếu ảnh tĩnh: VK-15 chống ảnh đứng yên, VK-16 dòng nguồn), R-19 (người dựng thuê ngoài: VK-20 sổ tài nguyên, VK-35 xuất dòng thời gian) và ràng buộc C1 (remake, ghi nguồn: VK-16) qua D-067; D-074 ghi các thay đổi hợp đồng của tài liệu này; kiến trúc theo D-068, quy tắc mã D-069, nhịp rà soát D-070, skeleton D-071, lớp trừu tượng và bố cục D-072, ống khung và đo tệp D-073; yêu cầu VK-01, 03, 04, 05, 14, 31, 42, 43, 44, 47, 49, 50, 51.
- **Giới hạn:** mã skeleton chưa theo các mục ghi "hợp đồng đích"; mô hình thời gian và hợp đồng đích chưa có test (ghi ở §8); chưa kiểm trên phiên bản Python dưới 3.12.
- **Xong khi:** các mục đủ, mỗi ca kiểm có tên (đã có hay sẽ thêm ở task nào), và qua rà soát độc lập.
- **Chờ:** owner xem cùng bộ thiết kế ở EPIC-009L (kể cả D-074).
- **Tiếp theo:** EPIC-009B (thiết kế `core`).

## 1. Quy ước chung
Mọi mô-đun theo các quy ước này; mô-đun nào cần khác phải sửa tài liệu này trước.

| Chủ đề | Quy ước | Có trong mã ở |
| :--- | :--- | :--- |
| Hệ tọa độ | Gốc ở góc trên trái; x sang phải, y hướng xuống; đơn vị điểm ảnh số thực; điểm ảnh `i` phủ khoảng `[i, i+1)`, tâm ở `i + 0,5` | `core/impl/affine.py` (`warp`) |
| Khung hình | `Frame` là ảnh RGBA của Pillow, alpha **thẳng** (không nhân trước) ở mọi ranh giới giữa các mô-đun; khung hoàn chỉnh luôn đục (alpha 255); lớp (`layer`) đưa vào `Canvas` là ảnh cùng cỡ với khung hoặc một `ImagePatch` đặt ở vị trí nguyên (EPIC-016E) | `core/models/types.py`, `core/models/patch.py`, `core/impl/pillow_canvas.py` |
| Giao cho bộ mã hóa | `render` làm phẳng khung thành RGB và đưa **RGB24, `rộng × cao × 3` byte mỗi khung**, theo thứ tự khung; bộ mã hóa đổi sang yuv420p, ma trận BT.709, dải tv, H.264; yuv420p cần cạnh chẵn (ghi chú kỹ thuật của x264, kiểm lại ở EPIC-009E) | `render/impl/frame_scene_renderer.py`, `media/impl/ffmpeg_encoder.py` |
| Màu | `Colour` là bộ ba số nguyên 0 đến 255 (R, G, B); độ trong suốt đi riêng: `alpha` 0 đến 255 hoặc `opacity` 0,0 đến 1,0 | `core/models/types.py` |
| Đơn vị âm thanh | dB cho độ lệch, LUFS cho âm lượng tích hợp, dBTP cho đỉnh thật; giá trị mục tiêu của kênh chốt ở thiết kế `audio` (VK-23) | đã có mã: `SoundCue`, `Loudness` ở `core`, các cổng giọng ở `audio` (EPIC-009S) |
| Đường dẫn | `pathlib.Path`; tên tệp ghi trong tệp lưu dùng dấu `/` (VK-34); bên đọc chấp nhận cả `\` | `project` (manifest chỉ ghi tên tệp) |
| Chuỗi | UTF-8; tên và docstring trong mã bằng tiếng Anh (quy tắc mã §5) | toàn bộ |
| Tất định | Cùng đầu vào cho cùng khung trên cùng một máy, theo thứ tự gọi bất kỳ (VK-01); số ngẫu nhiên và thời gian được tiêm vào | `scene/impl/layered_scene.py` |

### 1.1. Mô hình thời gian
Quyết định ở đây, mô-đun không được đổi riêng (VK-01, VK-03, VK-10).
1. **Hai hệ thời gian, đơn vị giây số thực.** *Thời gian video* `T` tính từ đầu video: mốc phụ đề, âm thanh. *Thời gian cảnh* `t` tính từ đầu cảnh: `Scene.frame(t)`, `Layer.span`, `Composition.time_of`. Tham số nào là loại nào phải ghi rõ trong tên (`video_time`, `scene_time`) hoặc docstring; `Motion.scale_at` nhận giây từ đầu lớp.
2. **Mỗi cảnh có `Composition` riêng; khung `i` của cảnh ứng với `t = i / fps`**, tính bằng `Composition.time_of(i)`.
3. **Số khung** `frames = round(seconds * fps)` theo `round` của Python (về số chẵn khi đúng một nửa: `round(2,5) = 2`, `round(0,5) = 0`); phải từ 1 trở lên (`Composition` từ chối).
4. **Độ lệch giữa cảnh và video là số khung nguyên.** Cảnh bắt đầu ở khung toàn video `k` (số nguyên); `Sequence` biểu diễn độ lệch bằng số khung, không bằng số giây thực. Chuyển từ khung toàn video sang khung cảnh bằng phép trừ số nguyên (`i_cảnh = i_video - k`) rồi `time_of(i_cảnh)`; không trừ hai số giây thực.
5. **Mốc phụ đề lượng tử hóa một lần:** mốc `T` (số giây thực đọc từ thời gian của câu trong SRT do `audio` tạo) đổi sang khung toàn video bằng `round(T * fps)`, rồi sang khung cảnh theo điểm 4. Mốc còn là số thực trong `audio`; chỉ bên dựng cảnh (`niche` hay `scene`) lượng tử hóa.
6. **Ai làm tròn độ dài cảnh:** bên tạo `Composition` đưa vào `seconds` đã là bội của `1/fps` (`round(x * fps) / fps`, như nhánh SRT của `run` trong `render_lib.py`). `Composition` hiện không ép điều này; nó là quy ước, chưa có kiểm tra.
7. **Khoảng nửa mở:** một lớp hiện khi `start <= t < end`. Trong **một** cảnh, mọi `start` và `end` được tạo bằng `time_of(i)` (cùng biểu thức với `t` của khung) nên so sánh số thực khớp tuyệt đối, **không dùng dung sai**; qua ranh giới cảnh thì dùng số khung nguyên (điểm 4), không dùng so sánh số thực. Mã cũ `fade` dùng khoảng đóng `t0 <= t <= t1`; vì `ease(0)` bằng 0 ở cả hai đầu, giá trị không đổi giữa khoảng đóng và nửa mở.
8. **`fps` là số nguyên theo quy ước** (30 cho kênh); 29,97 và 23,976 không biểu diễn được và `Composition` không ép kiểu. `MediaFacts.fps` là số thực vì đo từ tệp, so với `Composition.fps` bằng dung sai 0,01 (`ProbeFactsChecker`).

## 2. Kiểu dùng chung
Kiểu giá trị bất biến (dataclass đóng băng) khai báo ở `core/models/` và xuất ra từ gói gốc `vidkit.core`; mô-đun khác nhập qua gói gốc. Một kiểu chỉ vào đây khi từ hai mô-đun trở lên dùng.

| Kiểu | Trường | Bất biến | Ai tạo, ai đọc | Yêu cầu |
| :--- | :--- | :--- | :--- | :--- |
| `Composition` | `width`, `height`, `fps`, `seconds` | Rộng, cao chẵn từ 2; `fps` từ 1; `seconds` > 0 và cho ít nhất 1 khung; vi phạm thì `VidkitError` có cách sửa | `project` tạo; `scene`, `fx`, `render`, `qa`, `media` đọc | VK-03 |
| `Picture` | `image` (RGBA), `backdrop` (`Colour`) | `backdrop` là màu nền của chính ảnh | `ImageSource` tạo; `fx`, `niche` đọc | VK-07 |
| `Theme` | `background`, `text`, `stroke`, `accent`, `title_y`, `source_y`, `safe_left`, `safe_right`, `reference_width`, `reference_height` | `title_y` và `source_y` tính trên khung tham chiếu `reference_width` × `reference_height` (mặc định 1080 × 1920, giá trị của hồ sơ, D-076) và `fx` co theo tỉ lệ khung thật trên khung tham chiếu; `safe_left`, `safe_right` tính trên khung rộng 1080, co theo `rộng/1080` (**đích**: chưa có mã nào đọc hai trường này, `NicheProfile.to_theme` chưa đặt chúng); `safe_left < safe_right` là quy ước mà skeleton chưa kiểm | `niche` đổi từ `NicheProfile`; `fx` và `scene` đọc | VK-08 |
| `MediaFacts` | `width`, `height`, `fps`, `duration` (độ dài luồng hình), `video_streams`, `audio_streams`, `container`, `subtitles` (`SubtitleStreamFacts`) | Đo từ tệp thật, không từ khai báo | `media` tạo; `qa` đọc | VK-03, VK-103 |
| `SubtitleTrack`, `SubtitleStreamFacts`, `DeliveryPlan` | tệp, ngôn ngữ, tên, default; codec, ngôn ngữ, default, forced; `speech`, `burned`, `track_default`, `language`, `title` | Giá trị bất biến (D-187) | `project` tạo; `media`, `qa` đọc | VK-103, VK-104 |
| `Ctx` | xem mục 3 | bất biến | `project` tạo; `scene`, `fx`, `render` đọc | VK-44 |

**Hợp đồng đích** (chốt ở đây, mã chưa theo; task nêu bên phải làm cho mã khớp):

| Kiểu | Quyết định | Task |
| :--- | :--- | :--- |
| `Span(start, end)` | Kiểu giá trị ở `core/models`, `start < end` (vi phạm là `VidkitError` có cách sửa, vì mốc có thể từ phụ đề), đơn vị giây; có `duration`, `contains(t)` nửa mở; `Layer.span` trả về `Span` | EPIC-009B, 009N, 016G |
| `Rect(x0, y0, x1, y1)` | Kiểu giá trị ở `core/models`, điểm ảnh số thực, `x1 >= x0`, `y1 >= y0`; có `intersects` chặt, `intersection`, `clip`; skeleton đã bỏ vì chưa dùng; `Layer.bounds(t, ctx, size)` trả `Rect` | EPIC-009B (thiết kế), 009N |
| `Cue(start, end, text)` | Kiểu giá trị ở `audio/models/cue.py` (không phải `core`): một câu có thời gian (giây, thời gian video), `start < end`; `audio` tạo từ SRT, `niche` đọc (`scene` không dùng `Cue`: nó nhận biên cảnh là số thực) (đóng một phần điều còn mở ở mục 11) | EPIC-009C (thiết kế: `modules/scene.md`), 009N |
| `Finding` | **Ở lại `qa`** (chỉ `qa` tạo, `project` đọc): `severity` ∈ {`error`, `warning`}, bước dựng dừng khi có `error`; `code` có tiền tố theo nguồn (`LINT-…`, `FACT-…`); `scene` là nhãn cảnh, `second` là thời gian cảnh; `file` cho lỗi về tệp | EPIC-009I |

## 3. Ngữ cảnh `Ctx`
`Ctx` gom những thứ mà một lớp vẽ cần, truyền rõ vào từng khung thay cho trạng thái toàn cục (VK-44).

| Trường | Kiểu | Nguồn | Ai đọc |
| :--- | :--- | :--- | :--- |
| `theme` | `Theme` | `niche.NicheProfile.to_theme()` | `fx`, `scene` |
| `fonts` | `FontSource` / `RoleFontSource` | `assets.FileFontSource` | `fx` |
| `reporter` | `Reporter` | `project.ConsoleReporter` | `render`; `project` giữ bản của riêng nó |
| `text` | `TextRenderer` | `core.PillowTextRenderer` | `fx` |
| `canvas_factory` | `CanvasFactory \| None` | `core.PillowCanvasFactory` | `scene` (EPIC-016G) |

Quy tắc:
1. `Ctx` nằm ở `core` và chỉ chứa kiểu và lớp trừu tượng khai báo ở `core`, để `core` tự dựng được. Cổng của mô-đun khác (`Encoder`, `ImageSource`, `MediaProbe`) đi qua hàm khởi tạo của bên dùng, không qua `Ctx`.
2. Chỉ `project` tạo `Ctx`; sau khi tạo không đổi. Trong ví dụ và test được để trường là `None` khi lớp đang thử không dùng nó.
3. **Khác bản nháp đầu của SAD §5 có chủ ý:** không có bộ thu lỗi lint (lint là tĩnh, đọc siêu dữ liệu của lớp, không cần bộ thu trong lúc vẽ) và không có bộ nhớ ảnh (cài đặt `ImageSource` tự giữ bộ nhớ đệm nếu cần). SAD §5 đã sửa cho khớp.
4. Thêm một trường là sửa hợp đồng: sửa bảng này, thêm ca kiểm và ghi lý do; chỉ thêm khi từ hai mô-đun cần cùng thứ đó.
5. Lớp (`Layer.draw`) chỉ đọc `ctx`; không ghi vào trạng thái dùng chung giữa các khung (VK-01).
6. **Dựng song song (AD-5):** mỗi tiến trình dựng nhận dữ liệu mô tả đầu vào và tự dựng `Ctx`, `Scene`, `Layer` qua `project`; các đối tượng này **không cần pickle được**. Phông chữ tải theo lần gọi `FontSource.load` (cài đặt có thể giữ bộ nhớ đệm trong thể hiện của nó).

## 4. Cây lỗi
Mọi lỗi người dùng có thể gặp là lớp con của `VidkitError` (`core/models/errors.py`) và nêu **tệp, cảnh, giây và cách sửa** khi có dữ liệu (VK-42). `str(e)` có dạng `thông điệp (file: …, scene: …, second: 1.50) - fix: …`.

```text
VidkitError                    core    gốc; message, file, scene, second, fix
├── AssetError                 assets  tệp cần thiết thiếu hoặc không dùng được
│   ├── FontNotFound           assets  không thấy font; `fix` liệt kê mọi nơi đã tìm
│   └── ImageTooLarge          assets  ảnh quá 50 MiB (D-028)
├── MediaError                 media   ffmpeg hoặc ffprobe lỗi
│   └── ToolNotFound           media   không thấy công cụ trên PATH
└── QaError                    qa      gốc lỗi của qa
    ├── LintFailed             qa      lint có lỗi, dừng trước khi dựng
    └── CheckFailed            qa      tệp dựng ra không khớp khung
ComicError                     comic   lỗi đầu vào/mặt nạ/bundle của comic (hợp đồng đích EPIC-040C)
```

Quy tắc:
1. **Gốc theo mô-đun:** mô-đun có từ hai lỗi riêng thì có một gốc `<Mô-đun>Error` (hiện `AssetError`, `MediaError`, `QaError`); mô-đun khác bắt theo gốc đó. Mô-đun chỉ có một lỗi dùng thẳng `VidkitError` hoặc một lớp con trực tiếp. Các mô-đun `scene`, `render`, `audio`, `niche`, `project` hiện chưa có lỗi riêng; thiết kế của từng mô-đun liệt kê lỗi của nó vào bảng này. Kiểm tra đầu vào của `core` (`Composition`) và quy tắc kênh trong `fx` (`MicroPush` ngoài trần CH-15) ném thẳng `VidkitError` có cách sửa.
2. **`ValueError` chỉ cho lỗi dùng sai ở mức lập trình**, với danh sách đầy đủ hiện nay: `Affine.inverse` khi ma trận suy biến; `PillowCanvas.composite` khi lớp khác cỡ canvas; sau khi `core` cài đặt thêm: `Rect` đảo thứ tự, `CameraBox.height`, `Crop.width`, `TextStyle.alpha`, `stroke_width`, `TextShadow.blur` và `spread` ngoài miền, kích thước không dương ở `CropPlanner`, tham số easing sai, `Interpolator` khác kiểu hay độ dài (`Span` rỗng là `VidkitError`, vì dữ liệu có thể từ mốc phụ đề). Lỗi mà người dùng có thể gặp không bao giờ là `ValueError`.
3. **Lỗi từ thư viện ngoài được bọc thành lỗi của mô-đun ở chỗ gọi, kèm tên tệp.** Đây là **mục tiêu**; mã skeleton còn các chỗ lọt, mỗi chỗ do task của mô-đun đó sửa: `FileFontSource.load` để `OSError` của `ImageFont.truetype` lọt (EPIC-009F); `FfprobeProbe.facts` chưa bọc lỗi JSON và `KeyError` ở `data["streams"]` (EPIC-009E), và các `ToolNotFound` của nó chưa nêu tệp; `subprocess` có thể ném `OSError` (EPIC-009E); `JsonManifestWriter`, `WaveTrackWriter` và `mkdir` có thể ném `OSError` (EPIC-009K, 009G).
4. **Chỉ `project` biến lỗi thành đầu ra:** bắt `VidkitError`, in một dòng `ERROR: …` ra stderr, trả mã thoát 1. Lỗi không phải `VidkitError` là lỗi chương trình và để lộ traceback.
5. **Phát hiện không phải lỗi:** một `Finding` (kết quả lint hoặc kiểm tệp) là dữ liệu; lỗi chỉ phát sinh khi `project` quyết dừng (`LintFailed`, `CheckFailed`).
6. **Cảnh báo không gây dừng:** `Reporter.warn` dành cho `project` và các bước (`render`, kiểm) báo điều bất thường ở mức bước. **Một lớp không gọi `Reporter.warn` trong `draw`** (sẽ lặp theo từng khung và làm khung không thuần). Điều có thể biết mà không dựng khung (chữ rộng hơn khung, chữ chồng dòng nguồn) là `Finding` do một `LintRule` ở `qa` tạo, đọc siêu dữ liệu của lớp (`bounds(t, ctx)`, được đo chữ qua `ctx` nhưng không dựng khung); `fx` chỉ cung cấp siêu dữ liệu, không tạo `Finding`.

## 5. Cổng, lớp trừu tượng và sổ đăng ký

### 5.1. Quy ước
1. **Cổng là lớp trừu tượng** (`abc.ABC` với `@abstractmethod`), không dùng `typing.Protocol` (D-072). Đặt tên theo vai trò (`Encoder`, `MediaProbe`), không tiền tố `I`, không hậu tố `Base` hay `Abstract`.
2. **Khai báo ở `contracts/` của mô-đun cần nó** (quy tắc mã §2.1); cổng nhiều mô-đun dùng thì khai báo ở `core` và nói rõ trong thiết kế.
3. **Bộ cài đặt nhập mô-đun khai báo cổng** (`assets` nhập `niche`; `media` nhập `render` và `qa`); mô-đun khai báo không bao giờ nhập bộ cài đặt (SAD §4).
4. **Mỗi cổng nhỏ**, chỉ có điều bên dùng gọi (chữ I của SOLID); một cổng có quá khoảng bảy phương thức (con số ví dụ, thiết kế mô-đun được quyết khác kèm lý do) thì cân nhắc tách.
5. **Mỗi lớp trừu tượng có docstring với ví dụ `>>>`** (VK-40).
6. **Bộ test hợp đồng (VK-47, một phần):** cổng có từ hai cài đặt trở lên (kể cả giả) có một lớp trộn `<Cổng>Contract` đặt ở `tests/module/<mô-đun khai báo>/`, mỗi cài đặt thừa kế nó. Hiện có `LayerContract` cho ba lớp thật (chưa cho `FakeLayer`); các cổng còn lại ghi ở mục 8. Với cổng có sổ đăng ký, test duyệt các thể hiện sổ đăng ký do `project` dựng (hàm `compose_registries`, thêm cùng `Registry`) để cài đặt mới được kiểm ngay khi đăng ký.

### 5.2. Chỉ mục cổng hiện có
| Cổng | Khai báo ở | Phương thức | Cài đặt (thật; giả) | Yêu cầu |
| :--- | :--- | :--- | :--- | :--- |
| `Transform` | `core` | `apply_point`, `inverse`, `warp`, `map_rect` (đã cài) | `Affine` | VK-04 |
| `Canvas` | `core` | `image`, `size`, `fill`, `composite` | `PillowCanvas` | VK-05 |
| `CanvasFactory` | `core` | `create` | `PillowCanvasFactory` | PRB-9, EPIC-016G |
| `TextRenderer` | `core` | `render` | `PillowTextRenderer` | VK-05 |
| `FontSource` / `RoleFontSource` | `core` | `load`, `load_role` | `assets.FileFontSource`; `FakeFontSource` | VK-18, VK-68 |
| `Reporter` | `core` | `info`, `warn` | `project.ConsoleReporter`; `RecordingReporter` | VK-42 |
| `Layer` | `scene` | `kind` (`LayerKind`), `span` (`Span`), `source`, `text`, `draw`, `active` | `fx.ImageLayer`, `TextLayer`, `SourceLineLayer`; `FakeLayer` | VK-01, VK-47 |
| `Scene` | `scene` | `name`, `composition`, `frame`, `placed_layers()` (chính), `layers` (dẫn xuất) | `LayeredScene`, `SequentialScene`, `SceneSlice` | VK-01, VK-10 |
| `Transition`, `Scheduler` (đã cài) | `scene` | `blend`; `schedule` | `Crossfade`, `DissolveLayer` dùng nó; `PerSceneRounding`, `CumulativeBoundary` | VK-11, VK-10 |
| `FrameBlender` (đã cài) | `core` | `blend` | `PillowFrameBlender` | VK-11 |
| `Motion` | `fx` | `scale_at` | `MicroPush` | VK-13 |
| `Encoder` | `render` | `encode` | `media.FfmpegEncoder`; `RecordingEncoder` | VK-03 |
| `SceneRenderer` | `render` | `frame`, `frames`, `render` | `FrameSceneRenderer`, `ParallelSceneRenderer` | VK-02, VK-32 |
| `Stopwatch` | `render` | `seconds` | `MonotonicStopwatch`; `FakeStopwatch` | VK-32 |
| `MediaProbe` | `qa` | `facts` | `media.FfprobeProbe`, `FfmpegInfoProbe`, `FallbackProbe`; `FixedProbe` | VK-51 |
| `LintRule`, `Linter`, `FactsChecker` | `qa` | `code`/`check`, `run`, `check` | `SourceLineRule`, `RuleLinter`, `ProbeFactsChecker` | VK-16, VK-28 |
| `ImageSource` | `niche` | `load`, `size` | `assets.ImageStore`; `FakeImageSource` | VK-07, VK-19, VK-164 |
| `PictureReference` | `core` | `size`, `resolve`, `with_backdrop` | `project.FilePicture` | VK-164, VK-168 |
| `UseCase` | `niche` | `build` | `SingleObjectUseCase` | VK-37 |
| `TrackWriter` | `audio` | `silence` | `WaveTrackWriter` | VK-21 |
| `Clock`, `ManifestWriter`, `ClipBuilder` | `project` | `now_iso`, `write`, `build` | `SystemClock`, `JsonManifestWriter`, `StandardClipBuilder`; `FixedClock` | VK-31 |
| `Registry` (đã cài) | `core` | `register`, `get`, `names` | `DictRegistry` | VK-14 |
| `Easing`, `Interpolator` (đã cài) | `core` | `value`; `blend` | `SmoothStep`, `LinearEasing`, `SpringEasing`; `LinearInterpolator` | VK-09 |
| `CropPlanner`, `CropPath`, `Camera`, `CameraFactory`, `ImageSampler` (đã cài) | `core` | `plan`, `whole_image`; `crop_at`; `crop_at`, `transform_at`; `build`; `sample` | `FocusCropPlanner`, `FixedPointCropPath`, `ImageCamera`, `PlannedCameraFactory`, `PaddedLanczosSampler` | VK-06, VK-07 |
| `PanelFrameLayout`, `LayerDecomposer`, `MasterFrameMotion`, `ComicSpeechRenderer`, `ComicFxEffect`, `CharacterBundleSource` (hợp đồng đích `EPIC-040C..E`) | `comic` | `panel_polygon`/`draw`; `decompose`; `comic_tag`/`draw`; `text`/`bounds`/`draw`; `comic_tag`/`draw`; `load`, `list_ids` | `PolygonPanelLayout`; `OpenCvLayerDecomposer`/`PillowLayerDecomposer`; `MasterFrameMotionLayer`; `VectorSpeechBubbleLayer`/`ExtractedBubbleOverlayLayer`/`ComicSfxTextLayer`; `ManpuOverlayLayer`/`SpeedLinesLayer`/`ImpactFrameLayer`/`ColorShiftLayer`/`DeadpanHoldLayer`; `assets.FileCharacterBundleSource`, `InMemoryCharacterBundleSource` | VK-156..161 |

### 5.3. Hợp đồng từng cổng
Tiền điều kiện là điều bên gọi bảo đảm; hậu điều kiện là điều bên cài đặt bảo đảm. Đơn vị: điểm ảnh, giây, trừ khi nói khác. **Lỗi ở mức cổng** là một lớp con của `VidkitError` nêu tệp (mô-đun khai báo cổng không nhập được lỗi của bộ cài đặt); lớp lỗi cụ thể của từng bộ cài đặt ghi ở bảng sau và bộ test hợp đồng chỉ kiểm "lớp con của `VidkitError` có nêu tệp".

| Phương thức | Tiền điều kiện | Hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Transform.apply_point(x, y)` | số thực | trả điểm đã biến đổi, không làm tròn | — |
| `Transform.inverse()` | — | trả phép biến đổi ngược | `ValueError` khi suy biến |
| `Transform.map_rect(rect)` (đã cài) | — | trả hình bao của bốn góc đã biến đổi (`then` chỉ có ở `Affine`) | — |
| `Transform.warp(image, size)` | `image` RGBA | trả ảnh RGBA trong suốt cỡ `size`, alpha thẳng; lấy mẫu với alpha nhân trước và lọc khối khi thu nhỏ từ 2 lần | — |
| `Canvas.image`, `size` | — | ảnh RGBA đục (alpha 255), cỡ cố định | — |
| `Canvas.fill(colour)` | `colour` hợp lệ | phủ cả mặt một màu đục | — |
| `Canvas.paste(image, origin)` (đã cài) | `image` đục (ảnh Pillow hoặc `ImagePatch`), có thể nhỏ hơn canvas; `origin` là cặp số nguyên (nếu là `ImagePatch` thì dùng vị trí của patch) | thay hẳn vùng tại `origin`, cắt phần ngoài canvas | — |
| `Canvas.composite(layer, opacity=1.0)` | `layer` RGBA cùng cỡ canvas hoặc một `ImagePatch`; `opacity` 0,0 đến 1,0 | canvas vẫn đục, ngoài chữ không đổi | `ValueError` khác cỡ |
| `TextRenderer.render(size, text, font, centre, fill, alpha, stroke, stroke_width)` (đã cài: nhận `TextStyle` và `TextShadow`; thêm `render_lines` vẽ nhiều dòng chung một bóng) | `alpha` 0 đến 255 | trả `ImagePatch` chỉ chứa phần có mực và lề bóng, không tạo lớp to bằng cả khung (EPIC-016E); chữ canh giữa tại `centre` | — |
| `Easing.value(u)` (đã cài) | — | `u` kẹp vào 0..1; `value(0) = 0`, `value(1) = 1` đúng và liên tục; giữa chừng có thể vượt 1 (lò xo) | — |
| `Interpolator.blend(a, b, t)` (đã cài) | `a`, `b` cùng kiểu (số thực hoặc bộ số cùng độ dài) | không kẹp `t`; `blend(a, b, 0) = a`, `blend(a, b, 1) = b` | `ValueError` khi khác kiểu |
| `CropPlanner.plan(box, image_size, frame_size)`, `whole_image(...)` (đã cài) | `box` theo ảnh thật; kích thước dương | `Crop` đã kẹp (kẹp riêng từng trục; tiêu điểm theo chiều cao khung); `whole_image` trả hộp ôm cả ảnh | `ValueError` |
| `CropPath.crop_at(t)` (đã cài) | `t` thời gian cảnh | giữ hộp đầu trước khóa đầu và hộp cuối sau khóa cuối; hai khóa cùng thời điểm thì lấy khóa sau | — |
| `ImageSampler.sample(picture, crop, frame_size)`, `sample_uncached(...)` (đã cài) | — | trả `ImagePatch` đục (`opaque=True`, RGB hoặc RGBA) cỡ `frame_size` tại vị trí `(0, 0)`; ảnh có alpha được trải lên màu nền; kết quả không phụ thuộc lịch sử gọi (EPIC-016E); `sample_uncached` bỏ qua ghi bộ đệm (EPIC-016I) | — |
| `Camera.crop_at(t)`, `transform_at(t)` (đã cài) | — | cùng `Camera` và `t` cho cùng kết quả cho mọi lớp dùng chung; `transform_at` ánh xạ ảnh thật lên khung con mà sampler vẽ | — |
| `CameraFactory.build(keys, image_size, frame_size)` (đã cài) | `keys` sắp xếp; `image_size` đúng cỡ ảnh | một `Camera` | `VidkitError` khi khóa rỗng hay không sắp xếp |
| `FontSource.load(size, bold)` | `size` điểm ảnh | cùng đối số cho cùng font | lớp con của `VidkitError` nêu tệp (`assets`: `FontNotFound` liệt kê mọi nơi đã tìm) |
| `Reporter.info(msg)`, `warn(msg)` | — | không trả gì, không ném lỗi | — |
| `MediaMeter.levels_between(path, start, end)`, `mean_between(path, start, end)` | `qa`: độ to (ebur128), đỉnh mẫu và nhịp của một đoạn âm thanh; mức trung bình (`volumedetect`, dB) của một đoạn, `None` khi đoạn im (cùng loại số `mean_db` mà bộ lập kế hoạch nhạc nền dùng); `FfmpegMeter` cài | `video-sound` (VK-110) |
| `RunEstimator.estimate(built, quality, encoder, workers, history)`; `RunHistory.latest(quality, encoder, size)`, `append(entry)` | `project`: ước lượng thời gian dựng từ lịch sử (không có thì `none`, D-195); sổ `run-times.jsonl` của dự án; JSON khóa `estimate` `{seconds, method, parts}` (D-191 §3.7, VK-112) | `video-build`, `video-make` |
| `EnvironmentProbe.rows(project=None)`, `motion_ready()`; `ToolRunner.run(command)` | `project`: các hàng `ENV-1`... của máy (Python, Pillow, `raqm`, ffmpeg, ffprobe, OpenCV, Node.js, Remotion, bộ mã hóa, phông của gói) với `PASS`/`FLAG`/`INFO`; thứ Remotion còn thiếu; chạy công cụ ngoài qua lớp được tiêm (`None` khi chưa cài) (D-191 §3.6, VK-111) | `video-doctor`, `CHECK-MOTION-DEPS` của `video-check` |
| `Reporter.record_finding(..., pointer=None)`, `record_row(...)`, `record_output(...)`, `record_error(...)`, `record_data(key, value)` | — | bản sao có cấu trúc cho `--json` (D-179); mặc định không giữ gì; `record_data` thêm một khóa vào khung và `JsonReporter` từ chối khóa của khung (`ValueError`); mỗi phát hiện JSON có `pointer` (`null` khi không có) (D-191 §3.2a) | — |
| `CanvasFactory.create(size, background)` (EPIC-016G) | `size` chẵn >= 2 | `Canvas` mới cỡ `size`, tô `background` nếu có | `ValueError` |
| `Layer.kind`, `span`, `source`, `text` | — | `kind` ∈ `LayerKind` (`IMAGE`, `TEXT`, `SOURCE_LINE`, `OVERLAY`, `TRANSITION`, `LEGACY`); `span` là `Span(start, end)` với `start < end`; `source` rỗng khi `kind` không phải `IMAGE` (với lớp ảnh, `source` rỗng là một phát hiện lint `LINT-SOURCE-LINE`, không phải vi phạm hợp đồng); `text` rỗng khi `kind` là `IMAGE` | — |
| `Layer.active(t)` | — | `span.contains(t)` (`span.start <= t < span.end`) | — |
| `Layer.draw(canvas, t, ctx)` | `canvas` đục, `t` trong `span` | vẽ xác định (cùng đầu vào cùng điểm ảnh), không đổi trạng thái dùng chung | — |
| `Scene.name`, `composition` | — | nhãn cảnh dùng trong lỗi; `Composition` của cảnh | — |
| `Scene.placed_layers()` (đã cài) | — | mọi lớp kèm độ lệch (khung nguyên) trong video; **cách duy nhất hỏi các lớp cùng vị trí thời gian** (`Scene.layers` suy ra từ đây, đúng với mọi cài đặt kể cả cảnh nối tiếp, EPIC-016G) | — |
| `Transition.blend(frame_a, frame_b, u)` (đã cài) | `u` trong 0..1 (bên gọi kẹp); hai khung đục cùng cỡ | `blend(a, b, 0) = a`, `blend(a, b, 1) = b`; khung đục cùng cỡ | `ValueError` khi khác cỡ |
| `Scheduler.schedule(boundaries, fps)` (đã cài) | `boundaries[0] = 0,0`, tăng chặt, giây thực | các `Slot` liền nhau, `frames >= 1` | `SceneError` |
| `Scene.frame(t, ctx)` | — | khung RGBA đục cỡ `composition`; kết quả không phụ thuộc thứ tự gọi | — |
| `Scene.layers` | — | từ dưới lên; lớp ảnh phủ cả khung phải đứng dưới cùng | — |
| `Motion.scale_at(t)` | `t` giây từ đầu lớp | hệ số phóng; 1,0 là cỡ vừa khung | — |
| `Encoder.encode(frames, composition, audio, out)` | `frames` sinh RGB24 `rộng × cao × 3` byte mỗi khung; `audio` là `Path` hoặc `None` | ghi `out` H.264, yuv420p, BT.709 dải tv; một luồng hình và, khi có `audio`, một luồng tiếng AAC (cắt theo cái ngắn hơn); không có `audio` thì không có luồng tiếng | lớp con của `VidkitError`; khi lỗi không để tệp dở (xóa khi nguồn khung lỗi hoặc ffmpeg trả mã khác 0; trường hợp ffmpeg không tạo tệp thì không có gì để xóa, và test chỉ kiểm kết quả "không còn tệp"); lỗi của nguồn khung được ném lại nguyên |
| `SceneRenderer.frame(scene, i, ctx)` | `0 <= i < composition.frames` | bằng `scene.frame(time_of(i))` | — |
| `SceneRenderer.frames(scene, ctx, first, count)` | `0 <= first`, `first + count <= composition.frames` | trình sinh `count` khung từ `first` | `ValueError` |
| `SceneRenderer.render(scene, ctx, encoder, audio, out)` | — | gọi `encoder.encode` một lần với mọi khung đã làm phẳng; báo tiến độ và thời gian từng khung qua `ctx.reporter.info` (VK-32) | lỗi của `Encoder`; `RenderError` khi dựng song song mà cảnh không gửi được |
| `MediaProbe.facts(path)` | — | `MediaFacts` đo từ tệp | lớp con của `VidkitError` nêu tệp; riêng lỗi "thiếu công cụ" phải là `ToolNotFound` của `media` để `FallbackProbe` bắt được (cổng này khai báo ở `qa`, `FallbackProbe` ở `media`) |
| `LintRule.code` | — | mã quy tắc, có tiền tố `LINT-` | — |
| `LintRule.check(scene)` | — | danh sách `Finding`, không dựng khung (được đo chữ qua `ctx`, xem 5.4) | — |
| `Linter.run(scene)` | — | mọi phát hiện của mọi quy tắc | — |
| `FactsChecker.check(path, composition)` | — | danh sách `Finding` (khổ, fps, thời lượng sai quá một khung; một luồng hình, và một luồng tiếng khi `expect_audio`, mặc định bật) | lỗi của `MediaProbe` |
| `DeliveryPolicy.plan(project)`, `.srt_name(name, suffix, plan)` | dự án | `DeliveryPlan`; tên tệp SRT giao | `VidkitError` có `fix`: khung vuông, ngôn ngữ chưa có mã khi có lời |
| `CueClipper.clip(cues, start, length)`, `SubtitleWriter.write(cues, path, keep_lines=False)` | cue | cue của đoạn, dời về 0; tệp SRT | `AudioError`: chữ chứa mã đánh dấu |
| `MediaRemuxer.remux_audio(video_in, audio_in, video_out, seconds, subtitle=None)` | — | video với tiếng và track mới, cắt ở `seconds` | `MediaError`, `ToolNotFound` |
| `SubtitleExtractor.extract(video)`, `DeliveryChecker.rows(path, facts, plan=None, expected=None)` | — | dòng phụ đề của track đầu; hàng `DL-n`, `VO-1` (không `plan`: chỉ `DL-1`) | `MediaError` |
| `DeliveryRecord`, `DeliveryFiles`, `ReviewTargetResolver` | xem [modules/project](modules/project.md) | dấu vân tay; tệp giao của một bản dựng; tùy chọn rà đã điền | `VidkitError` |
| `ImageSource.load(path)` | — | `Picture` RGBA kèm màu nền | lớp con của `VidkitError` nêu tệp (`assets`: `AssetError`, `ImageTooLarge`) |
| `ImageSource.size(path)` | — | kích thước nguồn trước tông. `ImageStore` đọc kích thước mà không giải mã raster | như `load` với các lỗi có thể phát hiện khi đọc kích thước |
| `UseCase.build(request)` | `request` hợp lệ | `Scene` có lớp từ dưới lên, lớp ảnh đầu tiên | — |
| `TrackWriter.silence(path, seconds)` | `seconds > 0` | tệp WAV đơn kênh 16 bit đúng độ dài, trả `path` | — |
| `Clock.now_iso()` | — | giờ UTC dạng `YYYY-MM-DDTHH:MM:SSZ` | — |
| `ManifestWriter.write(path, video, facts)` | `video` tồn tại | ghi manifest giản đồ 1, trả `path` | — |
| `Registry.register(name, factory, samples=())` (đã cài) | `name` khác rỗng, `factory` gọi được; `samples` là các bộ đối số mẫu | lưu nhà máy; mỗi thể hiện sổ đăng ký chỉ chứa một loại | `VidkitError` khi tên trùng |
| `Registry.get(name)` (đã cài) | — | trả **nhà máy**, bên gọi gọi nó với đối số của mình | `VidkitError` liệt kê tên đang có khi không thấy |
| `Registry.names()` (đã cài) | — | danh sách tên đã sắp xếp | — |
| `ClipBuilder.build(request)` | — | trả `BuildResult`; thứ tự: nạp ảnh, lint, dựng, kiểm, ghi manifest | `LintFailed` trước khi dựng; `CheckFailed` sau khi dựng; lỗi của mô-đun khác |
| `PanelFrameLayout.panel_polygon(t, size)`, `bounds(t, ctx, size)` (hợp đồng đích `EPIC-040C`) | `comic`: `t` giây cảnh, `size` chẵn >= 2 | trả đa giác tọa độ tỉ lệ `0..1` và `Rect \| None`; vẽ giữ alpha sạch trên biên cắt | `ComicError` |
| `LayerDecomposer.decompose(base, spec, masks)` (hợp đồng đích `EPIC-040C`) | `comic`: `base` (`Picture`), `spec` (`MasterFrameSpec`), `masks` (`dict[str, Picture]`) | trả `(inpainted_bg_plate, fg_cutout_layers)` tất định; không I/O tệp | `ComicError` |
| `MasterFrameMotion.comic_tag()`, `bounds(t, ctx, size)` (hợp đồng đích `EPIC-040C`) | `comic`: nhận `Picture` đã nạp từ `ImageSource` | trả `ComicMotionTag` và `Rect \| None`; chuyển động `2.5D` tất định | `ComicError` |
| `ComicSpeechRenderer.comic_tag()`, `bounds(t, ctx, size)` (hợp đồng đích `EPIC-040D`) | `comic`: nội dung thoại đọc qua `Layer.text` | trả `ComicMotionTag` và hộp bao thật `Rect \| None` cho `qa` | `ComicError` |
| `ComicFxEffect.comic_tag()`, `bounds(t, ctx, size)` (hợp đồng đích `EPIC-040D`) | `comic`: nhận `Picture` đã nạp nếu là `Manpu` ảnh | trả `ComicMotionTag` (gắn `disruptive` / `min_silence_seconds`) và `Rect \| None` | `ComicError` |
| `CharacterBundleSource.load(character_id)`, `list_ids()` (hợp đồng đích `EPIC-040E`) | `comic`: `character_id` khác rỗng | trả `CharacterBundle` hợp lệ với đường dẫn `Path`; `assets` cài đọc đĩa | `ComicError` |

**Lỗi cụ thể của bộ cài đặt hiện có:** `FileFontSource` → `FontNotFound`; `ImageStore` → `AssetError`, `ImageTooLarge`; `FfmpegEncoder`, `FfprobeProbe`, `FfmpegInfoProbe` → `MediaError`, `ToolNotFound`; `project` → `LintFailed`, `CheckFailed` (qua `qa`).

### 5.4. Hợp đồng đích của `Layer` và `TextRenderer`

Nguồn của ảnh ghép có thể cung cấp từng mục qua `Layer.source_parts`. Dòng nguồn theo cột cung cấp `Layer.source_column` dưới dạng cặp phần chiều rộng khung. Kiểm tra VK-16 dùng cả chữ, cột và khoảng thời gian để xác nhận đủ hai nguồn.
Skeleton chỉ có `kind`, `span`, `source`, `text`, `draw`. Hợp đồng đích, mà thiết kế `core` (EPIC-009B), `scene` (EPIC-009C), `fx` (EPIC-009D) và `qa` (EPIC-009I) cài đặt:

| Thành phần | Hợp đồng | Dùng để |
| :--- | :--- | :--- |
| `span` | `Span` (mục 2), không còn bộ đôi số thực | lint, dựng |
| `bounds(t, ctx, size)` | `Rect` mà mực của lớp chiếm trên khung tại `t` (điểm ảnh), hoặc `None` khi lớp trống; có `ctx` để đo chữ qua `FontSource` và `TextRenderer` | lint chồng chữ và chữ tràn khung (VK-08) |
| `known` | `bool`: siêu dữ liệu (`bounds`, `moving`, ...) đáng tin; `FnLayer` đặt `False`, lint đánh dấu "mờ" | phân biệt "trống" với "không biết" |
| `moving` | `bool`: lớp có chuyển động theo `t`; chỉ có nghĩa khi `known` | lint đứng yên quá lâu (VK-15) |
| `transitions` | `tuple[Span, ...]`: đoạn lớp đang trong chuyển cảnh hợp lệ | lint chuyển camera hợp lệ (AX-12) |
| `min_luma` | `float` 0 đến 255 hoặc `None`: độ sáng thấp nhất lớp có thể cho ở khung đầu và cuối của nó | lint khung gần đen (VK-28) |
| `protected_regions(t, size)` | danh sách `Rect` (điểm ảnh của khung cỡ `size`) mà chữ không được đè; rỗng khi không có; lớp ảnh trả `subjects` của tệp cảnh đã đổi sang khung (`ImageLayer` theo tỉ lệ vừa khung, `PanTiltReveal` qua `Camera.transform_at`); `TimedLayer` chuyển tiếp (D-191 §3.3) | `LINT-SUBJECT` (VK-108) |
| `glyph_only` | `bool` không trừu tượng, mặc định `False`: lớp chỉ vẽ nét chữ, không tấm nền (`TextLayer`, `SubtitleLayer`, `EditorialTitle` trả `True`) | `LINT-CONTRAST` (VK-108) |
| `FontSource.faces()` | không trừu tượng: mọi phông nguồn cho được (mặc định `load(48)` và `load(48, bold=True)`; `RoleFontSource` thêm phông mỗi vai trò tìm được) | `LINT-GLYPH` (VK-108) |
| `plane` | chuỗi định danh mặt phẳng camera hoặc `None` | lint chuyển camera hợp lệ (AX-12, thay `orient`) |
| `TextRenderer.wrap(text, font, max_width, balance=True)` | trả danh sách dòng (xuống dòng tham lam, cân hai dòng có thưởng dấu câu, như `_wrap` và `_balance` của mã cũ); `render` hiện vẽ một dòng, không cắt hay xuống dòng (giới hạn của skeleton) | chữ nhiều dòng (chi tiết ở `modules/core.md`) |
| `TextRenderer.measure(lines, font, line_height=1.15)`, `ink_bounds(layer)` | `(rộng, cao)` điểm ảnh; hình bao điểm có alpha lớn hơn 32 | `bounds` (chi tiết ở `modules/core.md`) |

Các thành phần này làm `Layer` và `TextRenderer` có thêm phương thức trừu tượng; đó là thay đổi phá vỡ có chủ ý, ghi ở D-074, và task nêu bên trên cập nhật mọi bộ cài đặt cùng commit.

### 5.5. Cổng sẽ thêm (do thiết kế mô-đun quyết, không chốt ở đây)
`pan-and-tilt-reveal` đến `two-layer-card` (fx, D); `Executor` và mức chất lượng (render, H); `MapBuilder`, `AssetRegister`, `SfxLibrary` (assets, F); `Retimer`, `Mixer`, `SubtitleMaker` (audio, G); các dòng kiểm video, `ContactSheet` (qa, I); `ProfileLoader` và các tình huống mẫu khác (niche, J); các bước quy trình sáu bước (project, K). Mỗi cổng mới vào bảng 5.2 và 5.3 trong cùng commit với thiết kế của nó.

### 5.5b. Phần thêm ở EPIC-024 và EPIC-025
| Cổng hay phương thức | Mô-đun | Hợp đồng |
| :--- | :--- | :--- |
| `FootageClip.prepare() -> Path \| None` | `core` | làm mọi khung sẵn sàng; trả thư mục đệm mà lần dựng phụ thuộc |
| `Layer.footage_clips() -> tuple` | `scene` | các đoạn khung mà lớp (kể cả lớp bọc) vẽ từ đó |
| `MotionRenderer.render_settings() -> dict` | `core` | cài đặt làm đổi điểm ảnh, nằm trong khóa đệm |
| `MotionCache.prune(max_entries, max_bytes, pinned) -> int` | `core` | không bao giờ xóa thư mục được ghim hay thư mục dùng trong `keep_recent_seconds` (mặc định một giờ) |
| `AlphaPredictor`, `ForegroundEstimator`, `ArtifactMatter`, `CutoutSheet` | `assets` | xem [thiết kế `assets`](modules/assets.md) |
| `MotionPreparer` | `project` | `prepare(built, max_bytes, windows)`: `max_bytes` `None` là không dọn; lỗi dựng là `MediaError` |
| `ArtifactMatter.cut(image, settings) -> Cutout` | `assets` | trước: ảnh 8 bit đục; sau: pixel `alpha == 255` bằng ảnh gốc; lỗi `AssetError`, `MattingUnavailable` |

### 5.6. Sổ đăng ký
Hiệu ứng, chuyển cảnh, quy tắc lint, tình huống mẫu cần thêm được mà không sửa lõi (VK-14), trong khi quy tắc mã cấm trạng thái cấp mô-đun. Hợp đồng:
1. **`Registry` là lớp trừu tượng có tham số kiểu** (`Registry[T]`, mỗi thể hiện chứa nhà máy trả về `T`) ở `core/contracts/` (dùng chung nên ở `core`, SAD §4 đã sửa) với `register(name, factory, samples=())`, `get(name)`, `names()` (hợp đồng từng phương thức ở 5.3); cài đặt đầu tiên `DictRegistry` ở `core/impl/` giữ một `dict` **riêng của từng thể hiện**. Vì thế nó không vi phạm quy tắc cấm trạng thái cấp mô-đun, và đúng với lớp trừu tượng mặc định và bố cục.
2. **Mục lưu là nhà máy** (hàm gọi được, trả về một thể hiện), để mỗi lần dùng tạo thể hiện mới với tham số riêng; `get` trả nhà máy, bên gọi gọi nó. **Test hợp đồng tự duyệt sổ đăng ký bằng `samples`**: mỗi đăng ký có thể kèm các bộ đối số mẫu (ví dụ một `Picture` giả cho lớp ảnh), test gọi nhà máy với từng bộ để dựng thể hiện và chạy `<Cổng>Contract` trên đó; nhà máy không có `samples` thì không được tự duyệt và phải ghi rõ lý do.
3. Mỗi loại (hiệu ứng, chuyển cảnh, quy tắc lint) có một thể hiện riêng do `project` tạo và truyền vào bên dùng; không có sổ đăng ký toàn cục. Đăng ký bằng lời gọi tường minh ở `project`: **thêm một hiệu ứng là một lớp trong `impl/` của `fx` cộng một dòng đăng ký ở `project`** (VK-14 nói không sửa `core` và `scene`; sửa gốc ghép nối là có chủ ý).
4. Tên trùng thì `VidkitError` kèm cách sửa; tên không có thì `VidkitError` liệt kê các tên đang có.

Skeleton chưa có sổ đăng ký; thiết kế `scene` (EPIC-009C) và `fx` (EPIC-009D) cài đặt lần đầu.

## 6. Giản đồ có số phiên bản
Mọi tệp dữ liệu JSON vidkit ghi hoặc đọc có trường `schema` là số nguyên (không áp dụng cho `.mkv`, `.mp4`, `.wav`, `.srt`, ảnh).

| Tệp | Giản đồ | Trường (phiên bản 1) | Nơi ghi |
| :--- | :--- | :--- | :--- |
| `vidkit-manifest.json` | 1 | `schema`, `built_at` (UTC, `…Z`), `output.file_name`, `output.size_bytes`, `output.duration_s`, `output.sha256_12` (12 ký tự đầu của SHA-256 byte tệp video); đầu vào `scenes` băm qua `scenes_digest` (gộp tệp con `include` nếu có, không có thì bằng `_hash`, D-178 §3.4) | `project.JsonManifestWriter` |
| Khung JSON `--json` | `vidkit: 1` | `vidkit` (1), `command`, `status` (`"error"` khi `error != null`, `"flag"` khi có hàng `FLAG`/phát hiện `error`/`exit_code != 0`, ngược lại `"ok"`), `exit_code`, `error` (`message`, `file`, `scene`, `second`, `fix`), `findings` (mỗi phát hiện có `pointer`), `rows`, `outputs` (`kind` `frame`, `sheet`, ...; `path` POSIX tuyệt đối), `messages` (`level`, `text`), cộng các khóa thêm bằng `record_data`; `video-frame --info` thêm `frames`: danh sách `{second, scene, image, layers: [{fx, kind, text, box, pointer}], subtitle: {text, box, burned} \| null}` (D-191 §3.2, VK-107); `video-sound` thêm khóa `sound` (D-191 §3.5, VK-110); với `--compare` mỗi phần tử thêm `diff: {mean, changed}` và `frames` có cả khi không có `--info` (D-191 §3.4, VK-109) | `project.JsonReporter` (D-179) |
| Hồ sơ ngách (tệp dữ liệu) | chưa có (VK-39 mức Sau) | do thiết kế `niche` quyết | — |

**Tên tệp khác `build-manifest.json`** của bộ công cụ cũ (D-056): guard (`check_docs.py`, `MANIFEST_KEYS`) đọc các tệp `build-manifest*.json` nằm trong thư mục video dưới `Docs/Niches/*/Videos/` và đòi các khóa `schema`, `lang`, `script_file`, `script_version`, `voice_text_sha256_12`, `inputs`, `output`, `probe`, `built_at`. Manifest của vidkit dùng tên riêng và ghi vào thư mục `--out`, nên guard không đọc nó; khi `project` thay `build.py` (EPIC-009U), hoặc manifest mới giữ các khóa guard cần, hoặc guard được sửa cùng commit.

Quy tắc đổi giản đồ:
1. **Thêm trường tùy chọn** không đổi số phiên bản; bên đọc bỏ qua trường lạ.
2. **Đổi tên, xóa hay đổi nghĩa trường** là thay đổi phá vỡ: tăng `schema`; bên đọc nhận mọi phiên bản từ 1 đến hiện tại và báo lỗi rõ khi gặp phiên bản mới hơn; ghi một `D-nnn`.
3. Đường dẫn trong tệp lưu dùng `/`; bên đọc chấp nhận cả `\`.

## 7. Quy tắc đổi hợp đồng
1. **API công khai** là mọi tên trong `__all__` của gói gốc mỗi mô-đun (quy tắc mã §5.3). Tên bắt đầu bằng `_` và mọi thứ trong `contracts/`, `models/`, `impl/` không xuất ra là nội bộ.
2. **Thêm** tên, phương thức hay trường tùy chọn là thay đổi cộng thêm; **đổi chữ ký**, **xóa** hay **đổi nghĩa** là thay đổi phá vỡ và cần `D-nnn`.
3. Thêm phương thức trừu tượng vào lớp trừu tượng đã có cài đặt là thay đổi phá vỡ cho mọi bộ cài đặt; chỉ làm khi cập nhật hết bộ cài đặt trong cùng commit.
4. Mọi thay đổi hợp đồng cập nhật tài liệu này (bảng liên quan), ca kiểm có tên, và SPEC hoặc SAD nếu chạm tới.
5. Phiên bản gói ghi ở `pyproject.toml`; bản `0.x` được đổi hợp đồng nhưng vẫn theo các bước trên.

## 8. Test của hợp đồng chung
| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_composition_frame_count_and_time`, `test_unusable_compositions_are_refused_with_a_fix` (đã có) | không | VK-03 |
| Unit | `test_vidkit_error_carries_context` (đã có) | không | VK-42 |
| Unit | `test_affine_translate_keeps_float_position`, `test_shrunk_square_lands_where_the_map_says` (đã có) | không | VK-04 |
| Unit | `test_core_text_alpha_leaves_no_hole` (đã có) | font mặc định của Pillow | VK-05 |
| Module | `test_scene_frame_is_pure_function_of_t` (đã có) | lớp giả | VK-01 |
| Module | `test_layer_contract_for_every_layer_kind` (đã có, `LayerContract`, ba lớp thật) | không | VK-47 (một phần) |
| Module | `test_every_motion_cache_satisfies_contract`, `test_every_matting_port_satisfies_contract` | thư mục tạm, `FakeMotionRenderer`, `BoxAlphaPredictor` | VK-47, VK-91, VK-93, VK-95 |
| Module | `FontSourceContract`, `ReporterContract`, `EncoderContract`, `MediaProbeContract`, `ImageSourceContract`, `ClockContract` (sẽ thêm ở thiết kế và cài đặt mô-đun khai báo cổng đó) | các giả đã có | VK-47 |
| Module | `test_no_module_level_state_or_instances`, `test_pure_modules_do_no_input_or_output`, `test_import_direction_has_no_cycle_or_backward_edge`, `test_concrete_adapters_imported_only_by_project` (đã có) | không | VK-43, VK-44 |
| Module | `test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed`, `test_layout_one_level_per_directory_and_size_limits` (đã có) | không | VK-49, VK-50 |
| Module | `test_every_vk_requirement_has_a_test` (sẽ thêm, EPIC-009M) | không | VK-46 |
| Module | `test_registry_rejects_duplicate_and_unknown_names`, `test_registry_instances_do_not_share_state` (sẽ thêm cùng `Registry`, EPIC-009C) | không | VK-14, VK-44 |
| Module | `test_manifest_reader_ignores_unknown_fields_and_rejects_newer_schema` (sẽ thêm cùng bộ đọc manifest, EPIC-009K) | thư mục tạm | VK-31 |
| Unit | `test_python_round_ties_to_even_for_frame_counts`, `test_layer_active_is_half_open_at_start_and_end` (sẽ thêm, EPIC-009B và 009C) | không | VK-03, VK-01 |
| Module | `test_scene_offset_is_whole_frames`, `test_marks_are_quantised_to_frame_boundaries_by_integer_offsets` (sẽ thêm, EPIC-009C) | không | VK-10 |
| Module | `test_full_frame_image_layer_is_bottom_of_scene` (lint `LINT-IMAGE-ORDER`, sẽ thêm, EPIC-009I) | cảnh giả | VK-28 |
| Integration | `test_build_command_produces_expected_clip` (đã có) | ảnh tổng hợp, ffmpeg thật | VK-03, VK-31 |
| Integration | `test_real_encoder_failure_is_a_media_error_naming_the_file`, `test_ffprobe_errors_become_media_errors_naming_the_file`, `test_failing_frame_source_leaves_no_half_written_file` (đã có) | ffmpeg thật | VK-42 |
| Integration | `test_ffmpeg_only_probe_reads_a_real_clip` (đã có) | ffmpeg thật | VK-51 |
| Regression | `test_regression_translucent_text_leaves_no_hole`, `test_regression_font_found_from_other_working_directory`, `test_regression_golden_mid_and_last_frame` (đã có) | font mặc định của Pillow | VK-05, VK-18, VK-29 |

## 9. Phủ yêu cầu và vết
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-01 | Mục 1, 1.1 (tất định, thời gian), mục 3 (`Ctx` chỉ đọc) | `test_scene_frame_is_pure_function_of_t` |
| VK-03 | Mục 1.1, mục 2 (`Composition`) | `test_composition_frame_count_and_time` |
| VK-04 | Mục 1 (tọa độ số thực), mục 5.3 (`Transform`) | `test_affine_translate_keeps_float_position` |
| VK-05 | Mục 1 (alpha thẳng, khung đục), mục 5.3 (`Canvas`, `TextRenderer`) | `test_core_text_alpha_leaves_no_hole` |
| VK-14 | Mục 5.6 (sổ đăng ký) | `test_registry_*` (sẽ thêm) |
| VK-31 | Mục 6 (giản đồ) | `test_manifest_reader_*` (sẽ thêm) |
| VK-42 | Mục 4 (cây lỗi) | `test_vidkit_error_carries_context` |
| VK-43, VK-44 | Mục 3, 5.1, 5.6 | `test_import_direction_*`, `test_no_module_level_state_or_instances`, `test_pure_modules_do_no_input_or_output` |
| VK-47 (một phần) | Mục 5.1 điểm 6 | `test_layer_contract_for_every_layer_kind` |
| VK-49, VK-50 | Mục 5.1 | `test_every_behaviour_class_*`, `test_layout_*` |
| VK-51 | Mục 5.3 (`MediaProbe.facts`) | `test_fallback_used_only_when_the_tool_is_missing` |

## 10. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py` và script cũ) | Chỗ trong hợp đồng này | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `W, H, FPS = 1080, 1920, 30` | `Composition` (mục 2) | Mặc định kênh giữ 1080 × 1920, 30 fps; không còn là hằng toàn cục |
| `nframes(dur) = int(round(dur*FPS))` và làm tròn ở `run` (`round((end-start)*FPS)/FPS`) | Mục 1.1 điểm 3 và 4 | Giữ phép làm tròn về bội của `1/fps`; chỉ đổi chỗ làm tròn sang bên tạo `Composition` |
| `at`, `_time_of`, `marks`, `parse_srt`, `align` (mốc theo giọng và phụ đề) | Mục 1.1 điểm 6; `audio` (EPIC-009G) | Mốc lấy từ thời gian thật của câu; lỗi "SRT words differ" đã gặp |
| `SAFE_L, SAFE_R, TITLE_CY, SUB_BOTTOM, FOCUS_Y` | `Theme` (`safe_left`, `safe_right`, `title_y`); `SUB_BOTTOM`, `FOCUS_Y` do `fx` và `qa` quyết (EPIC-009D, 009I) | Giữ giá trị 120, 960, 400; chữ không chồng dải phụ đề |
| `ease`, `lerp`, `fade` | `Easing` ở `core` (EPIC-009B); `fade` dùng khoảng nửa mở (mục 1.1 điểm 5) | Giữ đường cong làm mượt `t*t*(3-2t)`; `fade` đóng `t0 <= t <= t1` đổi thành nửa mở có chủ ý |
| `text`, `put`, `_ink` | `TextRenderer`, `Canvas.composite` (mục 5.3) | Chữ trên lớp trong suốt rồi ghép, không vẽ thẳng lên khung (lỗi lỗ dưới chữ trong suốt ở video 07) |
| `rect_of`, `cam`, `move`, `wide` | `Camera` ở `core` (EPIC-009B) | Dưới điểm ảnh, không làm tròn (lỗi rung hình ở video 07) |
| `crossfade`, `spot`, `orient` | `Transition` ở `scene` (C), `fx` (D), lint `qa` (I) | Màu mở trên ngưỡng khung đen; chuyển camera hợp lệ (AX-12) |
| `_PROT`, `_CTX`, `VIOLATIONS`, `ORIENT` (trạng thái chung) | `Ctx` (mục 3) và `Finding` | Khung không phụ thuộc thứ tự dựng (VK-01) |
| `encode` (ống `rawvideo`, kiểm kích thước 50 MiB `MAX_BYTES`) | `Encoder` (mục 5.3); kiểm 50 MiB chuyển sang bước kiểm đầu ra của `qa` hoặc `project` (EPIC-009I, 009K) | Giữ ống rawvideo, BT.709; đầu ra Matroska có map rõ và track phụ đề (VK-103); giữ giới hạn D-028 |
| `sys.exit('…')` trong thư viện | `VidkitError` có cách sửa (mục 4) | Thư viện không thoát tiến trình |
| `FONTS` lấy từ biến môi trường | `FontSource` | Tìm font theo vị trí của mã, không theo thư mục làm việc (lỗi đã gặp trên Windows) |
| `SW.bg` gán tay | `Picture.backdrop` | Nền khung theo ảnh (yêu cầu owner, VK-07) |
| `subprocess` rải rác | `media` (SAD §4) | Một chỗ gọi ffmpeg; đường dẫn đa hệ điều hành |
| `subs`, `_cue_chunks`, `SUB_BOTTOM`, `SUB_SIZE`, kiểu chữ `sub` | `audio` (`SubtitleMaker`, EPIC-009G) tạo SRT; `fx` (EPIC-009D) vẽ chữ phụ đề | Phụ đề không chồng dòng nguồn; không phụ đề cũ (lỗi video 07) |
| `_wrap`, `_balance` | `TextRenderer.wrap` (mục 5.4, EPIC-009B) | Xuống dòng và cân dòng như cũ |
| `Clip`, `jobs`, `_parallel`, `QUALITY` (crf, maxrate), `-level 4.1`, `-sc_threshold 0`, `-bufsize`, `-preset slow` | `render` (EPIC-009H) và `Encoder`: **chất lượng là tham số của hàm khởi tạo bộ mã hóa** (hồ sơ nháp và cuối) nên thêm sau không phá `encode`; skeleton dùng crf 20, preset medium, chưa có maxrate | Giữ maxrate và bufsize để tệp dưới 50 MiB (D-028); VK-30 so hình, không so mức nén |
| `protect`, `VIOLATIONS`, `orient` | `Layer.protected_regions` và `plane` (mục 5.4), lint ở `qa` | Chữ không đè vùng bảo vệ; chuyển camera hợp lệ (AX-12) |
| `read_voice`, `sentences`, `sound`, `music`, `mix_sfx` | `audio` (EPIC-009G) | Âm lượng và nhạc nền theo VK-23 |
| `retime_voice.py`, `make_srt.py` | `audio` (EPIC-009G) | Lời giữ nguyên, không đoạn câm |
| `maps.py` | `assets` (EPIC-009F) | D-022: không biên giới quốc gia |
| `probe.py` (review-video) | `qa` (EPIC-009I) | Giữ ID các dòng kiểm |
| `build.py`, `build-manifest.json` (D-056) | `project` (EPIC-009K); mục 6 | Giữ các khóa guard cần khi thay `build.py` |

## 11. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Hình dạng của kiểu "mốc theo phụ đề" truyền từ `audio` sang bên dựng cảnh | EPIC-009G | Đã chốt phần `scene`: `Cue` ở `audio` và biên cảnh là dãy số thực đưa vào `Scheduler`; còn việc `audio` gióng câu kịch bản với cảnh |
| `UseCase.build` và `ClipBuilder.build` gắn với một kiểu yêu cầu cụ thể (`SingleObjectRequest`, `BuildRequest`); năm tình huống sẽ có năm kiểu yêu cầu | EPIC-009J, 009K | Hướng: lớp trừu tượng có tham số kiểu, hoặc một kiểu yêu cầu gốc |
| Dung sai khi so khung giữa Windows và Linux | EPIC-009R | Ảnh vàng skeleton so từng byte trên một máy, đã chạy trên hai máy riêng |
| Phiên bản Python tối thiểu thấp hơn 3.12 | khi có nhu cầu | `pyproject.toml` ghi 3.12 theo CI |
| Cách thực thi chi tiết của `compose_registries` và test duyệt sổ đăng ký | EPIC-009C và EPIC-009M | Mục 5.1 điểm 6 chỉ nêu mục tiêu |

## 12. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Lượt 1: agent mới, ngữ cảnh riêng, cùng loại mô hình với người viết | 3 chặn, 13 cần sửa, 12 nhỏ; đã sửa trong v0.2: hợp đồng từng cổng (mục 5.3), mô hình thời gian đầy đủ (mục 1.1), hợp đồng đích của `Layer`, `Span`, `Rect`, `Finding` (mục 2 và 5.4), cây lỗi có gốc theo mô-đun và danh sách chỗ lọt (mục 4), điều hòa sổ đăng ký với SAD (mục 5.6, SAD §4, §5, AD-6), cổng còn thiếu test hợp đồng (mục 8), đường cảnh báo (mục 4 điểm 6), tên manifest riêng (mục 6), bảng chuyển đủ hàm (mục 10), truy vết (đầu tài liệu), `Ctx` và dựng song song (mục 3); sửa mã: `MicroPush` ném `VidkitError`, thêm `QaError`, manifest `vidkit-manifest.json` | Sửa rồi rà soát lại (lượt 2) |
| 2026-11-12 | Lượt 2: agent mới khác, cùng loại mô hình | 2 chặn, 14 cần sửa, 11 nhỏ; đã sửa trong v0.3: hai hệ thời gian và độ lệch bằng số khung nguyên (mục 1.1), `bounds(t, ctx)`, `TextRenderer.wrap` và `measure` (mục 5.4), siêu dữ liệu vùng bảo vệ và mặt phẳng camera, lỗi ở mức cổng và lỗi theo bộ cài đặt (mục 5.3), `Encoder` và `FactsChecker` về luồng tiếng, hợp đồng `Layer` (lỗi `source` rỗng là phát hiện lint), hợp đồng `Registry` và `samples` (mục 5.6), `Finding` ở lại `qa`, khóa của guard (mục 6), truy vết R-14, R-19, C1, bảng chuyển đủ hàm, D-074 cho các thay đổi hợp đồng, cột yêu cầu ở bảng cổng; sửa mã: xóa tệp dở khi ffmpeg trả mã khác 0, `ProbeFactsChecker(expect_audio)` | Hết hai vòng nên không có lượt ba: "sửa xong, chưa được xác nhận độc lập lần ba"; owner xem ở EPIC-009L |
| 2026-11-29 | EPIC-030D (phiên ngữ cảnh riêng, cùng loại mô hình với người viết) | 0 chặn, 1 cần sửa (`video-join-voice` gắn `--json` ở `voice_cli.py`, đã gỡ theo D-179 §3.3), 3 nhỏ (`voice_cli.py` dòng 183 `print` thẳng stderr, `video_make_cli.py` fallback `_prep_subtitles`, chưa có test so byte chữ cũ) | PASS (305 unit, 13 `test_json_output`, architecture tests, `video-build --json` và `video-make --json` trên dự án mẫu đều OK) |
| 2026-11-29 | EPIC-031D (phiên ngữ cảnh riêng, cùng loại mô hình với người viết) | Lượt 1: 1 chặn (`_VOWEL_RUNS = re.compile(...)` ở cấp module `estimated_subtitle_reader.py`), 0 cần sửa, 2 nhỏ (`AudioPlanner` annotation, `rate <= 0` guard). Đã sửa cả ba và chạy lại | PASS sau sửa (19/19 `test_dependencies` + `test_estimated_subtitle_reader` + `test_storyboard_timing` OK) |
| 2026-11-29 | EPIC-029D (phiên ngữ cảnh riêng, cùng loại mô hình với người viết) | Lượt 1: 3 chặn (`TOP_KEYS` module-level call ở `scene_file_reader.py`, `_KIND_EXAMPLES` dict ở `scene_key_checker.py`, test AST thiếu chiều ngược), 1 cần sửa (`scenes` `converted=True`), 1 nhỏ (`converted` trên chuỗi). Đã sửa các lỗi chặn + cần sửa và chạy lại | PASS sau sửa (10/10 `test_scene_keys` + `test_scene_key_catalogue` OK, `test_dependencies` OK) |
| 2026-11-29 | EPIC-029H (phiên ngữ cảnh riêng, cùng loại mô hình với người viết) | Lượt 1: 0 chặn, 3 cần sửa (`additionalProperties: False` trái D-178 §3.3 + `comment` trên `include`; `origins` khóa theo `name` thay vì chỉ số; `video-describe --all` chỉ in mục lục), 3 nhỏ. Đã sửa toàn bộ và rà lại | PASS sau sửa (`test_scene_schema` 3/3, `test_scene_includes` 5/5, `test_video_scenes_split` 3/3, `test_classes` + `test_dependencies` 11/11 OK) |
| 2026-11-29 | EPIC-032E (phiên ngữ cảnh riêng `4156a1f3`, cùng loại mô hình với người viết) | 0 chặn, 0 cần sửa, 4 nhỏ (`country` chồng khi `badge=""`, dấu ` · ` đầu ở `SourceTag.text`, bổ sung test `SourceTagFactory` + `AiDisclosureRule`, `panel` chưa đặt `converted=True`). Đã sửa 3 điểm đầu và chạy lại test | PASS (72/72 test ở 7 module + test `AiDisclosureRule` & `SourceTagFactory` OK) |
| 2026-11-29 | EPIC-028D (phiên ngữ cảnh riêng, cùng loại mô hình với người viết) | 0 chặn, 1 cần sửa (`test_motion_cache_contract.py` đặt `keep_recent_seconds=3600.0` làm `prune` giữ nhờ thời gian thay vì `pinned`, đã sửa thành `0.0`), 2 nhỏ (`test_matting_contract.py` tách hàm ≤ 40 dòng, 28 cảnh báo `check_docs.py` ngoài phạm vi) | PASS (`unit` 318/318, `module` 719/719, `integration` 50/50, `vk-ci` Pillow-only `test_matting_contract` 1/1 OK, `BYTE_PARITY_OK`) |

| 2026-12-02 | EPIC-035C (`5200485a`, ngữ cảnh riêng, cùng mô hình) | 0 chặn, 0 cần sửa, 2 nhỏ (`SAD.md` dòng 80 ``micro-push`..29`, đã sửa; cập nhật `CONTRACTS.md` cho `error.pointer` và `frames[].intent_expansion` theo `D-196` §3.3) | PASS (`D-196`, `D-197` Accepted) |

## 13. Chờ và tiếp theo
- **Chờ:** owner xem cùng bộ thiết kế ở EPIC-009L, kể cả D-074.
- **Tiếp theo:** EPIC-009B, thiết kế `core`, theo các quy ước ở đây; khung `--json` (`D-179`) bổ sung tùy chọn `error.pointer` và `frames[].intent_expansion` (`D-196`, `VK-113`).
