# vidkit — Hợp đồng chung

**Trạng thái:** v0.1, chờ rà soát độc lập (D-070). **Task:** EPIC-009A. **Kiến trúc:** [SAD](SAD.md). **Đặc tả:** [SPEC](SPEC.md). **Skeleton đã chạy:** [SKELETON](SKELETON.md). **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md).

## At a glance
- **Việc của tài liệu:** chốt những điều mà mọi mô-đun dùng chung, một lần, để mười thiết kế mô-đun (EPIC-009B đến K) không tự định nghĩa lệch nhau: quy ước (tọa độ, đơn vị, thời gian, màu), kiểu dùng chung, ngữ cảnh `Ctx`, cây lỗi, quy ước cổng và sổ đăng ký, giản đồ có số phiên bản, quy tắc đổi hợp đồng.
- **Không làm:** thiết kế bên trong từng mô-đun (việc của B đến K), hiệu ứng, âm thanh, quy trình dựng.
- **Nguồn:** mã skeleton đã chạy trên Linux và Windows (EPIC-009Y), không phải đoán; mỗi mục ghi nơi mã hiện có.
- **Yêu cầu phục vụ:** VK-01, VK-03, VK-04, VK-05, VK-42, VK-44, VK-47, VK-49, VK-50.
- **Xong khi:** các mục dưới đây đủ, có ca kiểm có tên, và qua một lượt rà soát độc lập.
- **Chờ:** rà soát độc lập.
- **Tiếp theo:** EPIC-009B (thiết kế `core`).

## 1. Quy ước chung
Mọi mô-đun theo các quy ước này; mô-đun nào cần khác phải sửa tài liệu này trước.

| Chủ đề | Quy ước | Có trong mã ở |
| :--- | :--- | :--- |
| Hệ tọa độ | Gốc ở góc trên trái của khung; x sang phải, y hướng xuống; đơn vị điểm ảnh số thực; tọa độ liên tục, điểm ảnh `i` phủ khoảng `[i, i+1)` (tâm ở `i + 0,5`) | `core/impl/affine.py` (`warp`) |
| Khung hình | `Frame` là ảnh RGBA của Pillow, alpha thẳng (không nhân trước), sRGB 8 bit; khung hoàn chỉnh luôn đục (alpha 255) | `core/models/types.py`, `core/impl/pillow_canvas.py` |
| Màu | `Colour` là bộ ba số nguyên 0 đến 255 (R, G, B); độ trong suốt đi riêng bằng `alpha` 0 đến 255 hoặc `opacity` 0,0 đến 1,0 | `core/models/types.py` |
| Thời gian | Giây, số thực. Khung `i` ứng với `t = i / fps`. Một lớp hiện khi `bắt đầu <= t < kết thúc` | `core/models/types.py` (`Composition.time_of`), `scene/contracts/layer.py` (`active`) |
| Số khung | `frames = round(seconds * fps)`; phải từ 1 trở lên | `Composition` |
| Khổ khung | Rộng và cao là số nguyên chẵn từ 2 trở lên (bộ mã hóa yuv420p cần số chẵn); mặc định của kênh 1080 × 1920, 30 fps | `Composition.__post_init__` |
| Âm lượng | dB cho độ lệch, LUFS cho âm lượng tích hợp, dBTP cho đỉnh thật; mục tiêu kênh khoảng −14 LUFS và đỉnh không quá −1,5 dBTP (VK-23, giá trị chốt ở thiết kế `audio`) | chưa có mã (EPIC-009G) |
| Đường dẫn | Dùng `pathlib.Path`; ghi vào tệp lưu bằng dấu `/` (VK-34) | `project/impl/json_manifest_writer.py` |
| Chuỗi | Văn bản UTF-8; tên và docstring trong mã bằng tiếng Anh (quy tắc mã §5) | toàn bộ |
| Tất định | Cùng đầu vào cho cùng khung trên cùng một máy, theo thứ tự gọi bất kỳ (VK-01); số ngẫu nhiên và thời gian được tiêm vào, không đọc từ môi trường | `scene/impl/layered_scene.py` |

