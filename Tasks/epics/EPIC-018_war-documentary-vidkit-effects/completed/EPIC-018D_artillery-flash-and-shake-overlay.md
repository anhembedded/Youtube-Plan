# EPIC-018D: Cài đặt hiệu ứng chớp sáng theo nhịp pháo đêm (ArtilleryFlash FX-25 cho S24)

> **Executor rules (đọc trước khi làm):**
> - Chỉ làm đúng những gì ghi trong file này. Không refactor, không "tiện tay" sửa thêm.
> - Chỉ sửa/tạo các file liệt kê trong mục Scope.
> - Gặp gì không rõ hoặc mâu thuẫn → DỪNG và báo cáo theo mục "If stuck". Không đoán.

---

## 0. Meta
- **Depends on:** none
- **Blocks:** EPIC-018E
- **Estimated size:** S–M: 90–140 dòng

## 1. Goal
Cài đặt lớp hiệu ứng `ArtilleryFlash` (`FX-25`) tạo các đợt chớp sáng họng pháo / chân trời theo danh sách thời điểm `bursts` và tắt dần mượt mà (`decay`), giúp cảnh bắn pháo ban đêm không có phim tư liệu thật (như S24 của `gulf-of-tonkin-1964`) có nhịp điệu thị giác ăn khớp với tiếng pháo.

## 2. Context

- **Files liên quan:**
  - `tools/vidkit/vidkit/fx/contracts/overlay.py`: lớp cơ sở `Overlay` (`Layer` + `Effect`).
  - `tools/vidkit/vidkit/fx/impl/drawing.py`: hàm `fade`, `check_positive`.
  - `tools/vidkit/vidkit/project/models/scene_model.py`: nơi khai báo `ArtilleryFlashLayerSpec`.
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: `FX_FIELDS` và bộ đọc layer spec.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: `ArtilleryFlashFactory` và `standard_layer_registry`.
  - `tools/vidkit/tests/module/architecture/test_classes.py`: `VALUE_OBJECTS`.
  - `tools/vidkit/tests/module/fx/test_layer_contract.py`: `SAMPLES`.
- **Code hiện tại cần biết:**
  ```python
  # tools/vidkit/vidkit/fx/contracts/overlay.py
  class Overlay(Layer, Effect):
      @abstractmethod
      def amount(self, t: float) -> float:
          """Visibility of the effect at scene time `t` (0..1)."""
  ```
- **Quy ước của project:**
  - `ArtilleryFlash` chỉ phụ thuộc vào `t` (hàm thuần theo thời gian, không trạng thái ngẫu nhiên biến thiên giữa các lần gọi cùng `t`), kế thừa `Overlay`, có `fx_id = "FX-25"`, `title = "Artillery flash"`, `kind = LayerKind.OVERLAY`, `moving = True`.
  - Mặt nạ gradient tỏa tròn (`Image.radial_gradient("L")`) theo khổ khung được đệm trong `OrderedDict` (`limit=2`) và xóa trong `clear_cache()`.

## 3. Scope
- **Tạo mới:**
  - `tools/vidkit/vidkit/fx/impl/artillery_flash.py`: lớp `ArtilleryFlash` (`FX-25`).
  - `tools/vidkit/tests/unit/fx/test_artillery_flash.py`: unit test cho `ArtilleryFlash` và `ArtilleryFlashFactory`.
- **Được sửa:**
  - `tools/vidkit/vidkit/fx/__init__.py`: export `ArtilleryFlash`.
  - `tools/vidkit/vidkit/project/models/scene_model.py`: thêm `ArtilleryFlashLayerSpec` và export trong `__all__`.
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: thêm `("FX-25", ("bursts", "peak", "decay", "center", "colour"))` vào `FX_FIELDS` và đọc `FX-25` thành `ArtilleryFlashLayerSpec`.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: thêm `ArtilleryFlashFactory` và đăng ký `"FX-25"` trong `standard_layer_registry`.
  - `tools/vidkit/tests/module/architecture/test_classes.py`: thêm `"project.ArtilleryFlashLayerSpec"` vào `VALUE_OBJECTS`.
  - `tools/vidkit/tests/module/fx/test_layer_contract.py`: thêm `ArtilleryFlash` vào `SAMPLES`.
- **KHÔNG được động vào:**
  - `tools/vidkit/docs/fx/README.md` và `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py` (thuộc `EPIC-018E`).

## 4. Interface / Contract

```python
# tools/vidkit/vidkit/fx/impl/artillery_flash.py
from collections.abc import Sequence
from vidkit.core import Canvas, Colour, Ctx, Span
from vidkit.scene import LayerKind
from ..contracts.overlay import Overlay

class ArtilleryFlash(Overlay):
    fx_id, title = "FX-25", "Artillery flash"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(
        self,
        bursts: Sequence[float],
        span: Span | tuple[float, float],
        peak: float = 0.55,
        decay: float = 0.45,
        center: tuple[float, float] = (0.5, 0.45),
        colour: Colour | None = None,
        edge: float = 0.1,
    ) -> None: ...

    def intensity(self, t: float) -> float:
        """Flash strength 0..peak at scene second `t`."""
```

