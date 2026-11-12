# vidkit — Thiết kế mô-đun `scene`

**Trạng thái:** v0.1, chờ rà soát độc lập (D-070). **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md` (mọi quy ước ở đó áp dụng, nhất là §1.1 mô hình thời gian; tài liệu này không chép lại). **Thiết kế `core`:** `tools/vidkit/docs/modules/core.md`.

## At a glance
- **Việc của mô-đun:** mô hình dòng thời gian: lớp (`Layer`) có thời gian và siêu dữ liệu cho lint, cảnh (`Scene`) là khung hình như hàm thuần của thời gian, chuỗi cảnh nối tiếp với độ lệch bằng số khung nguyên (`Sequence`), chuyển cảnh (`Transition`) có phần chồng, lịch cảnh từ mốc phụ đề (`Scheduler`), và cầu nối cho mã cũ (`FnLayer`).
- **Không làm:** vẽ ảnh, chữ hay hiệu ứng (`core` có công cụ, `fx` có lớp cụ thể); đọc SRT và gióng câu với cảnh (`audio`); lint (`qa`); chọn mô hình dựng (`render`).
- **Phụ thuộc:** chỉ `core` (qua gói gốc) và thư viện chuẩn; Pillow gián tiếp qua `core`.
- **Yêu cầu phục vụ:** VK-01, VK-03, VK-10, VK-11, VK-14, VK-47; góp phần VK-15, VK-28, VK-30, VK-43, VK-44, VK-49, VK-50. **Truy vết rủi ro:** chuỗi cảnh và chuyển cảnh mềm giữ nhịp chuyển động liên tục, chống ảnh đứng yên (R-14, VK-15 do `qa` kiểm trên siêu dữ liệu của `Layer`); chuyển video 07 đúng từng khung (VK-30); theo D-067, D-072, D-074.
- **Giới hạn:** `scene` thuần (không vào ra tệp, tiến trình, môi trường); mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; giá trị ghi "ví dụ" là chưa chốt.
- **Xong khi:** mọi hợp đồng ở mục 2 có cài đặt và test ở bốn tầng theo mục 6; các hàm `crossfade`, `run` (phần làm tròn độ dài cảnh), `orient` (phần chuyển cảnh) và kiểu cảnh `scN` của `render_lib.py` không còn cần cho vidkit.
- **Chờ:** rà soát độc lập; owner xem ở EPIC-009L.
- **Tiếp theo:** EPIC-009O (cài đặt `scene`, `media`, `render`).

## 1. Trách nhiệm và ranh giới
`scene` có một lý do để đổi: cách một video được dựng thành các cảnh theo thời gian.

| Thuộc `scene` | Không thuộc `scene`, nhận bởi |
| :--- | :--- |
| `Layer` (giao diện, siêu dữ liệu), `Scene`, `Sequence` | Lớp ảnh, chữ, dòng nguồn, hiệu ứng cụ thể: `fx` |
| `Transition` (giao diện) và `Crossfade` (cài đặt đầu tiên) | Chuyển cảnh mở mềm, quét: `fx` (EPIC-009D) |
| `Scheduler`: đổi mốc phụ đề thành lịch khung nguyên | Đọc SRT, gióng câu kịch bản với cảnh: `audio` (EPIC-009G) |
| `FnLayer`: bọc hàm cũ `f(t)` | Quy tắc lint (`orient`, chồng chữ): `qa` đọc siêu dữ liệu |
| `SceneError` | Lỗi của mô-đun khác: mô-đun đó |

## 2. Hợp đồng công khai
Quy ước chung ở CONTRACTS (đặc biệt §1.1: hai hệ thời gian, độ lệch bằng số khung nguyên, khoảng nửa mở). **Hiện có** nghĩa là skeleton đã có mã; **đích** là hợp đồng mà EPIC-009O cài đặt.

### 2.1. Kiểu dữ liệu
| Tên | Gồm | Đơn vị | Bất biến | Yêu cầu, trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| `Slot` | `start` (khung toàn video), `frames` | số khung nguyên | `start >= 0`, `frames >= 1` | VK-10; đích |
| `Part` | `scene`, `offset` | `offset` là số khung nguyên toàn video | `offset >= 0`; cỡ và `fps` của `scene.composition` bằng của dòng thời gian | VK-10; đích |
| `Overlap` | `frames` | số khung nguyên | `frames >= 1` và không lớn hơn số khung của hai cảnh kề nhau | VK-11; đích |
| `Cue` (khai báo ở `core`, đích) | `start`, `end`, `text` | giây thời gian video | `start < end`; `audio` tạo, `scene` và `niche` đọc | VK-10; đích (CONTRACTS §2) |

### 2.2. Cổng do `scene` khai báo
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Layer` | `kind`, `span`, `source`, `text`, `draw`, `active`; đích: `bounds(t, ctx)`, `known`, `moving`, `min_luma`, `protected_regions(t)`, `plane` | CONTRACTS §5.3 và §5.4. `kind` ∈ {`image`, `text`, `source_line`, `legacy`}; `legacy` chỉ dành cho `FnLayer`. `span` là `Span` (đích; skeleton còn bộ đôi số thực). `draw` không đổi trạng thái dùng chung | — |
| `Scene` | `name`, `composition`, `layers`, `frame` | `frame(t, ctx)` trả khung RGBA đục cỡ `composition`; cùng `t` và `ctx` cho cùng điểm ảnh theo thứ tự gọi bất kỳ (VK-01) | — |
| `Sequence` (là một `Scene`) | thêm `parts`, `overlaps` | `frame(t, ctx)` yêu cầu `t` nằm trên lưới khung (`\|t·fps − round(t·fps)\| < 1e-6`) và trong `[0, composition.seconds)`; chọn cảnh theo **số khung nguyên** `i = round(t·fps)` và độ lệch nguyên; thời gian cảnh là `time_of(i − offset)` của cảnh đó; trong phần chồng gọi `Transition.blend` với `u = easing.value(j / n)`, `j` là chỉ số khung trong phần chồng từ 0 và `n` là số khung chồng (như `crossfade` cũ: khung đầu của phần chồng đúng là cảnh trước, khung ngay sau phần chồng đúng là cảnh sau) | `ValueError` khi `t` ngoài lưới; `SceneError` khi dựng sai (xem 5) |
| `Transition` | `blend(frame_a, frame_b, u)` | `u` trong 0..1 (đã qua easing); `blend(a, b, 0)` bằng `a`, `blend(a, b, 1)` bằng `b`; hai khung cùng cỡ, đều đục; trả khung đục cùng cỡ; thuần | `ValueError` khi khác cỡ |
| `Scheduler` | `schedule(boundaries, fps) -> list[Slot]` | `boundaries` là biên cảnh theo thời gian video (giây số thực), bắt đầu từ 0, tăng chặt; trả các `Slot` liền nhau, `Slot` đầu có `start = 0`, mỗi `frames >= 1`; không dùng đồng hồ hay ngẫu nhiên | `SceneError` khi biên không tăng chặt, hay một cảnh ngắn hơn một khung sau khi làm tròn |

