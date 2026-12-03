# vidkit — Thiết kế mô-đun `scene`

**Trạng thái:** v0.5 (tài liệu sống theo D-075, cập nhật EPIC-016G): `Layer.kind` là `LayerKind` (tập đóng `Enum`), `Layer.span` là `Span`, `Scene.layers` suy ra từ `placed_layers()`, và `scene` tạo mặt vẽ qua cổng `CanvasFactory` (không nhập `PillowCanvas`). **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md` (mọi quy ước ở đó áp dụng, nhất là §1.1 mô hình thời gian). **Thiết kế `core`:** `tools/vidkit/docs/modules/core.md`.
**Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc của mô-đun:** mô hình dòng thời gian: lớp (`Layer`) có thời gian và siêu dữ liệu cho lint; cảnh (`Scene`) là khung hình như hàm thuần của thời gian; chuỗi cảnh nối tiếp (`SequentialScene`) với độ lệch bằng số khung nguyên; chuyển cảnh (`Transition`) dùng **trong một cảnh** (`DissolveLayer`, đúng cách mã cũ dùng `crossfade`) và **giữa hai cảnh** (`Join`, tính năng mới); lịch cảnh từ mốc phụ đề (`Scheduler`); cầu nối cho mã cũ (`FnLayer`).
- **Không làm:** vẽ ảnh, chữ, hiệu ứng (`core` có công cụ, `fx` có lớp cụ thể); đọc SRT và gióng câu với cảnh (`audio`); lint (`qa`); chọn mô hình dựng (`render`).
- **Phụ thuộc:** chỉ `core` (qua gói gốc) và thư viện chuẩn.
- **Yêu cầu phục vụ:** VK-01, VK-03, VK-10, VK-11, VK-14, VK-47; góp phần VK-15, VK-28, VK-30, VK-43, VK-44, VK-49, VK-50. **Truy vết rủi ro:** chuyển cảnh mềm và siêu dữ liệu `moving` giữ nhịp chuyển động liên tục, chống ảnh đứng yên (R-14, VK-15 do `qa` kiểm); chuyển video 07 đúng từng khung (VK-30); theo D-067, D-072, D-074, D-075.
- **Giới hạn:** `scene` thuần (không vào ra tệp, tiến trình, môi trường); mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; giá trị ghi "ví dụ" là chưa chốt. Ở mốc 1, các cảnh cũ vẫn gọi `crossfade` của `render_lib.py` bên trong `FnLayer`; `DissolveLayer` thay chúng khi `fx` viết lại cảnh (mốc 4).
- **Xong khi:** mọi hợp đồng ở mục 2 có cài đặt và test ở bốn tầng theo mục 6, và cảnh của video 07 chạy qua `scene` đúng từng khung (VK-30, EPIC-009R).
- **Chờ:** cài đặt cùng thiết kế ở EPIC-009O; owner xem ở EPIC-009L.
- **Tiếp theo:** EPIC-009O.

## 1. Trách nhiệm và ranh giới
| Thuộc `scene` | Không thuộc `scene`, nhận bởi |
| :--- | :--- |
| `Layer`, `Scene`, `SequentialScene`, `Join` | Lớp ảnh, chữ, dòng nguồn, hiệu ứng cụ thể: `fx` |
| `Transition` (giao diện), `Crossfade` (cài đặt cơ bản), `DissolveLayer` | Chuyển cảnh mở mềm, quét và các chuyển cảnh kênh khác: `fx` (nhà máy đăng ký) |
| `Scheduler`: biên cảnh theo giây thực thành lịch khung nguyên | Đọc SRT, gióng câu kịch bản với cảnh, kiểu `Cue`: `audio` (EPIC-009S) |
| `FnLayer`: bọc hàm cũ `f(t)` | Quy tắc lint và cảnh báo lớp "mờ": `qa` (EPIC-009T) |
| `SceneError` | Lỗi của mô-đun khác: mô-đun đó |

`Timeline` trong tiêu chí cũ của EPIC-009C chính là `Scheduler` (biên cảnh thành lịch khung) cộng `SequentialScene` (đặt cảnh theo lịch).

## 2. Sơ đồ
```mermaid
classDiagram
  class Scene {
    <<abstract>>
    name
    composition
    layers
    placed_layers()
    frame(t, ctx)
  }
  class Layer {
    <<abstract>>
    kind
    span
    source
    text
    known
    moving
    transitions
    draw(canvas, t, ctx)
  }
  class Transition {
    <<abstract>>
    blend(a, b, u)
  }
  class Scheduler {
    <<abstract>>
    schedule(boundaries, fps)
  }
  Scene <|-- LayeredScene
  Scene <|-- SequentialScene
  Layer <|-- FnLayer
  Layer <|-- DissolveLayer
  Transition <|-- Crossfade
  Scheduler <|-- PerSceneRounding
  Scheduler <|-- CumulativeBoundary
  LayeredScene o-- Layer
  SequentialScene o-- Scene
  SequentialScene o-- Join
  DissolveLayer o-- Layer
  DissolveLayer --> Transition
  Join --> Transition
