# vidkit — Thiết kế mô-đun `core`

**Trạng thái:** v0.3, đã sửa theo hai lượt rà soát độc lập (§10); hết hai vòng nên không có lượt ba. **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md` (mọi quy ước ở đó áp dụng; tài liệu này không chép lại).
**Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc của mô-đun:** toán và vẽ không biết gì về video: hình học (khoảng thời gian, hình chữ nhật, phép biến đổi affine), đường cong làm mượt và nội suy, camera (đường đi của vùng cắt, ánh xạ, lấy mẫu ảnh có nền đệm), mặt phẳng ghép lớp, chữ, sổ đăng ký, và các kiểu giá trị dùng chung.
- **Không làm:** lớp (`Layer`), cảnh, hiệu ứng (`scene`, `fx`); đọc tệp và tìm phông (`assets`); gọi ffmpeg (`media`); vùng bảo vệ và lint (`qa`). Vùng an toàn: `core` chỉ giữ hai số `safe_left`, `safe_right` trong `Theme`; `fx` và `qa` dùng.
- **Phụ thuộc:** chỉ Pillow và thư viện chuẩn; không nhập mô-đun nào của vidkit. Mọi mô-đun khác được nhập `core` (CONTRACTS §2).
- **Yêu cầu phục vụ:** VK-03, VK-04, VK-05, VK-06, VK-07, VK-09, VK-12, VK-42; góp phần VK-01, VK-14, VK-43, VK-44, VK-49, VK-50. **Truy vết rủi ro:** camera chuyển động liên tục và ảnh không rung phục vụ R-14 (video không thành trình chiếu ảnh tĩnh; VK-15 do `fx` và `qa` kiểm); khoảng đệm theo màu nền ảnh phục vụ yêu cầu của owner và C1 (ghi nguồn, VK-16, do `fx`); tất cả theo D-067, D-072, D-074.
- **Giới hạn:** `core` thuần: không vào ra tệp, tiến trình hay môi trường; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; giá trị ghi "ví dụ" là chưa chốt.
- **Xong khi:** mọi hợp đồng ở mục 2 có cài đặt và test ở bốn tầng theo mục 6; `render_lib.py` không còn hàm hình học, camera hay chữ mà vidkit cần.
- **Chờ:** owner xem ở EPIC-009L.
- **Tiếp theo:** EPIC-009N (cài đặt `core`).

## 1. Trách nhiệm và ranh giới
| Thuộc `core` | Không thuộc `core`, nhận bởi |
| :--- | :--- |
| Phép biến đổi affine, `Span`, `Rect`, easing, nội suy | — |
| Camera: vùng cắt, bộ tính vùng cắt, đường đi, bộ lấy mẫu ảnh (`ImageSampler`) | Lớp ảnh dùng camera và đặt tiêu điểm theo kênh: `fx`, `niche` |
| Ghép lớp RGBA lên mặt đục (`Canvas`) | Lớp có thời gian và siêu dữ liệu: `scene` |
| Vẽ và đo chữ (`TextRenderer`); nguồn phông là cổng `FontSource` | Tìm tệp phông trong repo: `assets` |
| Cổng báo cáo, cây gốc lỗi, `Registry` | In ra màn hình: `project`; lỗi riêng mô-đun: mô-đun đó |
| Kiểu giá trị dùng chung | Vùng bảo vệ, mặt phẳng camera, lint: `Layer` và `qa` (CONTRACTS §5.4) |

## 2. Hợp đồng công khai
Quy ước chung (tọa độ, alpha, thời gian) ở CONTRACTS §1. Mọi hợp đồng dưới đây đã có mã (EPIC-009N xong); từ "đích" trong các phiên bản cũ của tài liệu này đã bỏ. Ghi chú cũ: đặt. Các thay đổi hợp đồng của tài liệu này ghi ở D-074.

### 2.1. Kiểu dữ liệu
| Tên | Gồm | Đơn vị | Bất biến | Yêu cầu, trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| `Colour`, `Frame` | bộ ba số nguyên; ảnh RGBA Pillow | 0..255 mỗi kênh; điểm ảnh | như CONTRACTS §1 | VK-05; hiện có |
| `ImagePatch` | `image` (Pillow Image), `position` (`tuple[int, int]`), `opaque` (`bool`), `ink_bounds` (`Rect \| None`), `full_size` (`tuple[int, int] \| None`) | điểm ảnh | bất biến; `composite_onto(target, opacity)`, `to_image()`; tương thích Pillow qua `.im`, `.mode`, `.getbbox()` (EPIC-016E) | VK-05, PRB-4; hiện có |
| `Composition`, `Picture`, `Theme`, `MediaFacts`, `Ctx` | như CONTRACTS §2, §3 | như CONTRACTS | như CONTRACTS | VK-03, VK-07; hiện có |
| `PictureReference` | `size`, `resolve()`, `with_backdrop(colour)` | kích thước bằng điểm ảnh | Camera lấy kích thước trước khi ảnh được giải mã. Đổi màu nền vẫn giữ khả năng đọc pixel theo yêu cầu. | VK-164, VK-168 |
| `Span` | `start`, `end` | giây, thời gian cảnh | `start < end`, vi phạm là `VidkitError` có cách sửa (dữ liệu có thể từ mốc phụ đề); `duration`; `contains(t)` nửa mở | VK-01 |
| `Rect` | `x0`, `y0`, `x1`, `y1` | điểm ảnh, số thực | `x1 >= x0`, `y1 >= y0` (vi phạm: `ValueError`); `width`, `height`; `intersects` chặt (chỉ chạm cạnh thì không giao, như phép kiểm cũ `a[0] < r[2] and a[2] > r[0]`); `intersection(other) -> Rect \| None`; `clip(bounds: Rect) -> Rect \| None` | VK-08 |
| `CameraBox` | `cx`, `cy`, `height` | điểm ảnh của ảnh **thật** | `height > 0` (vi phạm: `ValueError`); `box_scale` do người gọi quy đổi (mục 9) | VK-06 |
| `CameraKey` | `time`, `box` | giây thời gian cảnh; điểm ảnh | khóa sắp xếp không giảm theo `time` (vi phạm: `VidkitError`) | VK-06 |
| `Crop` | `left`, `top`, `width` | điểm ảnh ảnh thật | `width > 0` (vi phạm: `ValueError`); chiều cao suy ra `width · h / w` của khung | VK-06 |
| `CropKey` | `time`, `crop` | giây thời gian cảnh; điểm ảnh | sắp xếp không giảm theo `time` (vi phạm: `VidkitError`); hai khóa cùng `time` là bước nhảy | VK-06 |
| `TextStyle` | `fill`, `alpha`, `stroke`, `stroke_width`, `shadow` (`TextShadow` hoặc `None`) | màu 0..255; độ rộng điểm ảnh | `alpha` 0..255, `stroke_width >= 0` (vi phạm: `ValueError`) | VK-05 |
| `TextShadow` | `colour`, `alpha`, `blur`, `spread`, `dx`, `dy` | điểm ảnh | `blur >= 0`, `spread >= 0`, `alpha` 0..255; `spread` là độ dày viền của chính hình chữ làm bóng (mã cũ: 8 cho chữ chính, 4 cho dòng nguồn) | VK-05 |

### 2.2. Cổng do `core` khai báo
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Transform` | `apply_point`, `inverse`, `warp`: `map_rect(rect)` | CONTRACTS §5.3; `map_rect` trả hình bao của bốn góc đã biến đổi; `then` chỉ có ở `Affine` (xem 2.3) | `ValueError` khi suy biến |
| `Canvas` | `image`, `size`, `fill`, `composite(layer, opacity=1.0)`: `paste(image, origin=None)` | CONTRACTS §5.3; `composite` nhận ảnh Pillow hoặc `ImagePatch`; `paste` nhận ảnh Pillow hoặc `ImagePatch` đục (nếu là `ImagePatch` thì lấy `origin=patch.position`), thay hẳn vùng đó, cắt phần ngoài canvas | `ValueError` khi `composite` khác cỡ |
| `TextRenderer` | `render(size, text, font, centre, style)`, `render_lines`, `wrap`, `measure`, `ink_bounds` | xem 2.3; trả `ImagePatch` bao phần mực và lề bóng (giảm >95% bộ nhớ cho lớp chữ, EPIC-016E); hiện có | — |
| `FontSource`, `Reporter` | `load`; `info`, `warn` | CONTRACTS §5.3 | lớp con `VidkitError` nêu tệp |
| `Easing` | `value(u)` | `u` ngoài 0..1 được **kẹp** vào 0..1; **mọi cài đặt phải có `value(0) = 0` và `value(1) = 1` đúng, và liên tục**; giữa 0 và 1 có thể vượt 1 một chút (lò xo) | — |
| `Interpolator` | `blend(a, b, t)` | `a`, `b` cùng kiểu: số thực hoặc bộ số cùng độ dài (màu, vị trí); **không kẹp** `t`; `blend(a, b, 0) = a`, `blend(a, b, 1) = b` | `ValueError` khi kiểu hay độ dài khác nhau |
| `CropPlanner` | `plan(box, image_size, frame_size) -> Crop`, `whole_image(image_size, frame_size, push) -> CameraBox` | `box` tính theo ảnh thật; `plan` trả vùng đã kẹp (4.2); `whole_image` trả hộp ôm cả ảnh vừa chiều rộng khung, đẩy vào `push` (0,04 là 4 phần trăm) | `ValueError` khi kích thước không dương |
| `CropPath` | `crop_at(t)` | `t` giây thời gian cảnh; trước khóa đầu và sau khóa cuối giữ nguyên; **tại đúng thời điểm của hai khóa cùng `time` lấy khóa trước, ngay sau đó lấy khóa sau** (đúng `move` cũ, giữ khung giống bản vàng VK-30) | — |
| `ImageSampler` | `sample(picture, crop, frame_size) -> ImagePatch`; `sample_uncached(picture, crop, frame_size) -> ImagePatch` | trả `ImagePatch` **đục** (`opaque=True`, RGB hoặc RGBA) cỡ `frame_size` tại `(0, 0)`; ảnh nguồn có alpha nhỏ hơn 255 được **trải lên màu nền** của `Picture` trước; vùng ngoài ảnh mang màu `backdrop`; **kết quả chỉ phụ thuộc `picture`, `crop`, `frame_size`, không phụ thuộc lịch sử gọi** (VK-01, EPIC-016E). `sample_uncached` bỏ qua ghi bộ đệm cho khung dùng một lần (EPIC-016I) | — |
| `ImageWarper` | `warp(transform, image, size) -> Image` | RGBA trong suốt cỡ `size`; alpha nhân trước khi lấy mẫu; `ValueError` khi phép biến đổi không khả nghịch (VK-155) | `test_image_warper.py` | |
| `FootageSource`, `FootageClip` (VK-63, VK-91) | `open(path, start, seconds, fps)` trả `FootageClip`; `FootageClip` có `size`, `fps`, `frames`, `frame(index)`, `layout_boxes()` | `frame(index)` trả ảnh RGB hoặc RGBA thẳng; `layout_boxes()` trả danh sách hộp bao bố cục chuẩn hóa `[0..1]` từ `bridge-manifest.json` (mặc định rỗng); chỉ số ngoài đoạn cho khung gần nhất; kết quả chỉ phụ thuộc đối số (VK-01); `core` chỉ khai báo cổng, `media` cài (`FfmpegFootageSource`) | `VidkitError` nêu tệp và cách sửa khi tệp không đọc được hay `start` quá cuối tệp |
| `MotionRenderer`, `MotionCache`, `validate_bridge_manifest` (VK-91) | `component_version`, `render_sequence`, `render_still`; `resolve_sequence`, `prune`; hàm kiểm giản đồ kê khai cầu nối | kiểm tra chặt `frame_index_base == 0`, `alpha` (`opaque` \| `straight_rgba`), `color_space == "srgb_bt709"`, kích thước, thời lượng và `layout_boxes`; `media` cài `RemotionMotionRenderer` và `ContentAddressedMotionCache` | `VidkitError` kèm `fix:` |
| `Camera` | `crop_at(t)`, `transform_at(t)` | cùng `Camera` và cùng `t` cho cùng kết quả cho mọi lớp dùng chung (VK-06); `transform_at` ánh xạ điểm ảnh ảnh thật lên điểm ảnh **của khung con mà sampler vẽ** (lớp khung con ghép thêm `Affine.translate(origin)` bằng `then`) | — |
| `CameraFactory` | `build(keys, image_size, frame_size, easing=None, curve=False) -> Camera` | `curve` (VK-77) nối bằng đường cong trơn `HermiteCropPath`; `easing` (tùy chọn, VK-76) thay easing của nhà máy cho đường đi này; `keys` là `CameraKey` sắp xếp; `image_size` phải đúng cỡ ảnh của `Picture` mà sampler sẽ nhận | `VidkitError` khi khóa rỗng hay không sắp xếp |
| `FrameBlender` | `blend(a, b, u)` | hai khung đục cùng cỡ; `u` trong 0..1; `blend(a, b, 0) = a`, `blend(a, b, 1) = b`; trả khung đục cùng cỡ (cho `scene.Crossfade`, VK-11) | `ValueError` khi khác cỡ |
| `Registry[T]` | `register(name, factory, samples=())`, `get`, `names` | CONTRACTS §5.3 và §5.6 (cổng khai báo ở đây, cài đặt đầu tiên dùng ở EPIC-009C) | `VidkitError` |

