# vidkit — Thiết kế mô-đun `core`

**Trạng thái:** v0.1, chờ rà soát độc lập (D-070). **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md` (mọi quy ước ở đó áp dụng; tài liệu này không chép lại).

## At a glance
- **Việc của mô-đun:** toán và vẽ không biết gì về video: hình học (điểm, hình chữ nhật, khoảng thời gian, phép biến đổi affine), đường cong làm mượt và nội suy, camera (đường đi của hộp nhìn và phép ánh xạ ảnh nguồn lên khung), mặt phẳng ghép lớp, chữ, sổ đăng ký, và các kiểu giá trị dùng chung.
- **Không làm:** lớp (`Layer`), cảnh, hiệu ứng (`scene`, `fx`); đọc tệp (`assets`); gọi ffmpeg (`media`).
- **Phụ thuộc:** chỉ Pillow và thư viện chuẩn; không nhập mô-đun nào của vidkit. Mọi mô-đun khác được nhập `core` (CONTRACTS §2).
- **Yêu cầu phục vụ:** VK-04, VK-05, VK-06, VK-07, VK-09, VK-12; góp phần VK-01, VK-14, VK-43, VK-44, VK-49, VK-50.
- **Giới hạn:** `core` thuần: không vào ra tệp, tiến trình hay môi trường; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng.
- **Xong khi:** mọi hợp đồng ở mục 2 có cài đặt và test ở bốn tầng theo mục 6; `render_lib.py` không còn hàm hình học hay chữ mà vidkit cần.
- **Chờ:** rà soát độc lập; owner xem ở EPIC-009L.
- **Tiếp theo:** EPIC-009N (cài đặt `core`).

## 1. Trách nhiệm và ranh giới
`core` có một lý do để đổi: cách tính toán và vẽ cơ bản mà không phụ thuộc vào ý niệm "cảnh" hay "video".

| Thuộc `core` | Không thuộc `core`, nhận bởi |
| :--- | :--- |
| Phép biến đổi affine, `Span`, `Rect`, camera, easing, nội suy | — |
| Ghép lớp RGBA lên mặt đục (`Canvas`) | Lớp có thời gian và siêu dữ liệu: `scene` |
| Vẽ và đo chữ (`TextRenderer`), nguồn phông (`FontSource` là cổng) | Tìm tệp phông trong repo: `assets` |
| Cổng báo cáo (`Reporter`), cây gốc lỗi (`VidkitError`), `Registry` | In ra màn hình: `project`; lỗi riêng từng mô-đun: mô-đun đó |
| Kiểu giá trị dùng chung (`Composition`, `Picture`, `Theme`, `MediaFacts`, `Ctx`) | Hiệu ứng dùng camera và chữ: `fx`; đọc ảnh: `assets` |

## 2. Hợp đồng công khai
Quy ước chung (tọa độ, alpha, thời gian) ở CONTRACTS §1; không nhắc lại. **Hiện có** nghĩa là skeleton đã có mã; **đích** là hợp đồng mà EPIC-009N cài đặt.

### 2.1. Kiểu dữ liệu
| Tên | Gồm | Bất biến | Trạng thái |
| :--- | :--- | :--- | :--- |
| `Composition`, `Picture`, `Theme`, `MediaFacts`, `Ctx` | như CONTRACTS §2 và §3 | như CONTRACTS | hiện có |
| `Span` | `start`, `end` (giây, thời gian cảnh) | `start < end`; vi phạm thì `ValueError` (lỗi lập trình) | đích |
| `Rect` | `x0`, `y0`, `x1`, `y1` (điểm ảnh, số thực) | `x1 >= x0`, `y1 >= y0`; vi phạm thì `ValueError`; có `width`, `height`, `intersects(other)` | đích (skeleton đã bỏ) |
| `CameraBox` | `cx`, `cy` (tiêu điểm trên ảnh nguồn, điểm ảnh nguồn), `height` (chiều cao vùng nhìn, điểm ảnh nguồn) | `height > 0` | đích |
| `CameraKey` | `time` (giây, thời gian cảnh), `box` (`CameraBox`) | khóa sắp xếp tăng theo `time` | đích |
| `Crop` | `left`, `top`, `width` (điểm ảnh nguồn; chiều cao suy ra theo tỉ lệ khung) | `width > 0` | đích |

### 2.2. Cổng do `core` khai báo
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Transform` | `apply_point`, `inverse`, `warp` | CONTRACTS §5.3 | `ValueError` khi suy biến |
| `Canvas` | `image`, `size`, `fill`, `composite` | CONTRACTS §5.3; lớp luôn cùng cỡ canvas | `ValueError` khác cỡ |
| `TextRenderer` | `render`, `wrap`, `measure` (đích) | CONTRACTS §5.3 và §5.4 | — |
| `FontSource`, `Reporter` | `load`; `info`, `warn` | CONTRACTS §5.3 | lớp con `VidkitError` nêu tệp |
| `Easing` (đích) | `value(u)` | `u` ngoài 0..1 được kẹp vào 0..1; trả số thực 0..1 (riêng lò xo có thể vượt 1 trong khoảng ngắn, xem 4) | — |
| `Interpolator` (đích) | `blend(a, b, u)` | `a`, `b` số thực dương khi là nội suy hình học; trả giá trị giữa `a` và `b` theo `u` | `ValueError` nếu hình học mà `a` hoặc `b` không dương |
| `CameraPath` (đích) | `box_at(t)` | `t` giây thời gian cảnh; trả `CameraBox`; trước khóa đầu và sau khóa cuối giữ nguyên hộp đầu và cuối | — |
| `CropPlanner` (đích) | `plan(box, image_size, frame_size)` | trả `Crop` (vùng nguồn mà hộp nhìn thấy, đã kẹp trong ảnh khi hộp nhỏ hơn ảnh, hoặc giữ cả ảnh trong khung khi hộp lớn hơn ảnh) | — |
| `Camera` (đích) | `transform_at(t, image_size, frame_size)` | trả `Transform` ánh xạ điểm ảnh nguồn lên điểm ảnh khung; cùng `Camera` và cùng `t` cho cùng phép biến đổi cho mọi lớp dùng chung (VK-06) | — |
| `Registry[T]` (đích) | `register`, `get`, `names` | CONTRACTS §5.3 và §5.6 | `VidkitError` |

