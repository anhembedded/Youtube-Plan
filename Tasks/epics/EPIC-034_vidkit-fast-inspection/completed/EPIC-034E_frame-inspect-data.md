# EPIC-034E — Đọc khung bằng dữ liệu: cảnh, beat, lớp, hộp, chữ, phụ đề ở một giây

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** Medium — gom dữ liệu từ bộ dựng cảnh, ghi gốc JSON của lớp.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034D (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — hộp sai với hình thật làm người dùng tin nhầm.
**Size:** M — ba lớp dữ liệu, một khóa JSON mới, gốc lớp.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034D](../completed/EPIC-034D_frame-ranges-and-sheets.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.2

---

## 1. Context and problem

### 1.1 Context
Muốn biết ở giây t trên hình có gì, người dùng phải đọc `scenes.json` và tính tay, hoặc nhìn ảnh. `Layer.bounds` và hộp nhãn bản đồ đã có, nhưng không lệnh nào in ra, và lớp không biết mình đến từ đâu trong tệp cảnh.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người kiểm phải nhìn ảnh để biết trên khung có gì | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.2, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/project_scene_builder.py` | chỗ tạo lớp từ `scenes[i].layers[j]` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | `resolve_includes` (dòng 70 đến 87) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/contracts/scene_builder.py` | `SceneGraphBuilder.build_scene` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule._map_rects` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `StandardFrameCommand.run` (sau EPIC-034D) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/scene_model.py`, `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | `SceneSpec`; `SceneFileReader.read` (dòng 66 đến 81) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/project_video_builder.py`, `tools/vidkit/vidkit/project/models/video_build.py` | `ProjectVideoBuilder.build` (dòng 101), `BuiltVideo` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `LayerOrigin`, `LayerInfo`, `FrameInfo` trong `project/models/` và `DATA_ALLOWLIST`; `resolve_includes` trả thêm chỉ số và dạng của cảnh trong tệp; `SceneSpec.origin` (đường dẫn tuyệt đối, pointer, cờ `$lang`) và `SceneFileReader.read` giữ gốc; `ProjectVideoBuilder.build` đổi đường dẫn sang dạng tính từ `project.folder`; pointer cho tiêu đề cảnh (`/title`) và dòng nguồn; `build_scene(..., origins=None)` ở hợp đồng và `ProjectSceneBuilder`; `ProjectVideoBuilder.build` giữ bảng, `BuiltVideo.origins`; `compose_video` trả kết quả đó; `qa.ink_rects` (tách từ `_map_rects`); `--info`, `--no-image` ở `video-frame` (ghi qua `record_data` của EPIC-034D); `CONTRACTS.md`, `tools/vidkit/docs/modules/project.md`; test; tài liệu. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4. Số đo trên `VP-021_en` chạy ở thư mục làm việc chính của repo: giọng và phụ đề của nó (`voice_en.wav`, `subtitles_en.srt`) không có trong worktree. `FrameOptions` (`info`, `no_image`) trong `project/models/options.py`.
- **Out-of-scope:** luật lint mới (EPIC-034F).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Nhanh | `--info --no-image` hai giây dưới 5 giây trên `VP-021_en` (`video-frame` 2 khung đo 3,7 giây ngày 2026-11-30) | PRB-1 |
| CR-2 | Đúng với hình | Hộp khớp vùng điểm ảnh của lớp trên khung vẽ thật, sai số ≤2 điểm ảnh | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-frame --info` in khóa `frames` theo D-191 §3.2 cho mỗi giây đã chọn; `--no-image` không ghi PNG (CR-1, CR-2).
- [ ] 2. Test so hộp với khung vẽ thật, và `pointer` với dự án tách `include`; số đo thời gian trên `VP-021_en` trong Notes.
- [ ] 3. SPEC `VK-107` mốc `B`; `CONTRACTS.md`, `modules/project.md`, USAGE §2 và hướng dẫn `use-vidkit` có cờ, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.2: `--info` thêm khóa `frames`; gốc lớp đi `resolve_includes` → `SceneSpec.origin` → `build_scene(origins=)` → `BuiltVideo.origins`; pointer một dạng `"<tệp tính từ thư mục dự án>#<RFC 6901>"`, theo dạng tệp (`/scenes/<i>`, `/<i>`, rỗng) cộng `/layers/<j>`; cảnh dùng `$lang` chỉ tới cảnh. Tiêu đề cảnh có pointer `<cảnh>/title`, dòng nguồn có pointer của mục sinh ra nó; tệp ngoài dự án giữ đường dẫn tuyệt đối.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.2; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/models/`, `tests/module/architecture/test_classes.py` | Ba lớp dữ liệu đông cứng; thêm vào `DATA_ALLOWLIST` kèm lý do (Q-045, SRC-532) | Test kiến trúc đạt |
| 2 | `scene_includes.py`, `scene_model.py`, `scene_file_reader.py` | `resolve_includes` trả thêm chỉ số và dạng; `SceneSpec.origin`; `SceneFileReader.read` điền gốc | Mỗi cảnh biết tệp và pointer |
| 3 | `project/contracts/scene_builder.py`, `project_scene_builder.py`, `project_video_builder.py`, `project/models/video_build.py`, `video_build_cli.py` (`compose_video`) | `build_scene(..., origins=None)`; ghi gốc mỗi lớp; `ProjectVideoBuilder` giữ bảng; `BuiltVideo.origins` | Kiểu trả về của `build_scene` không đổi |
| 4 | `qa/impl/` | Tách `ink_rects(layer, t, ctx, size)`; `TextOverlapRule` gọi nó | Lint cũ cho cùng phát hiện |
| 5 | `video_frame_cli.py` | `--info` dựng `FrameInfo` cho từng giây (lớp đang hiện, hộp, chữ, phụ đề; `burned` và `box` theo chính sách giao D-186); `--no-image` bỏ vẽ; chế độ chữ in mỗi lớp một dòng | Dữ liệu đúng giây |
| 6 | Test | Module: hộp lớp chữ khớp vùng điểm ảnh khác nền (≤2 px); `pointer` với dự án một tệp, tệp `include` là danh sách, tệp `include` là đối tượng, cảnh đứng đầu tệp `include`; `id()` ở `video-frame` là lớp gốc; integration: `--info --no-image --json` trên dự án mẫu, không có PNG | Ca của D-191 §3.10 |
| 7 | `tools/vidkit/docs/SPEC.md` hàng `VK-107`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 8 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 9 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Một loại lớp không cho được hộp mà không đổi `core` hay `scene` ngoài `Reporter`; gốc lớp không lấy được từ bộ dựng cảnh mà không đổi định dạng `scenes.json`. Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python examples/sample-video/prepare.py` (tạo ảnh và clip của dự án mẫu, Git bỏ qua), rồi `cd tools/vidkit && python -m vidkit video-frame examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --at 2 --info --no-image --json` | Khóa `frames` có lớp, hộp, `pointer`; không có PNG | `video-frame ... --at 2 --info --no-image --json` trên `VP-901_en`: khóa `frames` có 3 lớp, hộp, `pointer` (`scenes.json#/scenes/0/layers/0`, `/title`, `/source`) và phụ đề `burned`; không có PNG, `outputs` rỗng. Test `tests/integration/test_video_frame_info.py`, `tests/module/project/test_frame_inspect.py` | Pass |
| 2 | `cd tools/vidkit && python run_tests.py`; đo `--info --no-image --at 5 20` trên `VP-021_en` | Bốn mức đạt; dưới 5 giây | `run_tests.py` (nạp raqm): unit 347, module 766, integration 72, regression 46 đạt. `--info --no-image --at 5 20` trên `VP-021_en`: 2,79; 2,78; 2,63 giây (đích dưới 5 giây) | Pass |
| 3 | `grep -n "VK-107" tools/vidkit/docs/SPEC.md`; `grep -n "\-\-info" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Mốc `B`; có dòng | `grep VK-107 SPEC.md`: mốc `B`; `--info` có trong `USAGE.md`, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/project.md`; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.2: `LayerOrigin`, `LayerInfo`, `FrameInfo` (đã thêm vào `DATA_ALLOWLIST`, Q-045); `resolve_includes` trả thêm `(chỉ số, dạng)`; `SceneSpec.origin`; `build_scene(..., origins=None)`; `BuiltVideo.origins`; `qa.ink_rects` và `TextOverlapRule` gọi nó; `video-frame --info`, `--no-image`; chế độ chữ in một dòng mỗi lớp. Mã mới: `project/impl/frame_inspector.py`, `qa/impl/ink_rects.py`. `qa.items` và `qa.Item` được xuất ở gốc `qa`.
- Lệch nhỏ trong phạm vi, ghi để F, H, I đọc:
  - `resolve_includes` thành ba phần tử trả về; chỗ gọi duy nhất ngoài đọc tệp cảnh là `storyboard_previews.py` (đổi cách bóc tuple, không đổi hành vi).
  - `SceneSpec.origin` không tính vào so sánh (`compare=False`), để test cũ "tệp tách và tệp liền ra cùng spec" không phải đổi.
  - `SubtitleLayer.current(t)` (công khai, mới) cho chữ của cue đang hiện; `fx` thêm một phương thức, không đổi `core` hay `scene`.
  - Hộp của phụ đề là mực của glyph; bóng đổ và viền của phụ đề rộng thêm tới 3 điểm ảnh, nên test dùng sai số 4 cho phụ đề (2 cho chữ tiêu đề và dòng nguồn, đúng D-191 §3.10). Chữ trong USAGE nói rõ điều này.
  - Nhãn của lớp bản đồ ra thành các mục riêng (`kind` `label`) cùng `pointer` của lớp mẹ; D-191 không nói rõ chỗ này.
  - Phụ đề không in vào hình (video dài): chữ lấy từ tệp `.srt` của dự án, `burned` false, `box` null. Không có `beat`, đúng D-191 §3.2 (tên cảnh đã là beat).
  - `--no-image` mà không có `--info`, hay cùng `--sheet`, là lỗi có `fix`.
- Số đo: `--info --no-image --at 5 20` trên `VP-021_en` 2,6 đến 2,8 giây ba lần (máy Windows này), đích dưới 5 giây đạt.
- Chạy test cần `PYTHONUTF8=1` và nạp raqm (xem Notes của EPIC-034D). Tầng test vẫn tạo `build-manifest.json` trong `VP-022_en`; đã xoá, không commit.
- Chưa kiểm: `$lang` cho `layers` trên một dự án thật (có test đọc tệp, không có test trên khung vẽ); `TimedLayer` (chỉ `video-bench`).
- Rà độc lập sớm C đến H (2026-12-01, phiên mới chỉ đọc; không thay EPIC-034K): E đạt, chỉ lỗi nhỏ. Đã sửa: `--sheet --info` để `image` là `null` (nay là tờ chứa giây đó). Chưa sửa (ghi nhận): sai số hộp phụ đề 4 điểm ảnh (đã nêu), `ink_rects` chưa có ca dương trên lớp bản đồ thật.
- Rà độc lập: chờ EPIC-034K.
