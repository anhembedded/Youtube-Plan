# vidkit — Thiết kế mô-đun `core`

**Trạng thái:** v0.2, đã sửa theo lượt rà soát độc lập thứ nhất (§10); chờ lượt thứ hai. **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md` (mọi quy ước ở đó áp dụng; tài liệu này không chép lại).

## At a glance
- **Việc của mô-đun:** toán và vẽ không biết gì về video: hình học (khoảng thời gian, hình chữ nhật, phép biến đổi affine), đường cong làm mượt và nội suy, camera (đường đi của vùng nhìn, ánh xạ vùng cắt, lấy mẫu ảnh có nền đệm), mặt phẳng ghép lớp, chữ, sổ đăng ký, và các kiểu giá trị dùng chung.
- **Không làm:** lớp (`Layer`), cảnh, hiệu ứng (`scene`, `fx`); đọc tệp và tìm phông (`assets`); gọi ffmpeg (`media`); vùng bảo vệ và lint (`qa`).
- **Phụ thuộc:** chỉ Pillow và thư viện chuẩn; không nhập mô-đun nào của vidkit. Mọi mô-đun khác được nhập `core` (CONTRACTS §2).
- **Yêu cầu phục vụ:** VK-03, VK-04, VK-05, VK-06, VK-07, VK-09, VK-12, VK-42; góp phần VK-01, VK-14, VK-43, VK-44, VK-49, VK-50. **Truy vết rủi ro:** camera chuyển động liên tục và ảnh không rung phục vụ R-14 (video không thành trình chiếu ảnh tĩnh, VK-15 do `fx` và `qa` kiểm); khoảng đệm theo màu nền ảnh và dòng nguồn phục vụ C1 (ghi nguồn, VK-16); tất cả theo D-067, D-072, D-074.
- **Giới hạn:** `core` thuần: không vào ra tệp, tiến trình hay môi trường; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; giá trị mặc định ghi "ví dụ" là chưa chốt.
- **Xong khi:** mọi hợp đồng ở mục 2 có cài đặt và test ở bốn tầng theo mục 6; `render_lib.py` không còn hàm hình học, camera hay chữ mà vidkit cần.
- **Chờ:** rà soát độc lập (lượt 2); owner xem ở EPIC-009L.
- **Tiếp theo:** EPIC-009N (cài đặt `core`).

## 1. Trách nhiệm và ranh giới
| Thuộc `core` | Không thuộc `core`, nhận bởi |
| :--- | :--- |
| Phép biến đổi affine, `Span`, `Rect`, easing, nội suy | — |
| Camera: đường đi vùng cắt, bộ tính vùng cắt, bộ lấy mẫu ảnh (`ImageSampler`) | Lớp ảnh dùng camera và đặt tiêu điểm theo kênh: `fx`, `niche` |
| Ghép lớp RGBA lên mặt đục (`Canvas`) | Lớp có thời gian và siêu dữ liệu: `scene` |
| Vẽ và đo chữ (`TextRenderer`); nguồn phông là cổng `FontSource` | Tìm tệp phông trong repo: `assets` |
| Cổng báo cáo, cây gốc lỗi, `Registry` | In ra màn hình: `project`; lỗi riêng mô-đun: mô-đun đó |
| Kiểu giá trị dùng chung | Vùng bảo vệ, mặt phẳng camera, lint: `Layer` và `qa` (CONTRACTS §5.4) |

## 2. Hợp đồng công khai
Quy ước chung (tọa độ, alpha, thời gian) ở CONTRACTS §1. **Hiện có** nghĩa là skeleton đã có mã; **đích** là hợp đồng mà EPIC-009N cài đặt.

### 2.1. Kiểu dữ liệu
| Tên | Gồm | Đơn vị | Bất biến | Yêu cầu, trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| `Colour`, `Frame` | bộ ba số nguyên; ảnh RGBA Pillow | 0..255 mỗi kênh; điểm ảnh | như CONTRACTS §1 | VK-05; hiện có |
| `Composition`, `Picture`, `Theme`, `MediaFacts`, `Ctx` | như CONTRACTS §2, §3 | như CONTRACTS | như CONTRACTS | VK-03, VK-07; hiện có |
| `Span` | `start`, `end` | giây, thời gian cảnh | `start < end`; vi phạm thì `VidkitError` có cách sửa (dữ liệu có thể từ mốc phụ đề); có `duration` và `contains(t)` nửa mở `start <= t < end` | VK-01; đích |
| `Rect` | `x0`, `y0`, `x1`, `y1` | điểm ảnh, số thực | `x1 >= x0`, `y1 >= y0` (vi phạm: `ValueError`, lỗi lập trình); `width`, `height`; `intersects` chặt (hai hình chỉ chạm cạnh thì không giao, như phép kiểm cũ `a[0] < r[2] and a[2] > r[0]`); `intersection(other)` trả `Rect` hoặc `None`; `clip(frame)` | VK-08; đích |
| `CameraBox` | `cx`, `cy`, `height` | điểm ảnh của ảnh **thật** (không phải ảnh đo ban đầu) | `height > 0`; tiêu điểm `cx`, `cy`; `box_scale` đã được người gọi quy đổi (xem 9) | VK-06; đích |
| `CameraKey` | `time`, `box` | giây thời gian cảnh | khóa sắp xếp không giảm theo `time`; hai khóa cùng `time` được phép (bước nhảy, `u = 1`) | VK-06; đích |
| `Crop` | `left`, `top`, `width` | điểm ảnh ảnh thật | `width > 0`; chiều cao suy ra `width · h / w` của khung | VK-06; đích |
| `TextStyle` | `fill`, `alpha`, `stroke`, `stroke_width`, `shadow` (`TextShadow` hoặc `None`) | màu 0..255; độ rộng điểm ảnh | `alpha` 0..255; `stroke_width >= 0` | VK-05; đích |
| `TextShadow` | `colour`, `alpha`, `blur`, `dx`, `dy` | điểm ảnh | `blur >= 0` | VK-05; đích |

### 2.2. Cổng do `core` khai báo
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Transform` | `apply_point`, `inverse`, `warp`; đích: `then(other)`, `map_rect(rect)` | CONTRACTS §5.3; `then` ghép hai phép (áp dụng cái đầu trước); `map_rect` trả hình bao của bốn góc đã biến đổi | `ValueError` khi suy biến |
| `Canvas` | `image`, `size`, `fill`, `composite`; đích: `paste(image, origin)` | CONTRACTS §5.3; `paste` dán ảnh đục (có thể nhỏ hơn canvas) tại `origin` điểm ảnh, thay hẳn vùng đó, cắt phần ngoài canvas | `ValueError` khi `composite` khác cỡ |
| `TextRenderer` | `render`; đích: `wrap`, `measure`, `ink_bounds` | xem 2.3 | — |
| `FontSource`, `Reporter` | `load`; `info`, `warn` | CONTRACTS §5.3 | lớp con `VidkitError` nêu tệp |
| `Easing` | `value(u)` | `u` ngoài 0..1 được **kẹp** vào 0..1 trước khi tính; trả số thực (lò xo có thể vượt 1 một chút ở giữa, và đúng 1,0 tại `u = 1`) | — |
| `Interpolator` | `blend(a, b, t)` | **không kẹp** `t` (cho phép vượt, ví dụ lò xo); hình học cần `a`, `b` dương | `ValueError` khi hình học gặp giá trị không dương |
| `CropPlanner` | `plan(box, image_size, frame_size)`, `whole_image(image_size, frame_size, push)` | `box` tính theo ảnh thật; `plan` trả `Crop` đã kẹp (xem 4.2); `whole_image` trả `CameraBox` ôm cả ảnh vừa chiều rộng khung, đẩy vào `push` (0,04 là 4 phần trăm) | — |
| `CropPath` | `crop_at(t)` | `t` giây thời gian cảnh; trước khóa đầu và sau khóa cuối giữ nguyên | — |
| `ImageSampler` | `sample(picture, crop, frame_size)` | trả ảnh RGBA **đục** cỡ `frame_size` thấy vùng `crop` của ảnh; vùng ngoài ảnh mang màu `picture.backdrop` | — |
| `Camera` | `crop_at(t)`, `transform_at(t)` | cùng `Camera` và cùng `t` cho cùng kết quả cho mọi lớp dùng chung (VK-06); `transform_at` ánh xạ điểm ảnh ảnh thật lên điểm ảnh khung | — |
| `Registry[T]` | `register(name, factory, samples=())`, `get`, `names` | CONTRACTS §5.3 và §5.6 (cổng khai báo ở đây, cài đặt đầu tiên dùng ở EPIC-009C) | `VidkitError` |