### 2.3. Lớp cài đặt
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Affine` (hiện có) | `Affine(a..f)`, `translate`, `scale`, `then`, `apply_point`, `inverse`, `warp` | float, không làm tròn (VK-04); `warp` lấy trung bình khối khi thu nhỏ từ 2 lần | `ValueError` |
| `PillowCanvas` (hiện có) | `PillowCanvas(size, background)` | mặt đục; ghép alpha thẳng (VK-05) | `ValueError` |
| `PillowTextRenderer` (hiện có; `wrap`, `measure` đích) | `render`; `wrap(text, font, max_width) -> list[str]`; `measure(lines, font) -> (rộng, cao)` | vẽ trên lớp trong suốt (VK-05); `wrap` xuống dòng và cân dòng như `_wrap`, `_balance` cũ | — |
| `SmoothStep` (đích) | `value(u) = u²(3 − 2u)` sau khi kẹp | trùng `ease` của mã cũ | — |
| `LinearEasing` (đích) | `value(u) = u` sau khi kẹp | — | — |
| `SpringEasing(stiffness, damping)` (đích, mức N) | lò xo giảm chấn về 1 | `damping > 0`; kết thúc ở 1,0 sai số dưới 0,001 ở `u = 1` | `ValueError` khi tham số không hợp lệ |
| `LinearInterpolator`, `GeometricInterpolator` (đích) | `a + (b − a)·u`; `a·(b/a)^u` | hình học dùng cho chiều cao vùng nhìn để phóng giữ tốc độ đều với mắt (như `path` cũ) | `ValueError` |
| `KeyedCameraPath(keys, easing, interpolator)` (đích) | đường đi qua các khóa, làm mượt giữa hai khóa | khóa cùng chiều cao: lia ngang; khác chiều cao: phóng quanh **một điểm cố định** ánh xạ vùng đầu lên vùng sau với tốc độ đều, để mọi điểm ảnh đi thẳng và không có nếp gấp khi vùng chạm mép ảnh (yêu cầu owner, video 02) | — |
| `FocusCropPlanner(focus_y)` (đích) | `focus_y` là tỉ lệ chiều cao khung chứa tiêu điểm (giá trị kênh `FOCUS_Y/H`, D-029) | tiêu điểm nằm ở `focus_y` của khung cao; vùng kẹp trong ảnh; hộp lớn hơn ảnh thì cả ảnh nằm trong khung | — |
| `ImageCamera(path, planner)` (đích) | `Camera` ghép `CameraPath` và `CropPlanner`, trả `Affine` | `transform_at` thuần theo `t` | — |
| `DictRegistry` (đích) | `Registry` với một `dict` riêng của thể hiện | CONTRACTS §5.6 | `VidkitError` |

## 3. Phụ thuộc
- **Nhập:** chỉ Pillow và thư viện chuẩn (`dataclasses`, `abc`, `math`, `typing`).
- **Cổng nhận qua hàm khởi tạo:** `ImageCamera` nhận `CameraPath` và `CropPlanner`; `KeyedCameraPath` nhận `Easing` và `Interpolator`; `FocusCropPlanner` nhận `focus_y`. Không có cổng nào của mô-đun khác.
- **Lớp cụ thể do `project` tiêm:** `PillowCanvas`, `PillowTextRenderer`, `Affine`, các easing, `DictRegistry`.
- **Ai nhập `core`:** mọi mô-đun khác, qua gói gốc `vidkit.core`.

## 4. Hành vi và thuật toán
1. **Affine.** Chuyển phép biến đổi nguồn sang khung bằng ma trận 2×3 số thực; `warp` dùng bicubic trên ảnh `RGBa` (nhân trước alpha) rồi trả về RGBA thẳng; khi hệ số thu nhỏ từ 2 trở lên, lấy trung bình khối trước. Giới hạn đã biết (SKELETON §4c): với phép co giãn lệch hai trục, cỡ khối chọn từ căn bậc hai của định thức nên chỉ lọc gần đúng; độ nét đổi bậc khi hệ số thu nhỏ qua 1/2, 1/3. Thiết kế đích xử lý riêng từng trục khi cần (quyết khi cài đặt, EPIC-009N).
2. **Camera.** `box_at(t)` nội suy các khóa: chiều cao vùng nhìn đổi hình học, tiêu điểm đổi tuyến tính hoặc theo điểm cố định (xem 2.3); giữa hai khóa dùng `Easing` (`SmoothStep` mặc định, như `ease` của mã cũ). `FocusCropPlanner` chuyển `CameraBox` thành `Crop` theo công thức của `rect_of` cũ (độ rộng `ch·w/h`, trái kẹp trong ảnh, trên là `cy − ch·focus_y`, kẹp trong ảnh), rồi `ImageCamera` dựng `Affine` ánh xạ `Crop` lên khung. **Phần đệm quanh ảnh** (khi hộp lớn hơn ảnh) không dựng bản sao ảnh có lề như `_show` cũ; `ImageLayer` tô nền bằng `Picture.backdrop` rồi ghép ảnh đã `warp` (trong suốt ngoài ảnh), nên không có lề để rung (VK-07).
3. **Easing và lò xo (VK-09, mức N).** Mọi easing nhận `u` đã kẹp vào 0..1. `SmoothStep` và `LinearEasing` đơn điệu. `SpringEasing` có thể vượt 1 một chút rồi hội tụ về 1; đây là ngoại lệ duy nhất của "trả 0..1". Giá trị tham số mặc định (độ cứng, giảm chấn) là ví dụ, chốt khi cài đặt theo mắt nhìn rồi ghi vào bảng.
4. **Chữ.** `render` vẽ một dòng căn giữa tại điểm cho trước trên lớp trong suốt. `wrap` và `measure` giữ hành vi của `_wrap`, `_balance` cũ (hai dòng cân, không quá số dòng cho phép); chữ rộng hơn khung không bị cắt âm thầm: `measure` trả đúng cỡ để `fx` và `qa` phát hiện (CONTRACTS §4 điểm 6).
5. **Ghép lớp.** `composite` nhân alpha lớp với `opacity` rồi `alpha_composite` lên mặt đục; kết quả luôn đục, điểm ảnh ngoài vùng lớp không đổi (VK-05).
6. **Tất định và lệch hệ điều hành.** Không số ngẫu nhiên, không float32 ngầm; phép toán số thực của Python. Chữ có thể lệch nhẹ giữa các phiên bản FreeType và Pillow; dung sai giữa Windows và Linux đo ở EPIC-009R (VK-12). Các hằng số mặc định của kênh (FOCUS_Y 860 trên 1920) do `niche` đưa vào, không đặt cứng trong `core`.

## 5. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| `Composition` không hợp lệ | `VidkitError` | cách sửa (đã có) |
| `Span`, `Rect` đảo thứ tự; `Affine` suy biến; lớp khác cỡ canvas; tham số easing sai; nội suy hình học với giá trị không dương | `ValueError` | lỗi lập trình, danh sách theo CONTRACTS §4 điểm 2 (cần thêm `Span`, `Rect`, easing, nội suy vào danh sách đó, sửa cùng commit cài đặt) |
| Khóa camera không sắp xếp hoặc rỗng | `VidkitError` | cách sửa: sắp khóa theo thời gian, ít nhất một khóa |
| `Registry`: tên trùng hoặc không có | `VidkitError` | cách sửa; liệt kê tên đang có |
| Không thấy phông | `VidkitError` (lớp con của `assets`) | các nơi đã tìm |

## 6. Kế hoạch test
| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_affine_translate_keeps_float_position`, `test_shrunk_square_lands_where_the_map_says`, `test_shrinking_thin_stripes_does_not_alias`, `test_inverse_round_trip` (đã có) | không | VK-04 |
| Unit | `test_span_and_rect_reject_inverted_bounds`, `test_rect_intersects` (sẽ thêm) | không | VK-04 |
| Unit | `test_smoothstep_matches_the_old_ease_at_sample_points`, `test_easing_clamps_input`, `test_spring_settles_at_one` (sẽ thêm) | không | VK-09 |
| Unit | `test_geometric_interpolation_keeps_a_steady_zoom_rate`, `test_geometric_interpolation_rejects_non_positive` (sẽ thêm) | không | VK-09 |
| Unit | `test_core_text_alpha_leaves_no_hole` (đã có), `test_wrap_balances_two_lines`, `test_measure_reports_overflow_wider_than_frame` (sẽ thêm) | font mặc định của Pillow | VK-05 |
| Unit | `test_keyed_path_holds_before_first_and_after_last_key`, `test_same_height_keys_pan`, `test_different_height_keys_zoom_about_a_fixed_point` (sẽ thêm) | không | VK-06 |
| Module | `test_camera_transform_is_the_same_for_every_layer_sharing_it` (hai lớp cùng camera cùng `t` cho cùng phép biến đổi) (sẽ thêm) | không | VK-06 |
| Module | `test_crop_planner_matches_the_old_rect_of_on_sample_boxes`, `test_box_larger_than_image_keeps_whole_image_in_frame` (sẽ thêm; so với giá trị tính tay từ `rect_of`) | không | VK-06 |
| Module | `test_canvas_composite_keeps_the_frame_opaque`, `test_canvas_rejects_layer_of_other_size` (đã có phần sau) | không | VK-05 |
| Module | `test_backdrop_padding_around_a_smaller_image_is_the_backdrop_colour` (qua `ImageCamera` và `Canvas`, sẽ thêm) | `Picture` giả | VK-07 |
| Module | `test_registry_rejects_duplicate_and_unknown_names`, `test_registry_instances_do_not_share_state` (sẽ thêm) | không | VK-14, VK-44 |
| Integration | không áp dụng: `core` không gọi ffmpeg hay tệp; bao phủ bởi `test_build_command_produces_expected_clip` ở tầng `project` | — | — |
| Regression | `test_regression_translucent_text_leaves_no_hole` (đã có), `test_regression_camera_zoom_does_not_jitter` (sẽ thêm: trôi 0,1 điểm ảnh mỗi khung, vị trí tâm tăng đều, lỗi rung ở cảnh 7 video 07) | không | VK-04, VK-05, VK-48 |

