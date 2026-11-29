# D-178 — `vidkit`: một danh mục khóa cho `scenes.json` sinh ra bộ kiểm, giản đồ JSON và tài liệu khóa; một cảnh được tách ra tệp riêng

**Scope:** [EPIC-029](../../Tasks/epics/EPIC-029_vidkit-scene-file-authoring/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** Trợ lý, trong phạm vi bộ công cụ đã duyệt ở [D-067](D-067_video-toolkit-vidkit-python.md). Riêng ba lớp dữ liệu mới thêm vào danh sách ngoại lệ `VK-49` (§3.6) cần owner duyệt (D-072, Q-038); owner đã duyệt (SRC-522).

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🤖 Assistant decision | trong phạm vi đã duyệt: trợ lý quyết, ghi lại và báo owner |
| ❓ Open | chặn giai đoạn có tên cho tới khi được trả lời |

## 1. Context
- ✅ Fact (đo 2026-11-29 trên `main` `27711f60`): 21 tệp `scenes.json` thật; các dự án lớn dài 5.790 đến 7.221 dòng (`VP-012`, `VP-013`, `VP-021`, `VP-022`). Tệp do AI viết tay theo bảng chữ ở [USAGE §4](../../tools/vidkit/docs/USAGE.md).
- ✅ Fact: khóa của mỗi hiệu ứng nằm rải ở nhiều nơi không khớp nhau: `FX_FIELDS` trong `tools/vidkit/vidkit/project/impl/scene_file_reader.py` (chỉ có tên); các lần đọc `s.get("...")` trong cùng tệp; các lần đọc `spec.extra`, `options_of(...)`, `plate_options`, `card_factory`, `gap_factories` ở các nhà máy lớp (`layer_factories.py` dòng 40, 58, 93, 319, 323, 363 đến 367); và bảng chữ ở USAGE §4. FX-26 đến FX-29 chỉ đi qua `BaseLayerSpec` (`scene_file_reader.py` dòng 258).
- ✅ Fact (quét 21 tệp bằng `SceneFileReader._parse_and_validate`, 2026-11-29): 15/21 dự án có cảnh báo "unknown key", **474 cảnh báo sai** trên khóa có tài liệu và có người đọc: `y` và `size` của FX-07 (193 + 193), FX-09 (16 + 14), FX-10 (7 + 7); `focus`, `columns`, `split`, `slide`, `push`, `margin`, `since` của FX-16; `scale_bar`, `graticule` của FX-08; cùng `schema` ở 8 tệp (luôn bằng `1`; `version` không nơi nào đọc) và `comment` ở 1 tệp.
- ✅ Fact: lẫn trong đó là **một lỗi thật**: 23 mục FX-01 có `focus` (`VP-012_en` 2, `VP-013_en` 21) mà cả bộ đọc lẫn `PushFactory.make` (`layer_factories.py` dòng 28 đến 40) đều không đọc, nên khóa không có tác dụng. Cảnh báo đúng bị chìm trong cảnh báo sai.
- ✅ Fact (cùng lần quét): ở cấp cảnh, camera, khóa camera, tiêu đề, tiếng động, nhạc và phụ đề của 21 tệp chỉ có các khóa mà bộ đọc dùng (cảnh: `name`, `source`, `cameras`, `layers`, `title`, `subtitles`, `subtitle`, `sfx`, `music`; camera: `picture`, `keys`, `ease`, `through`; khóa: `t`, `x`, `y`, `w`; tiêu đề: `text`, `at`, `until`, `size`; tiếng động: `id`, `at`, `until`, `seconds`, `loop`, `fade`; nhạc: `id`, `below_db`, `from`, `until`, `fade`, `continue`; phụ đề: `size`, `bottom`), nên kiểm khóa lạ ở các cấp này không thêm cảnh báo nào.
- ✅ Fact: `float()`/`int()` trong bộ đọc ném `ValueError` thô khi giá trị sai kiểu, và các lệnh chỉ bắt `(VidkitError, OSError)`, nên người dùng thấy traceback.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Sửa tay `FX_FIELDS` cho đủ | Nhỏ, hết cảnh báo sai | Vẫn nhiều nơi; lần thêm khóa sau lại lệch; không có giản đồ | §1 |
| B. Thêm thư viện `jsonschema` và viết giản đồ tay | Kiểm chuẩn | Thêm gói (owner quyết, D-116); giản đồ tay thành thêm một nơi | `test_tests_and_code_use_only_the_standard_library_and_pillow` |
| **C. Một danh mục khóa có kiểu (dữ liệu Python) sinh ra bộ kiểm, giản đồ JSON và tài liệu khóa; test hai chiều với mã** | Một nguồn sự thật; không thêm gói; test bắt được lệch | Phải chép ý nghĩa khóa từ USAGE sang danh mục một lần | Nguyên tắc 2, 3 |

Tách tệp: **E. một mục của `scenes` có thể là `{"include": "<tệp>"}`** (chọn) so với D. giữ một tệp (tệp 7.000 dòng) và F. đọc cả thư mục theo tên (thứ tự ngầm, dễ sai).

## 3. Decision
🤖 Chọn **C** và **E**.

### 3.1 Danh mục khóa (`VK-98`)
- Tệp mới `tools/vidkit/vidkit/project/models/scene_keys.py`: lớp `KeySpec` (frozen dataclass: `name: str`, `kind: str`, `doc: str`, `default: object = None`, `choices: tuple[str, ...] = ()`, `converted: bool = False`), hằng `KINDS` (tuple chuỗi) và các bảng `TOP_KEYS`, `SCENE_KEYS`, `CAMERA_KEYS`, `CAMERA_KEY_KEYS`, `TITLE_KEYS`, `SUBTITLE_KEYS`, `SFX_KEYS`, `MUSIC_KEYS`, `COMMON_LAYER_KEYS`, mỗi bảng là `tuple[KeySpec, ...]`.
- Khóa của hiệu ứng: `fx_keys_core.py` (FX-01 đến FX-07) và `fx_keys_rich.py` (FX-08 đến FX-29) cùng thư mục, mỗi tệp một tuple các cặp `(mã FX, tuple[KeySpec, ...])`; `scene_keys.FX_KEYS` là tuple ghép hai tuple đó, **không phải dict** (test `test_no_module_level_state_or_instances` từ chối `dict` ở cấp module; tuple các giá trị đông cứng được phép, như `FX_FIELDS` hiện nay). Hàm `fx_keys(fx: str) -> tuple[KeySpec, ...]` trả khóa của một FX (rỗng nếu không biết). Mỗi tệp dưới 400 dòng.
- `KINDS`:

| `kind` | Nhận | Ví dụ |
| :--- | :--- | :--- |
| `number` | `int` hoặc `float`, không nhận `bool` | `0.6` |
| `integer` | `int`, không nhận `bool` | `64` |
| `bool` | `true` / `false` | `true` |
| `string` | chuỗi | `"VA-01"` |
| `rgb` | danh sách 3 số nguyên 0 đến 255 | `[222, 180, 90]` |
| `box` | danh sách 4 số | `[0.1, 0.2, 0.9, 0.8]` |
| `point` | danh sách 2 số | `[0.5, 0.45]` |
| `moment` | số, `"end"`, `{"say": chuỗi, "plus": số}` (`plus` tùy chọn) hay `{"scene": chuỗi, "at": moment}` | `{"say": "Look"}` |
| `span` | danh sách 2 `moment` | `[0, "end"]` |
| `list` | danh sách bất kỳ | `[...]` |
| `object` | từ điển bất kỳ | `{...}` |
| `any` | mọi giá trị (khóa nhiều dạng, như `fade` là số hay `[vào, ra]`) | |

- Mọi giá trị còn có thể là `{"$lang": {...}}`: `localize` chạy trước khi kiểm.
- `doc`: một câu tiếng Việt chép từ USAGE §4. `default`: giá trị mà bộ đọc hay nhà máy lớp dùng khi thiếu khóa; **chỉ ghi khi đọc được trong mã** (`s.get("k", <mặc định>)` hay tham số mặc định của lớp hiệu ứng), không thì `None` và `doc` không nêu số. `converted=True` khi bộ đọc gọi `float()`/`int()`/`tuple()` trên khóa đó.
- Khóa mới được nhận: `comment` (`any`, bị bỏ qua) ở cấp tệp, cảnh và lớp; `schema` (`integer`, bí danh của `version`; có cả hai thì `version` thắng, như mã hiện nay) và `$schema` (`string`, đường dẫn giản đồ cho trình soạn thảo) ở cấp tệp.
- **Không** thêm `focus` vào FX-01: khóa không có tác dụng, cảnh báo phải còn (Q-037).

### 3.2 Bộ kiểm dùng danh mục
- Tệp mới `tools/vidkit/vidkit/project/impl/scene_key_checker.py`: hàm `check_keys(data, keys, file, scene, idx, diags)` (khóa lạ, kèm gợi ý `difflib` như hiện nay) và `check_kinds(data, keys, file, scene, idx, diags)` (kiểu). `scene_file_reader.py` gọi hai hàm này ở mọi cấp (tệp, cảnh, camera, khóa camera, tiêu đề, phụ đề, tiếng động, nhạc, lớp) và lấy `TOP_KEYS`, `COMMON_LAYER_FIELDS`, `FX_FIELDS` từ danh mục (giữ tên cũ).
- Sai kiểu trên khóa `converted=True` là **lỗi** (`Diagnostic("error", ...)`, gom chung với các lỗi khác, ném `VidkitError` có `fix`), vì nếu để qua thì `float()` ném traceback. Sai kiểu trên khóa khác là **cảnh báo**. Kiểm kiểu chạy trước bước dựng spec của lớp đó; lớp có lỗi kiểu không được dựng (thay bằng `BaseLayerSpec(fx)`) để các lỗi khác vẫn được gom đủ.
- Test 21 dự án thật: **0 lỗi**, **0 cảnh báo kiểu**, và cảnh báo khóa lạ chỉ còn đúng 23 cái FX-01 `focus` ở `VP-012_en`, `VP-013_en`.
- Test hai chiều với mã (quét AST): (a) mọi chuỗi khóa đọc trong `scene_file_reader.py` (`s.get("k")`, `s["k"]`, `"k" in s`) và trong các nhà máy lớp (`spec.extra.get("k")`, `spec.get("k")`, `spec["k"]`, `spec.k` trên spec có `extra`, và tên trong `options_of(...)`, `plate_options`, `card_factory`, `gap_factories`) phải có trong danh mục của FX đó; (b) mọi khóa của danh mục phải được đọc ở một trong các nơi đó, trừ danh sách miễn ghi rõ trong test (`comment`, `$schema`, `schema`, khóa chỉ để lint như `map`). Một test thứ ba: với mỗi FX, dựng spec từ `{"fx": "<mã>"}` và so trường của spec với `default` của danh mục ở các khóa mà spec có trường cùng tên.

### 3.3 Giản đồ JSON và lệnh `video-describe` (`VK-98`)
- `tools/vidkit/vidkit/project/impl/scene_schema.py`: `scene_file_schema() -> dict` và `scene_schema() -> dict`, JSON Schema draft 2020-12 sinh từ danh mục. Lớp có `fx` dùng `allOf` các khối `if {"properties": {"fx": {"const": "FX-nn"}}} then {...}`. Không `additionalProperties: false` (khóa lạ là cảnh báo của bộ kiểm). Mỗi thuộc tính nhận kiểu của nó hoặc `{"$ref": "#/$defs/lang"}`. Mục của `scenes` là cảnh hoặc `{"include": string}`.
- Lệnh `video-describe [FX-nn ...] [--all] [--markdown] [--schema <thư mục>] [--json]`: in bảng khóa (`khóa`, `kind`, `mặc định`, `ý nghĩa`); `--markdown` in Markdown; `--schema` ghi `scenes.schema.json` và `scene.schema.json` (`json.dumps(indent=2, ensure_ascii=False, sort_keys=True)` để ổn định).
- Tệp sinh ra nằm trong Git: `tools/vidkit/docs/schema/scenes.schema.json`, `scene.schema.json`, `tools/vidkit/docs/fx/KEYS.md`. Test sinh lại và so; khác là đỏ.
- USAGE §4: bảng khóa từng FX thay bằng liên kết tới `KEYS.md` và lệnh `video-describe`; các gạch đầu dòng hướng dẫn giữ nguyên.

### 3.4 Tách cảnh ra tệp (`VK-99`)
- Một mục trong mảng `scenes` có thể là `{"include": "<đường dẫn>"}` (thêm được `comment`). Đường dẫn tương đối, viết bằng `/`, phải nằm **trong thư mục của tệp chứa nó** (không `..`, không đường dẫn tuyệt đối; sai là lỗi). Tệp con chứa một cảnh (object) hay một danh sách cảnh. Tệp con không được có `include` (lỗi). `include` không được nằm trong `$lang` (lỗi).
- Tệp mới `tools/vidkit/vidkit/project/impl/scene_includes.py`: `resolve_includes(raw: dict, main: Path) -> tuple[dict, tuple[tuple[str, Path], ...]]` trả dữ liệu đã gộp và bảng `(tên cảnh, tệp gốc)`; `include_files(main: Path) -> tuple[Path, ...]` (dùng cho manifest; tệp hỏng hay thiếu thì trả những tệp đọc được, không ném). `SceneFileReader.read` gọi `resolve_includes` **trước** `localize`; `localize` chạy cho từng cảnh với `file=` là tệp gốc của cảnh đó; diagnostic của một cảnh có `file` là tệp gốc của nó, và `_report_diagnostics` ghi tệp của từng diagnostic.
- Manifest (`json_build_manifest.py`): hàm mới `scenes_digest(main: Path) -> str`. Không có tệp con: bằng `_hash(main)` (manifest cũ không bị `MANIFEST-STALE`). Có tệp con: SHA-256 của `main_bytes + b"\0" + rel1.encode("utf-8") + b"\0" + child1_bytes + b"\0" + rel2...`, mỗi `*_bytes` đã đổi `\r\n` thành `\n`, `rel` là đường dẫn như viết trong `include`; lấy 12 ký tự đầu. Ghi và kiểm đều gọi hàm này cho đầu vào `scenes`. Khi kiểm, tệp con thiếu hay JSON hỏng cho kết quả khác băm (tức `MANIFEST-STALE`), **không bao giờ ném** (vì `video-next` gọi nó). Giản đồ manifest không đổi.
- Lệnh `video-scenes-split <dự án> [--dir scenes] [--force] [--json]`: làm trên dữ liệu thô (trước `localize`); ghi mỗi cảnh ra `<dir>/<tên cảnh>.json` (indent 2, `ensure_ascii=False`), viết lại `scenes.json` với mục `include`, giữ mọi khóa khác và thứ tự; không ghi đè tệp có sẵn trừ khi `--force`; từ chối khi `scenes.json` đã có `include`, và khi `inputs.scenes` của dự án trỏ ra tệp ngoài thư mục dự án (tệp của dự án khác: phải tách ở dự án đó). Test: với **mọi** ngôn ngữ mà tệp có trong `$lang` hay `phrases`, `SceneFileSpec` đọc trước và sau khi tách bằng nhau.
- Dự án ngôn ngữ thứ hai trỏ `inputs.scenes` vào tệp của dự án đầu vẫn chạy, vì đường dẫn tệp con tính từ tệp chính.

### 3.5 Không thay đổi
Đầu ra dựng (khung, âm, manifest của dự án không dùng `include`) giữ nguyên từng byte. Lỗi hiện có vẫn là lỗi; thêm lỗi chỉ cho sai kiểu trên khóa được chuyển kiểu (trước đây là traceback) và cho `include` sai.

### 3.6 Danh sách ngoại lệ `VK-49` cần owner
Ba lớp dữ liệu mới, frozen dataclass không hành vi: `project.KeySpec`, `project.DescribeOptions`, `project.SplitOptions`. ❓ Chờ owner duyệt (Q-038, cùng câu hỏi với `project.StoryboardOptions` của D-180); các task thêm chúng bị chặn tới lúc đó.

## 3a. Kiểm theo nguyên tắc dự án
| Nguyên tắc | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | Số đo §1 lấy từ lần quét ngày 2026-11-29 |
| 2 One source of truth | ✅ | Danh mục là nơi duy nhất; giản đồ và `KEYS.md` sinh ra và được test |
| 3 Mechanism over memory | ✅ | Test hai chiều, test mặc định, test tệp sinh ra, test 21 dự án |
| 6 Smallest end-to-end first | ✅ | Không thêm gói; tệp cũ chạy như cũ |
| 8 Human gates never bypassed | ✅ | Danh sách `VK-49` và FX-01 `focus` để owner |
| 12 Remake, never copy | không đụng, vì chỉ là mã và tài liệu của bộ công cụ | |
| Reversible | ✅ | Gỡ được bằng revert; không tiền, tài khoản hay đăng bài |

## 4. Consequences
- `SPEC.md` có `VK-98`, `VK-99`; `CONTRACTS.md`, `USAGE.md`, `modules/project.md` và hướng dẫn `use-vidkit` đổi trong task triển khai.
- Thêm một khóa cho hiệu ứng từ nay là thêm một `KeySpec` rồi chạy `video-describe --markdown` và `--schema`; test đỏ nếu quên.
- [EPIC-026](../../Tasks/epics/EPIC-026_vidkit-qc-and-handoff/README.md) cũng sửa manifest: §3.4 không đổi giản đồ manifest, chỉ cách tính một băm.


Hàng SPEC (task triển khai thêm vào `tools/vidkit/docs/SPEC.md` cùng commit với test của nó):
```text
| VK-98 | Một danh mục khóa có kiểu (`KeySpec`, `project/models/scene_keys.py`) là nguồn duy nhất của khóa `scenes.json`: bộ đọc kiểm khóa lạ và kiểu ở mọi cấp từ nó (sai kiểu ở khóa được chuyển kiểu là lỗi có `fix`, không traceback); giản đồ JSON `docs/schema/*.json`, `docs/fx/KEYS.md` và lệnh `video-describe` sinh ra từ nó | D-178 | Test: 21 dự án thật chỉ còn cảnh báo thật; test hai chiều khóa và mã; test mặc định; tệp sinh ra so byte | M4 · B |
| VK-99 | Một mục `scenes` có thể là `{"include": "<tệp>"}` (trong thư mục của tệp chứa nó, không lồng); lỗi nêu tệp con; băm đầu vào `scenes` của manifest gồm tệp con và bằng băm cũ khi không có tệp con; `video-scenes-split` tách không đổi `SceneFileSpec` | D-178 | Test: tách và chưa tách cho cùng spec ở mọi ngôn ngữ; manifest cũ không `MANIFEST-STALE`; tệp con thiếu là `MANIFEST-STALE`, không ném | M4 · B |
```

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-038 | Thêm `project.KeySpec`, `project.DescribeOptions`, `project.SplitOptions` (D-178) và `project.StoryboardOptions` (D-180) vào danh sách ngoại lệ `VK-49`? | `EPIC-029A`, `029E`, `029G`, `EPIC-031B` | 2026-11-29 |
| Q-037 | FX-01 `focus` ở `VP-012_en`, `VP-013_en`: bỏ khóa khỏi hai tệp, hay làm FX-01 đẩy về điểm đó (đổi hình đã duyệt)? Không chặn epic: cảnh báo hiện ra, hình không đổi | Không | 2026-11-29 |

## 6. Review log (code rules §7, rà thiết kế)
- **2026-11-29, vòng 1** (phiên có ngữ cảnh riêng, cùng loại model): FAIL, không lỗi chặn; 9 cần sửa: `dict` ở cấp module; test đủ khóa chỉ quét bộ đọc và một chiều; mặc định chép tay; sai kiểu thành traceback; chưa đo khóa ở cấp cảnh; `moment` thiếu dạng `{"scene", "at"}`; tệp gốc của lỗi trong tệp con; giới hạn đường dẫn không có gốc repo; cách băm chưa định rõ và không được ném; tệp bộ đọc gần 400 dòng. Đã sửa tất cả trong bản này (§1, §3.1 đến §3.4); các điểm nhỏ (đếm lớp, Q-038, tách trên dữ liệu thô, mọi ngôn ngữ, `inputs.scenes` của dự án khác, `include` trong `$lang`, `version` thắng `schema`) cũng đã sửa. Chưa rà lại.