### 2.3. Lớp cài đặt
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Affine` (hiện có: `translate`, `scale`, `then`, `apply_point`, `inverse`, `warp`: `rotate`, `map_rect`) | `Affine(a..f)`; `rotate(degrees, cx, cy)` (độ, ngược chiều kim đồng hồ trên màn hình) | số thực, không làm tròn (VK-04: di chuyển, phóng, xoay). `then(other: Affine)` chỉ có ở `Affine`. **Dùng cho phép biến đổi tổng quát và lớp nhỏ**; ảnh nền của camera đi qua `ImageSampler`. `warp` lọc bằng lấy trung bình khối khi thu nhỏ từ 2 lần (hiện không giới hạn hệ số: tối đa 16, ví dụ) và còn giới hạn ở thu nhỏ 1 đến 2 lần (4.1) | `ValueError` |
| `PillowCanvas` (hiện có; `paste` chỉ nhận ảnh đục, ảnh có alpha dưới 255 là `ValueError`: dùng `composite` cho ảnh trong suốt) | `PillowCanvas(size, background)` | mặt đục; ghép alpha thẳng (VK-05) | `ValueError` |
| `PillowCanvasFactory` (EPIC-016G) | `create(size, background=None)` | cài đặt `CanvasFactory`, tạo `PillowCanvas` theo kích thước và màu nền | `ValueError` |
| `PillowTextRenderer` (hiện có; mũi tên `→` vẽ bằng hình của `_line` cũ **chưa** có, sẽ thuộc `fx`/`niche`) | `render(size, text, font, centre, style)`; `render_lines(size, lines, font, centre, style, line_height)`; `wrap(text, font, max_width, balance=True) -> list[str]`; `measure(lines, font, line_height=1.15) -> (rộng, cao)`; `ink_bounds(layer) -> Rect \| None` | `render` một dòng; `render_lines` vẽ mọi dòng trên **một** lớp có chung một bóng mờ (như `text()` cũ); bóng vẽ trước chữ theo `TextShadow`; `wrap`: xuống dòng tham lam theo `max_width`, **một từ rộng hơn `max_width` đứng riêng một dòng**; khi kết quả đúng hai dòng và `balance` thì chia lại để hai dòng gần bằng nhau, thưởng `0,25 · max_width` khi ngắt sau một trong `, ; : —`, và quay về kết quả tham lam nếu không có cách chia vừa; mã cũ chỉ cân chữ phụ đề, không cân tiêu đề: `niche` truyền `balance=False` cho tiêu đề; `measure`: rộng là dòng rộng nhất, cao là `số dòng × cỡ phông × line_height` (1,15 là ví dụ, mã cũ dùng 1,15 đến 1,54 tùy loại chữ); `ink_bounds`: hình bao điểm có alpha lớn hơn 32, `None` khi lớp trống (như `_ink` cũ). Điểm neo: `render` dùng canh giữa (`mm`), mã cũ `_line` dùng góc trái trên (`lt`) cùng hộp dòng, nên `fx` đổi vị trí để giữ bản vàng VK-30 | — |
| `SmoothStep`, `LinearEasing` | `value(u) = u²(3 − 2u)`; `value(u) = u` sau kẹp | `SmoothStep` trùng `ease` của mã cũ | — |
| `SpringEasing(damping=0,6)` (mức N) | `value(u) = f(u·T) / f(T)` với `f` là đáp ứng bước của dao động giảm chấn và `T` là thời gian ổn định (chọn để `f(T)` sai khác 1 dưới 0,001, ví dụ) | `value(0) = 0`, `value(1) = 1` đúng và liên tục; độ vượt tối đa với `damping=0,6` đo được 9,4 phần trăm (với 0,8: 1,4; với 0,1 lên 73: vượt tăng khi `damping` nhỏ, người gọi tự chọn) | `ValueError` khi `damping` không nằm trong khoảng mở (0, 1) |
| `LinearInterpolator` | `a + (b − a)·t` | số thực hoặc bộ số; không kẹp | `ValueError` |
| `FocusCropPlanner(focus_fraction, reference_height)` | `plan`, `whole_image` | **Tiêu điểm nằm ở `focus_fraction` chiều cao khung khi `frame_size.height == reference_height`, ngược lại ở 0,5** (luật `FOCUS_Y/H` của `rect_of` cũ; ví dụ kênh 860/1920 và 1920); kẹp **riêng từng trục** (trái theo bề ngang ảnh, trên theo bề dọc ảnh); vùng nhỏ hơn ảnh luôn nằm trong ảnh; vùng lớn hơn ảnh giữ cả ảnh trong khung | `ValueError` |
| `FixedPointCropPath(keys: Sequence[CropKey], easing)` | `crop_at(t)` | **Nội suy các `Crop` đã kẹp** (đúng `move` cũ). Giữa hai khóa: chiều rộng cùng cỡ (`\|r − 1\| < 1e-4`, `r` là tỉ số chiều rộng) thì lia, `left`, `top` nội suy tuyến tính theo `u`; khác cỡ thì phóng quanh **một điểm cố định** ánh xạ vùng đầu lên vùng sau, `q = r^u`, mọi điểm ảnh đi thẳng, không nếp gấp khi vùng chạm mép (owner, video 02); `u` lấy từ `Easing`; hai khóa cùng `time` thì `u = 1` | `VidkitError` khi khóa rỗng hoặc không sắp xếp |
| `PlannedCameraFactory(planner, easing)` | `build` | `plan` từng `CameraKey` thành `CropKey`, dựng `FixedPointCropPath` rồi `ImageCamera`: việc dựng các lớp cụ thể này **là nhiệm vụ của nhà máy**; `planner` và `easing` được tiêm vào | như `CameraFactory` |
| `ImageCamera(path: CropPath, image_size, frame_size)` | `crop_at`, `transform_at` | `crop_at` ủy cho `path`; `transform_at(t)` trả `Affine` tỉ lệ `frame/width` và dịch theo `Crop`; thuần theo `t` | — |
| `PaddedLanczosSampler(max_cached ≥ 1, mặc định 16)` | `sample`, `sample_uncached` (`ValueError` khi `max_cached` dưới 1; mỗi mục ảnh 3400 × 4800 tốn khoảng 49 MB RGB, ví dụ `max_cached` 4 là bộ nhớ đến vài trăm MB, mặc định 16 (EPIC-014A, đủ bản làm phẳng, thu nhỏ, đệm lề của hai ảnh trong một cảnh) có thể gấp bốn lần mức đó với ảnh rất lớn, nhân với số tiến trình con; vùng cắt rất rộng cần lề lớn tương ứng) | lấy mẫu bằng `resize` LANCZOS với hộp số thực (chính xác dưới điểm ảnh), trả `ImagePatch` RGB đục (`opaque=True`, bỏ `.convert("RGBA")` thừa với 0 sai khác điểm ảnh, EPIC-016I); ảnh nguồn được trải lên màu nền rồi **đệm lề màu nền**; **lề là hàm thuần của yêu cầu** (bội số nhỏ nhất của 256 điểm ảnh đủ phủ vùng cắt), không phụ thuộc lịch sử gọi; nhìn rộng thì dùng bản thu nhỏ trước theo bội 2 (tối đa 8, ví dụ như `_show`) để còn ít nhất 1,5 điểm ảnh nguồn mỗi điểm ảnh ra; bộ nhớ đệm **riêng của thể hiện**, khóa theo (đối tượng `Picture` được giữ tham chiếu, lề, bội thu nhỏ) để một `id` tái dùng không trả điểm ảnh cũ; giới hạn `max_cached` mục, đuổi mục cũ nhất; **đuổi mục không đổi kết quả**, chỉ tốn thời gian dựng lại | — |
| `CvCubicSampler(max_cached ≥ 1, mặc định 16)` và `CvLanczos4Sampler` | `sample`, `sample_uncached` | lấy mẫu cắt phóng ảnh bằng `cv2.warpAffine` (thu nhỏ trước theo bội 2 bằng `cv2.INTER_AREA` khi nhìn rộng, nội suy SIMD `cv2.INTER_CUBIC` ở `CvCubicSampler` — bộ lấy mẫu chuẩn cho `--quality final` theo D-146 — hoặc `cv2.INTER_LANCZOS4` ở `CvLanczos4Sampler`) và màu viền `backdrop`; `CvCubicSampler` tự động lùi về `PaddedLanczosSampler` ở chế độ nháp khi vắng `cv2` (EPIC-014E, EPIC-016I, D-116, D-146) | — |
| `PillowFrameBlender` | `blend` | trộn tuyến tính từng kênh (như `Image.blend` của mã cũ) | `ValueError` |
| `CvFrameBlender` | `blend` | trộn hai khung hình bằng `cv2.addWeighted`, tăng tốc gấp 3–4 lần và tự động lùi về `PillowFrameBlender` khi vắng `cv2` (EPIC-014E, D-116) | `ValueError` |
| `DictRegistry` | cài đặt `Registry` | một `dict` riêng của thể hiện | `VidkitError` |

### 2.4. Sơ đồ
```mermaid
classDiagram
  class Transform { <<abstract>> }
  class Canvas { <<abstract>> }
  class TextRenderer { <<abstract>> }
  class Easing { <<abstract>> }
  class Interpolator { <<abstract>> }
  class CropPlanner { <<abstract>> }
  class CropPath { <<abstract>> }
  class Camera { <<abstract>> }
  class CameraFactory { <<abstract>> }
  class ImageSampler { <<abstract>> }
  class FootageSource { <<abstract>> open(path, start, seconds, fps) }
  class FootageClip { <<abstract>> frame(index) layout_boxes() }
  class MotionRenderer { <<abstract>> render_sequence() render_still() }
  class MotionCache { <<abstract>> resolve_sequence() resolve_still() prune() }
  FootageSource --> FootageClip
  MotionCache --> MotionRenderer
  class FrameBlender { <<abstract>> }
  class Registry { <<abstract>> }
  Transform <|-- Affine
  Canvas <|-- PillowCanvas
  class CanvasFactory { <<abstract>> create(size, background) }
  CanvasFactory <|-- PillowCanvasFactory
  CanvasFactory --> Canvas
  TextRenderer <|-- PillowTextRenderer
  Easing <|-- SmoothStep
  Easing <|-- LinearEasing
  Easing <|-- SpringEasing
  Interpolator <|-- LinearInterpolator
  CropPlanner <|-- FocusCropPlanner
  CropPath <|-- FixedPointCropPath
  Camera <|-- ImageCamera
  CameraFactory <|-- PlannedCameraFactory
  ImageSampler <|-- PaddedLanczosSampler
  ImageSampler <|-- CvCubicSampler
  CvCubicSampler <|-- CvLanczos4Sampler
  FrameBlender <|-- PillowFrameBlender
  FrameBlender <|-- CvFrameBlender
  Registry <|-- DictRegistry
  PlannedCameraFactory --> CropPlanner
  PlannedCameraFactory --> Easing
  PlannedCameraFactory ..> FixedPointCropPath : dựng
  ImageCamera --> CropPath
  FixedPointCropPath --> Easing