## 7. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-04 | 2.3 `Affine`; 4 điểm 1 | `test_affine_translate_keeps_float_position`, `test_regression_camera_zoom_does_not_jitter` |
| VK-05 | 2.2 `Canvas`, `TextRenderer`; 4 điểm 4 và 5 | `test_core_text_alpha_leaves_no_hole`, `test_canvas_composite_keeps_the_frame_opaque` |
| VK-06 | 2.2 `Camera`, `CameraPath`, `CropPlanner` | `test_camera_transform_is_the_same_for_every_layer_sharing_it` |
| VK-07 | 4 điểm 2 (nền theo `Picture.backdrop`) | `test_backdrop_padding_around_a_smaller_image_is_the_backdrop_colour` |
| VK-09 | 2.2 `Easing`, `Interpolator`; 2.3 | `test_smoothstep_matches_the_old_ease_at_sample_points` |
| VK-12 | 4 điểm 6 (tất định) | `test_regression_golden_mid_and_last_frame` (ở `niche`/`project`); dung sai giữa hệ điều hành ở EPIC-009R |
| VK-14 | 2.2 `Registry` | `test_registry_*` |

## 8. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `core` | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `ease(t)`, `lerp(a, b, t)` | `SmoothStep`, `LinearInterpolator` | Cùng giá trị (`t*t*(3−2t)` sau kẹp); thêm `GeometricInterpolator` cho chiều cao |
| `path(keys, t)` | `KeyedCameraPath` | Chiều cao đổi hình học; tiêu điểm tuyến tính |
| `move(img, keys, t, ...)` | `KeyedCameraPath` + `ImageCamera` | Phóng quanh một điểm cố định, mọi điểm ảnh đi thẳng, không nếp gấp khi chạm mép (owner, video 02) |
| `rect_of(img, cx, cy, ch, w, h)` | `FocusCropPlanner.plan` | Tiêu điểm ở `FOCUS_Y`; vùng kẹp trong ảnh; hộp lớn hơn ảnh giữ cả ảnh; `box_scale` của ảnh độ phân giải cao (quyết ở EPIC-009F: `Picture` mang hệ số hay `assets` quy đổi) |
| `cam`, `wide` | `ImageCamera`, hộp "cả ảnh" do `fx` dựng | Dưới điểm ảnh, không làm tròn (lỗi rung ở cảnh 7 video 07) |
| `_show`, `_PAD`, `_SHOW_CACHE` | bỏ: thay bằng `Affine.warp` trên nền `backdrop` | Không còn bản sao ảnh có lề; ảnh rất lớn thu nhỏ bằng lấy trung bình khối trong `warp` (lỗi răng cưa); bộ nhớ đệm nếu cần thuộc `render` (EPIC-009H) |
| `_register`, `_plane_of`, `protect`, `mark` | không ở `core`: `Layer.protected_regions` và `plane` (CONTRACTS §5.4), lint ở `qa` | Vùng bảo vệ và mặt phẳng camera; không trạng thái chung |
| `text`, `put`, `_ink`, `_wrap`, `_balance` | `TextRenderer.render`, `wrap`, `measure`; `Canvas.composite` | Chữ trên lớp trong suốt, hai dòng cân (lỗi lỗ dưới chữ trong suốt ở video 07) |
| `fade(t, t0, t1, f)` | thuộc `fx`/`scene` (khoảng nửa mở), dùng `Easing` của `core` | Giá trị `ease` không đổi giữa khoảng đóng và nửa mở |
| `W, H, FPS`, `SAFE_L`, `FOCUS_Y`, `TITLE_CY`... | `Composition`, `Theme`, `focus_y` của `FocusCropPlanner` do `niche` đưa vào | Không còn hằng toàn cục |

## 9. Điều còn mở và tiếp theo
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| `Rect` có thêm phép hợp, giao, dịch không | EPIC-009N | Chỉ thêm khi `fx` hoặc `qa` cần |
| `box_scale` của ảnh độ phân giải cao thuộc `Picture` hay `assets` | EPIC-009F | `core` chỉ cần `Crop` đã quy đổi |
| `warp` xử lý phép lệch hai trục bằng cách nào | EPIC-009N | Giới hạn hiện có ghi ở 4 điểm 1 |
| Giá trị mặc định của `SpringEasing` | EPIC-009N | Ví dụ, chốt theo mắt nhìn |
| Chữ nhiều dòng: số dòng tối đa và cân dòng theo ngôn ngữ (tiếng Việt, tiếng Anh) | EPIC-009N, EPIC-009D | Giữ hành vi `_wrap`, `_balance` cũ trước |

- **Tiếp theo:** EPIC-009N cài đặt theo thiết kế này, test trước (đỏ rồi xanh), bốn tầng, quy tắc mã; rà soát độc lập theo nhóm M, N, O (D-070).
- **Ai duyệt:** owner xem cùng bộ thiết kế ở EPIC-009L.

## 10. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Chờ lượt 1 (D-070) | — | — |