Điều chưa chốt ở đây (để thiết kế mô-đun quyết, ghi ở mục 9): quy ước làm tròn khi một cảnh có độ dài lệch giọng; cách tính độ trong suốt khi nhiều lớp chồng; dung sai khi so khung giữa hai hệ điều hành (VK-12).

## 2. Kiểu dùng chung
Các kiểu giá trị bất biến (dataclass đóng băng) khai báo ở `core/models/` và xuất ra từ gói gốc `vidkit.core`; mô-đun khác chỉ nhập qua gói gốc. Một kiểu chỉ được vào đây khi từ hai mô-đun trở lên dùng; kiểu của riêng một mô-đun ở lại mô-đun đó.

| Kiểu | Trường | Bất biến | Ai tạo, ai đọc |
| :--- | :--- | :--- | :--- |
| `Composition` | `width`, `height`, `fps`, `seconds` | Rộng và cao chẵn từ 2; `fps` từ 1; `seconds` lớn hơn 0 và cho ít nhất 1 khung; vi phạm thì ném `VidkitError` có cách sửa | `project` tạo; `scene`, `fx`, `render`, `qa`, `media` đọc |
| `Picture` | `image` (RGBA), `backdrop` (`Colour`) | `backdrop` là màu nền của chính ảnh | `ImageSource` (cài đặt ở `assets`) tạo; `fx`, `niche` đọc |
| `Theme` | `background`, `text`, `stroke`, `accent`, `title_y`, `source_y`, `safe_left`, `safe_right` | Vị trí `title_y`, `source_y` tính trên khung cao 1920 và co theo khổ; `safe_left < safe_right` là quy ước mà mã skeleton chưa kiểm (EPIC-009B thêm kiểm tra) | `niche` đổi từ `NicheProfile`; `core`, `fx` đọc |
| `MediaFacts` | `width`, `height`, `fps`, `duration`, `video_streams`, `audio_streams` | Đo từ tệp thật, không từ khai báo | `media` tạo; `qa` đọc |
| `Ctx` | xem mục 3 | bất biến | `project` tạo; `scene`, `fx` đọc |

Kiểu được thêm khi các thiết kế mô-đun cần, bằng cách sửa bảng này: `Span` (khoảng thời gian bắt đầu, kết thúc; hiện là bộ đôi số thực trong `Layer.span`), `Rect` (hộp bao để lint chồng chữ, VK-08), `Finding` hiện ở `qa` (chuyển lên `core` nếu `project` hoặc mô-đun khác cần tạo nó). Skeleton đã bỏ `Rect` và `ease` vì chưa có nơi dùng.

Quy tắc chung cho kiểu giá trị: đóng băng; không có hành vi có thể đổi theo cài đặt (có thì thành lớp trừu tượng, quy tắc mã §1b); mỗi kiểu có ví dụ `>>>` chạy được và nằm trong danh sách ngoại lệ của test kiến trúc (`DATA_ALLOWLIST`).

## 3. Ngữ cảnh `Ctx`
`Ctx` gom những thứ mà mọi lớp vẽ cần, để truyền rõ vào từng khung thay cho trạng thái toàn cục (VK-44).

| Trường | Kiểu | Nguồn | Ai đọc |
| :--- | :--- | :--- | :--- |
| `theme` | `Theme` | `niche.NicheProfile.to_theme()` | `fx` (vị trí và màu), `scene` (nền) |
| `fonts` | `FontSource` | `assets.FileFontSource` | `fx` (chữ) |
| `reporter` | `Reporter` | `project.ConsoleReporter` | `render`, `qa`, `project` |
| `text` | `TextRenderer` | `core.PillowTextRenderer` | `fx` (chữ) |

Quy tắc:
1. `Ctx` nằm ở `core` và chỉ chứa kiểu và lớp trừu tượng khai báo ở `core`, để `core` tự dựng được mà không nhập mô-đun nào khác. Cổng của mô-đun khác (`Encoder`, `ImageSource`, `MediaProbe`) đi qua hàm khởi tạo của bên dùng, không qua `Ctx`.
2. Chỉ `project` tạo `Ctx`; sau khi tạo không đổi.
3. Thêm một trường là sửa hợp đồng: phải sửa bảng này, thêm ca kiểm và ghi lý do; chỉ thêm khi từ hai mô-đun cần cùng thứ đó. Tiền điều kiện: các trường khác `None` chỉ được dùng trong ví dụ và test.
4. Một lớp (`Layer.draw`) chỉ đọc `ctx`; ghi vào trạng thái dùng chung giữa các khung là vi phạm VK-01 (test hợp đồng của `Layer` kiểm hai lần vẽ cho cùng điểm ảnh).

