# EPIC-057A — Kiểm toán cơ chế dựng `vidkit` theo trực giác editor (user-end)

- **Ngày kiểm toán:** 2026-12-30
- **Phạm vi:** 7 nhóm cơ chế user-facing của `tools/vidkit/` (chỉ đọc; đối chiếu cả `HEAD` và bản vá working-tree ngày 2026-12-30).
- **Mục tiêu:** Tìm các cơ chế phản trực giác so với tư duy của một editor dùng NLE/compositor (DaVinci Resolve, Premiere Pro, After Effects), phân loại mức độ rủi ro `RF-nn`, đề xuất bảng severity `ERROR`/`WARNING` cho các mã `LINT-*`, và bàn giao 3 hướng tái thiết kế cho `EPIC-057B`.

---

## 1. Tóm tắt kết quả

| Mức độ | Số lượng | Nhóm nổi bật |
| :--- | :-: | :--- |
| **Critical** | 4 | `RF-01` (clip độc lập thay vì shot liên tục), `RF-08` (`parallax_px` ngầm lệch `-0.5..+0.5`), `RF-09` (không nối được parallax xuyên clip), `RF-19` (`LINT-CAM-CONT` chỉ là `WARNING`) |
| **High** | 6 | `RF-04` (`easing` đổi luôn thời điểm dừng camera khi dissolve), `RF-05` (clamp ngầm zoom/pan/grain/vignette), `RF-10` (`depth_stack` gắn theo clip), `RF-17` (bỏ trống `transition` ≠ hard cut), `RF-20` (mã lỗi thật vẫn là `WARNING`), `RF-21` (bug truyền sai thứ tự đối số `Finding` ở `MaskSubjectRule` & `LookDriftRule`) |
| **Medium** | 12 | `RF-02`, `RF-03`, `RF-06`, `RF-07`, `RF-11`, `RF-12`, `RF-13`, `RF-14`, `RF-18`, `RF-22`, `RF-23`, `RF-24` |
| **Low** | 3 | `RF-15`, `RF-16`, `RF-25` |

> **Phát hiện phụ nghiêm trọng ngoài lề camera/depth (`RF-21`):** `MaskSubjectRule` (`tools/vidkit/vidkit/qa/impl/mask_rule.py:29-34`) và `LookDriftRule` (`tools/vidkit/vidkit/qa/impl/look_drift_rule.py:37-42`) truyền sai thứ tự tham số cho `Finding(code, message, scene, second, severity)` — chuỗi `"error"`/`"warning"` rơi vào `message`, còn số giây `round(t, 2)` rơi vào `severity`. Hậu quả: `f.severity == "error"` luôn `False`, và khi rule kích hoạt thì `video_build_cli.py:263` gọi `f.severity.upper()` gây crash `AttributeError: 'float' object has no attribute 'upper'`.

---

## 2. Danh sách Red Flags (`RF-01` đến `RF-25`) theo 7 nhóm cơ chế