### 2.3. Lớp cài đặt
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `LayeredScene` (hiện có) | `LayeredScene(name, composition, layers)` | vẽ mọi lớp đang hiện (`active(t)`) từ dưới lên trên mặt đục màu nền của `Theme`; không trạng thái giữa các lần gọi | — |
| `SequentialScene` (đích) | `SequentialScene(name, composition, parts, overlaps, easing)`; `overlaps[k]` là chồng giữa `parts[k]` và `parts[k + 1]`; `transitions[k]` cùng chỉ số | độ lệch `parts[k + 1].offset = parts[k].offset + frames_k − overlaps[k].frames` (số nguyên); các cảnh nối liền, không có khoảng trống; tổng số khung bằng `composition.frames`; `easing` mặc định `SmoothStep` của `core` | `SceneError` |
| `Crossfade` | `blend` | trộn tuyến tính từng kênh theo `u` (như `Image.blend` của mã cũ) | `ValueError` |
| `PerSceneRounding` | `schedule` | độ dài mỗi cảnh là `round((biên_{k+1} − biên_k) · fps)`; `start` là tổng các số khung trước đó. **Giữ nguyên phép làm tròn của `run` cũ** (làm tròn từng cảnh, cộng dồn) nên có thể trôi so với giọng tới nửa khung mỗi cảnh | `SceneError` |
| `CumulativeBoundary` | `schedule` | mỗi biên làm tròn một lần, `round(biên_k · fps)`; số khung của cảnh là hiệu hai biên đã làm tròn; **tổng số khung bằng đúng `round(biên_cuối · fps)`, không trôi** | `SceneError` |
| `FnLayer` | `FnLayer(fn, span)` | bọc `fn(t) -> ảnh` của mã cũ; `kind = "legacy"`, `source = ""`, `text = ""`, `known = False`; `draw` dán `fn(t)` chuyển sang RGB lên canvas bằng `Canvas.paste(image, (0, 0))`; `fn` chỉ được trả ảnh cùng cỡ canvas | `ValueError` khi khác cỡ |