## 4. Cây lỗi
Mọi lỗi nghiệp vụ là lớp con của `VidkitError` (`core/models/errors.py`) và nêu **tệp, cảnh, giây và cách sửa** khi có dữ liệu (VK-42). `str(e)` có dạng `thông điệp (file: …, scene: …, second: 1,50) - fix: …`.

```text
VidkitError                    core    gốc; trường message, file, scene, second, fix
├── AssetError                 assets  tệp cần thiết thiếu hoặc không dùng được
│   ├── FontNotFound           assets  không thấy font; `fix` liệt kê mọi nơi đã tìm
│   └── ImageTooLarge          assets  ảnh quá 50 MiB (D-028)
├── MediaError                 media   ffmpeg hoặc ffprobe lỗi
│   └── ToolNotFound           media   không thấy công cụ trên PATH
├── LintFailed                 qa      lint có lỗi, dừng trước khi dựng
└── CheckFailed                qa      tệp dựng ra không khớp khung
```

Quy tắc:
1. Mỗi mô-đun đặt lỗi của mình ở `models/` và chỉ ném lớp con của `VidkitError`; mô-đun khác bắt theo lớp gốc mô-đun đó xuất ra.
2. Lỗi dùng sai ở mức lập trình (đối số ngoài miền, ví dụ ma trận suy biến) là `ValueError` và chỉ ở mã thuần của `core`; mọi lỗi mà người dùng có thể gặp là `VidkitError`.
3. Lỗi từ thư viện ngoài (Pillow, `subprocess`, đọc tệp) được bọc thành lỗi của mô-đun ở chỗ gọi, kèm tên tệp; không để `OSError` hay lỗi của Pillow lọt qua ranh giới mô-đun.
4. Chỉ `project` biến lỗi thành đầu ra: bắt `VidkitError`, in một dòng `ERROR: …` ra stderr và trả mã thoát 1; lỗi không phải `VidkitError` là lỗi chương trình và để lộ traceback.
5. Một `Finding` (kết quả lint hoặc kiểm tệp) không phải lỗi: nó là dữ liệu; lỗi chỉ phát sinh khi `project` quyết dừng (`LintFailed`, `CheckFailed`).

## 5. Cổng, lớp trừu tượng và sổ đăng ký

### 5.1. Quy ước
1. **Cổng là lớp trừu tượng** (`abc.ABC` với `@abstractmethod`), không dùng `typing.Protocol` (D-072). Đặt tên theo vai trò (`Encoder`, `MediaProbe`), không có tiền tố `I` hay hậu tố `Base`, `Abstract`.
2. **Khai báo ở `contracts/` của mô-đun cần nó** (quy tắc mã §2.1); cổng nhiều mô-đun dùng thì khai báo ở `core` và nói rõ trong thiết kế.
3. **Bộ cài đặt nhập mô-đun khai báo cổng** (`assets` nhập `niche`; `media` nhập `render` và `qa`); mô-đun khai báo không bao giờ nhập bộ cài đặt (SAD §4).
4. **Mỗi cổng nhỏ**, chỉ có điều bên dùng gọi (chữ I của SOLID). Một cổng có hơn khoảng bảy phương thức thì tách.
5. **Mỗi lớp trừu tượng có docstring với ví dụ `>>>`** (VK-40), thường là `sorted(X.__abstractmethods__)`.
6. **Cổng có từ hai cài đặt trở lên** (thật và giả đã tính) có bộ test hợp đồng: một lớp trộn `<Cổng>Contract` đặt ở `tests/module/<mô-đun khai báo>/`, các cài đặt thừa kế nó (VK-47). Hiện có `LayerContract` cho `Layer`.