### Nhóm 1 — Timeline / Clip vs. Continuous Shot

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-01` | **Critical** | Mỗi clip video biên dịch thành một `LayeredScene` độc lập (`tools/vidkit/vidkit/timeline/impl/scene_edit_compiler.py:88-100`); `CinematicFullbleed.camera_progress()` reset `u: 0 → 1` mỗi clip (`tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py:197-200`) | 1 ảnh master sống qua 2–3 câu thoại là **1 cú máy liên tục** (đổi thời lượng thoại không phá vỡ chuyển động) | Mỗi clip là 1 hộp kín có đồng hồ camera riêng; muốn liền mạch phải tự tính tay `zoom_from/to`, `focal_from/to`, `parallax_from/to` ở từng mối nối | Rút ngắn 1 câu thoại 0.5 s làm lệch tốc độ và vị trí tại biên cắt → giật hình |
| `RF-02` | Medium | `SceneEditCompiler._overlay()` (`scene_edit_compiler.py:124-156`) tự cắt overlay qua biên và truyền `span_offset` + `total_seconds`; picture/depth/camera **không có** cơ chế tương đương | Quy tắc sống xuyên biên phải nhất quán giữa overlay và nền/camera | Title/chapter fade mượt qua nhiều beat, nhưng ảnh nền/2.5D/camera dưới nó lại reset mỗi beat | Người dùng thấy title không reset nên ngầm tưởng ảnh master và parallax cũng không reset |
| `RF-03` | Medium | `video_gaps_and_overlaps()` cấm overlap trên track `video` (`TL-08`, `tools/vidkit/vidkit/timeline/impl/edit_rules_time.py:42-52`); `SequentialScene.frame()` ngầm kéo dài scene trước qua dissolve (`tools/vidkit/vidkit/scene/impl/sequential_scene.py:106-116`) | Muốn crossfade thì kéo 2 clip chồng lên nhau trên timeline | Cấm chồng clip; dissolve được gắn ẩn vào khóa `transition` của clip đi vào và âm thầm kéo dài thời lượng render của clip trước | Khó hình dung số giây thật sự của clip trước khi dissolve diễn ra |

### Nhóm 2 — Camera / Zoom / Focal / Pan / Easing

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-04` | **High** | `CinematicFullbleedFactory.make()` (`tools/vidkit/vidkit/project/impl/cinematic_factory.py:163-166`) chỉ gán `camera_seconds = scope.slot_seconds` và kéo `span` đến `render_seconds` khi `camera.get("easing") == "linear" and spec.span is None` | `easing` chỉ đổi **đường cong vận tốc**, không bao giờ đổi **thời điểm dừng** hay hành vi giữ khung trong dissolve | Đổi `"linear"` sang `"smooth"` hoặc `"through"` âm thầm làm camera ngừng giữ khung cuối trong dissolve và chạy bằng đồng hồ `span` khác | Clip đang mượt với `"linear"`, đổi sang `"through"` bỗng bị lệch khớp tại đoạn dissolve |
| `RF-05` | **High** | Clamp ngầm không báo lỗi/cảnh báo: `zoom_range()` (`cinematic_fullbleed.py:173-176`), `pan_x/y` (`:169-171`), `effective_grain()` (`:69-79`), `_vignette` (`:138`), `_letterbox` (`:139`), và `crop_at()` kẹp `focal` sát biên ảnh (`:239-240`) | Nhập giá trị vượt trần → báo lỗi rõ (hoặc tối thiểu cảnh báo giá trị hiệu lực khác giá trị nhập) | Im lặng kẹp `zoom_to: 1.15 → 1.06`, `pan_x: 0.08 → 0.03`, `grain: 5 → 0.015`, `vignette: 0.5 → 0.25`, hoặc kẹp `focal` tại mép | Editor tăng zoom/pan/focal nhưng render không đổi, tưởng hiệu ứng bị hỏng |
| `RF-06` | Medium | Hai ngôn ngữ camera song song: `FX-02`/`intent` dùng `keys: [{t,x,y,w}]` + `ease` (`project_scene_builder.py:242-254`, `default_intent_expander.py:149-162`); `cinematic-fullbleed` dùng `focal`/`focal_from`/`focal_to`/`zoom_from`/`zoom_to`/`pan_x`/`pan_y` + `easing` (kể cả tên khóa khác: `ease` vs `easing`) | Một phần mềm dựng có một khái niệm camera thống nhất, một tên khóa easing | Phải nhớ 2 cú pháp khác nhau; `pan` lấy `focal` làm **tâm** (`u - 0.5`) nên nối 2 clip pan buộc tự tính 2 `focal` lệch nhau (`USAGE.md:257`) | Khó học, dễ viết nhầm tên khóa hoặc lệch tâm khi nối pan |
| `RF-07` | Medium | `camera.through` ngoại suy tuyến tính (`_carry_on()`, `project_scene_builder.py:265-274`); còn `cinematic-fullbleed` `easing: "through"` là đường cong sin giữ 65% đạo hàm ở hai biên (`cinematic_fullbleed.py:55-63`) | Cùng một từ khóa `"through"` phải mang cùng một ngữ nghĩa | Hai hành vi toán học hoàn toàn khác nhau cùng dùng tên `"through"` | Editor kỳ vọng camera chạy lố qua dissolve nhưng thực tế chỉ đổi đường cong easing |