## 3. Phụ thuộc
- **Nhập:** `core` qua gói gốc (`Composition`, `Ctx`, `Frame`, `Canvas`, `PillowCanvas`, `Easing`, `SmoothStep`, `Span`, `Rect`, `VidkitError`) và thư viện chuẩn.
- **Nhận qua hàm khởi tạo:** `SequentialScene` nhận `Easing` (và các `Transition`); `FnLayer` nhận `fn`. Không cổng nào của mô-đun khác.
- **Lớp cụ thể do `project` tiêm:** `LayeredScene`, `SequentialScene`, `Crossfade`, hai `Scheduler`; sổ đăng ký `Registry` (của `core`) cho hai loại nhà máy: **nhà máy lớp** (để thêm hiệu ứng, VK-14) và **nhà máy chuyển cảnh** (VK-11), mỗi loại một thể hiện do `project` tạo (CONTRACTS §5.6); `scene` chỉ nhận thể hiện đã dựng, không giữ sổ đăng ký.
- **Ai nhập `scene`:** `fx`, `niche`, `render`, `qa` qua gói gốc `vidkit.scene`.

## 4. Hành vi và thuật toán
1. **Lớp và cảnh.** `LayeredScene.frame` tạo mặt đục, gọi `draw` của từng lớp có `active(t)` theo thứ tự từ dưới lên. Lớp ảnh phủ cả khung (ví dụ `ImageLayer`) phải đứng dưới cùng; `qa` kiểm (CONTRACTS §8).
2. **Chuỗi cảnh (VK-10).** `SequentialScene` giữ độ lệch bằng số khung nguyên, không bằng giây. `frame(t)` đổi `t` sang chỉ số khung nguyên một lần (`round`), rồi mọi so sánh là so sánh số nguyên; thời gian cảnh lấy `time_of(chỉ_số_cảnh)` của chính cảnh đó, nên span của lớp (tạo bằng `time_of`) so khớp tuyệt đối (CONTRACTS §1.1 điểm 7). Trong phần chồng, cả hai cảnh được dựng ở chỉ số cục bộ của chúng rồi `Transition.blend`; ngoài phần chồng chỉ dựng một cảnh.
3. **Lịch cảnh từ mốc phụ đề (VK-10).** `audio` đưa cho bên dựng các biên cảnh theo thời gian video (số thực, lấy từ thời gian thật của câu); `Scheduler` đổi chúng thành `Slot` bằng số khung nguyên. Hai cài đặt cùng cổng: `PerSceneRounding` để giữ đúng cách `run` cũ làm (cần cho VK-30), `CumulativeBoundary` để không trôi so với giọng. **M1 dùng `PerSceneRounding`** để bản dựng video 07 qua vidkit khớp từng khung với bản 2026-11-11; chuyển sang `CumulativeBoundary` là quyết định riêng sau khi so (có thể làm một cảnh dài hơn hay ngắn hơn một khung so với bản cũ).
4. **Chuyển cảnh (VK-11).** Phần chồng có `n` khung; khung `j` (0 đến `n − 1`) dùng `u = easing.value(j / n)`; như `crossfade` cũ, `u = 0` ở khung đầu và khung ngay sau phần chồng đã là cảnh sau. `Crossfade` là chuyển cảnh duy nhất của `scene`; mở mềm, quét và các chuyển cảnh kênh khác là `Transition` ở `fx`, đăng ký bằng nhà máy.
5. **Siêu dữ liệu cho lint.** `Sequence.overlaps` cho `qa` biết các đoạn chuyển cảnh hợp lệ (thay cờ `_CTX['transition'] == 'CROSSFADE'` của `orient` cũ); `Layer.known`, `moving`, `bounds`, `min_luma`, `protected_regions`, `plane` do mô-đun `fx` cung cấp (CONTRACTS §5.4). `FnLayer.known = False` nên lint đánh dấu "mờ" thay vì kết luận.
6. **Tất định.** Không đồng hồ, không ngẫu nhiên; mọi kết quả chỉ phụ thuộc `t`, `ctx` và dữ liệu dựng; khung của một cảnh dựng riêng bằng khung trong chuỗi (VK-01, VK-02).

## 5. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| `parts` rỗng, hở hay chồng sai, cảnh khác cỡ hoặc `fps`, phần chồng dài hơn một cảnh kề, `Part.offset` không khớp độ dài; `Scheduler` nhận biên không tăng chặt hay cảnh ngắn hơn một khung | `SceneError` (một lớp, gốc `VidkitError`) | cảnh (nhãn), cách sửa |
| `Sequence.frame` nhận `t` ngoài lưới khung hay ngoài độ dài; `Transition.blend` nhận hai khung khác cỡ; `FnLayer` nhận ảnh khác cỡ canvas | `ValueError` | lỗi lập trình, thêm vào CONTRACTS §4 điểm 2 khi cài đặt |