- **Công thức `intensity(t)`:**
  - Ngoài `span`: trả về `0.0`.
  - Với mỗi thời điểm nổ `b` trong `self._bursts` có `0.0 <= t - b < self._decay`:
    - `u = (t - b) / self._decay`
    - Độ sáng của đợt nổ là `self._peak * ((1.0 - u) ** 2)`.
  - `intensity(t)` là `max` của các đợt nổ tại `t` nhân với `self.amount(t)`.
  - Khi `intensity(t) > 0`: vẽ quầng sáng tỏa tròn tâm `center` (tỉ lệ khung `0..1`) với màu `self._colour or ctx.theme.accent`, sáng nhất ở tâm (`round(255 * intensity(t))`) và giảm dần ra rìa.

| Input | Expected output |
|-------|-----------------|
| `ArtilleryFlash([1.0, 2.0], (0.0, 3.0), peak=0.6, decay=0.4)` | Tại `t=0.5`: `intensity == 0.0`; tại `t=1.0`: `intensity == 0.6`; tại `t=1.2`: `intensity == 0.15`; tại `t=1.5`: `intensity == 0.0` |
| `ArtilleryFlash([], (0.0, 3.0))` hoặc `peak` ngoài `(0.0, 1.0]` hoặc `decay <= 0` | Ném `VidkitError` nêu `"FX-25"` và `fix` |

## 5. Steps
1. Tạo `tools/vidkit/vidkit/fx/impl/artillery_flash.py` với lớp `ArtilleryFlash` (`FX-25`), đệm mặt nạ gradient theo `(size, center)` trong `self._cache: OrderedDict` (`limit=2`), có `clear_cache()`, và export trong `tools/vidkit/vidkit/fx/__init__.py`.
2. Thêm `ArtilleryFlashLayerSpec` vào `tools/vidkit/vidkit/project/models/scene_model.py` và cập nhật `tools/vidkit/vidkit/project/impl/scene_file_reader.py`.
3. Thêm `ArtilleryFlashFactory` (đổi từng phần tử trong `bursts` qua `scope.at(b)`) và đăng ký `"FX-25"` trong `standard_layer_registry` tại `tools/vidkit/vidkit/project/impl/layer_factories.py`.
4. Cập nhật `VALUE_OBJECTS` trong `tools/vidkit/tests/module/architecture/test_classes.py` và `SAMPLES` trong `tools/vidkit/tests/module/fx/test_layer_contract.py`.
5. Viết test trong `tools/vidkit/tests/unit/fx/test_artillery_flash.py` cho: (a) `intensity(t)` đạt đỉnh tại `b` và tắt dần về 0 sau `decay`; (b) khung hình tại `t=b` sáng hơn khung hình nền tối; (c) tham số không hợp lệ ném `VidkitError`; (d) `ArtilleryFlashFactory` dựng được từ dict/spec.

## 6. Constraints
- Ngôn ngữ / phiên bản: Python >= 3.12.
- Thư viện được dùng: stdlib + `Pillow`. **Không thêm dependency mới.**
- Style: giữ mỗi file <= 400 dòng, mỗi hàm <= 40 dòng.

## 7. Pitfalls / Edge cases
- **Mốc `bursts` trong `scenes.json`:** mỗi phần tử của `bursts` có thể là số giây hoặc mốc cụm lời `{"phrase": "..."}`, nên `ArtilleryFlashFactory` phải chuyển qua `[scope.at(b) for b in spec.bursts]`.
- **`test_layer_contract.py` gọi `layer.draw(canvas, 1.0, ctx)`:** trong `SAMPLES` của `test_layer_contract.py`, đặt `bursts=[0.9]` để tại `t=1.0` hiệu ứng đang phát sáng và được kiểm tra đường vẽ thật.

## 8. Acceptance criteria
- [ ] `ArtilleryFlash` (`FX-25`) tính đúng `intensity(t)`, vẽ quầng chớp sáng tại thời điểm nổ và tắt dần sau `decay` giây.
- [ ] Tham số lỗi (`bursts` rỗng, `peak <= 0` hoặc `> 1`, `decay <= 0`, `center` ngoài `0..1`) ném `VidkitError` có `fix`.
- [ ] `SceneFileReader` và `ArtilleryFlashFactory` đọc được `"fx": "FX-25"` và đăng ký trong `standard_layer_registry()`.
- [ ] `clear_cache()` xóa bộ đệm gradient của `ArtilleryFlash`.
- [ ] Test mới pass.
- [ ] Test cũ không vỡ.
- [ ] Không có file nào ngoài Scope bị thay đổi.

## 9. Verify
```bash
cd tools/vidkit && python -m unittest tests.unit.fx.test_artillery_flash tests.module.architecture.test_classes tests.module.fx.test_layer_contract   # expected: OK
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
