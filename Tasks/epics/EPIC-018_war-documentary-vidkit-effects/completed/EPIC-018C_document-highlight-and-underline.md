# EPIC-018C: Cài đặt hiệu ứng gạch chân và tô sáng vùng chữ trên tài liệu (DocumentHighlight FX-24)

> **Executor rules (đọc trước khi làm):**
> - Chỉ làm đúng những gì ghi trong file này. Không refactor, không "tiện tay" sửa thêm.
> - Chỉ sửa/tạo các file liệt kê trong mục Scope.
> - Gặp gì không rõ hoặc mâu thuẫn → DỪNG và báo cáo theo mục "If stuck". Không đoán.

---

## 0. Meta
- **Depends on:** none
- **Blocks:** EPIC-018E
- **Estimated size:** M: 140–200 dòng

## 1. Goal
Theo quyết định `D-145`: (1) dựng khung thử S08 bằng `FX-05` (`Loupe`) và `FX-16` (`DetailGrid`) trên ảnh tài liệu NSA để đối chiếu; (2) cài đặt lớp hiệu ứng `DocumentHighlight` (`FX-24`) cùng kiểu giá trị `HighlightMark` bám `Camera` dùng chung để gạch chân (`underline`) hoặc tô sáng (`highlight`) trực tiếp từng vùng chữ trên ảnh tài liệu lưu trữ theo mốc thời gian lời đọc (phục vụ S08 bản tin NSA và S31 nhấn hai từ `COMRADES`, `BOATS` trong `gulf-of-tonkin-1964`).

## 2. Context

- **Files liên quan:**
  - `tools/vidkit/vidkit/fx/impl/track_animation.py` & `scale_bracket.py`: mẫu hiệu ứng `Overlay` bám `Camera` (`self._camera.transform_at(t).map_rect(Rect(*box))`).
  - `tools/vidkit/vidkit/project/models/scene_model.py`: nơi khai báo các `*LayerSpec` dataclass.
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: `FX_FIELDS` và bộ đọc layer spec.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: các `LayerFactory` và `standard_layer_registry`.
  - `tools/vidkit/tests/module/architecture/test_classes.py`: danh sách `VALUE_OBJECTS` được phép không kế thừa `ABC`.
  - `tools/vidkit/tests/module/fx/test_layer_contract.py`: `SAMPLES` kiểm tra hợp đồng cho mọi `Layer`.
- **Code hiện tại cần biết:**
  ```python
  # Cách đổi hộp từ tọa độ ảnh gốc sang tọa độ khung hình qua Camera (ví dụ trong spotlight.py):
  r = self._camera.transform_at(t).map_rect(Rect(*box))
  ```
  ```python
  # tools/vidkit/tests/module/architecture/test_classes.py
  VALUE_OBJECTS = {
      ...
      "fx.CardLine", "fx.GridCell", "fx.Track",
      ...
  }
  ```
- **Quy ước của project:**
  - Mỗi hiệu ứng mới có mã `FX-nn` duy nhất (`fx_id = "FX-24"`, `title = "Document highlight"`), kế thừa `Overlay`.
  - Kiểu giá trị bất biến đi kèm (`HighlightMark`) phải là `@dataclass(frozen=True)`, kiểm tra hợp lệ ngay trong `__post_init__` (ném `VidkitError` khi sai), và được thêm vào `VALUE_OBJECTS` trong `tests/module/architecture/test_classes.py`.
  - Lớp hiệu ứng mới phải có mặt trong `SAMPLES` của `tests/module/fx/test_layer_contract.py`.

## 3. Scope
- **Tạo mới:**
  - `tools/vidkit/vidkit/fx/impl/document_highlight.py`: định nghĩa `HighlightMark` và `DocumentHighlight` (`FX-24`).
  - `tools/vidkit/tests/unit/fx/test_document_highlight.py`: unit test cho `HighlightMark`, `DocumentHighlight`, và `DocumentHighlightFactory`.
- **Được sửa:**
  - `tools/vidkit/vidkit/fx/__init__.py`: export `DocumentHighlight`, `HighlightMark`.
  - `tools/vidkit/vidkit/project/models/scene_model.py`: thêm `DocumentHighlightLayerSpec` và export trong `__all__`.
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: thêm `("FX-24", ("camera", "marks", "dim", "edge"))` vào `FX_FIELDS` và đọc `FX-24` thành `DocumentHighlightLayerSpec`.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: thêm `DocumentHighlightFactory` và đăng ký `"FX-24"` trong `standard_layer_registry`.
  - `tools/vidkit/tests/module/architecture/test_classes.py`: thêm `"fx.HighlightMark"` và `"project.DocumentHighlightLayerSpec"` vào `VALUE_OBJECTS`.
  - `tools/vidkit/tests/module/fx/test_layer_contract.py`: thêm `DocumentHighlight` vào `SAMPLES`.