### Nhóm 3 — `depth_stack` / 2.5D Parallax / Scale / Blur

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-08` | **Critical** | `shift = parallax_px * (H/720) * (u - 0.5)` (`tools/vidkit/vidkit/fx/impl/cinematic_depth.py:97` trên `HEAD`; bản vá working-tree giữ làm mặc định khi không khai `parallax_from/to`) | `parallax_px: 16` → dịch từ gốc `0` ra `16px` (hoặc có neo rõ ràng ở `0`) | Ngay frame đầu (`u=0`), ảnh đã lệch **`-8px`** khỏi gốc master; frame cuối lệch **`+8px`** | Vào/ra khỏi 1 clip phẳng (nằm ở `0`) chắc chắn bị giật snap |
| `RF-09` | **Critical** | Trên `HEAD`, `depth_stack` không có `parallax_from`/`parallax_to` hay phase offset để nối qua nhiều clip cùng master (bản vá working-tree mới thêm làm đường thoát tạm). Ngoài ra `depth_prep.py:48-55` (`_suggested_stack()`) tự sinh `parallax_px: 5/12/30` và `scale_to: 1.015/1.035/1.06` không kèm endpoint, đẩy thẳng người dùng vào `RF-08`/`RF-12` | Nối 2 clip 2.5D cùng master thì chuyển động tiếp diễn tự nhiên | Clip B reset lại về `-0.5 * parallax_px`, tạo cú giật ngược ở biên cắt | Sự cố giật giây 4 ngày 2026-12-30 |
| `RF-10` | **High** | `depth_stack` gắn trên từng clip (`cinematic_factory.py:77-109`) thay vì gắn ở cấp master/shot | Bật 2.5D cho 1 ảnh master thì toàn bộ đoạn dùng master đó giữ chiều sâu, hoặc có trọng số `hero_weight` mượt | Quên khai (hoặc tắt) `depth_stack` ở clip sau cùng master → rớt thẳng từ 2.5D về ảnh phẳng | Thoát hero snap về `0` ở giây 4 |
| `RF-11` | Medium | Bốn hệ đơn vị trộn lẫn trong cùng 1 scene: `parallax_px`/`blur_px` theo `720p` (`cinematic_depth.py:10`, `cinematic_factory.py:104`), `letterbox_px_1080` (legacy fallback đổi sang `letterbox_ratio` ở `:179`) theo `1080p`, `AnimatedLayer` `x`/`y` theo output px, `focal`/`scale_anchor` theo `0..1` | 1 hệ quy chiếu nhất quán (ưu tiên tỉ lệ `0..1` hoặc 1 reference height duy nhất) | Cùng một con số `20` ở hai khóa cạnh nhau lại mang ý nghĩa khác nhau khi đổi độ phân giải `480p`/`720p`/`1080p` | Preview `480p` trông khác tỉ lệ chuyển động so với final `1080p` ở lớp `AnimatedLayer` |
| `RF-12` | Medium | `_depth_problems()` (`cinematic_continuity.py:58-77` bản vá) mới kiểm dịch chuyển ngang `depth_offsets`, chưa kiểm nhảy `scale_from`/`scale_to` giữa 2 clip `depth_stack` hoặc khi thoát hero về phẳng (`scale = 1.0`) | Nếu kiểm liên tục hero thì kiểm cả vị trí lẫn độ phóng (`scale`) | Subject kết thúc ở `scale_to: 1.15` rồi sang clip phẳng (scale `1.0`) vẫn pass continuity nhưng vẫn giật kích thước | Lọt lỗi snap scale khi thoát hero |

### Nhóm 4 — Keyframe & Animation Clock (`keys`, `enter`, `exit`, `fade`)

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-13` | Medium | Mặc định easing lệch nhau theo loại lớp: `KeyframeLayerMotion._curve()` dùng `ease_out` (`tools/vidkit/vidkit/scene/impl/keyframe_layer_motion.py:98-101`), `cinematic-fullbleed` dùng `smooth` (smoothstep), `FX-02` dùng `smooth` | Một mặc định chung (hoặc ghi rõ khác biệt trong spec/UI) | Bỏ trống easing cho 2 lớp chạy cùng lúc lại lệch nhịp tăng/giảm tốc | Khó đồng bộ chuyển động chữ và camera |
| `RF-14` | Medium | `AnimatedLayer.draw()` (`tools/vidkit/vidkit/scene/impl/animated_layer.py:118-126`) làm tròn `origin = (round(...), round(...))` và `BILINEAR` resize/rotate | Chuyển động chậm mượt sub-pixel đồng nhất với camera | Dịch chuyển chậm trên overlay/card có thể nhích từng bậc `1px` | Cảm giác rung/bậc thang nhẹ khi di chuyển chậm |
| `RF-15` | Low | Preset `rise`/`slide_left`/`slide_right`/`sink` gắn cứng `40.0` / `80.0` **output px** (`keyframe_layer_motion.py:25-39`) | Preset giữ cùng độ lớn thị giác trên mọi độ phân giải | `"rise"` trên `720p` nhìn xa gấp đôi trên `1440p` | Bản draft độ phân giải thấp và bản final có cảm giác biên độ khác nhau |
| `RF-16` | Low | `AnimatedLayer` (`enter`/`exit`/`keys`) không hỗ trợ `span_offset`/`total_seconds` như `CinematicTypography` (`cinematic_fullbleed.py:362-383`) | Overlay có animation cắt qua beat vẫn tiếp tục chuyển động | Nếu một overlay dùng `enter`/`exit`/`keys` bị chia thành 2 đoạn, animation vào/ra lặp lại ở mối cắt | Chữ/card giật vào lại giữa chừng khi vượt biên clip |