```

```mermaid
flowchart LR
  A["boundaries (giây thực, từ audio)"] --> S["Scheduler"]
  S --> L["Slot: start, frames (khung nguyên)"]
  L --> Q["SequentialScene: Part(scene, offset = slot.start), Join"]
  Q --> F["frame(t): i = round(t·fps), chọn cảnh theo số nguyên"]
  F --> R["SceneRenderer (render)"]
```

## 3. Hợp đồng công khai
Quy ước chung ở CONTRACTS. **Hiện có** nghĩa là skeleton đã có mã; **đích** là hợp đồng mà EPIC-009O đã cài đặt.

### 3.1. Kiểu dữ liệu
| Tên | Gồm | Đơn vị | Bất biến, lỗi | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| `Slot` | `start`, `frames` | khung nguyên toàn video | `start >= 0`, `frames >= 1`; vi phạm: `SceneError` | đã cài (EPIC-009O) |
| `Part` | `scene`, `offset` | `offset` khung nguyên toàn video | **chưa là kiểu riêng trong mã**: `SequentialScene` giữ `scenes` và `slots` và suy độ lệch từ `Slot.start`; cỡ và `fps` của `scene.composition` bằng của chuỗi, vi phạm: `SceneError` | ý định, không cài |
| `Join` | `frames`, `transition` | số khung nguyên | `frames >= 0`; **`frames = 0` là cắt cứng** (cách video 07 đang nối cảnh); `frames >= 1` cần `transition` | đã cài (EPIC-009O) |
| `PlacedLayer` | `layer`, `offset`, `scene_name` | khung nguyên | `offset` là độ lệch của cảnh chứa lớp trong video | đã cài (EPIC-009O) |

### 3.2. Cổng do `scene` khai báo
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `Layer` | xem bảng 3.2b | CONTRACTS §5.3 và §5.4 | — |
| `Scene` | `name`, `composition`, `frame`, `placed_layers()`; dẫn xuất: `layers` | `frame(t, ctx)` trả khung RGBA đục cỡ `composition`; **mọi `t` thực đều được nhận**, cảnh nối tiếp làm tròn `t` về khung gần nhất (`i = round(t · fps)`); cùng `t` và `ctx` cho cùng điểm ảnh theo thứ tự gọi bất kỳ (VK-01). `placed_layers()` là cách duy nhất hỏi lớp kèm độ lệch trong video; `layers` suy ra từ `placed_layers()` (EPIC-016G) | — |
| `Transition` | `blend(frame_a, frame_b, u)` | `u` luôn nằm trong 0..1 khi được gọi (bên gọi **kẹp** `u` vào 0..1 sau easing, nên độ vượt của lò xo không đi vào `blend`); `blend(a, b, 0)` bằng `a`, `blend(a, b, 1)` bằng `b`; hai khung cùng cỡ, đều đục (khung không đục là lỗi lập trình, không kiểm); trả khung đục cùng cỡ; thuần | `ValueError` khi khác cỡ |
| `Scheduler` | `schedule(boundaries, fps) -> list[Slot]` | `boundaries[0]` đúng `0.0`, tăng chặt, theo thời gian video (giây thực); trả các `Slot` liền nhau, `Slot` đầu `start = 0`, mỗi `frames >= 1`; không đồng hồ, không ngẫu nhiên. Khoảng trống trước câu đầu tiên là việc của `audio` khi tạo biên | `SceneError` |

### 3.2b. `Layer`: thành phần, loại lớp và lỗi
| Thành phần | Hợp đồng | Đơn vị, kiểu | Trạng thái |
| :--- | :--- | :--- | :--- |
| `kind` | `LayerKind`: `IMAGE`, `TEXT`, `SOURCE_LINE`, `OVERLAY`, `TRANSITION`, `LEGACY` | `Enum` (`LayerKind`) | đã cài (EPIC-016G) |
| `span` | khoảng hiện của lớp, nửa mở | `Span(start, end)` (thời gian cảnh) | đã cài (EPIC-016G) |
| `source` | bắt buộc là chuỗi; rỗng khi `kind` khác `image`; ở lớp `image`, rỗng là một phát hiện lint, không phải vi phạm hợp đồng | chuỗi | hiện có |
| `text` | chuỗi lớp hiển thị; rỗng khi `kind` là `image`, `legacy`, `transition` | chuỗi | hiện có |
| `draw(canvas, t, ctx)` | `t` trong `span`; không đổi trạng thái dùng chung (**trừ `FnLayer`**, xem 4.6) | giây thời gian cảnh | hiện có |
| `bounds(t, ctx, size)` | `Rect` mực của lớp chiếm trên khung, hoặc `None` khi trống | điểm ảnh | đã cài (EPIC-009O) |
| `known` | `bool`: siêu dữ liệu đáng tin; `False` ở `FnLayer` | — | đã cài (EPIC-009O) |
| `moving` | `bool`: có chuyển động theo `t`; chỉ có nghĩa khi `known` | — | đã cài (EPIC-009O) |
| `min_luma` | `float` 0..255 hoặc `None`: độ sáng thấp nhất ở khung đầu và cuối | mức xám | đã cài (EPIC-009O) |
| `protected_regions(t, size)` | danh sách `Rect` mà chữ không được đè, điểm ảnh của khung cỡ `size`; mặc định rỗng; `ImageLayer` và `PanTiltReveal` trả `subjects` của tệp cảnh; `TimedLayer` chuyển tiếp | điểm ảnh, tọa độ khung | đã cài (EPIC-034F, VK-108) |
| `glyph_only` | `bool`: lớp chỉ vẽ nét chữ, không tấm nền; mặc định `False` | — | đã cài (EPIC-034F, VK-108) |
| `plane` | định danh mặt phẳng camera hoặc `None` | chuỗi | đã cài (EPIC-009O) |
| `transitions` | các `Span` (thời gian cảnh) mà lớp đang trong một chuyển cảnh hợp lệ; rỗng khi không có; `qa` dùng thay cờ `_CTX['transition']` của `orient` cũ | `tuple[Span, ...]` | đã cài (EPIC-009O) |

### 3.3. Lớp cài đặt
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `LayeredScene` (hiện có; `placed_layers` đích) | `LayeredScene(name, composition, layers)` | vẽ các lớp có `active(t)` từ dưới lên trên mặt đục màu nền của `Theme`; không trạng thái giữa các lần gọi; `placed_layers()` trả lớp với độ lệch 0 | — |
| `SequentialScene` (đã cài) | `SequentialScene(name, composition, scenes, slots, joins, easing)` | `scenes[k]` đặt tại `slots[k].start` (độ lệch **suy ra**, bằng số khung nguyên); `joins[k]` nối `scenes[k]` với `scenes[k + 1]` (một phần tử cho mỗi cặp liền kề); **cảnh `k` kéo dài quá khe của nó thêm `joins[k].frames` khung**, nên thời gian cục bộ trong cảnh không đổi và mốc giọng vẫn đúng; tổng độ dài bằng hết khe cuối; bất biến `joins[k−1].frames + joins[k].frames <= số khung của cảnh k` (không chồng ba cảnh); `frame(t)`: `i = round(t · fps)`, chọn cảnh theo số nguyên, thời gian cảnh là `time_of(i − offset)`; trong phần chồng `u = clamp(easing.value(j / n), 0, 1)` với `j` là chỉ số khung từ 0 và `n = joins[k].frames`; `placed_layers()` trả lớp của mọi cảnh kèm độ lệch, `layers` dẫn xuất từ `placed_layers()` (EPIC-016G) | `SceneError` |
| `SceneSlice` (VK-59) | `SceneSlice(scene, first_frame, frames, name)`; `SequentialScene.slots`, `SequentialScene.scene_names` | một đoạn khung của cảnh, đánh số từ 0, vẽ y hệt cảnh gốc (kể cả chỗ chuyển cảnh); `placed_layers` dời theo; đoạn ngoài cảnh là `SceneError` | `video-scene` cắt từng cảnh của video bằng `slots` |
| `Crossfade` | `Crossfade(blender)` | trộn từng kênh theo `u` bằng `FrameBlender` của `core` (đích, xem core.md; `scene` không nhập Pillow trực tiếp) | `ValueError` |
| `DissolveLayer` (đã cài) | `DissolveLayer(layer_a, layer_b, start, duration, transition, easing, canvas_factory=None)` | **cả hai lớp con vẽ cùng thời gian cảnh `t`** (đúng cách mã cũ dùng `crossfade`); trước `start`: chỉ `layer_a`; trong `[start, start + duration)`: `transition.blend(a, b, u)` với `u = clamp(easing.value((t − start) / duration), 0, 1)` liên tục theo `t`, **không lượng tử hóa** (`start` có thể lệch lưới như `t_l − 0,4` của mã cũ); từ `start + duration`: chỉ `layer_b`; `kind = LayerKind.TRANSITION`, `known` là `and` còn `moving` là `or` của hai lớp con (một lớp con không đáng tin thì cả lớp không đáng tin), `transitions = (Span(start, start + duration),)` | `SceneError` khi `duration <= 0` |
| `PerSceneRounding` | `schedule` | độ dài cảnh là `round((biên_{k+1} − biên_k) · fps)`, `start` là tổng các độ dài trước; **đúng phép của `run` cũ**, nên có thể trôi so với giọng tới nửa khung mỗi cảnh | `SceneError` |
| `CumulativeBoundary` | `schedule` | mỗi biên làm tròn một lần; độ dài là hiệu hai biên đã làm tròn; **tổng đúng `round(biên_cuối · fps)`, không trôi**. Giữ làm cổng thứ hai vì tiêu chí đồng bộ với giọng; dùng khi EPIC-009R so xong | `SceneError` |
| `FnLayer` | `FnLayer(fn, span)` | bọc `fn(t) -> ảnh` của mã cũ; `kind = LayerKind.LEGACY`, `known = False`, `draw` dán `fn(t)` đã chuyển RGB bằng `Canvas.paste(image, (0, 0))`; `fn` chỉ được trả ảnh cùng cỡ canvas | `ValueError` khi khác cỡ |

## 4. Phụ thuộc
- **Nhập:** `core` qua gói gốc (`Composition`, `Ctx`, `Frame`, `Canvas`, `CanvasFactory`, `Easing`, `SmoothStep`, `Span`, `Rect`, `FrameBlender`, `VidkitError`) và thư viện chuẩn. `scene` không nhập `PillowCanvas` hay Pillow trực tiếp; mặt vẽ tạo qua `CanvasFactory` được tiêm (EPIC-016G), phép trộn khung qua `FrameBlender`.
- **Nhận qua hàm khởi tạo:** `SequentialScene` nhận `Easing` và `Join`; `DissolveLayer` nhận `Transition` và `Easing`; `Crossfade` nhận `FrameBlender`; `FnLayer` nhận `fn`.
- **Lớp cụ thể do `project` tiêm:** `LayeredScene`, `SequentialScene`, `Crossfade`, hai `Scheduler`; hai `Registry` của `core` (nhà máy lớp, nhà máy chuyển cảnh), mỗi loại một thể hiện do `project` tạo (CONTRACTS §5.6).
- **Ai nhập `scene`:** `fx`, `niche`, `render`, `qa`, qua gói gốc `vidkit.scene`.

## 5. Hành vi và thuật toán
1. **Lớp và cảnh.** `LayeredScene.frame` tạo mặt đục, gọi `draw` của từng lớp có `active(t)` từ dưới lên. Lớp ảnh phủ cả khung phải đứng dưới cùng; `qa` kiểm.
2. **Chuyển cảnh trong một cảnh (`DissolveLayer`).** Mã cũ gọi `crossfade(fn_a, fn_b, t, t0, dur)` bên trong hàm cảnh, mọi chỗ (cảnh 1 đến 6 và 8 của video 07), với `u = ease((t − t0)/dur)` theo `t` liên tục và `t0` lấy từ giọng (lệch lưới). `DissolveLayer` giữ đúng cách đó, nên `u` bằng nhau ở mọi khung khi `Easing` là `SmoothStep` (đã so số với mã cũ: giống nhau chừng nào `t0` và `dur` cho cùng phép so `t >= t0 + dur`; mã cũ có chỗ sai lệch dấu phẩy động ở khung ngay sau phần chồng với `t0 = 0,9; dur = 0,8` và `t0 = 5,7; dur = 0,9`, nơi khung đó vẫn còn trộn với `u` gần 1; `DissolveLayer` dùng `t < start + duration` chặt nên khung đó là lớp B hẳn, một khác biệt nhỏ có chủ ý, ghi vào dung sai VK-30).
3. **Chuyển cảnh giữa hai cảnh (`Join`).** Video 07 nối cảnh bằng cắt cứng (`ffmpeg concat`), nên `Join` với `frames >= 1` là **tính năng mới, chưa có người dùng cũ**; mặc định của mốc 1 là `Join(0)` (cắt cứng). Phần chồng dùng số khung nguyên: với `n` khung chồng, khung thứ `j` (đếm từ 0 tính từ khung đầu của cảnh sau) có `u = ease(j / n)` kẹp vào 0..1, nên khung đầu của phần chồng vẫn là cảnh trước hoàn toàn và khung ngay sau phần chồng là cảnh sau hoàn toàn: khác công thức liên tục của `DissolveLayer`, vì độ lệch giữa hai cảnh là số khung nguyên (CONTRACTS §1.1 điểm 4).
4. **Lịch cảnh từ mốc phụ đề (VK-10).** `audio` đưa biên cảnh theo thời gian video (số thực); `Scheduler` đổi thành `Slot`. **M1 dùng `PerSceneRounding`** để khớp từng khung với bản 2026-11-11; chuyển sang `CumulativeBoundary` là quyết định riêng sau khi so. **Hai điều ngầm của mã cũ phải nhập vào dữ liệu đầu vào, không nằm ở `Scheduler`:** (a) `tail` (giây thêm cho thẻ cuối, D-033): mã cũ làm tròn hai lần, `round((round(d·fps)/fps + tail) · fps)`; thiết kế này cộng `tail` vào biên cuối rồi làm tròn một lần, hai cách cho cùng kết quả khi `tail · fps` là số nguyên (tail 2, 2,5, 3, 4: 0 lệch trong 20000 thử) và lệch 1 khung khi không (tail 3,3333: 15 trên 20000); (b) `align` của mã cũ đặt biên cuối của cảnh cuối ở `cue_cuối.end + 0,6` giây, một hằng số ngầm ảnh hưởng VK-30; `audio` (EPIC-009S) ghi nó thành tham số rõ.
5. **Cảnh nối tiếp và lint.** `Scene.placed_layers()` là cách duy nhất hỏi các lớp kèm độ lệch khung nguyên; `Scene.layers` (kể cả `SequentialScene.layers`) dẫn xuất từ `placed_layers()` (EPIC-016G). Mọi bên đọc lớp (đặc biệt `qa`) đọc qua `placed_layers()` để thấy lớp của mọi cảnh kèm độ lệch. Chuyển cảnh hợp lệ cho kiểm AX-12 lấy từ `Layer.transitions` và từ `Join` của cảnh nối tiếp.
6. **`FnLayer` và mã cũ.** Hàm cảnh cũ dựa vào trạng thái toàn cục của `render_lib.py` (`_frame_start`, `_CTX`, `_PROT`, `orient`), nên `FnLayer` **không** thuần: bộ test hợp đồng `LayerContract` được mở rộng cho loại `legacy` và bỏ kiểm tính thuần ở loại đó. Lớp ảnh bên trong `FnLayer` vô hình với `SourceLineRule`; `qa` (EPIC-009T) phải có một quy tắc tạo `Finding` mức `warning` cho mọi lớp có `known = False`, và ở mốc 1 dòng nguồn của video 07 vẫn do mã cũ vẽ. Ở mốc 1, `crossfade` của `render_lib.py` còn nằm trong các hàm cảnh bọc bởi `FnLayer`; nó chỉ hết cần khi `fx` thay các hàm cảnh bằng lớp thật.
7. **Tất định.** Không đồng hồ, không ngẫu nhiên; kết quả chỉ phụ thuộc `t`, `ctx` và dữ liệu dựng (ngoại trừ `FnLayer`, 5.6).

## 6. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| `slots` rỗng hay không khớp `scenes`, cảnh khác cỡ hoặc `fps`, `joins` sai số lượng, `joins[k−1].frames + joins[k].frames` vượt số khung cảnh `k`, `Join` có `frames >= 1` mà thiếu `transition`, `DissolveLayer.duration <= 0`, `Slot` hay `Scheduler` đầu vào sai (biên không tăng chặt, cảnh ngắn hơn một khung) | `SceneError` (một lớp, gốc `VidkitError`) | nhãn cảnh, cách sửa |
| `Transition.blend` hay `FnLayer` nhận khung khác cỡ | `ValueError` | lỗi lập trình, thêm vào CONTRACTS §4 điểm 2 khi cài đặt |

## 7. Kế hoạch test
Tiêu chí: **Unit** chỉ cho toán thuần không dùng Pillow (lịch, độ lệch, số nguyên, `Layer.active`); mọi ca có ảnh là **Module**. Mỗi tên ghi "(đã có)" hoặc "".

| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_layer_active_is_half_open_at_start_and_end` | lớp giả | VK-01 |
| Unit | `SchedulerContract` chạy trên hai cài đặt: `test_slots_are_contiguous_and_start_at_zero`, `test_scheduler_rejects_non_increasing_boundaries_and_sub_frame_scenes` | không | VK-10, VK-47 |
| Unit | `test_per_scene_rounding_reproduces_the_old_run_lengths` (cố định từ độ dài từng cảnh in ra bởi lần dựng 2026-11-11 của video 07, lấy ở EPIC-009R; trước đó dùng một bộ độ dài mẫu tính tay), `test_cumulative_boundary_sums_exactly_to_the_rounded_last_boundary`, `test_cumulative_boundary_has_no_drift_where_per_scene_rounding_has` (10 cảnh dài 3,4 khung: 30 so với 34 khung) | không | VK-10, VK-03 |
| Unit | `test_joins_cannot_overlap_three_scenes`, `test_placed_layers_carry_the_offset` | không | VK-10 |
| Module | `test_scene_frame_is_pure_function_of_t` (đã có), `test_every_scene_satisfies_the_contract` trên `LayeredScene` và `SequentialScene` | lớp giả | VK-01, VK-47 |
| Module | `test_layer_contract_for_every_layer_kind` (đã có, ba lớp thật; mở rộng cho `FakeLayer`, `FnLayer` loại `legacy`, `DissolveLayer` loại `transition` và các siêu dữ liệu mới) | không | VK-47 |
| Module | `test_sequence_frame_equals_the_scene_frame_at_its_local_index`, `test_sequence_rounds_off_grid_time_to_the_nearest_frame`, `test_sequence_is_pure_in_any_call_order`, `test_sequence_rejects_scenes_of_different_size_or_fps_and_bad_slots`, `test_placed_layers_carry_the_offset` | cảnh giả | VK-01, VK-10 |
| Module | `test_hard_cut_join_shows_scene_b_from_its_first_frame`, `test_join_overlap_blends_with_clamped_eased_u`, `test_scene_extends_past_its_slot_by_the_join_frames` | cảnh giả | VK-10, VK-11 |
| Module | `test_dissolve_u_is_continuous_in_t_and_equal_to_the_old_formula`, `test_dissolve_shows_a_before_start_and_b_after_the_end`, `test_dissolve_exposes_its_transition_span`, `test_dissolve_is_unknown_when_a_child_is_unknown` | lớp giả | VK-11 |
| Module | `test_every_transition_satisfies_the_contract` trên `Crossfade` (`blend(a, b, 0) == a`, `blend(a, b, 1) == b`, kích thước giữ), `test_transition_contract_for_crossfade` (khung vàng; ngưỡng độ sáng và khung đen của chuyển cảnh mở mềm thuộc `fx`) | khung giả | VK-11, VK-47 |
| Module | `test_fnlayer_is_unknown_and_pastes_the_frame`, `test_fnlayer_is_unknown_and_pastes_the_frame` (dùng một hàm giả, không nhập `render_lib`), `test_fnlayer_rejects_a_frame_of_other_size` | hàm giả | VK-30 |
| Module | `test_a_new_layer_can_be_added_without_editing_scene` (đăng ký một lớp giả qua `Registry` của `core` bằng `samples` và dựng cảnh với nó; sổ đăng ký tự có test ở core.md) | `Registry` | VK-14 |
| Module | `test_import_direction_has_no_cycle_or_backward_edge` và các test kiến trúc chung (đã có) | không | VK-43, VK-44, VK-49, VK-50 |
| Integration | `test_two_scene_clip_with_a_crossfade_join_has_the_expected_duration` (hai cảnh có `Join` qua gốc ghép nối, ffmpeg thật; sẽ thêm ở EPIC-009O) | ảnh tổng hợp | VK-10, VK-11, VK-03 |
| Regression | `test_dissolve_u_is_continuous_in_t_and_equal_to_the_old_formula` (so `DissolveLayer` với công thức `crossfade` cũ trên khung mẫu có `t0` trùng lưới và `dur · fps` nguyên, đúng từng byte; các trường hợp khác ngưỡng sai khác ghi ở VK-30; sẽ thêm), `test_per_scene_rounding_reproduces_the_old_run_lengths` (sẽ thêm ở EPIC-009R) | khung giả | VK-11, VK-30 |

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| VK-01 | 3.2 `Scene`; 5.7 | `test_scene_frame_is_pure_function_of_t`, `test_sequence_is_pure_in_any_call_order` |
| VK-03 | 3.2 `Scheduler` | `test_slots_are_contiguous_and_start_at_zero`, `test_two_scene_clip_with_a_crossfade_join_has_the_expected_duration` |
| VK-10 | 3.3 `SequentialScene`, `Scheduler`; 5.4 | `test_placed_layers_carry_the_offset`, `test_cumulative_boundary_sums_exactly_to_the_rounded_last_boundary`, `test_sequence_frame_equals_the_scene_frame_at_its_local_index` |
| VK-11 | 3.2 `Transition`; 3.3 `Crossfade`, `DissolveLayer`; 5.2, 5.3 | `test_dissolve_u_is_continuous_in_t_and_equal_to_the_old_formula`, `test_join_overlap_blends_with_clamped_eased_u`, `test_transition_contract_for_crossfade` |
| VK-14 | 4 (nhà máy qua `Registry`) | `test_a_new_layer_can_be_added_without_editing_scene` |
| VK-15, VK-28 | 3.2b `moving`, `known`, `min_luma`, `transitions`; 5.5 | do `qa` kiểm (EPIC-009T): `test_lint_reports_a_finding_inside_a_part_of_a_sequence` |
| VK-30 (phần cảnh) | 3.3 `PerSceneRounding`, `FnLayer`; 5.4 | `test_per_scene_rounding_reproduces_the_old_run_lengths`, `test_fnlayer_is_unknown_and_pastes_the_frame` |
| VK-43, VK-44, VK-49, VK-50 | 4 | test kiến trúc chung (đã có) |
| VK-47 | 3.2, 3.3 | `LayerContract`, `test_every_scene_satisfies_the_contract`, `test_every_transition_satisfies_the_contract`, `SchedulerContract` (các lớp trộn; mỗi cài đặt có ca `test_*_contract_*` của nó) |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py` và ví dụ) | Đích trong `scene` | Hành vi phải giữ, lỗi cần tránh |
| :--- | :--- | :--- |
| `SEGMENTS = {sc: (giây, hàm, tên)}`, hàm cảnh `scN(vo, d)` trả `f(t)` | `FnLayer` bọc `f(t)` trong một `LayeredScene` (mốc 1), rồi thay bằng lớp thật của `fx` (mốc 4) | Hình không đổi (VK-30); `FnLayer` bị `qa` cảnh báo "mờ" |
| `crossfade(fn_a, fn_b, t, t0, dur)` (dùng **trong** hàm cảnh, chỗ nào cũng cùng `t`) | `DissolveLayer` (cùng thời gian cảnh, `u` liên tục theo `t`) | `u = ease((t − t0)/dur)`; `t0` lệch lưới; `assert` cũ thành `ValueError`; mã cũ chỉ dùng trong cảnh, **không có chuyển cảnh giữa hai cảnh** (`Join` là mới) |
| `nframes(dur)`, làm tròn trong `run`, `tail`, `align +0,6 s` | `PerSceneRounding`, `CumulativeBoundary`; `tail` và hằng 0,6 là dữ liệu đầu vào (5.4) | Giữ phép cũ ở mốc 1; không làm tròn hai lần ngầm |
| `ffmpeg concat -c copy` nối các cảnh | `SequentialScene` (cắt cứng là `Join(0)`) | Khung cuối cảnh này liền khung đầu cảnh sau, không trộn |
| `orient`, `_CTX['transition']`, `_PREV`, `ORIENT` (kiểm chuyển camera AX-12) | không ở `scene`: `Layer.transitions`, `plane`, `Join`; lint ở `qa` (EPIC-009T) | Chuyển camera hợp lệ chỉ trong cùng mặt phẳng hoặc trong chuyển cảnh; không trạng thái chung |
| `_frame_start`, `_CHECK`, `_CHECK[0]` (chạy kiểm bằng cách dựng giả) | bỏ: lint tĩnh ở `qa` không cần dựng | Không còn hai đường dựng |
| `Clip` (đọc clip có sẵn từng khung qua ffmpeg) | không ở `scene`: nguồn khung cho lớp thuộc `media` (đọc) và `assets` (tệp), quyết ở EPIC-009O và EPIC-009Q | Đọc một lần; `sys.exit` khi hỏng thành `VidkitError` |
| `at`, `marks`, `sentences`, `read_voice`, `align`, `_cue_chunks`, `subs` | không ở `scene`: `audio` (EPIC-009S) cho biên cảnh, phụ đề và `Cue` | Mốc theo thời gian thật của câu |
| `rgba(im)` | không cần: khung của vidkit luôn là RGBA đục | — |

### 7b. Trạng thái test (2026-11-12)
Đã có: `SchedulerContract` trên hai bộ lập lịch, `test_per_scene_rounding_reproduces_the_old_run_lengths` (độ dài mẫu, chưa phải bản dựng 2026-11-11), `test_cumulative_boundary_*`, `test_slot_and_join_reject_unusable_values`, `test_layer_active_is_half_open_at_start_and_end`, toàn bộ ca của `SequentialScene`, `DissolveLayer` (bốn ca và ca `duration <= 0`), `FnLayer` (hai ca), `test_transition_contract_for_crossfade` (đầu và cuối đúng, giá trị giữa đúng, khác cỡ báo lỗi; **thay cho khung vàng**: một khung vàng cho phép trộn hai màu phẳng không chứng minh thêm gì), `test_every_layer_satisfies_the_contract` (mọi lớp đã đăng ký tự được kiểm), `test_every_scene_satisfies_the_contract` (`test_every_scene_satisfies_the_contract` tự tìm cả hai cảnh), `test_a_new_layer_can_be_added_without_editing_scene` (VK-14), `test_two_scene_clip_with_a_crossfade_join_has_the_expected_duration` (tích hợp, ffmpeg thật). Chưa có: `test_fnlayer_is_unknown_and_pastes_the_frame` và hai ca hồi quy so với mã cũ (cần video 07 thật, EPIC-009R).

## 10. Điều còn mở và tiếp theo
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Chuyển từ `PerSceneRounding` sang `CumulativeBoundary` | EPIC-009R | Cần so với giọng và bản 2026-11-11 |
| Nguồn khung cho clip có sẵn (thay `Clip`) | EPIC-009O, EPIC-009Q | Mô-đun nào đọc |
| Dựng song song theo cảnh với `SequentialScene` có `Join` | EPIC-009O (`render`) | Khung phần chồng cần cả hai cảnh |
| Cảnh lệch giọng sau làm tròn: kéo co hay cắt | EPIC-009V | `niche` quyết theo tình huống |

- **Tiếp theo:** EPIC-009O đã cài đặt `scene`, `media`, `render` cùng thiết kế (D-075), test trước.
- **Ai duyệt:** owner xem cùng bộ thiết kế ở EPIC-009L.

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Lượt 1: agent mới, ngữ cảnh riêng, cùng loại mô hình với người viết; đã so số `crossfade`, làm tròn độ dài cảnh và `tail` với mã cũ | 3 chặn, 9 cần sửa, 6 nhỏ; đã sửa trong v0.2: `crossfade` cũ nằm trong một cảnh nên thêm `DissolveLayer` và đổi `Join` thành tính năng mới (`frames = 0` là cắt cứng), nối dây `Slot` và `Part` (độ lệch suy ra, cảnh kéo quá khe), cấm chồng ba cảnh, `placed_layers()` thay cho `layers` rỗng bị lint bỏ qua, `u` kẹp vào 0..1, `Sequence.frame` làm tròn thay vì ném lỗi, `Crossfade` dùng `FrameBlender` của `core`, `FnLayer` không thuần và cảnh báo `known = False` do `qa`, bỏ `Cue` khỏi `scene`, bảng thành phần `Layer` đầy đủ, ghi `tail` và hằng 0,6, sửa kế hoạch test và phủ yêu cầu, thêm sơ đồ Mermaid | Theo D-075 không chạy lượt hai riêng cho thiết kế: lượt rà soát tiếp theo áp dụng cho thiết kế và mã cùng lúc ở EPIC-009O |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn, không phát hiện riêng cho `SceneSlice` (3 đột biến bị bắt) | Đạt; xem EPIC-009W, Notes |

## 12. Dấu vân tay của cảnh (VK-145, VK-146, [D-205](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md))
Cổng `SceneFingerprinter.fingerprint(subject) -> str` và bộ cài `ReflectiveFingerprinter`: băm sha256 (16 ký tự đầu) từ thuộc tính; đường dẫn cần cổng `FileFingerprintReader` được tiêm từ `media`, tệp theo byte và thư mục theo tên tương đối cùng byte con (bỏ `.git` và `node_modules`). Lớp có `__scene_cache_fingerprint__` khai báo trạng thái bất biến riêng; map dùng các tệp đã có và nguồn in-memory ổn định. Hàm hay đối tượng không đọc được là `UnfingerprintableError` (lớp con `SceneError`, nêu vị trí và cách sửa). `SequentialScene` lộ thêm `scenes` và `easing` để khóa gồm cả cảnh trước của `Join`.