### 5.2. Chỉ mục cổng hiện có
| Cổng | Khai báo ở | Phương thức | Cài đặt thật | Giả cho test |
| :--- | :--- | :--- | :--- | :--- |
| `Transform` | `core` | `apply_point`, `inverse`, `warp` | `Affine` | — |
| `Canvas` | `core` | `image`, `size`, `fill`, `composite` | `PillowCanvas` | — |
| `TextRenderer` | `core` | `render` | `PillowTextRenderer` | — |
| `FontSource` | `core` | `load` | `assets.FileFontSource` | `FakeFontSource` |
| `Reporter` | `core` | `info`, `warn` | `project.ConsoleReporter` | `RecordingReporter` |
| `Layer` | `scene` | `kind`, `span`, `source`, `text`, `draw` (+ `active`) | `fx.ImageLayer`, `TextLayer`, `SourceLineLayer` | `FakeLayer` |
| `Scene` | `scene` | `name`, `composition`, `layers`, `frame` | `LayeredScene` | — |
| `Motion` | `fx` | `scale_at` | `MicroPush` | — |
| `Encoder` | `render` | `encode` | `media.FfmpegEncoder` | `RecordingEncoder` |
| `SceneRenderer` | `render` | `frame`, `render` | `FrameSceneRenderer` | — |
| `MediaProbe` | `qa` | `facts` | `media.FfprobeProbe`, `FfmpegInfoProbe`, `FallbackProbe` | `FixedProbe` |
| `LintRule`, `Linter`, `FactsChecker` | `qa` | `code`/`check`, `run`, `check` | `SourceLineRule`, `RuleLinter`, `ProbeFactsChecker` | — |
| `ImageSource` | `niche` | `load` | `assets.ImageStore` | `FakeImageSource` |
| `UseCase` | `niche` | `build` | `SingleObjectUseCase` | — |
| `TrackWriter` | `audio` | `silence` | `WaveTrackWriter` | — |
| `Clock`, `ManifestWriter`, `ClipBuilder` | `project` | `now_iso`, `write`, `build` | `SystemClock`, `JsonManifestWriter`, `StandardClipBuilder` | `FixedClock` |

### 5.3. Cổng sẽ thêm (do thiết kế mô-đun quyết, không chốt ở đây)
`Camera` và `Easing` (core, B); `Transition`, `Sequence` (scene, C); các hiệu ứng `FX-02` đến `FX-10` (fx, D); `Executor` và mức chất lượng (render, H); `MapBuilder`, `AssetRegister`, `SfxLibrary` (assets, F); `Retimer`, `Mixer`, `SubtitleMaker` (audio, G); các dòng kiểm video, `ContactSheet` (qa, I); `ProfileLoader`, các tình huống mẫu khác (niche, J); các bước của quy trình sáu bước (project, K). Mỗi cổng mới ghi vào bảng 5.2 trong cùng commit với thiết kế của nó.

### 5.4. Sổ đăng ký
Hiệu ứng, chuyển cảnh, quy tắc lint, tình huống mẫu và hồ sơ ngách cần thêm được mà không sửa lõi (VK-14), nhưng quy tắc mã cấm trạng thái cấp mô-đun. Hợp đồng:
1. `Registry` là lớp trừu tượng khai báo ở `core` với `register(name, item)`, `get(name)`, `names()`; cài đặt đầu tiên `DictRegistry` giữ một `dict` **riêng của từng thể hiện**.
2. Mỗi loại (hiệu ứng, chuyển cảnh, quy tắc lint) có một thể hiện riêng, **do `project` tạo và truyền vào** bên dùng; không có sổ đăng ký toàn cục.
3. Đăng ký bằng lời gọi tường minh ở `project` (không tự dò tệp); tên trùng thì ném `VidkitError` với cách sửa; tên không có thì ném `VidkitError` liệt kê các tên đang có.
4. Thêm một hiệu ứng là: một lớp trong `impl/` của mô-đun `fx`, một dòng đăng ký ở `project`, một bộ test hợp đồng của `Layer` (VK-14, VK-47).
Skeleton chưa có sổ đăng ký (chưa ai cần); thiết kế `scene` (EPIC-009C) và `fx` (EPIC-009D) cài đặt `Registry` lần đầu.

## 6. Giản đồ có số phiên bản
Mọi tệp mà vidkit ghi hoặc đọc có trường `schema` là số nguyên.