### Nhóm 5 — Transitions / Joins / Hold Frames

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-17` | **High** | `SceneEditCompiler._join()` (`scene_edit_compiler.py:59-85`): bỏ trống `transition` ở clip `k >= 1` **không** phải hard cut mà ngầm chèn `defaults.join_fx` / `defaults.join_seconds` từ niche pack | Không khai transition = **cắt thẳng (hard cut)** | Tự động chèn dissolve ngầm từ pack, sau đó có thể xung đột với continuity hoặc làm đổi độ dài chồng khung ngoài ý muốn | Editor muốn cắt thẳng trên cùng master nhưng vẫn bị dính dissolve (hoặc báo lỗi continuity khó hiểu) |
| `RF-18` | Medium | `check_cinematic_continuity()` (`cinematic_continuity.py:165-186`) trên `HEAD` mặc định `strict=False`, chỉ dừng build cho cặp đã khai `camera.continuity`, bỏ qua cặp cùng master không khai | Mọi mối cắt cùng master dù có khai nhãn nhóm hay không đều áp cùng quy tắc an toàn | Quên ghi `camera.continuity` là lọt hết kiểm tra ở `ProjectSceneBuilder` | Phải nhớ gắn thêm nhãn nhóm thủ công mới được bảo vệ |

### Nhóm 6 — Lint Severity (`ERROR` vs. `WARNING`)

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-19` | **Critical** | `video_build_cli.py` trên `HEAD` in `WARNING LINT-CAM-CONT` và trả exit `0` *(bản vá working-tree đã nâng lên `ERROR` exit `1`)* | Lỗi phá vỡ liên tục hình ảnh/parallax phải chặn build | Báo warning nhưng vẫn render ra video giật | Lọt bản dựng hỏng giây 4 |
| `RF-20` | **High** | `LINT-GLYPH` (`glyph_rule.py:75,80`), `LINT-UNKNOWN` (`unknown_layer_rule.py:25`), `unknown intent key` (`intent_wiring.py:30`), `unknown key` (`scene_key_checker.py:91`) vẫn là `WARNING` | Thiếu ký tự (ra ô vuông `□`) hoặc gõ sai tên khóa phải báo lỗi ngay | Build vẫn chạy qua và render ký tự hỏng / bỏ qua chỉ dẫn gõ nhầm | Sai chính tả khóa trong intent hoặc mất dấu tiếng Việt mà không dừng build |
| `RF-21` | **High** | **Bug cài đặt phát hiện khi kiểm toán:** `MaskSubjectRule` (`qa/impl/mask_rule.py:29-34`) và `LookDriftRule` (`qa/impl/look_drift_rule.py:37-42`) truyền chuỗi severity vào vị trí `message` và số giây vào vị trí `severity` của `Finding` | `Finding` luôn nhận đúng `(code, message, scene, second, severity=...)` | `f.severity` nhận kiểu `float`, nên `f.severity == "error"` luôn `False` và `video_build_cli.py:263` (`f.severity.upper()`) crash `AttributeError` khi rule kích hoạt | Mặt nạ sai/thiếu làm crash build thay vì báo lỗi `LINT-MASK-EMPTY` rõ ràng |
| `RF-22` | Medium | Toàn bộ nhóm `LINT-BP08` dùng chung 1 mức `lint.bp08_level` (`timeline_lint_rules.py:18-32`), gộp cả lỗi chất lượng thật (`LINT-TEXT-MOTION`) lẫn gợi ý nhịp dựng chủ quan (`LINT-CAMERA-MIX`, `LINT-JOIN-MIX`) | Tách lỗi kỹ thuật (nên chặn) khỏi gợi ý thẩm mỹ (nên cảnh báo) | Muốn chặn zoom chữ thì buộc phải biến cả tỉ lệ zoom-in/mix chuyển cảnh thành lỗi cứng | Editor phải tắt cả cụm hoặc liên tục bị lỗi giả vì gu nhịp dựng |

