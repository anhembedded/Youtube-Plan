# EPIC-041B — Mô-đun `timeline`: kiểu giá trị, đọc tệp, giải giây, khung tỷ lệ, biên dịch xuống dữ liệu cảnh

**Status:** ✅ Done (2026-12-04)
**Task type:** Execution
**Reasoning demand:** High — mô-đun mới, đồ thị tham chiếu, hình học khung, phải đúng ngữ nghĩa chuyển cảnh của `SequentialScene`
**Readiness:** Ready — thiết kế v0.3 sau hai vòng rà ([timeline.md §10](../../../../tools/vidkit/docs/modules/timeline.md)); không còn lựa chọn của owner
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🔴 — biên dịch sai thì mọi video mới sai giờ hoặc sai khung
**Size:** M — một mô-đun thuần, khoảng 8–10 tệp mã, test unit và module
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041A

---

## 1. Context and problem

### 1.1 Context
Thiết kế [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) v0.3 đặt mô-đun thuần `timeline`: đọc `timeline.json`, tính giây mọi clip, đổi khung `0..1` thành hộp ảnh, biên dịch xuống dữ liệu cảnh dạng `scenes.json` và danh sách âm thanh, dòng phụ đề. Task này chỉ làm mô-đun thuần; luật `TL-nn` và bảng là EPIC-041D, nối vào `project` là EPIC-041C.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa có mã đọc và giải giây của `timeline.json` | Video mới không có gốc thời gian (PRO-013 PRB-1) | CR-1, CR-2, CR-4 |
| PRB-2 | Chưa có mã đổi khung tỷ lệ thành camera | Tệp vẫn phải ghi pixel (PRO-013 PRB-2) | CR-3 |
| PRB-3 | Giờ trong lớp phải theo clip mà không viết lại khóa | Lớp chồng hiện sai giây (rà soát vòng 2 B-1) | CR-5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/timeline.md` | §1, §2.1–§2.3, §3, §4.1, §4.2, §4.4, §4.5, §4.6, §5, §6, §7 | Authoritative | v0.3, 2026-12-04 |
| `tools/vidkit/docs/schema/timeline.schema.json` | toàn tệp (khóa, khóa bắt buộc theo track) | Authoritative | 2026-12-04 |
| `tools/vidkit/docs/SPEC.md` | dòng VK-162, VK-163, VK-164, VK-166 | Authoritative | 2026-12-04 |
| `.agents/rules/vidkit-code-rules.md` | §1, §1b, §1c, §2, §3, §5, §9 | Authoritative | hiện hành |
| `tools/vidkit/vidkit/scene/impl/sequential_scene.py` | lớp `SequentialScene` (ô, `joins`, `_check_joins` dòng 56-63, 109-114) | Reference | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/factory_helpers.py` | `span_of` dòng 51-56 | Reference | `main` 2026-12-04 |
| `tools/vidkit/tests/module/architecture/test_dependencies.py` | `PURE` dòng 14 | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/tests/module/architecture/test_classes.py` | `DATA_ALLOWLIST` (dòng 13-77): mọi lớp trong `models/` phải có tên ở đây; 11 mục của task này owner đã duyệt 2026-12-04 (§4.3) | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/docs/schema/examples/timeline.pilot01-excerpt.json`, `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.json` | toàn tệp (dữ liệu thật để test module) | Reference | 2026-12-04 |
| `Docs/VOCABULARY/README.md` | §4 "Timeline dựng", "Clip và track" | Authoritative | hiện hành |