### 2.3. Lớp cài đặt
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Affine` (hiện có; `then` hiện có, `map_rect` đích) | `Affine(a..f)`, `translate`, `scale`, `warp` | số thực, không làm tròn (VK-04). **Dùng cho phép biến đổi tổng quát và lớp nhỏ**; ảnh nền của camera đi qua `ImageSampler`, không qua `warp`. `warp` lọc bằng lấy trung bình khối khi thu nhỏ từ 2 lần (cỡ khối tối đa 16, ví dụ) và còn giới hạn ở thu nhỏ 1 đến 2 lần (xem 4.1) | `ValueError` |
| `PillowCanvas` (hiện có; `paste` đích) | `PillowCanvas(size, background)` | mặt đục; ghép alpha thẳng (VK-05) | `ValueError` |
| `PillowTextRenderer` (`render` hiện có; còn lại đích) | `render(size, text, font, centre, style)`; `wrap(text, font, max_width, max_lines=None, balance=True) -> list[str]`; `measure(lines, font, line_height=1.15) -> (rộng, cao)`; `ink_bounds(layer) -> Rect` | `render` vẽ một dòng trên lớp trong suốt theo `TextStyle` (bóng mờ vẽ trước chữ); `wrap` xuống dòng tham lam theo `max_width`, và khi kết quả đúng hai dòng và `balance` thì chia lại cho hai dòng gần bằng nhau, ưu tiên ngắt sau dấu câu (như `_wrap`, `_balance` cũ); `max_lines` chỉ để người gọi so với kết quả (người gọi thu nhỏ phông nếu quá); `measure`: rộng là dòng rộng nhất, cao là `số dòng × cỡ phông × line_height` (`line_height` mặc định 1,15 là ví dụ, mã cũ dùng 1,15 đến 1,54 tùy loại chữ); `ink_bounds`: hình bao của điểm có alpha lớn hơn 32 (như `_ink` cũ) | — |
| `SmoothStep` | `value(u) = u²(3 − 2u)` sau kẹp | trùng `ease` của mã cũ | — |
| `LinearEasing` | `value(u) = u` sau kẹp | — | — |
| `SpringEasing(stiffness, damping)` (mức N) | lò xo giảm chấn về 1, ép đúng 1,0 tại `u = 1` | `stiffness`, `damping > 0`; độ vượt tối đa là ví dụ, e.g. 10 phần trăm | `ValueError` |
| `LinearInterpolator`, `GeometricInterpolator` | `a + (b − a)·t`; `a·(b/a)^t` | dùng cho vị trí, màu, độ mờ và (hình học) cỡ; **không** dùng để thay luật của `FixedPointCropPath` | `ValueError` |
| `FocusCropPlanner(focus_fraction, reference_height)` | `plan`, `whole_image` | **Tiêu điểm nằm ở `focus_fraction` chiều cao khung khi `frame_size.height == reference_height`, ngược lại ở 0,5** (luật `FOCUS_Y/H` của `rect_of` cũ, ví dụ kênh 860/1920 và 1920); kẹp **riêng từng trục**: trái dùng `width` so với bề ngang ảnh, trên dùng chiều cao vùng so với bề dọc ảnh; vùng nhỏ hơn ảnh luôn nằm trong ảnh; vùng lớn hơn ảnh thì giữ cả ảnh trong khung (ngoài ảnh là nền) | — |
| `FixedPointCropPath(keys, easing)` | `crop_at(t)` | **Nội suy trong không gian vùng cắt đã kẹp**: người gọi đưa các `Crop` đã qua `plan`. Giữa hai khóa: chiều rộng cùng cỡ (`\|r − 1\| < 1e-4`, `r` là tỉ số chiều rộng) thì lia, `left`, `top` nội suy tuyến tính theo `u`; khác cỡ thì phóng quanh **một điểm cố định** ánh xạ vùng đầu lên vùng sau, `q = r^u`, để mọi điểm ảnh đi thẳng và không có nếp gấp khi vùng chạm mép (yêu cầu owner, video 02); `u` lấy từ `Easing`; hai khóa cùng `time` thì `u = 1` | `VidkitError` khi khóa rỗng hoặc không sắp xếp |
| `PaddedLanczosSampler` | `sample` | lấy mẫu bằng `resize` LANCZOS với hộp số thực (chính xác dưới điểm ảnh); ảnh nguồn được **đệm lề bằng màu nền** của `Picture` một lần (lề lớn dần theo nhu cầu), nên vùng cắt vượt mép ảnh không làm ảnh rung và mép trùng màu nền khung (VK-07); nhìn rộng thì dùng bản thu nhỏ trước theo bội 2 (tối đa 8) để vẫn còn ít nhất 1,5 điểm ảnh nguồn mỗi điểm ảnh ra; bộ nhớ đệm (bản đệm lề, bản thu nhỏ) **riêng của thể hiện** và có giới hạn kích thước | — |
| `ImageCamera(keys, planner, easing, sampler, image_size, frame_size)` | `crop_at`, `transform_at` | khi dựng: `plan` từng khóa rồi tạo `FixedPointCropPath`; `crop_at(t)` thuần theo `t`; `transform_at(t)` trả `Affine` tỉ lệ `frame/width` và dịch theo `Crop` | — |
| `DictRegistry` | cài đặt `Registry` | một `dict` riêng của thể hiện | `VidkitError` |

## 3. Phụ thuộc
- **Nhập:** chỉ Pillow và thư viện chuẩn (`dataclasses`, `abc`, `math`, `typing`).
- **Nhận qua hàm khởi tạo:** `ImageCamera` nhận `CropPlanner`, `Easing`, `ImageSampler`; `FixedPointCropPath` nhận `Easing`. Không cổng nào của mô-đun khác.
- **Lớp cụ thể do `project` tiêm:** `PillowCanvas`, `PillowTextRenderer`, `Affine`, các easing, `PaddedLanczosSampler`, `DictRegistry`.
- **Ai nhập `core`:** mọi mô-đun khác, qua gói gốc `vidkit.core`.

## 4. Hành vi và thuật toán
1. **Affine và `warp`.** Ma trận 2×3 số thực; `warp` dùng bicubic trên ảnh `RGBa` (nhân trước alpha) và trả RGBA thẳng. Với thu nhỏ từ 2 lần, lấy trung bình khối trước. **Giới hạn đã biết** (đo ở rà soát): thu nhỏ từ 1 đến 2 lần (hệ số 0,55 đến 1) làm các vạch 1 điểm ảnh bị răng cưa vì bicubic của Pillow không lọc trước; mép ảnh của `warp` là nhị phân (alpha 0 hoặc 255), nên `warp` **không** dùng cho ảnh nền của camera. Hợp đồng đích cho `warp`: bộ test độ nhấp nháy ở hệ số 0,9, 0,7, 0,55, 0,36, 0,25 với ngưỡng độ lệch chuẩn ví dụ 5 mức xám; nếu cài đặt không đạt ở hệ số 0,55 đến 0,9 thì ghi rõ giới hạn và `fx` chỉ dùng `warp` cho lớp nhỏ.
2. **Camera.** `ImageCamera` dựng `Crop` cho từng khóa bằng `FocusCropPlanner.plan` rồi `FixedPointCropPath` nội suy **các `Crop` đã kẹp** (đúng như `move` cũ, tránh nếp gấp khi vùng cuối bị kẹp ở mép). Công thức `plan` theo `rect_of` cũ: `width = height · w/h`; `left` kẹp trong `[min(0, IW − width), max(0, IW − width)]`; `top = cy − height · tiêu_điểm`, kẹp tương tự theo `IH`; `tiêu_điểm` là `focus_fraction` hoặc 0,5 (xem 2.3). `whole_image` theo `wide` cũ.
3. **Lấy mẫu và nền đệm (VK-07).** Khung do `PaddedLanczosSampler` trả là ảnh đục, vùng ngoài ảnh mang màu nền của ảnh, nên lớp ảnh không phụ thuộc `Canvas.fill` và dùng được ở khung con (ví dụ nửa màn hình 540 điểm ảnh): `fx` dán kết quả bằng `Canvas.paste(image, origin)`. Ở lớp ảnh không nằm dưới cùng, nó thay hẳn vùng nó dán.
4. **Easing, nội suy (VK-09).** "Nội suy có kẹp" nghĩa là `Easing` kẹp đầu vào `u` vào 0..1; `Interpolator.blend` không kẹp để lò xo vượt được. `SpringEasing` (mức N) đúng 1,0 tại `u = 1`.
5. **Chữ.** `render` vẽ trên lớp trong suốt, bóng mờ trước chữ, viền theo `TextStyle`. `wrap` và `measure` như bảng 2.3; chữ rộng hơn khung không bị cắt âm thầm: `measure` trả cỡ đúng để `fx` và `qa` phát hiện (CONTRACTS §4 điểm 6). Phông không có glyph (mũi tên "→", ký tự đo "MM" của mã cũ) là việc của EPIC-009N: hoặc vẽ hình thay thế, hoặc báo `VidkitError` nêu ký tự (mục 9).
6. **Tất định và lệch hệ điều hành.** Không số ngẫu nhiên, không float32 ngầm. Chữ có thể lệch nhẹ giữa các phiên bản FreeType và Pillow; dung sai Windows và Linux đo ở EPIC-009R (VK-12). Hằng số kênh (tiêu điểm 860/1920) do `niche` đưa vào, không đặt cứng ở `core`.
7. **Hiệu năng.** Mục tiêu đo ở EPIC-009N: một khung 1080 × 1920 từ ảnh nguồn khoảng 3400 × 4800 trong thời gian thấp hơn mức của `render_lib.py` hiện nay (đo bằng cách chạy cả hai trên cùng ảnh); chưa đặt con số cứng trước khi đo (VK-32).

## 5. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| `Composition` không hợp lệ; `Span` có `start >= end`; khóa camera rỗng hay không sắp xếp | `VidkitError` | cách sửa |
| `Rect` đảo thứ tự; `Affine` suy biến; lớp khác cỡ canvas; tham số easing sai; nội suy hình học với giá trị không dương | `ValueError` | lỗi lập trình; danh sách theo CONTRACTS §4 điểm 2 (cập nhật cùng commit cài đặt) |
| `Registry`: tên trùng hoặc không có | `VidkitError` | cách sửa, liệt kê tên đang có |
| Không thấy phông; ảnh không đọc được | `VidkitError` (lớp con của `assets`) | tệp, nơi đã tìm |

## 6. Kế hoạch test
| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_affine_translate_keeps_float_position`, `test_shrunk_square_lands_where_the_map_says`, `test_shrinking_thin_stripes_does_not_alias` (cần mở rộng sang hệ số 0,9, 0,7, 0,55, 0,36, 0,25), `test_inverse_round_trip` (đã có) | không | VK-04 |
| Unit | `test_canvas_rejects_layer_of_other_size` (đã có, ở `tests/unit/core/test_text_alpha.py`), `test_canvas_paste_replaces_region_and_clips` (sẽ thêm) | không | VK-05 |
| Unit | `test_span_rejects_empty_with_a_fix`, `test_span_contains_is_half_open`, `test_rect_rejects_inverted_bounds`, `test_rect_intersects_is_strict_on_touching`, `test_rect_intersection_and_clip`, `test_transform_map_rect_and_then` (sẽ thêm) | không | VK-04, VK-08 |
| Unit | `test_smoothstep_matches_the_old_ease_at_sample_points`, `test_easing_clamps_input`, `test_spring_settles_at_exactly_one`, `test_blend_does_not_clamp`, `test_geometric_blend_keeps_a_steady_rate`, `test_geometric_blend_rejects_non_positive` (sẽ thêm) | không | VK-09 |
| Unit | `test_crop_planner_matches_old_rect_of_on_sample_boxes` (giá trị tính tay từ `rect_of` cho hộp nhỏ, hộp sát mép, hộp lớn hơn ảnh), `test_planner_uses_half_height_when_frame_is_not_reference_height`, `test_whole_image_matches_old_wide` (sẽ thêm) | không | VK-06 |
| Unit | `test_crop_path_pans_when_same_size_and_zooms_about_a_fixed_point`, `test_crop_path_with_a_clamped_end_crop_travels_straight_without_a_kink`, `test_crop_path_equal_key_times_step`, `test_crop_path_holds_before_first_and_after_last_key` (sẽ thêm) | không | VK-06 |
| Module | `test_core_text_alpha_leaves_no_hole` (đã có; dùng Pillow thật nên thuộc tầng module khi cài đặt, chuyển chỗ), `test_wrap_breaks_greedily_and_balances_exactly_two_lines`, `test_measure_reports_width_and_height_with_line_height`, `test_ink_bounds_ignores_faint_pixels`, `test_text_style_shadow_is_drawn_under_the_text` (sẽ thêm) | font mặc định của Pillow | VK-05 |
| Module | `test_camera_focus_maps_to_the_focus_line_at_every_frame` (tiêu điểm của hộp rơi vào `focus_fraction · h` ở mọi khung), `test_camera_is_the_same_for_every_layer_sharing_it`, `test_box_larger_than_image_keeps_whole_image_in_frame` (sẽ thêm) | không | VK-06 |
| Module | `test_sampler_pads_with_backdrop_colour_and_is_subpixel_exact`, `test_sampler_view_outside_the_image_does_not_shake` (nội dung dịch đều theo từng bước nhỏ), `test_sampler_cache_is_per_instance_and_bounded` (sẽ thêm) | `Picture` giả | VK-07, VK-44 |
| Module | `test_registry_rejects_duplicate_and_unknown_names`, `test_registry_instances_do_not_share_state`, `test_registry_samples_build_instances` (sẽ thêm, cùng `Registry` ở EPIC-009C) | không | VK-14, VK-44 |
| Integration | không áp dụng ở mô-đun này: `core` không gọi ffmpeg hay đọc tệp; chạy suốt được kiểm bởi `test_build_command_produces_expected_clip` (project) và bản vàng VK-30 ở mốc 1, nơi camera phóng ra được thử đầu cuối | — | — |
| Regression | `test_regression_translucent_text_leaves_no_hole` (đã có), `test_regression_zoom_out_of_the_wide_view_does_not_shake` (sẽ thêm: vùng cắt vượt mép ảnh khi phóng ra từ cảnh rộng, nội dung dịch từng bước nhỏ, mép trùng màu nền; lỗi ở video 02 và 07), `test_regression_camera_subpixel_push_has_no_jitter` (sẽ thêm: đẩy 0,1 điểm ảnh mỗi khung qua `ImageCamera`, lỗi rung ở cảnh 7 video 07) | không | VK-04, VK-05, VK-07, VK-48 |