```

```mermaid
flowchart LR
  K["CameraKey (hộp nhìn)"] --> P["CropPlanner.plan: kẹp trong ảnh, tiêu điểm"]
  P --> C["CropKey (vùng cắt đã kẹp)"]
  C --> F["FixedPointCropPath: lia hoặc phóng quanh điểm cố định"]
  F --> T["Camera.crop_at(t)"]
  T --> S["ImageSampler.sample: lề màu nền, LANCZOS"]
  S --> D["khung đục"]
  T --> X["Camera.transform_at(t): Affine cho các lớp khác"]
```

## 3. Phụ thuộc
- **Nhập:** chỉ Pillow và thư viện chuẩn (`dataclasses`, `abc`, `math`, `typing`).
- **Nhận qua hàm khởi tạo:** `ImageCamera` nhận `CropPath`; `PlannedCameraFactory` nhận `CropPlanner` và `Easing`; `FixedPointCropPath` nhận `Easing`; `PaddedLanczosSampler` nhận `max_cached`. Không cổng nào của mô-đun khác. Lớp ảnh (`fx`) gọi `ImageSampler.sample` và `Camera.crop_at` và `transform_at`, không phải `ImageCamera`.
- **Lớp cụ thể do `project` tiêm:** `PillowCanvas`, `PillowCanvasFactory`, `PillowTextRenderer`, `Affine`, các easing, `FocusCropPlanner`, `PlannedCameraFactory`, `PaddedLanczosSampler`, `DictRegistry`.
- **Ai nhập `core`:** mọi mô-đun khác, qua gói gốc `vidkit.core`.

### 3.3. Cổng và kiểu thêm sau thiết kế đầu (EPIC-009P đến U)
| Tên | Hợp đồng | Yêu cầu |
| :--- | :--- | :--- |
| `Effect` (cổng, `contracts/effect.py`) | một hiệu ứng nhìn thấy được: mã `fx_id` (`FX-nn`), `title`, `kind`, `source`; do `fx` (lớp phủ, chuyển động) và `scene` (`Crossfade`) cài | VK-14, D-078 |
| `SoundMixer` (cổng, `contracts/sound_mixer.py`) | `mix(cues, seconds, out, loudness=None)`: một track WAV đúng `seconds`, im lặng nơi không cue; `media` cài (`FfmpegSoundMixer`) | VK-23 |
| `SoundCue` (`models/sound.py`) | `path`, `start`, `gain_db`, `loop`, `clip`, `speed`, `seconds`, `fade_in`, `fade_out`; bất biến; `seconds` là thời gian phát từ `start` (nối vòng cho đủ), mờ vào ra nằm trong đó, `fade_out` cần `seconds`, hai mờ không dài hơn `seconds` (`ValueError`) | VK-23, VK-25, VK-64 |
| `Loudness` (`models/sound.py`) | `lufs`, `true_peak_db` (mặc định −1,5 dBTP, CH-11) | VK-23 |

## 4. Hành vi và thuật toán

OpenCV và Pillow lưu màu nền cùng với pixel đã chuẩn bị trong bộ đệm lấy mẫu. Khi dùng lại pixel đã chuẩn bị, kể cả để đệm vùng ngoài ảnh, bộ lấy mẫu không cần đọc lại tệp đã bị đuổi khỏi bộ đệm ảnh nguồn. Test hồi quy kiểm hai ảnh chồng nhau với tổng dung lượng vượt giới hạn bộ đệm ảnh nguồn.
1. **Affine và `warp`.** Ma trận 2×3 số thực; `warp` dùng bicubic trên ảnh `RGBa` (nhân trước alpha), trả RGBA thẳng; thu nhỏ từ 2 lần thì lấy trung bình khối trước. **Giới hạn đã biết** (đo ở rà soát): thu nhỏ 1 đến 2 lần (hệ số 0,55 đến 1) làm vạch 1 điểm ảnh bị răng cưa (độ lệch chuẩn khoảng 88 ở 0,9, 0,7 và 0,55; 0 ở 0,36 và 0,25) vì bicubic của Pillow không lọc trước; mép ảnh của `warp` nhị phân (alpha 0 hoặc 255). Vì vậy `warp` **không** dùng cho ảnh nền của camera. Hợp đồng đích cho `warp`: bộ test độ nhấp nháy ở hệ số 0,9, 0,7, 0,55, 0,36, 0,25 với ngưỡng độ lệch chuẩn ví dụ 5 mức xám; không đạt thì ghi giới hạn và `fx` chỉ dùng `warp` cho lớp nhỏ.
2. **Camera.** `PlannedCameraFactory` dựng `Crop` cho từng khóa bằng `FocusCropPlanner.plan` rồi `FixedPointCropPath` nội suy **các `Crop` đã kẹp**, đúng như `move` cũ (đã so số: hiệu lớn nhất bằng 0 trên bốn bộ khóa gồm lia, phóng bị kẹp ở mép, phóng ra vượt ảnh, nhiều khóa có khóa trùng thời điểm; nội suy hộp rồi kẹp mới lệch khoảng 135 điểm ảnh giữa đường). Công thức `plan`: `width = height · w/h`; `left` kẹp trong `[min(0, IW − width), max(0, IW − width)]`; `top = cy − height · tiêu_điểm`, kẹp tương tự theo `IH`; `tiêu_điểm` theo 2.3. `whole_image` theo `wide` cũ. `ImageCamera.transform_at` và hình do sampler vẽ thống nhất (đã đo trong rà soát: tâm lệch dưới 0,06 điểm ảnh ở bội thu nhỏ 1, 2, 4), nên spotlight và calipers dùng chung camera thẳng hàng với ảnh.
3. **Lấy mẫu và nền đệm (VK-07, VK-01).** Khung do `PaddedLanczosSampler` trả là ảnh đục; ảnh có alpha nhỏ hơn 255 được trải lên `backdrop` trước khi đệm lề. Lề (bội 256 nhỏ nhất đủ phủ) tính từ yêu cầu nên cùng yêu cầu cho cùng điểm ảnh bất kể gọi lần thứ mấy (rà soát đã đo: lề lớn dần theo lịch sử làm điểm ảnh lệch 1 mức ở 52 trên 60 vùng thử). Bộ nhớ: bản trải và đệm dùng RGB, ảnh 3400 × 4800 khoảng 49 MB trước lề (mục 9). `fx` dán kết quả bằng `Canvas.paste(image, origin)`, dùng được ở khung con (nửa màn hình 540 điểm ảnh) và ở lớp không nằm dưới cùng.
4. **Easing, nội suy (VK-09).** "Nội suy có kẹp" là: `blend(a, b, easing.value((t − t0)/(t1 − t0)))`, trong đó `Easing` kẹp đầu vào vào 0..1 nên hai đầu được giữ ngoài khoảng; `blend` bản thân không kẹp, để lò xo vượt được. Mọi easing có `value(0) = 0`, `value(1) = 1`.
5. **Chữ.** `render` và `render_lines` vẽ trên lớp trong suốt: bóng mờ (viền dày `spread`, làm nhòe `blur`, lệch `dx`, `dy`) trước, rồi chữ có viền. `measure` trả cỡ đúng để `fx` và `qa` phát hiện chữ rộng hơn khung (CONTRACTS §4 điểm 6). Phông thiếu glyph (mũi tên "→", ký tự đo "MM" của mã cũ): EPIC-009N chọn vẽ hình thay thế hay báo `VidkitError` nêu ký tự (mục 9).
6. **Tất định và lệch hệ điều hành.** Không số ngẫu nhiên, không float32 ngầm; kết quả không phụ thuộc lịch sử gọi (sampler, bộ nhớ đệm). Chữ có thể lệch nhẹ giữa các phiên bản FreeType và Pillow; dung sai Windows và Linux đo ở EPIC-009R (VK-12). Hằng số kênh (tiêu điểm 860/1920) do `niche` đưa vào.
7. **Hiệu năng.** Mục tiêu đo ở EPIC-009N: một khung 1080 × 1920 từ ảnh khoảng 3400 × 4800 không chậm hơn `render_lib.py` hiện nay (chạy cả hai trên cùng ảnh); chưa đặt con số cứng trước khi đo (VK-32).

## 5. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| `Composition` không hợp lệ; `Span` có `start >= end`; khóa camera hay `CropKey` rỗng hoặc không sắp xếp | `VidkitError` | cách sửa |
| `Rect` đảo thứ tự; `CameraBox.height <= 0`; `Crop.width <= 0`; `TextStyle.alpha` ngoài 0..255 hay `stroke_width < 0`; `TextShadow.blur` hay `spread < 0`; kích thước không dương ở `plan`; `Affine` suy biến; lớp khác cỡ canvas; `Interpolator` khác kiểu hay độ dài; tham số easing sai | `ValueError` | lỗi lập trình; danh sách này thêm vào CONTRACTS §4 điểm 2 khi cài đặt |
| `Registry`: tên trùng hoặc không có | `VidkitError` | cách sửa, liệt kê tên đang có |
| Không thấy phông; ảnh không đọc được | `VidkitError` (lớp con của `assets`) | tệp, nơi đã tìm |

## 6. Kế hoạch test
Tiêu chí chung: **Unit** chỉ cho toán thuần không dùng Pillow (không ảnh, không phông); mọi ca có ảnh hoặc phông Pillow là **Module**. Các ca nằm ở `tests/unit/core/` (toán thuần) và `tests/module/core/` (có Pillow).

| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_span_rejects_empty_with_a_fix`, `test_span_contains_is_half_open`, `test_rect_rejects_inverted_bounds`, `test_rect_intersects_is_strict_on_touching`, `test_rect_intersection_and_clip`, `test_affine_apply_point_then_and_inverse`, `test_affine_rotate_about_a_point`, `test_transform_map_rect` (sẽ thêm; `test_inverse_round_trip` đã có) | không | VK-04, VK-08 |
| Unit | `test_smoothstep_matches_the_old_ease_at_sample_points`, `test_interpolate_through_easing_holds_the_ends_outside_the_range`, `test_easing_contract_ends_and_continuity` (`EasingContract` chạy trên `SmoothStep`, `LinearEasing`, `SpringEasing`), `test_spring_settles_and_overshoots_within_the_bound`, `test_interpolator_contract_ends` (`test_every_interpolator_hits_both_ends`), `test_blend_does_not_clamp`, `test_interpolate_through_easing_holds_the_ends_outside_the_range`, `test_blend_rejects_mixed_kinds` | không | VK-09 |
| Unit | `test_crop_planner_matches_old_rect_of_on_sample_boxes` (giá trị tính tay từ `rect_of`: hộp nhỏ, sát mép, lớn hơn ảnh), `test_planner_uses_half_height_when_frame_is_not_reference_height`, `test_whole_image_matches_old_wide`, `test_planner_rejects_non_positive_sizes` | không | VK-06 |
| Unit | `test_crop_path_pans_when_same_size`, `test_crop_path_zooms_about_a_fixed_point_like_the_old_move`, `test_crop_path_with_a_clamped_end_crop_travels_straight_without_a_kink`, `test_crop_path_equal_key_times_keep_the_old_move_behaviour`, `test_crop_path_holds_before_first_and_after_last_key`, `test_rect_inside_both_key_crops_stays_in_frame_at_every_t` | không | VK-06 |
| Module | `test_affine_translate_keeps_float_position`, `test_shrunk_square_lands_where_the_map_says`, `test_shrinking_thin_stripes_does_not_alias` (mở rộng sang hệ số 0,9, 0,7, 0,55, 0,36, 0,25), `test_text_render_is_deterministic` (đã có phần đầu; thêm phần sau) | Pillow thật | VK-04, VK-12 |
| Module | `test_canvas_rejects_layer_of_other_size` (đã có), `test_canvas_paste_replaces_region_and_clips`, `test_canvas_paste_origin_is_integer`, `test_core_text_alpha_leaves_no_hole` (đã có) | font mặc định của Pillow | VK-05 |
| Module | `test_wrap_greedy_never_exceeds_the_width`, `test_wrap_puts_a_word_wider_than_the_limit_on_its_own_line`, `test_wrap_balances_two_lines`, `test_wrap_prefers_a_break_after_punctuation`, `test_measure`, `test_ink_bounds_of_empty_layer_is_none_and_ignores_faint_alpha`, `test_ink_bounds_of_empty_layer_is_none_and_ignores_faint_alpha`, `test_render_lines_shares_one_shadow_and_stacks_lines`, `test_shadow_is_drawn_behind_the_text_and_offset` | font mặc định của Pillow | VK-05 |
| Module | `test_transform_at_matches_the_sampler_output` (ô vuông đánh dấu qua sampler rơi đúng `transform_at(t).apply_point`, ở bội thu nhỏ 1, 2, 4 và có lề), `test_camera_gives_the_same_answer_whatever_was_asked_before` (hai lớp dùng chung một camera đặt cùng chỗ), `test_box_larger_than_image_keeps_whole_image_in_frame` | `Picture` giả | VK-06 |
| Module | `test_sampler_pads_with_backdrop_colour_and_flattens_alpha`, `test_sampler_is_subpixel_exact`, `test_sampler_output_does_not_depend_on_call_history` (cùng yêu cầu cho cùng điểm ảnh sau nhiều yêu cầu khác nhau và sau khi đuổi mục), `test_sampler_cache_is_per_instance_and_bounded` | `Picture` giả | VK-07, VK-01, VK-44 |
| Module | `test_registry_rejects_duplicate_and_unknown_names`, `test_registry_instances_do_not_share_state`, `test_registry_samples_build_instances` (sẽ thêm cùng `Registry`, EPIC-009C) | không | VK-14, VK-44 |
| Integration | không áp dụng ở mô-đun này: `core` không gọi ffmpeg hay đọc tệp; chạy suốt được kiểm bởi `test_build_command_produces_expected_clip` (project) và bản vàng VK-30 ở mốc 1, nơi camera phóng ra được thử đầu cuối | — | — |
| Regression | `test_regression_translucent_text_leaves_no_hole` (đã có), `test_regression_zoom_out_of_the_wide_view_does_not_shake` (sẽ thêm: vùng cắt vượt mép ảnh khi phóng ra từ cảnh rộng, nội dung dịch từng bước nhỏ, mép trùng màu nền; lỗi ở video 02 và 07), `test_regression_camera_subpixel_push_has_no_jitter` (sẽ thêm: đẩy 0,1 điểm ảnh mỗi khung qua camera; lỗi rung ở cảnh 7 video 07), `test_regression_golden_mid_and_last_frame` (đã có, ở `tests/regression/test_regressions.py`) | không | VK-04, VK-05, VK-07, VK-12, VK-48 |