| Tệp | Giản đồ hiện tại | Trường (phiên bản 1) | Nơi ghi |
| :--- | :--- | :--- | :--- |
| `build-manifest.json` | 1 | `schema`, `built_at` (UTC, `…Z`), `output.file_name`, `output.size_bytes`, `output.duration_s`, `output.sha256_12` (12 ký tự đầu của SHA-256 byte tệp `.mp4`) | `project.JsonManifestWriter` |
| Hồ sơ ngách (tệp dữ liệu) | chưa có tệp (VK-39 mức Sau) | do thiết kế `niche` (EPIC-009J) quyết | — |

Quy tắc đổi giản đồ:
1. **Thêm trường tùy chọn** không đổi số phiên bản; bên đọc bỏ qua trường lạ.
2. **Đổi tên, xóa hoặc đổi nghĩa trường** là thay đổi phá vỡ: tăng `schema`, bên đọc nhận mọi phiên bản từ 1 đến phiên bản hiện tại hoặc báo lỗi rõ nếu gặp phiên bản mới hơn, và ghi một `D-nnn`.
3. Manifest của bộ công cụ cũ (`build-manifest.json` của `build.py`, D-056) có giản đồ riêng (`schema` 1 nhưng trường khác: `script_file`, `inputs`, `tools`); guard đọc nó. Khi `project` thay `build.py` (EPIC-009U), manifest mới phải giữ các trường guard cần hoặc guard được sửa cùng commit.
4. Mọi đường dẫn trong tệp lưu dùng dấu `/`; bên đọc chấp nhận cả `\`.

## 7. Quy tắc đổi hợp đồng
1. **API công khai** là mọi tên trong `__all__` của gói gốc mỗi mô-đun (quy tắc mã §5.3). Tên bắt đầu bằng `_` và mọi thứ trong `contracts/`, `models/`, `impl/` không xuất ra là nội bộ.
2. **Thêm** tên, phương thức hay trường tùy chọn là thay đổi cộng thêm; **đổi chữ ký**, **xóa** hay **đổi nghĩa** là thay đổi phá vỡ và cần `D-nnn`.
3. Thêm phương thức trừu tượng vào một lớp trừu tượng có cài đặt là thay đổi phá vỡ cho mọi bộ cài đặt; chỉ làm khi cập nhật hết bộ cài đặt trong cùng commit.
4. Mọi thay đổi hợp đồng cập nhật tài liệu này (bảng liên quan), ca kiểm có tên, và SPEC hoặc SAD nếu chạm tới.
5. Phiên bản gói ghi ở `pyproject.toml`; bản `0.x` được phép đổi hợp đồng nhưng vẫn theo các bước trên.

## 8. Test của hợp đồng chung
| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_composition_frame_count_and_time`, `test_unusable_compositions_are_refused_with_a_fix` (đã có) | không | VK-03 |
| Unit | `test_vidkit_error_carries_context` (đã có) | không | VK-42 |
| Unit | `test_affine_translate_keeps_float_position`, `test_shrunk_square_lands_where_the_map_says` (đã có) | không | VK-04 |
| Unit | `test_core_text_alpha_leaves_no_hole` (đã có) | `FontSource` giả | VK-05 |
| Module | `test_scene_frame_is_pure_function_of_t` (đã có) | lớp giả | VK-01 |
| Module | `test_layer_contract_for_every_layer_kind` (đã có, `LayerContract`) | không | VK-47 |
| Module | `test_no_module_level_state_or_instances`, `test_import_direction_has_no_cycle_or_backward_edge`, `test_concrete_adapters_imported_only_by_project` (đã có) | không | VK-43, VK-44 |
| Module | `test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed` (đã có) | không | VK-49 |
| Module | `test_every_vk_requirement_has_a_test` (sẽ thêm ở EPIC-009M) | không | VK-46 |
| Module | `test_registry_rejects_duplicate_and_unknown_names`, `test_registry_instances_do_not_share_state` (sẽ thêm cùng `Registry`) | không | VK-14, VK-44 |
| Module | `test_manifest_reader_ignores_unknown_fields_and_rejects_newer_schema` (sẽ thêm cùng bộ đọc manifest) | thư mục tạm | VK-31 |
| Regression | `test_regression_translucent_text_leaves_no_hole`, `test_regression_font_found_from_other_working_directory`, `test_regression_golden_mid_and_last_frame` (đã có) | font giả | VK-05, VK-18, VK-29 |