## 7. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-03, VK-42 | 2.1 `Composition`, `Span`; mục 5 | `test_composition_frame_count_and_time`, `test_unusable_compositions_are_refused_with_a_fix`, `test_span_rejects_empty_with_a_fix` |
| VK-04 | 2.3 `Affine`; 4.1, 4.2 | `test_affine_translate_keeps_float_position`, `test_regression_camera_subpixel_push_has_no_jitter` |
| VK-05 | 2.2 `Canvas`, `TextRenderer`; 4.5 | `test_core_text_alpha_leaves_no_hole`, `test_canvas_paste_replaces_region_and_clips` |
| VK-06 | 2.2 `Camera`, `CropPlanner`, `CropPath`; 4.2 | `test_camera_focus_maps_to_the_focus_line_at_every_frame`, `test_crop_path_with_a_clamped_end_crop_travels_straight_without_a_kink` |
| VK-07 | 2.3 `PaddedLanczosSampler`; 4.3 | `test_sampler_pads_with_backdrop_colour_and_is_subpixel_exact` |
| VK-09 | 2.2 `Easing`, `Interpolator`; 4.4 | `test_easing_clamps_input`, `test_blend_does_not_clamp`, `test_spring_settles_at_exactly_one`, `test_geometric_blend_keeps_a_steady_rate` |
| VK-12 | 4.6: không số ngẫu nhiên, phép toán số thực của Python; đây là **hành vi**, không phải hợp đồng cổng | bản vàng so cùng máy ở `tests/regression/test_regressions.py`; dung sai giữa Windows và Linux **chưa có bằng chứng**, đo ở EPIC-009R |
| VK-14 | 2.2 `Registry` | `test_registry_*` |

