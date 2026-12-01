# EPIC-034F — Lint bố cục bắt chữ đè hình chính, chữ ngoài vùng an toàn, tương phản thấp và phông thiếu ký tự

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** High — bốn luật, ngưỡng có nguồn, ít bắt nhầm, đổi hợp đồng `Layer.protected_regions`.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034E (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — bắt nhầm nhiều khiến người dùng tắt luật.
**Size:** M — bốn luật, một khóa cảnh mới.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034E](../completed/EPIC-034E_frame-inspect-data.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.3

---

## 1. Context and problem

### 1.1 Context
`LINT-OVERLAP` chỉ bắt chữ đè chữ, chữ đè dải phụ đề, nhãn bản đồ và kính lúp. Khung `VP-021_en` giây 20 (2026-11-30) có nhãn bản đồ bị vòng tròn đè và một nhãn có vẻ in bằng phông khác; không luật nào bắt.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi bố cục lọt qua nếu người nhìn lướt | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.3, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py`, `tools/vidkit/vidkit/qa/impl/rule_linter.py` | `TextOverlapRule`, `RuleLinter` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `lint_rules(pack, ctx)` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/scene/contracts/layer.py`, `tools/vidkit/vidkit/render/impl/timed_layer.py`, `tools/vidkit/vidkit/fx/impl/image_layer.py` | `Layer.protected_regions`, `ImageLayer.draw` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/core/contracts/camera.py`, `tools/vidkit/vidkit/core/contracts/fonts.py` | `Camera.transform_at`, `FontSource.load_role` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/scene_keys.py`, `tools/vidkit/vidkit/project/models/niche_pack.py` | `TOP_KEYS`; khối `lint` | Reference | `25e4c695` |
| `Docs/Decisions/D-076_vidkit-no-hard-assumptions.md` | §2 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/layer_factories.py`, `tools/vidkit/vidkit/project/models/video_build.py` | nhà máy `ImageLayer` và `FX-02` (dòng 44 đến 57), `SceneScope` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/models/finding.py` | `Finding` (dòng 12 đến 23) | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** bốn luật trong `qa/impl/` (mỗi luật một tệp), nhận `Mapping[int, str]` từ `BuiltVideo.origins` qua hàm khởi tạo; `qa.Finding.pointer` và `qa.Finding.fix`; chuyển tiếp `pointer`, `fix` ở chỗ gọi `record_finding` của `video_build_cli.py`, `video_make_cli.py`, `video_project_cli.py`, `video_scene_cli.py`; `protected_regions(t, size)` ở hợp đồng `Layer`, `TimedLayer`; `subjects` (chỉ điểm ảnh) đi `scene_file_reader.py` → `SceneFileSpec` → `SceneScope` (hai chỗ dựng trong `project_scene_builder.py`) → `layer_factories.py` → `ImageLayer` và `PanTiltReveal`; `Layer.glyph_only` (không trừu tượng; `TextLayer`, `SubtitleLayer`, `EditorialTitle` trả `True`); `FontSource.faces` và `RoleFontSource.faces`; khóa `subjects` ở `scene_keys` và giản đồ; `lint.safe_area`, `lint.contrast` ở gói; `lint_rules`; USAGE §6 (kể cả giới hạn của `LINT-GLYPH`); `tools/vidkit/docs/modules/scene.md` dòng 112, `modules/qa.md`, `CONTRACTS.md` dòng 217; test; tài liệu. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4. Số đo trên `VP-021_en` chạy ở thư mục làm việc chính của repo: giọng và phụ đề của nó (`voice_en.wav`, `subtitles_en.srt`) không có trong worktree. `BuiltVideo.motion_texts` do `project_video_builder.py` gom từ `props` của `motions`, truyền vào `LINT-GLYPH` qua `lint_rules`.
- **Out-of-scope:** sửa nội dung video đang bị bắt; đặt số `safe_area` hay `contrast` cho gói ngách nào (việc của owner).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bắt đúng | Mỗi luật ca dương và ca âm; trên ba dự án thật, số phát hiện nhầm không hơn số phát hiện đúng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Bốn luật báo phát hiện có `scene`, `second`, `pointer` và `fix`; luật không khai thì không chạy (CR-1).
- [ ] 2. `video-build --lint-only` trên ba dự án thật; bảng đúng và nhầm, và thời gian thêm vào `--lint-only` của `VP-021_en`, trong Notes.
- [ ] 3. SPEC `VK-108` mốc `B`; USAGE §6 bảng mã, `modules/scene.md`, `modules/qa.md` và hướng dẫn `use-vidkit` có phần mới, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.3: `LINT-SUBJECT` (khi có `subjects`, hệ tọa độ của khóa camera, sau khi cắt), `LINT-SAFE-AREA` và `LINT-CONTRAST` (khi gói khai), `LINT-GLYPH` (luôn bật, `warning`, ký tự thiếu ở mọi phông của `faces()`, kể cả chữ của `motions` qua `BuiltVideo.motion_texts`). Tương phản: chỉ lớp `glyph_only`, một thời điểm mỗi lớp, `ring` và viền theo khổ khung; đạt khi `C(chữ, nền) >= min` hoặc có viền và `C(chữ, viền) >= min`; bỏ qua thời điểm có lớp chuyển động.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.3; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene/contracts/layer.py`, `timed_layer.py`, `modules/scene.md` | `protected_regions(t, size)`; sửa dòng 112 của tài liệu | Mọi lớp còn đạt test hợp đồng |
| 2 | `scene_file_reader.py`, `scene_model.py`, `video_build.py` (`SceneScope`), `project_scene_builder.py` (hai chỗ dựng `SceneScope`), `layer_factories.py`, `image_layer.py`, `pan_tilt_reveal.py` | `subjects` (chỉ điểm ảnh) đi tới lớp ảnh; lớp trả vùng đổi sang điểm ảnh khung | Vùng đúng vị trí |
| 3 | `core/contracts/fonts.py` | `faces()` không trừu tượng; `RoleFontSource` thêm phông vai trò | Danh sách phông |
| 4 | `qa/models/finding.py`, bốn tệp luật trong `qa/impl/`, `text_layer.py`, `subtitle_layer.py`, `editorial_title.py` | `Finding.pointer`, `Finding.fix`; `glyph_only`; bốn luật theo D-191 §3.3 | Mỗi luật một mã |
| 5 | `scene_keys.py`, `niche_pack.py`, `video_build_cli.py` (`lint_rules`), `video_make_cli.py`, `video_project_cli.py`, `video_scene_cli.py` | Khóa `subjects`; `lint.safe_area`, `lint.contrast`; đăng ký luật với bảng gốc lớp; chuyển tiếp `pointer`, `fix` | `video-describe --write-docs` sinh lại giản đồ |
| 6 | `project_video_builder.py`, `project/models/video_build.py` | `BuiltVideo.motion_texts`: các chuỗi chữ trong `props` của `spec.motions`, kèm mã `VA-` | `LINT-GLYPH` thấy chữ của Remotion |
| 7 | Test | Mỗi luật ca dương và ca âm; luật không khai thì không chạy; ảnh cắt bằng `picture_tones` (vùng sau khi cắt); thẻ có tấm nền bị bỏ qua; chữ trắng viền đen trên nền sáng là ca âm; ký tự thiếu ở mọi phông; phông `.notdef` rỗng ghi `messages` | Ca của D-191 §3.10 |
| 8 | Dự án thật | `video-build --lint-only` trên ba dự án (một dọc, `VP-021_en`, một có `motions`); xếp từng phát hiện đúng hay nhầm; đo thời gian thêm vào `--lint-only` của `VP-021_en` | Bảng trong Notes |
| 9 | `tools/vidkit/docs/SPEC.md` hàng `VK-108`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 10 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 11 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Số phát hiện nhầm của một luật trên ba dự án lớn hơn số phát hiện đúng; `LINT-CONTRAST` thêm quá 30 giây vào `--lint-only` của `VP-021_en` (báo Planner, kèm số đo). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, có ca dương và ca âm của từng luật | `run_tests.py` (nạp raqm): unit 347, module 796, integration 75, regression 46 đạt. Test mỗi luật ca dương và ca âm: `tests/module/qa/test_layout_lint.py` (20 ca), `tests/module/project/test_layout_lint_plumbing.py`, `tests/integration/test_layout_lint_cli.py` (`LINT-SUBJECT` có `scene`, `second`, `pointer` `scenes.json#/scenes/0/title`, `fix`; luật không khai thì không chạy) | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-build <dự án> --lint-only --json` trên ba dự án | Bảng đúng và nhầm trong Notes | Đo ngày 2026-12-01 bằng `measure_lint.py` trên `VP-001_en` (dọc), `VP-021_en`, `VP-022_en` (có `motions`) và `video-build --lint-only --json` trên `VP-021_en` (3,1 s cả lệnh, không phát hiện). Bảng ở Notes | Pass |
| 3 | `grep -n "LINT-SUBJECT\|LINT-GLYPH" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | `grep LINT-SUBJECT USAGE.md SKILL.md`: có dòng; `VK-108` mốc `B`; `modules/scene.md`, `modules/qa.md`, `CONTRACTS.md` có phần mới; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.3: `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH` mỗi luật một tệp trong `qa/impl/`; `Finding.pointer`, `Finding.fix`; `Layer.protected_regions(t, size)` và `Layer.glyph_only`; `FontSource.faces()`; khóa `subjects` (`SceneFileSpec.subjects` → `SceneScope.subjects` → `ImageLayer`, `PanTiltReveal`); `lint.safe_area`, `lint.contrast` ở gói (có kiểm giá trị); `BuiltVideo.motion_texts`; `lint_rules(pack, ctx, origins, motion_texts)`; bốn chỗ gọi `record_finding` chuyển tiếp `pointer`. Giản đồ JSON và `docs/fx/KEYS.md` sinh lại bằng `video-describe --write-docs`. Không lớp dữ liệu mới.
- Mức: `LINT-SUBJECT`, `LINT-SAFE-AREA` là `error` (như `LINT-OVERLAP`, D-191 không nêu); `LINT-CONTRAST`, `LINT-GLYPH` là `warning` theo D-191. `LINT-SUBJECT` và `LINT-GLYPH` luôn có trong `lint_rules` (không tìm thấy gì khi không có `subjects`); `LINT-SAFE-AREA`, `LINT-CONTRAST` chỉ có khi gói khai.
- Lệch nhỏ, ghi để G, H, I và rà K đọc:
  - Tiêu chí "viền dày từ 2 × (khổ ÷ tham chiếu) điểm ảnh" cài bằng xấp xỉ: có viền khi các điểm đặc (alpha ≥ 250) khác màu chữ chiếm từ một phần năm số điểm đặc. Chưa kiểm trên chữ viền mảnh.
  - `layer_factories.py` chạm trần 400 dòng, nên `subjects_of` đặt ở `factory_helpers.py`.
  - `ContrastRule` vẽ lớp trên nền đen rồi nền trắng để lấy nét chữ, vì `PillowCanvas` luôn đục; chỉ đọc byte, không dùng `getdata` (đã bị Pillow ghi bỏ).
  - Ảnh vàng không đổi; `qa.Finding` chỉ thêm trường có mặc định.
- Bảng đúng và nhầm trên ba dự án thật (ngày 2026-12-01; ngưỡng thử chỉ để đo, không gói nào bị sửa):
  | Luật | `VP-001_en` (dọc 1080×1920) | `VP-021_en` (ngang 1920×1080, 0 lớp `glyph_only`) | `VP-022_en` (ngang, có `motions`) |
  | :--- | :--- | :--- | :--- |
  | `LINT-SUBJECT` | 0 (không dự án nào khai `subjects`) | 0 | 0 |
  | `LINT-SAFE-AREA` (thử top 150, bottom 330, left 60, right 130) | 12, đều đúng với dải thử (dòng nguồn đặt ở đầu khung) | 86, đúng hình học nhưng dải thử viết cho khung dọc: không có ý nghĩa | 73, như bên cạnh |
  | `LINT-CONTRAST` (4,5; đặt 21 cho thấy tỉ số 10,3:1 của chữ trắng viền đen) | 0 | 0 (không có lớp chữ thuần nét) | 0 |
  | `LINT-GLYPH` | 0 | 0 | 0 |
  Kết luận trung thực cho CR-1: không phát hiện nhầm nào (0), nhưng trên dữ liệu thật chỉ `LINT-SAFE-AREA` có phát hiện (đúng hình học); ca dương của `LINT-SUBJECT`, `LINT-CONTRAST`, `LINT-GLYPH` có ở test, không có ở ba dự án. Số `safe_area` và `contrast` cho gói là việc của owner.
- Thời gian: `LINT-CONTRAST` 1,9 giây trên `VP-001_en` (11 lớp chữ), 0 trên hai dự án dài; `LINT-GLYPH` 0,7 giây (`VP-021_en`), 2,6 giây (`VP-022_en`); `LINT-SAFE-AREA` 3,9 giây (`VP-021_en`); cả `video-build --lint-only` trên `VP-021_en` 3,1 giây. Đích dưới 30 giây thêm vào đạt.
- Chưa kiểm: chữ thật của một dự án có `subjects` (chưa dự án nào khai); `LINT-CONTRAST` trên chữ có viền mảnh; bỏ qua lúc có lớp chuyển động trên khung thật (chỉ có test với lớp giả).
- Chạy test cần `PYTHONUTF8=1` và nạp raqm; tầng test vẫn tạo `build-manifest.json` trong `VP-022_en`, đã xoá.
- Rà độc lập sớm C đến H (2026-12-01, phiên mới chỉ đọc; không thay EPIC-034K): F đạt kèm 2 lỗi lớn, đã sửa cùng ngày: (1) `LINT-SUBJECT` báo cả lớp phụ đề (mức `error`, chặn dựng, `fix` nói về `y` không áp dụng được): nay bỏ `FX-14` như `LINT-SAFE-AREA`, có test; (2) `LINT-CONTRAST` coi chữ có viền là không viền khi viền chỉ chiếm dưới một phần năm điểm đặc (chữ to, viền mảnh bị báo nhầm): nay đo độ dày viền (điểm đặc khác màu chữ chia độ dài mép chữ, từ 2 điểm ảnh tham chiếu thì có viền), có test chữ to viền mảnh. Chưa sửa (ghi nhận): `LINT-SUBJECT` và `LINT-SAFE-AREA` mức `error` (D-191 không nói), tỉ lệ vùng an toàn dùng tỉ lệ bề rộng cho cả hai trục, `PanTiltReveal.protected_regions` chỉ test với camera giả, test pointer `$lang` chỉ kiểm cờ.
- Rà độc lập: chờ EPIC-034K.