### Nhóm 7 — `intent` & `comic` Authoring

| ID | Mức | Cơ chế & dẫn chứng | Kỳ vọng của editor NLE | Hành vi thực tế của `vidkit` | Kịch bản gây lỗi / bất ngờ |
| :--- | :-: | :--- | :--- | :--- | :--- |
| `RF-23` | Medium | `MasterFrameMotionLayer` (`tools/vidkit/vidkit/comic/impl/master_frame_motion.py:76-92`) dùng `dt = t - self._span.start`, dịch nguyên pixel `round(...)` cho `bob`/`parallax`/`slide_in` | Plate comic nối qua nhiều khung vẫn giữ pha `breath`/`bob`/`parallax` và dịch sub-pixel | Mỗi clip reset pha `sin()` về `0` và dịch theo bậc `1px` | Nhân vật/plate khựng pha mỗi khi chuyển beat trên cùng 1 trang |
| `RF-24` | Medium | `DefaultIntentExpander` từ chối `units: "ratio"` dùng chung với named `move` (`default_intent_expander.py:145-146`), trong khi `SceneEditCompiler` luôn phát `units: "ratio"` (`scene_edit_compiler.py:114`) | Đã chọn luồng `timeline.json` thì vẫn dùng được named move (`push`, `drift`, ...) | Bị chặn, buộc quay về tọa độ tay hoặc đổi lớp authoring | Tăng ma sát khi viết scene bằng `intent` |
| `RF-25` | Low | `_reject_wrapper_on_reader()` (`intent_wiring.py:265-272`) cấm `enter`/`exit`/`keys`/`mask`/`blend` trên `adjust`/`effect`/`warp` | Adjustment layer trong After Effects có thể keyframe opacity/mask trực tiếp | Phải tự bọc thủ công vào `{"fx": "group", "layers": [...]}` (tuy đã có thông báo lỗi kèm hướng sửa rõ) | Thêm bước bọc JSON thừa cho thao tác quen thuộc |

---

## 3. Đề xuất phân loại lại Severity của các mã `LINT-*`