## 8. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `core` | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `ease(t)`, `lerp(a, b, t)` | `SmoothStep`, `LinearInterpolator` | Cùng giá trị (`t*t*(3−2t)` sau kẹp); `lerp` không kẹp |
| `move(img, keys, t, ...)` | `ImageCamera` (`plan` từng khóa rồi `FixedPointCropPath`) | Nội suy **các vùng cắt đã kẹp**; lia khi cùng cỡ (`1e-4`), phóng quanh điểm cố định khi khác cỡ, `q = r^u`; khóa cùng thời điểm (`t1 > t0`) thì `u = 1`; mọi điểm ảnh đi thẳng, không nếp gấp khi chạm mép (owner, video 02) |
| `path(keys, t)` | **bỏ**: không có chỗ gọi nào trong mã hiện nay và khác `move` (nội suy hộp, không phải vùng cắt) | Không mang sang |
| `rect_of(img, cx, cy, ch, w, h)` | `FocusCropPlanner.plan` | Tiêu điểm ở `FOCUS_Y/H` chỉ khi khung cao đúng `H`, ngược lại 0,5; kẹp riêng từng trục; hộp lớn hơn ảnh giữ cả ảnh; `box_scale` quy đổi do người gọi (mục 9) |
| `cam`, `wide` | `ImageCamera`, `CropPlanner.whole_image` | Chính xác dưới điểm ảnh, không làm tròn (lỗi rung ở cảnh 7 video 07) |
| `_show`, `_PAD`, `_SHOW_CACHE` | `PaddedLanczosSampler` (giữ cơ chế: lề màu nền, bản thu nhỏ theo bội 2 tối đa 8, `resize` LANCZOS với hộp số thực, bộ nhớ đệm có giới hạn) | Phóng ra từ cảnh rộng không rung; khung nền cùng màu nền ảnh (owner); bộ nhớ đệm **theo thể hiện** thay cho dict toàn cục |
| `_register`, `_plane_of`, `protect`, `mark`, `_PROT`, `_CTX`, `VIOLATIONS` | không ở `core`: `Layer.protected_regions`, `plane` (CONTRACTS §5.4), lint ở `qa`; `Rect.clip` thay phép cắt khung của `_register` | Vùng bảo vệ bị cắt vào khung; không trạng thái chung |
| `text`, `put`, `_ink`, `_wrap`, `_balance`, kiểu chữ `sub`, `title`, `credit`, `note` | `TextRenderer.render`, `wrap`, `measure`, `ink_bounds`, `TextStyle`; các loại chữ của kênh là hồ sơ ngách (`niche`) | Chữ trên lớp trong suốt (lỗi lỗ dưới chữ trong suốt ở video 07); `wrap` tham lam rồi cân hai dòng có thưởng dấu câu; bóng mờ; hộp bao theo alpha lớn hơn 32 |
| `fade(t, t0, t1, f)` | thuộc `fx` (khoảng nửa mở), dùng `Easing` | Giá trị không đổi giữa khoảng đóng và nửa mở |
| `W, H, FPS`, `SAFE_L`, `FOCUS_Y`, `TITLE_CY`... | `Composition`, `Theme`, `focus_fraction` và `reference_height` của `FocusCropPlanner` do `niche` đưa vào | Không còn hằng toàn cục |