## 6. Kế hoạch test
Tiêu chí: **Unit** chỉ cho toán thuần không dùng Pillow (lịch, độ lệch, số nguyên); mọi ca có ảnh là **Module**.

| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_per_scene_rounding_matches_the_old_run_formula` (so với `round((đầu − cuối)·fps)` tính tay trên các độ dài mẫu), `test_cumulative_boundary_sums_exactly_to_the_rounded_last_boundary`, `test_cumulative_boundary_has_no_drift_where_per_scene_rounding_has`, `test_slots_are_contiguous_and_start_at_zero` (`SchedulerContract` chạy trên cả hai cài đặt), `test_scheduler_rejects_non_increasing_boundaries_and_sub_frame_scenes` (sẽ thêm) | không | VK-10, VK-03 |
| Unit | `test_sequence_offsets_are_whole_frames`, `test_overlap_cannot_exceed_either_neighbour`, `test_overlap_u_values_follow_the_old_crossfade` (`u_j = ease(j/n)`) (sẽ thêm) | không | VK-10, VK-11 |
| Module | `test_scene_frame_is_pure_function_of_t` (đã có), `test_layer_active_is_half_open_at_start_and_end`, `test_scene_contract_for_every_scene_kind` (`SceneContract` trên `LayeredScene`, `SequentialScene`) (sẽ thêm) | lớp giả | VK-01, VK-47 |
| Module | `test_layer_contract_for_every_layer_kind` (đã có, ba lớp thật; mở rộng cho `FakeLayer`, `FnLayer` và các siêu dữ liệu mới khi có) | không | VK-47 |
| Module | `test_sequence_frame_equals_the_part_frame_at_its_local_index`, `test_sequence_frame_is_pure_in_any_call_order`, `test_sequence_rejects_off_grid_time`, `test_sequence_rejects_parts_of_different_size_or_fps`, `test_sequence_rejects_gaps` (sẽ thêm) | lớp giả, cảnh giả | VK-01, VK-10 |
| Module | `test_transition_contract_ends_and_size` (`TransitionContract` trên `Crossfade` và cài đặt thêm sau: `blend(a, b, 0) == a`, `blend(a, b, 1) == b`), `test_crossfade_overlap_frames_blend_with_eased_u`, `test_frame_after_the_overlap_is_exactly_the_next_scene` (sẽ thêm) | khung giả | VK-11, VK-47 |
| Module | `test_fnlayer_is_unknown_and_pastes_the_frame`, `test_fnlayer_frame_equals_the_old_closure_frame`, `test_fnlayer_rejects_a_frame_of_other_size` (sẽ thêm) | hàm giả | VK-30 |
| Module | `test_registry_builds_layers_and_transitions_from_samples` (cổng `Registry` ở `core`; cài đặt ở EPIC-009C và 009D; sẽ thêm) | không | VK-14, VK-47 |
| Integration | `test_two_scene_clip_with_a_crossfade_has_the_expected_duration` (dựng hai cảnh có chuyển cảnh qua gốc ghép nối, ffmpeg thật; sẽ thêm ở EPIC-009O) | ảnh tổng hợp, ffmpeg thật | VK-10, VK-11, VK-03 |
| Regression | `test_regression_crossfade_matches_the_old_render_lib_output_on_sample_frames` (đầu ra cũ không đổi: khung chồng bằng `Image.blend` với `ease`; sẽ thêm), `test_regression_scene_schedule_matches_the_build_of_2026_11_11` (độ dài từng cảnh của video 07 theo `PerSceneRounding`; sẽ thêm ở EPIC-009R) | khung giả | VK-11, VK-30 |

## 7. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-01 | 2.2 `Scene`, `Sequence`; 4.6 | `test_scene_frame_is_pure_function_of_t`, `test_sequence_frame_is_pure_in_any_call_order` |
| VK-03 | 2.2 `Scheduler` (khung nguyên, `Composition`) | `test_slots_are_contiguous_and_start_at_zero`, `test_two_scene_clip_with_a_crossfade_has_the_expected_duration` |
| VK-10 | 2.2 `Sequence`, `Scheduler`; 4.2, 4.3 | `test_sequence_offsets_are_whole_frames`, `test_cumulative_boundary_sums_exactly_to_the_rounded_last_boundary`, `test_sequence_frame_equals_the_part_frame_at_its_local_index` |
| VK-11 | 2.2 `Transition`; 4.4 | `test_crossfade_overlap_frames_blend_with_eased_u`, `test_transition_contract_ends_and_size` |
| VK-14 | 3 (nhà máy lớp và nhà máy chuyển cảnh qua `Registry` của `core`) | `test_registry_builds_layers_and_transitions_from_samples` |
| VK-47 | 2.2 `Layer`, `Scene`, `Transition`, `Scheduler` | `LayerContract`, `SceneContract`, `TransitionContract`, `SchedulerContract` |
| VK-30 (phần cảnh) | 2.3 `PerSceneRounding`, `FnLayer`; 4.3 | `test_regression_scene_schedule_matches_the_build_of_2026_11_11`, `test_fnlayer_frame_equals_the_old_closure_frame` |

## 8. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py` và ví dụ) | Đích trong `scene` | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `SEGMENTS = {sc: (giây, hàm, tên)}`, hàm `scN(vo, d)` trả `f(t)` | `FnLayer` bọc `f(t)` trong một `LayeredScene` (mốc 1), rồi thay bằng lớp thật (`fx`, `niche`, mốc 4) | Hình không đổi (VK-30); lớp `FnLayer` bị lint đánh dấu "mờ" |
| `nframes(dur)`, làm tròn trong `run` (`round((cuối − đầu)·FPS)/FPS`) | `PerSceneRounding` (đúng phép cũ) và `CumulativeBoundary` (không trôi) | Giữ phép cũ ở mốc 1; `tail` (giây thêm cho thẻ cuối, D-033) do bên gọi cộng vào biên cuối trước khi lập lịch |
| `crossfade(fn_a, fn_b, t, t0, dur)` | `SequentialScene` với `Overlap` và `Crossfade` | `u = ease((t − t0)/dur)`, khung đầu của phần chồng đúng là cảnh trước, từ `t0 + dur` là cảnh sau; hai khung cùng cỡ; `assert` cũ thành `ValueError` |
| `orient(sc, t)`, `_CTX['transition']`, `_PREV`, `ORIENT` (kiểm chuyển camera AX-12) | không ở `scene`: `Sequence.overlaps` và siêu dữ liệu `plane` của lớp, lint ở `qa` (EPIC-009I) | Chuyển camera chỉ hợp lệ trong cùng mặt phẳng hoặc trong phần chồng; không trạng thái chung |
| `_frame_start`, `_CHECK`, `_CHECK[0]` (chạy kiểm bằng cách dựng giả) | bỏ: lint tĩnh ở `qa` không cần dựng | Không còn hai đường dựng (kiểm và thật) |
| `Clip` (đọc clip có sẵn từng khung qua ffmpeg) | không ở `scene`: một nguồn khung cho lớp, thuộc `media` (đọc) và `assets` (tệp) | Đọc khung một lần, `sys.exit` khi hỏng thành `VidkitError`; quyết ở EPIC-009E và EPIC-009F |
| `at`, `marks`, `sentences`, `read_voice`, `align`, `_cue_chunks`, `subs` | không ở `scene`: `audio` (EPIC-009G) cho biên cảnh và phụ đề | Mốc theo thời gian thật của câu; `scene` chỉ nhận biên số thực |
| `rgba(im)` | không cần: khung của vidkit luôn là RGBA đục | — |

## 9. Điều còn mở và tiếp theo
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Chuyển từ `PerSceneRounding` sang `CumulativeBoundary` sau mốc 1 | EPIC-009R | Cần so với giọng và với bản 2026-11-11 |
| Nguồn khung cho clip có sẵn (thay `Clip`) | EPIC-009E, EPIC-009F | Lớp nào đọc, ở mô-đun nào |
| Dựng song song theo cảnh: `SequentialScene` có cho phép dựng từng `Part` riêng không | EPIC-009H | Khung phần chồng cần cả hai cảnh |
| Cách `qa` đọc `overlaps` và `plane` để kiểm AX-12 | EPIC-009I | `Sequence.overlaps` là dữ liệu duy nhất `scene` đưa |
| Cảnh có độ dài lệch giọng sau khi làm tròn: kéo co hay cắt | EPIC-009J | `niche` quyết theo tình huống |

- **Tiếp theo:** EPIC-009O cài đặt theo thiết kế này, test trước (đỏ rồi xanh), bốn tầng, quy tắc mã; rà soát độc lập theo nhóm M, N, O (D-070).
- **Ai duyệt:** owner xem cùng bộ thiết kế ở EPIC-009L.

## 10. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Chờ lượt 1 (D-070) | — | — |