## 7. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-03, VK-42 | 2.1 `Composition`, `Span`; mục 5 | `test_composition_frame_count_and_time`, `test_unusable_compositions_are_refused_with_a_fix`, `test_span_rejects_empty_with_a_fix` |
| VK-04 | 2.3 `Affine` (dịch, phóng, xoay); 4.1, 4.2 | `test_affine_translate_keeps_float_position`, `test_affine_rotate_about_a_point`, `test_regression_camera_subpixel_push_has_no_jitter` |
| VK-05 | 2.2 `Canvas`, `TextRenderer`; 4.5 | `test_core_text_alpha_leaves_no_hole`, `test_canvas_paste_replaces_region_and_clips`, `test_render_lines_shares_one_shadow_and_stacks_lines` |
| VK-06 | 2.2 `Camera`, `CameraFactory`, `CropPlanner`, `CropPath`; 4.2 | `test_transform_at_matches_the_sampler_output`, `test_crop_path_with_a_clamped_end_crop_travels_straight_without_a_kink`, `test_rect_inside_both_key_crops_stays_in_frame_at_every_t` |
| VK-07 | 2.2, 2.3 `ImageSampler`, `PaddedLanczosSampler`; 4.3 | `test_sampler_pads_with_backdrop_colour_and_flattens_alpha`, `test_regression_zoom_out_of_the_wide_view_does_not_shake` |
| VK-09 | 2.2 `Easing`, `Interpolator`; 4.4 | `test_interpolate_through_easing_holds_the_ends_outside_the_range`, `test_easing_contract_ends_and_continuity`, `test_blend_does_not_clamp`, `test_interpolate_through_easing_holds_the_ends_outside_the_range` |
| VK-12 | 4.6: không số ngẫu nhiên, kết quả không phụ thuộc lịch sử gọi; đây là **hành vi**, không phải hợp đồng cổng | `test_text_render_is_deterministic`, `test_sampler_output_does_not_depend_on_call_history`, `test_regression_golden_mid_and_last_frame`; dung sai giữa Windows và Linux **chưa có bằng chứng**, đo ở EPIC-009R |
| VK-01 | 2.2 `ImageSampler` (kết quả không phụ thuộc lịch sử) | `test_sampler_output_does_not_depend_on_call_history` |
| VK-14 | 2.2 `Registry` | `test_registry_*` |