### 1.4 Scope
- **In-scope:** gói `tools/vidkit/vidkit/timeline/` (`__init__.py`, `models/`: `EditTime`, `EditFrame`, `EditClip`, `EditTrack`, `EditPicture`, `EditTimeline`, `EditDefaults`, `PlacedClip`, `EditIssue`, `CompiledEdit`, `TimelineError`; `contracts/`: `KeyCatalogue`, `EditParser`, `EditResolver`, `EditChecker` (chỉ khai), `EditCompiler`; `impl/`: `JsonEditParser`, `GraphEditResolver`, `RatioFrameFitter`, `SceneEditCompiler`); thêm `timeline` vào `PURE`; test `tests/unit/timeline/`, `tests/module/timeline/` (có `__init__.py`); fake `tests/fakes/` cho `KeyCatalogue`; dòng VK-162, 163, 164, 166 đổi `S` → `B`; cập nhật §6, §8 của thiết kế nếu tên test đổi.
- **Out-of-scope:** luật `TL-01..TL-14` trừ những luật bộ giải phải báo để chạy được (`TL-05` id lạ hoặc vòng, `TL-09` giây âm) — phần còn lại ở EPIC-041D; `EditTable`, lệnh `video-timeline` (D); mọi tệp dưới `vidkit/project/` (C); bộ vẽ, hiệu ứng, lint.
- **Invariants to preserve:** `timeline` thuần: không `os`, `sys`, `subprocess`, `pathlib` I/O, `shutil`, `tempfile`; chỉ nhập `core` (qua `from vidkit.core import ...`); gốc mô-đun chỉ có `__init__.py`; lớp có hành vi là `abc.ABC` trong `contracts/` + cài ở `impl/`; kiểu giá trị là `@dataclass(frozen=True)` trong `models/`, bảng dùng bộ cặp hoặc `MappingProxyType`; `CompiledEdit` chỉ chứa kiểu Python thuần, không kiểu của `project`; tệp ≤ 400 dòng, hàm ≤ 40 dòng; tên, docstring, chú thích tiếng Anh, docstring công khai có ví dụ chạy được; `__all__`; không `print`; lỗi là `TimelineError(VidkitError)` có `pointer` JSON và `fix`; không hằng số kênh (khung, độ dài chuyển cảnh, đường cong, mức nhạc đến qua `EditDefaults`); không gói mới.