- **KHÔNG được động vào:**
  - `tools/vidkit/docs/fx/README.md` và `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py` (việc đồng bộ danh mục và demo nằm ở `EPIC-018E` để không xung đột giữa các task chạy song song).

## 4. Interface / Contract

```python
# tools/vidkit/vidkit/fx/impl/document_highlight.py
from dataclasses import dataclass
from collections.abc import Sequence
from vidkit.core import Camera, Canvas, Colour, Ctx, Rect, Span
from vidkit.scene import LayerKind
from ..contracts.overlay import Overlay

MARK_KINDS = ("underline", "highlight", "box")

@dataclass(frozen=True)
class HighlightMark:
    """One timed annotation on a document picture (in picture pixels and scene seconds)."""
    box: tuple[float, float, float, float]
    start: float = 0.0
    until: float | None = None
    kind: str = "underline"      # "underline" | "highlight" | "box"
    grow: float = 0.35
    colour: Colour | None = None

class DocumentHighlight(Overlay):
    fx_id, title = "FX-24", "Document highlight"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(
        self,
        camera: Camera,
        marks: Sequence[HighlightMark],
        span: Span | tuple[float, float],
        dim: float = 0.0,
        edge: float = 0.3,
    ) -> None: ...
```

- **Hành vi vẽ của `DocumentHighlight.draw(canvas, t, ctx)`:**
  - Nếu `amount(t) <= 0`: không vẽ gì.
  - Nếu `self._dim > 0`: làm tối nhẹ phần khung bên ngoài hợp của các `mark.box` đang hoạt động (`t >= mark.start` và `(mark.until is None or t < mark.until)`).
  - Với mỗi `mark` đang hoạt động tại `t`:
    - Tính tiến độ mọc `u = ease((t - mark.start) / mark.grow)` (`1.0` nếu `mark.grow <= 0`), hộp khung `r = self._camera.transform_at(t).map_rect(Rect(*mark.box))`, màu `col = mark.colour or ctx.theme.accent`.
    - Nếu `mark.kind == "underline"`: vẽ đường gạch chân ngang dưới đáy hộp `(r.x0, r.y1 + 3*k)` tới `(r.x0 + (r.x1 - r.x0) * u, r.y1 + 3*k)` với độ dày `max(2, round(5 * k))` và alpha `round(255 * a)`.
    - Nếu `mark.kind == "highlight"`: vẽ băng màu bán trong suốt `(r.x0, r.y0, r.x0 + (r.x1 - r.x0) * u, r.y1)` với màu `col + (round(95 * a),)` kèm đường gạch chân mảnh `max(1, round(2 * k))` màu `col + (round(220 * a),)` ở đáy hộp.
    - Nếu `mark.kind == "box"`: vẽ khung viền chữ nhật quanh `(r.x0, r.y0, r.x1, r.y1)` với màu `col + (round(230 * a * u),)` và độ dày `max(2, round(3 * k))`.

| Input | Expected output |
|-------|-----------------|
| `HighlightMark((100, 100, 300, 140), start=0.5, kind="underline")` | Tại `t=0.2` chưa vẽ; tại `t=0.675` gạch chân mọc được 50% bề rộng; tại `t=1.0` gạch chân đủ 100% bề rộng dưới hộp |
| `HighlightMark((100, 100, 300, 140), start=0.5, kind="highlight")` | Vẽ lớp phủ màu nhấn bán trong suốt (`alpha ~ 95`) trên hộp chữ mà không che mất chữ đen bên dưới |
| `HighlightMark((200, 200, 100, 100))` hoặc `marks=()` hoặc `kind="circle"` | Ném `VidkitError` nêu `"FX-24"` và `fix` rõ ràng |