## 8. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `core` | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `ease(t)`, `lerp(a, b, t)` | `SmoothStep`, `LinearInterpolator` | Cùng giá trị (`t*t*(3−2t)` sau kẹp); `lerp` không kẹp |
| `move(img, keys, t, ...)` | `PlannedCameraFactory` → `FixedPointCropPath` → `ImageCamera` | Nội suy **các vùng cắt đã kẹp**; lia khi cùng cỡ (`1e-4`), phóng quanh điểm cố định khi khác cỡ, `q = r^u`; khóa cùng thời điểm thì `u = 1`; mọi điểm ảnh đi thẳng, không nếp gấp khi chạm mép (owner, video 02); đã so số với `move` |
| `path(keys, t)` | **bỏ**: chỉ ví dụ `examples/amn8-01/segments.py` gọi (7 chỗ, dạng `R.cam(IMG, *R.path(keys, t))`); video 07 không dùng | Ví dụ đó cần viết lại sang `ImageCamera`; kết quả sẽ khác ở chỗ vùng bị kẹp (nội suy hộp rồi kẹp có nếp gấp, đã đo lệch khoảng 135 điểm ảnh giữa đường) |
| `rect_of(img, cx, cy, ch, w, h)` | `FocusCropPlanner.plan` | Tiêu điểm ở `FOCUS_Y/H` chỉ khi khung cao đúng `H`, ngược lại 0,5; kẹp riêng từng trục; hộp lớn hơn ảnh giữ cả ảnh; `box_scale` quy đổi do người gọi (mục 9) |
| `cam`, `wide` | `Camera`, `CropPlanner.whole_image` | Chính xác dưới điểm ảnh, không làm tròn (lỗi rung ở cảnh 7 video 07) |
| `_show`, `_PAD`, `_SHOW_CACHE` | `PaddedLanczosSampler` | Phóng ra từ cảnh rộng không rung; khung nền cùng màu nền ảnh (owner); lề **không** lớn dần theo lịch sử (khác `_show`: lề đó làm điểm ảnh phụ thuộc thứ tự dựng); bộ nhớ đệm **theo thể hiện**, khóa an toàn, có giới hạn |
| `_register`, `_plane_of`, `protect`, `mark`, `_PROT`, `_CTX`, `VIOLATIONS` | không ở `core`: `Layer.protected_regions`, `plane` (CONTRACTS §5.4), lint ở `qa`; `Rect.clip` thay phép cắt khung của `_register` | Vùng bảo vệ bị cắt vào khung; không trạng thái chung |
| `text`, `put`, `_ink`, `_wrap`, `_balance`, `_line`, kiểu chữ `sub`, `title`, `credit`, `note` | `TextRenderer.render`, `render_lines`, `wrap`, `measure`, `ink_bounds`, `TextStyle`, `TextShadow`; các loại chữ của kênh là hồ sơ ngách (`niche`) | Chữ trên lớp trong suốt (lỗi lỗ dưới chữ trong suốt ở video 07); `wrap` tham lam rồi cân hai dòng có thưởng dấu câu (chỉ phụ đề); bóng mờ có viền dày `spread`; hộp bao theo alpha lớn hơn 32; điểm neo `lt` của `_line` so với `mm` của `render` |
| `fade(t, t0, t1, f)` | thuộc `fx` (khoảng nửa mở), dùng `Easing` | Giá trị không đổi giữa khoảng đóng và nửa mở |
| `W, H, FPS`, `SAFE_L`, `FOCUS_Y`, `TITLE_CY`... | `Composition`, `Theme`, `focus_fraction` và `reference_height` của `FocusCropPlanner` do `niche` đưa vào | Không còn hằng toàn cục |