## 2. Evaluation criteria
Dùng CR-1..CR-5 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. `JsonEditParser` đọc ví dụ trong `docs/schema/examples/` và nháp Pilot 01 thành `EditTimeline`; khóa lạ báo `pointer` và gợi ý gần đúng; khóa lạ trong `layer` hỏi `KeyCatalogue` (VK-162, CR-1).
- [x] 2. `GraphEditResolver` giải `after`/`with`/`plus`, bỏ `start` trên track `video`, độ dài tệp, `"end"`; độ dài video chỉ từ track `video`; id lạ hoặc vòng là `TL-05` kèm chuỗi id; giây âm là `TL-09` (VK-163, CR-2, D-212).
- [x] 3. `RatioFrameFitter`: phủ theo tỷ lệ khung, dời vào trong ảnh, `focus` + `zoom`, `anchor`, `move` thừa kế khóa thiếu từ `frame`; hộp lớn hơn ảnh là lỗi `TL-07` (VK-164, CR-3).
- [x] 4. `SceneEditCompiler` ra `CompiledEdit`: một cảnh cho mỗi clip `video`, camera tỷ lệ với `through` = giây chuyển cảnh ra, lớp nền không có `span`, `join` của cảnh là chuyển cảnh vào, overlay vào cảnh chứa nó kèm `times` (chỉ số lớp, độ dời, độ dài), `spans`, `voice`, `sounds`, `lines`, `seconds`, `table` (VK-166, CR-5).
- [x] 5. Test mức unit và module có tên `test_vk162_*`, `test_vk163_*`, `test_vk164_*`, `test_vk166_*` theo §6 thiết kế; kiểm kiến trúc xanh với `timeline` trong `PURE`; VK-162, 163, 164, 166 đổi sang `B` (code rules §3.3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** thiết kế `timeline.md` v0.3 (OPT-B của PRO-013): mô-đun thuần biên dịch xuống dữ liệu cảnh hiện có; giờ trong lớp theo clip bằng bảng `times` (không viết lại khóa).
- **Rationale:** dùng lại bộ vẽ, lint, mix (CR-5); một gốc thời gian (CR-4); hai vòng rà soát độc lập đã đóng mọi lỗi chặn.
- **Decision / authority reference:** D-211, D-212, D-213; `timeline.md` v0.3 §10.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/timeline/`, `tests/module/timeline/` | Viết test thất bại trước: bất biến `EditTime`, `EditFrame`; giải tham chiếu, vòng, giây âm; phủ khung; biên dịch ví dụ | Test đỏ, có tên VK |
| 2 | `vidkit/timeline/models/`, `tests/module/architecture/test_classes.py` `DATA_ALLOWLIST` | Viết kiểu giá trị và `TimelineError` theo §2.1; thêm 11 mục vào danh sách (owner đã duyệt 2026-12-04, §4.3) | Test bất biến và `test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed` xanh |
| 3 | `vidkit/timeline/contracts/` | Khai 5 cổng theo §2.2 | Kiểm kiến trúc (cổng là `abc.ABC`) xanh |
| 4 | `vidkit/timeline/impl/json_edit_parser.py` | Đọc `Mapping` theo giản đồ, `pointer` JSON, `difflib`, hỏi `KeyCatalogue` cho `layer` | tiêu chí 1 |
| 5 | `vidkit/timeline/impl/graph_edit_resolver.py` | Đồ thị, sắp topo, `"end"` giải sau cùng | tiêu chí 2 |
| 6 | `vidkit/timeline/impl/ratio_frame_fitter.py` | Thuật toán §4.5 với `picture_sizes`, `frame_size` | tiêu chí 3 |
| 7 | `vidkit/timeline/impl/scene_edit_compiler.py` | Các bước §4.4 (1–8), `EditDefaults` cho chuyển cảnh và đường cong | tiêu chí 4 |
| 8 | `tests/module/architecture/test_dependencies.py` | Thêm `"timeline"` vào `PURE` | Kiểm kiến trúc xanh |
| 9 | `docs/SPEC.md`, `docs/modules/timeline.md` §6–§8, `docs/modules/README.md` | VK-162, 163, 164, 166 → `B`; ghi tên test thật | tiêu chí 5 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp nào sắp quá 400 dòng thì tách theo việc (ví dụ `scene_edit_compiler.py` tách phần âm thanh, phụ đề sang `edit_sound_compiler.py` sau cùng một cổng). Tên test khác §6 thì sửa §6 trong cùng commit.
- **Đã duyệt (owner, chat 2026-12-04: *"Duyet. ban update luon cho nay"*):** thêm đúng 11 mục vào `DATA_ALLOWLIST` ở bước 2, cùng commit với các lớp: `timeline.EditTime`, `timeline.EditFrame`, `timeline.EditClip`, `timeline.EditTrack`, `timeline.EditPicture`, `timeline.EditTimeline`, `timeline.EditDefaults`, `timeline.PlacedClip`, `timeline.EditIssue`, `timeline.CompiledEdit` với lý do `"immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)"`, và `timeline.TimelineError` với lý do `"exception (EPIC-041B, VK-42; owner 2026-12-04)"`. Không thêm trước khi lớp có thật (test báo mục thừa).
- **Stop conditions:** cần thêm lớp nào khác vào `DATA_ALLOWLIST` ngoài 11 mục trên (cần owner); cần nhập `project`, `scene`, `fx`, `audio` từ `timeline`; cần gói mới; thấy ngữ nghĩa chuyển cảnh của `SequentialScene` khác §4.4 bước 2: dừng, đổi `Readiness` về `Blocked`, trả về thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/timeline/**` | Mô-đun mới |
| `tools/vidkit/tests/unit/timeline/`, `tests/module/timeline/`, `tests/fakes/` | Test và fake |
| `tools/vidkit/tests/module/architecture/test_dependencies.py`, `test_classes.py` | `PURE`, `DATA_ALLOWLIST` |
| `tools/vidkit/docs/SPEC.md`, `docs/modules/timeline.md`, `docs/modules/README.md` | Mức `B`, tên test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python3 -m unittest discover -s tests/unit/timeline -t . -k vk162` | OK | 11 test `test_vk162_*` + 2 test module (ví dụ, nháp Pilot 01, tập khóa giản đồ hai chiều); OK, 2026-12-04 | Đạt |
| 2 | `cd tools/vidkit && python3 -m unittest discover -s tests/unit/timeline -t . -k vk163` | OK | 10 test `test_vk163_*`; OK, 2026-12-04 | Đạt |
| 3 | `cd tools/vidkit && python3 -m unittest discover -s tests/unit/timeline -t . -k vk164` | OK | 7 test `test_vk164_*`; OK, 2026-12-04 | Đạt |
| 4 | `cd tools/vidkit && python3 -m unittest discover -s tests/module/timeline -t .` | OK, ví dụ và nháp Pilot 01 biên dịch được | `tests/module/timeline`: 10 test OK (ví dụ, nháp Pilot 01 75 clip, ô `SequentialScene` thật), 2026-12-04 | Đạt |
| 5 | `cd tools/vidkit && python3 run_tests.py --changed` và `python3 -m unittest discover -s tests/module/architecture -t .`, rồi `python3 .github/scripts/check_docs.py` | OK | Kiểm kiến trúc 26 test OK (có truy vết VK-162/163/164/166, `PURE`, `DATA_ALLOWLIST`); `run_tests.py --changed` (2026-12-04, 8 phút): module, 146 test tích hợp, 61 test hồi quy OK; `check_docs.py` OK | Đạt |

- **Independent review:** gộp vào rà mã EPIC-041F (quy tắc mã §7: một lần rà cho tối đa ba task).

## Notes (written when done)
- Mô-đun thuần `tools/vidkit/vidkit/timeline/` (2026-12-04): 6 cổng (5 theo thiết kế **và** `FrameFitter`, cổng thứ sáu do `RatioFrameFitter` phải cài một lớp trừu tượng, quy tắc mã §1b; `EditChecker` chỉ khai, cài ở EPIC-041D), 4 lớp cài (`JsonEditParser`, `GraphEditResolver`, `RatioFrameFitter`, `SceneEditCompiler`), 11 kiểu giá trị theo `DATA_ALLOWLIST` (đúng 11 mục owner đã duyệt, không thêm mục nào khác). Thiết kế `timeline.md` cập nhật v0.4 (§2.1 `EditFrame` khóa không ghi là `None` để `move` thừa kế; §2.2 `FrameFitter`; §7 tên test thật; §9).
- Test: unit `tests/unit/timeline/` (28), module `tests/module/timeline/` (10), fake `tests/fakes/timeline.py`; kiểm kiến trúc 26 test xanh với `timeline` trong `PURE`; `VK-162`, `VK-163`, `VK-164`, `VK-166` đổi `S` → `B`. Nháp Pilot 01 (75 clip) đọc bằng danh mục khóa thật (`scene_keys`, `canonical_fx`) và giải được với độ dài giả 3 s mỗi câu.
- **Lệch nhỏ so với hợp đồng, ghi rõ:** (1) `CompiledEdit.scenes` có thêm khóa `join` ở cảnh từ thứ hai (chuyển cảnh vào cảnh đó) — khóa này không thuộc `scenes.json`, EPIC-041C đổi nó sang `SceneSpec.join`; (2) camera luôn có hai khóa (`t=0` và `t="end"`), bằng nhau khi không có `move`; (3) `through` chỉ ghi khi lớn hơn 0; (4) vài luật `TL-nn` được ném thẳng từ bộ đọc, bộ giải, bộ vừa khung hay bộ biên dịch (`TL-05`, `TL-07`, `TL-09`, `TL-11`, `TL-13`, `TL-14`, `TL-06`) để không biên dịch ra dữ liệu sai; EPIC-041D vẫn làm bộ kiểm trả danh sách đầy đủ.
- **Chuyển sang EPIC-041C:** việc liệt kê nhà máy lớp đọc giờ không qua `scope.at` (thiết kế §4.6) — chỉ cần khi nối `ClipMomentResolver` vào bộ dựng.
- Rà soát độc lập: gộp vào EPIC-041F (quy tắc mã §7); chưa có, nên điều gì ở đây chưa phải "Confirmed" ngoài các test đã nêu.