Bốn ca "sẽ thêm" thuộc các task nêu trong ngoặc; tài liệu này chỉ chốt hợp đồng của chúng.

## 9. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-01 | Mục 1 (tất định, thời gian), mục 3 (`Ctx` chỉ đọc) | `test_scene_frame_is_pure_function_of_t` |
| VK-03 | Mục 1 (khổ khung, số khung), mục 2 (`Composition`) | `test_composition_frame_count_and_time` |
| VK-04 | Mục 1 (tọa độ số thực), cổng `Transform` | `test_affine_translate_keeps_float_position` |
| VK-05 | Mục 1 (alpha thẳng, khung đục), cổng `Canvas`, `TextRenderer` | `test_core_text_alpha_leaves_no_hole` |
| VK-42 | Mục 4 (cây lỗi) | `test_vidkit_error_carries_context` |
| VK-44 | Mục 3 (`Ctx`), mục 5.4 (sổ đăng ký theo thể hiện) | `test_no_module_level_state_or_instances` |
| VK-47 | Mục 5.1 điểm 6 | `test_layer_contract_for_every_layer_kind` |
| VK-49, VK-50 | Mục 5.1 (lớp trừu tượng, bố cục) | `test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed`, `test_layout_one_level_per_directory_and_size_limits` |

## 10. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py` và các script cũ) | Chỗ trong hợp đồng này | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| Hằng `W, H, FPS = 1080, 1920, 30` | `Composition` (mục 2) | Mặc định kênh giữ 1080 × 1920, 30 fps; không còn là hằng toàn cục |
| `SAFE_L, SAFE_R, TITLE_CY, SUB_BOTTOM, FOCUS_Y` | `Theme` (`safe_left`, `safe_right`, `title_y`); `SUB_BOTTOM` và `FOCUS_Y` để `fx` và `qa` quyết (EPIC-009D, 009I) | Giữ giá trị 120, 960, 400; lớp chữ không chồng dải phụ đề |
| `_PROT`, `_CTX`, `VIOLATIONS`, `ORIENT` (trạng thái chung) | `Ctx` (mục 3) và `Finding` ở `qa` | Khung không phụ thuộc thứ tự dựng (VK-01); lỗi hhậu quả của trạng thái chung đã gặp ở video 07 |
| `sys.exit('…')` trong thư viện | `VidkitError` có cách sửa (mục 4) | Thư viện không thoát tiến trình; chỉ `project` quyết mã thoát |
| `FONTS` lấy từ biến môi trường | `FontSource` (mục 5.2) | Tìm font theo vị trí của mã, không theo thư mục làm việc (lỗi đã gặp trên Windows) |
| `BG`, màu nền ảnh gán tay (`SW.bg`) | `Picture.backdrop` (mục 2) | Màu nền khung lấy theo ảnh (yêu cầu owner, VK-07) |
| `subprocess` rải rác | `media` (SAD §4) | Một chỗ gọi ffmpeg; đường dẫn đa hệ điều hành |
| Manifest của `build.py` (D-056) | mục 6 | Giữ trường guard cần khi thay `build.py` |

## 11. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Làm tròn thời lượng cảnh theo giọng; quy ước khi nhiều lớp chồng độ trong suốt | EPIC-009C (`scene`) | Skeleton chỉ có một cảnh |
| Có thêm `Span` và `Rect` vào `core/models` hay để ở `scene` | EPIC-009B và EPIC-009C | Skeleton bỏ `Rect` vì chưa dùng |
| `Finding` ở `qa` hay `core` | EPIC-009I | `project` hiện nhập nó từ `qa` |
| Dung sai khi so khung giữa Windows và Linux | EPIC-009R | Ảnh vàng skeleton so từng byte trên một máy |
| Phiên bản Python tối thiểu thấp hơn 3.12 | khi có nhu cầu | `pyproject.toml` ghi 3.12 theo CI |

## 12. Chờ và tiếp theo
- **Chờ:** rà soát độc lập (D-070); owner xem cùng bộ thiết kế ở EPIC-009L.
- **Tiếp theo:** EPIC-009B, thiết kế `core`, theo các quy ước ở đây.