**Nguyên tắc:**
- **`ERROR` (chặn build, exit `1`):** mọi lỗi làm hỏng pixel/glyph, mất liên tục vật lý (jump/reversal/snap), mất dữ liệu đầu vào (mask/key sai), hoặc vi phạm ràng buộc cứng đã bật.
- **`WARNING` (nhắc nhở, không chặn):** mọi gợi ý thẩm mỹ, nhịp dựng chủ quan, hoặc ước lượng gần đúng có thể false-positive.

| Mã Lint / Diagnostic | Hiện tại | Đề xuất | Lý do |
| :--- | :-: | :-: | :--- |
| `LINT-CAM-CONT` | `WARNING` (`HEAD`) / `ERROR` (working tree) | **`ERROR`** | Giật crop, đảo chiều, snap parallax/scale khi thoát hero là lỗi hình ảnh thật |
| `LINT-GLYPH` | `WARNING` | **`ERROR`** | Thiếu font glyph render trực tiếp ô vuông `□` lên video |
| `LINT-MASK-EMPTY` | Bug arg (không hiệu lực) | **`ERROR`** | Subject mask không tồn tại làm sai toàn bộ vùng che/lộ |
| `unknown intent key` / `unknown layer key` | `WARNING` | **`ERROR`** | Gõ sai tên khóa khiến chỉ dẫn bị bỏ qua im lặng |
| `LINT-SOURCE-LINE` / `LINT-AI-DISCLOSURE` | `ERROR` (khi bật) | **`ERROR`** | Ràng buộc chính sách kênh bắt buộc |
| `LINT-TRACK-LOST` | `ERROR` | **`ERROR`** | Bám chuyển động bị mất làm lớp đứng đơ lệch đối tượng |
| `LINT-ASPECT` / `LINT-MAP-EMPTY` / `LINT-LUMA` | `ERROR` (khi bật) | **`ERROR`** | Lỗi bố cục / bản đồ rỗng / khung gần đen |
| `LINT-TEXT-MOTION` | `lint.bp08_level` | **`ERROR`** | Nhãn/chữ bị trôi/zoom theo nền là lỗi rõ ràng |
| `LINT-UNKNOWN` | `WARNING` | **`WARNING`** | Cảnh báo lớp cũ không kiểm sâu được (giữ để không chặn migration cũ) |
| `LINT-CONTRAST` / `LINT-FOOTAGE-FIT` | `WARNING` | **`WARNING`** | Ước lượng trên mẫu ảnh, có thể cần mắt người xác nhận |
| `LINT-BANDING` | `ERROR` (mặc định `banding_rule.py:69`) | **`WARNING`** (hoặc giữ `ERROR` theo pack) | Nên xác minh ngưỡng theo ngách; hiện mặc định đang chặn cứng |
| `LINT-STILL` / `LINT-OVERLAP` / `LINT-SUBJECT` / `LINT-SAFE-AREA` | `ERROR` (mặc định khi bật) | **`ERROR`** | Lỗi tĩnh quá hạn / chồng chữ / đè chủ thể / lấn vùng an toàn nền tảng |
| `LINT-DOUBLE-CROP` | `WARNING` hoặc `lint.bp08_level` | **`WARNING`** | Cảnh báo mất độ phân giải do crop kép + zoom |
| `LINT-LOOK-DRIFT` | Bug arg (crash `AttributeError`) | **`WARNING`** | Sửa bug đối số `Finding`; giữ `WARNING` vì tông màu có thể cố ý lệch theo cảnh |
| `LINT-CAMERA-MIX` / `LINT-JOIN-MIX` / `LINT-DWELL` / `LINT-BED-DB` | `lint.bp08_level` | **`WARNING`** | Heuristic nhịp dựng và thẩm mỹ theo cảnh |
| `LINT-COMIC-SPLIT-ATTENTION` | `ERROR` (chồng `target_phrase_span`, `:48`) / `WARNING` (`deadpan_hold`, `:54,:61`) | **Giữ tách mức** | `ERROR` khi hiệu ứng phá thoại đang đọc; `WARNING` khi gợi ý tải nhận thức |
| `clamp` của `zoom`/`pan`/`grain` (`RF-05`) | Im lặng | **`ERROR`** (hoặc `WARNING` cho legacy `grain > 1`) | Không bao giờ được âm thầm bỏ qua ý đồ của người dựng |