## 9. Điều còn mở và tiếp theo
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| `box_scale` của ảnh độ phân giải cao: `Picture` mang hệ số, hay `assets` quy đổi hộp | EPIC-009F | `plan` nhận hộp theo ảnh thật; người gọi quy đổi |
| `warp` đạt bộ test lọc ở hệ số 0,55 đến 0,9 bằng cách nào, hay chỉ ghi giới hạn | EPIC-009N | 4.1 |
| Glyph thiếu ("→", "MM"): vẽ hình thay thế hay báo lỗi | EPIC-009N, EPIC-009D | mã cũ vẽ mũi tên tay |
| Giá trị mặc định của `SpringEasing`, `line_height`, `max_cached` | EPIC-009N | ví dụ, chốt theo mắt nhìn và đo bộ nhớ |
| Bộ nhớ của `PaddedLanczosSampler` | EPIC-009N | ảnh 3400 × 4800 RGB khoảng 49 MB trước lề; đo trên ảnh thật của video 07 |
| Có cần `GeometricInterpolator` không | khi `fx` cần (ví dụ phóng thẻ) | bỏ khỏi thiết kế này vì luật của `FixedPointCropPath` không dùng nó |
| Hiệu năng so với mã cũ | EPIC-009N, EPIC-009R | 4.7 |