## 5. Steps
0. Dựng nhanh khung thử S08 với `FX-05` (`Loupe`) và `FX-16` (`DetailGrid`) theo `D-145` §3.3 để xác nhận giới hạn của hiệu ứng hiện có (chỉ phóng to tròn hoặc chia lưới, không gạch chân / tô sáng trực tiếp lên dòng chữ trong trang tài liệu toàn khung).
1. Tạo `tools/vidkit/vidkit/fx/impl/document_highlight.py` với `HighlightMark` và `DocumentHighlight` (`FX-24`), export trong `tools/vidkit/vidkit/fx/__init__.py`.
2. Thêm `DocumentHighlightLayerSpec` vào `tools/vidkit/vidkit/project/models/scene_model.py` và cập nhật `tools/vidkit/vidkit/project/impl/scene_file_reader.py` (`FX_FIELDS` + nhánh đọc `"FX-24"`).
3. Thêm `DocumentHighlightFactory` (chuyển mốc `start`/`until` qua `scope.at(...)`) và đăng ký `"FX-24"` trong `standard_layer_registry` tại `tools/vidkit/vidkit/project/impl/layer_factories.py`.
4. Cập nhật `VALUE_OBJECTS` trong `tools/vidkit/tests/module/architecture/test_classes.py` và `SAMPLES` trong `tools/vidkit/tests/module/fx/test_layer_contract.py`.
5. Viết test trong `tools/vidkit/tests/unit/fx/test_document_highlight.py` kiểm tra: (a) `underline`, `highlight`, `box` mọc dần theo thời gian `t` và bám theo `Camera`; (b) dữ liệu sai (`marks` rỗng, `box` suy biến, `kind` lạ, `until <= start`, `dim` ngoài `0..1`) ném `VidkitError`; (c) `DocumentHighlightFactory` dựng đúng từ dict/spec với mốc cụm lời.

## 6. Constraints
- Ngôn ngữ / phiên bản: Python >= 3.12.
- Thư viện được dùng: stdlib + `Pillow`. **Không thêm dependency mới.**
- Style: giữ mỗi file <= 400 dòng, mỗi hàm <= 40 dòng.
- Quyết định đã chốt (không thay đổi): `DocumentHighlight.moving` trả về `True` (vì nét gạch chân mọc theo `t` và đi theo `camera`).

## 7. Pitfalls / Edge cases
- **Mốc thời gian theo cụm lời trong `scenes.json`:** trong `DocumentHighlightFactory`, `mark["start"]` và `mark.get("until")` có thể là chuỗi mốc phụ đề (ví dụ `{"phrase": "..."}` hoặc số giây), nên phải đổi qua `scope.at(...)` giống như `TrackFactory._track`.
- **Chạm `test_index_and_code_agree`:** test `tests/module/fx/test_catalogue.py` đối chiếu mọi class kế thừa `Effect` với bảng trong `tools/vidkit/docs/fx/README.md` và `amn_fx_demo_specs.py`. Nếu `test_catalogue.py` đòi hỏi mọi `Effect` phải có dòng trong `tools/vidkit/docs/fx/README.md`, hãy kiểm tra bằng cách chạy `test_layer_contract`; việc đăng ký đầy đủ vào `fx/README.md` và `amn_fx_demo_specs.py` sẽ hoàn tất ở `EPIC-018E` (hoặc nếu bạn chạy `run_tests.py` hãy lưu ý điều này).

## 8. Acceptance criteria
- [ ] `HighlightMark` và `DocumentHighlight` (`FX-24`) hoạt động đúng với 3 kiểu `"underline"`, `"highlight"`, `"box"` và bám đúng `Camera.transform_at(t)`.
- [ ] Mọi tham số sai đều ném `VidkitError` nêu `"FX-24"` kèm `fix`.
- [ ] `SceneFileReader` và `DocumentHighlightFactory` đọc được mục `"fx": "FX-24"` từ `scenes.json` và登録 trong `standard_layer_registry()`.
- [ ] `test_classes.py` và `test_layer_contract.py` đều xanh.
- [ ] Test mới pass.
- [ ] Test cũ không vỡ.
- [ ] Không có file nào ngoài Scope bị thay đổi.

## 9. Verify
```bash
cd tools/vidkit && python -m unittest tests.unit.fx.test_document_highlight tests.module.architecture.test_classes tests.module.fx.test_layer_contract   # expected: OK
python .github/scripts/check_docs.py --diff --skip-tests   # expected: OK
```

## 10. If stuck
Dừng lại, không tự ứng biến. Trả về báo cáo theo format ở mục 11, với `Status: BLOCKED`.

## 11. Report format (executor trả về khi xong)
```markdown
**Status:** DONE | BLOCKED
**Files changed:**
- <path>: <tóm tắt thay đổi>
**Verify output:** <kết quả chạy lệnh ở mục 9>
**Acceptance:** <tick từng tiêu chí ở mục 8>
**Issues / Notes:** <lỗi gặp phải, điểm cần planner xem lại>
```