---

## 4. Ba hướng tái thiết kế triết lý cho `EPIC-057B` cân nhắc

| Phương án | Mô tả triết lý user-end | Giải quyết được | Trade-off |
| :--- | :--- | :--- | :--- |
| **OPT-A — Vá an toàn tại chỗ (`fail-loud + *_from/*_to`)** | Giữ mô hình mỗi clip độc lập, nhưng thêm `parallax_from/to`, sửa bug `Finding`, bỏ clamp ngầm, nâng nhóm lỗi cứng lên `ERROR`, sửa `easing` hold-frame nhất quán | `RF-04`, `RF-05`, `RF-09`, `RF-12`, `RF-19`, `RF-20`, `RF-21` | Ít rủi ro schema nhất; **vẫn** bắt editor/AI tự chia tay `zoom/focal/parallax` khi cắt 1 ảnh thành nhiều beat (`RF-01`, `RF-08`, `RF-10` chưa sạch gốc) |
| **OPT-B — Shot liên tục là đơn vị mặc định (NLE-native)** | Tách **visual shot (`master + depth_stack + 1 đường camera`)** khỏi **voice/subtitle beats**: 1 shot sống xuyên suốt nhiều câu thoại; `parallax_px` mặc định xuất phát từ `0` (origin-anchored); `transition` bỏ trống = hard cut; 1 hệ đơn vị tỉ lệ; sửa toàn bộ lỗi `ERROR` | Giải quyết **triệt để** `RF-01..RF-10`, `RF-17`, `RF-19..RF-22`, `RF-23` | Cần migration seam cho `timeline.json` cũ; effort thiết kế & test lớn hơn |
| **OPT-C — Lai hai tầng (đề xuất nghiên cứu trước ở `057B`)** | Đợt 1 ship ngay nền an toàn (`OPT-A` + bản vá working-tree + sửa bug `Finding` + chuẩn hóa `ERROR`/`WARNING` + `easing` hold-frame); Đợt 2 bổ sung `continuous shot` / `span_offset` cho picture & `depth_stack` + chế độ `parallax_anchor: "origin"` (giữ tương thích ngược schema cũ) | Đạt ngay tính an toàn trong khi tiến dần về đúng trực giác NLE không phá vỡ các video đang làm | Phải quản lý 2 pha rõ ràng trong `D-nnn` để không dừng mãi ở Đợt 1 |

---

## 5. Tài liệu tham chiếu đã đối chiếu
- `tools/vidkit/vidkit/timeline/impl/scene_edit_compiler.py`
- `tools/vidkit/vidkit/timeline/impl/edit_rules_time.py`
- `tools/vidkit/vidkit/scene/impl/sequential_scene.py`
- `tools/vidkit/vidkit/scene/impl/keyframe_layer_motion.py`
- `tools/vidkit/vidkit/scene/impl/animated_layer.py`
- `tools/vidkit/vidkit/fx/impl/cinematic_depth.py`
- `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py`
- `tools/vidkit/vidkit/project/impl/cinematic_factory.py`
- `tools/vidkit/vidkit/project/impl/cinematic_continuity.py`
- `tools/vidkit/vidkit/project/impl/project_scene_builder.py`
- `tools/vidkit/vidkit/project/impl/video_build_cli.py`
- `tools/vidkit/vidkit/project/impl/lint_rule_set.py`
- `tools/vidkit/vidkit/project/impl/timeline_lint_rules.py`
- `tools/vidkit/vidkit/project/impl/intent_wiring.py`
- `tools/vidkit/vidkit/intent/impl/default_intent_expander.py`
- `tools/vidkit/vidkit/comic/impl/master_frame_motion.py`
- `tools/vidkit/vidkit/qa/impl/mask_rule.py`, `look_drift_rule.py`, `glyph_rule.py`, `unknown_layer_rule.py`, `track_lost_rule.py`, `aspect_ratio_rule.py`