- **Tiếp theo:** không còn việc của mô-đun này; thiết kế đã cài đặt (EPIC-009N) và được owner duyệt cùng bộ (EPIC-009L, 2026-11-12).
- **Ai duyệt:** owner xem cùng bộ thiết kế ở EPIC-009L.

## 10. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Lượt 1: agent mới, ngữ cảnh riêng, cùng loại mô hình với người viết | 2 chặn, 11 cần sửa, 6 nhỏ; đã sửa trong v0.2: nội suy trong không gian vùng cắt đã kẹp, `ImageSampler` có lề màu nền thay `warp` cho ảnh nền camera, luật tiêu điểm, `Rect`, `Span`, `TextStyle`, bỏ `path`, đặt lại tầng test | Sửa rồi rà soát lại (lượt 2) |
| 2026-11-12 | Lượt 2: agent mới khác, cùng loại mô hình; đã so số thuật toán camera mới với `move` cũ (hiệu lớn nhất bằng 0 trên bốn bộ khóa) | 1 chặn, 17 cần sửa, 8 nhỏ; đã sửa trong v0.3: lề của sampler là hàm thuần của yêu cầu (không phụ thuộc lịch sử gọi) kèm test, `ImageCamera` chỉ nhận `CropPath` và dựng bởi `PlannedCameraFactory`, `path` ghi đúng (ví dụ amn8-01 còn gọi), trải ảnh có alpha lên màu nền, khóa bộ nhớ đệm và giới hạn, `EasingContract` và `test_every_interpolator_hits_both_ends`, một tiêu chí chia Unit và Module, VK-12 có test đặt tên, `Affine.rotate`, `ink_bounds` trả `None` khi trống, `wrap` bỏ `max_lines` và nêu đủ hành vi cũ, `TextShadow.spread` và `render_lines`, lỗi cho mọi bất biến, `CropKey`, `then` chỉ ở `Affine`, `Rect.clip(bounds)` và `paste` với gốc nguyên, khóa trùng thời điểm lấy khóa sau, bỏ `GeometricInterpolator`, công thức `SpringEasing`, đồng bộ CONTRACTS và D-074 | Hết hai vòng nên không có lượt ba: "sửa xong, chưa được xác nhận độc lập lần ba"; owner xem ở EPIC-009L |
| 2026-11-12 | Rà soát mã cuối EPIC-009N: agent mới, ngữ cảnh riêng, cùng loại mô hình | 0 chặn, 6 cần sửa, 8 nhỏ; đã sửa: `paste` chỉ nhận ảnh đục, `SpringEasing` khớp mã, test rỗng thay bằng test thật, thêm test `transform_at` và sampler, hộp lớn hơn ảnh, hai hồi quy, test Pillow chuyển sang tầng mô-đun, kiểm `max_cached` và `push`; nhỏ còn lại ghi ở Notes của EPIC-009N | Một lượt; owner duyệt ở EPIC-009L |
| 2026-11-15 | Rà soát độc lập EPIC-014A & EPIC-014E (D-070, D-116): font caching, static layer caching, GaussianBlur bounding box, CvLanczosSampler và CvFrameBlender | 0 chặn, 2 cần sửa: (1) bảo đảm `CvLanczosSampler` và `CvFrameBlender` tự lùi an toàn về Pillow khi thiếu OpenCV/NumPy; (2) giữ nguyên hợp đồng `FrameBlender` và `ImageSampler` (VK-47) với độ lệch <= 1/255 | Đạt; bốn tầng test và test hợp đồng xanh hoàn toàn |
| 2026-11-16 | Rà soát độc lập tối ưu tốc độ dựng trên dự án thật `VP-006_vi` (2 lượt, ngữ cảnh độc lập, cùng họ mô hình): `CvLanczosSampler`, `PillowCanvas`, `PillowTextRenderer.ink_bounds`, `SubtitleLayer._word`, `MiniMap`, `ParallelSceneRenderer._clear_caches` | Lượt 1: 2 chặn (`[B-1]` đồng bộ đặc tả `CvLanczosSampler` và thêm thu nhỏ trước `cv2.INTER_AREA`; `[B-2]` tách `self._work` trong `MiniMap.draw` và dán đủ ảnh để giữ hợp đồng `Canvas`), 4 cần sửa (`[NF-1]`..`[NF-4]`), 1 nhỏ (`[M-1]`); Lượt 2: 0 chặn, 0 cần sửa, 0 nhỏ | Đạt sau 2 lượt; test đơn vị, mô-đun, kiến trúc và test hợp đồng xanh 100% |
| 2026-12-24 | Rà soát độc lập sửa bộ nhớ ảnh timeline, ngữ cảnh riêng cùng loại mô hình (D-070) | Phát hiện ảnh chồng nhau bị đọc lại mỗi khung dù bộ lấy mẫu còn pixel đã chuẩn bị. Đã sửa ở cả OpenCV và Pillow. | Rà lại không còn lỗi chặn. 36 phép đối chiếu lấy mẫu trùng từng byte, gồm ảnh có alpha, crop phân số, thu nhỏ và đệm lề. |

## 11. Phần thêm ở EPIC-025 (VK-95, VK-96)
- `FootageClip.prepare() -> Path | None`: làm mọi khung sẵn sàng; mặc định không làm gì.
- `MotionRenderer.render_settings() -> dict`: cài đặt làm đổi điểm ảnh, nằm trong khóa đệm.
- `MotionCache.prune(max_entries, max_bytes, pinned) -> int`: `None` là không giới hạn; không xóa thư mục được ghim, cài đặt có thể giữ thêm thư mục vừa dùng.