## 9. Điều còn mở và tiếp theo
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| `box_scale` của ảnh độ phân giải cao: `Picture` mang hệ số, hay `assets` quy đổi hộp | EPIC-009F | `plan` nhận hộp theo ảnh thật; người gọi quy đổi |
| `warp` đạt bộ test lọc ở hệ số 0,55 đến 0,9 bằng cách nào, hay chỉ ghi giới hạn | EPIC-009N | 4.1 |
| Glyph thiếu ("→", "MM"): vẽ hình thay thế hay báo lỗi | EPIC-009N, EPIC-009D | mã cũ vẽ mũi tên tay |
| Giá trị mặc định của `SpringEasing` và `line_height` | EPIC-009N | ví dụ, chốt theo mắt nhìn và so với mã cũ |
| Giới hạn kích thước bộ nhớ đệm của `PaddedLanczosSampler` | EPIC-009N | đo bộ nhớ trên ảnh 3400 × 4800 |
| Hiệu năng so với mã cũ | EPIC-009N, EPIC-009R | 4.7 |

- **Tiếp theo:** EPIC-009N cài đặt theo thiết kế này, test trước (đỏ rồi xanh), bốn tầng, quy tắc mã; rà soát độc lập theo nhóm M, N, O (D-070).
- **Ai duyệt:** owner xem cùng bộ thiết kế ở EPIC-009L.

## 10. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Lượt 1: agent mới, ngữ cảnh riêng, cùng loại mô hình với người viết | 2 chặn, 11 cần sửa, 6 nhỏ; đã sửa trong v0.2: nội suy trong không gian vùng cắt đã kẹp (`FixedPointCropPath` thay `CameraPath`), thay `Affine.warp` bằng `PaddedLanczosSampler` cho ảnh nền camera (giữ lề màu nền, lọc LANCZOS, bộ nhớ đệm theo thể hiện) và ghi rõ giới hạn lọc và mép của `warp`, luật `FOCUS_Y` theo chiều cao khung và kẹp riêng từng trục, `box_scale`, `whole_image`, `Rect` và `Span` đủ thao tác, `Transform.then` và `map_rect`, `Canvas.paste`, `TextStyle`, `wrap` và `measure` đủ tham số, nội suy không kẹp so với easing kẹp, bỏ `path` (không dùng), `Span` ném `VidkitError`, đặt lại tầng test và tên test, truy vết, đồng bộ `Registry` với CONTRACTS | Sửa rồi rà soát lại (lượt 2) |
