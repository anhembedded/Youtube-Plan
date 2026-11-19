# EPIC-018A: Bổ sung kiểu bản đồ nền tối (Battlefield Bronze) cho MapPlate và Theme

> **Executor rules (đọc trước khi làm):**
> - Chỉ làm đúng những gì ghi trong file này. Không refactor, không "tiện tay" sửa thêm.
> - Chỉ sửa/tạo các file liệt kê trong mục Scope.
> - Gặp gì không rõ hoặc mâu thuẫn → DỪNG và báo cáo theo mục "If stuck". Không đoán.

---

## 0. Meta
- **Depends on:** none
- **Blocks:** EPIC-018E
- **Estimated size:** M: 100–160 dòng

## 1. Goal
Bổ sung trường `map_style: str = "paper"` (`"paper"` hoặc `"dark"`) vào `Theme` và tách chiến lược màu bản đồ `MapStyle` (`PaperMapStyle`, `DarkMapStyle`) tiêm qua `JourneyFactory` tại `standard_layer_registry`, giúp `MapPlate` (FX-08) vẽ được bản đồ chiến sự nền tối (nền than, biển đen, đất xám than, bờ biển và tuyến màu đồng, chữ trắng ngà) khi cấu hình trong `pack.json` mà không đổi một điểm ảnh nào của kiểu `"paper"` mặc định.

## 2. Context

- **Files liên quan:**
  - `tools/vidkit/vidkit/core/models/types.py`: định nghĩa `Theme` dataclass và kiểm tra hợp lệ trong `__post_init__`.
  - `tools/vidkit/vidkit/fx/contracts/card_style.py`: mẫu hợp đồng chiến lược (`CardStyle`) đã dùng ở EPIC-016G để tham khảo cách tách chiến lược màu.
  - `tools/vidkit/vidkit/fx/impl/map_plate.py`: lớp `MapPlate` vẽ tấm bản đồ (`_paint_layer`, `_draw_land`, `_draw_borders`, `_draw_graticules`, `_draw_scale_bar`, `_draw_route_and_places`, `_draw_labels`).
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: `JourneyFactory` và `standard_layer_registry(theme, map_source)`.
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json`: gói cấu hình ngách AMN-13.
- **Code hiện tại cần biết:**
  ```python
  # tools/vidkit/vidkit/core/models/types.py
  @dataclass(frozen=True)
  class Theme:
      ...
      card_style: str = "panel"
      ...
      def __post_init__(self) -> None:
          if self.card_style not in ("panel", "label"):
              raise VidkitError(f"unknown card_style {self.card_style!r}", fix="use 'panel' or 'label'")
  ```
  ```python
  # tools/vidkit/vidkit/project/impl/layer_factories.py
  class JourneyFactory(LayerFactory):
      def __init__(self, map_source: MapSource | None = None) -> None:
          self._map_source = map_source
  ...
  def standard_layer_registry(theme: Theme | None = None, map_source: MapSource | None = None) -> Registry:
      ...
      registry.register("FX-08", lambda: JourneyFactory(map_source))
  ```
- **Quy ước của project:**
  - Không rẽ nhánh theo chuỗi `ctx.theme.map_style` bên trong `vidkit/fx/`; chiến lược `MapStyle` được chọn một lần tại `standard_layer_registry` trong `vidkit/project/impl/layer_factories.py` và tiêm vào `JourneyFactory` -> `MapPlate(..., style=...)`.
  - Mỗi file không quá 400 dòng, mỗi hàm không quá 40 dòng.
  - Mọi class mới trong `vidkit/` phải được kiểm tra hợp đồng hoặc khai báo trong `tests/module/architecture/test_classes.py` nếu là value object.

## 3. Scope
- **Tạo mới:**
  - `tools/vidkit/vidkit/fx/contracts/map_style.py`: hợp đồng `MapStyle(ABC)`.
  - `tools/vidkit/vidkit/fx/impl/map_styles.py`: hai lớp `PaperMapStyle` và `DarkMapStyle`.
  - `tools/vidkit/tests/unit/fx/test_map_style.py`: unit test cho `Theme.map_style`, `PaperMapStyle`, `DarkMapStyle`, và `MapPlate` ở cả hai kiểu.
- **Được sửa:**
  - `tools/vidkit/vidkit/core/models/types.py`: thêm trường `map_style: str = "paper"` vào `Theme` và kiểm tra `self.map_style not in ("paper", "dark")` trong `__post_init__`.
  - `tools/vidkit/vidkit/fx/__init__.py`: export `MapStyle`, `PaperMapStyle`, `DarkMapStyle`.
  - `tools/vidkit/vidkit/fx/impl/map_plate.py`: nhận `style: MapStyle | None = None` (mặc định `PaperMapStyle()`), thay các truy cập màu trực tiếp (`ctx.theme.paper`, `ctx.theme.ink`, `ctx.theme.rule`, `ctx.theme.accent`, `ctx.theme.accent_deep`) bằng lời gọi qua `self._style`, và đưa `type(self._style)` vào khóa `cached_layer`.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: `JourneyFactory.__init__(self, map_source: MapSource | None = None, style: MapStyle | None = None)` truyền `style=self._style` vào `MapPlate`; `standard_layer_registry` chọn `DarkMapStyle()` khi `theme is not None and theme.map_style == "dark"`, ngược lại `PaperMapStyle()`.
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json`: thêm `"map_style": "dark"` vào mục `"theme"`.
- **KHÔNG được động vào:**
  - `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`
  - Các lớp hiệu ứng khác ngoài `MapPlate`.
  - Không đổi public API hiện có ngoài những gì ghi ở mục 4.

## 4. Interface / Contract

```python
# tools/vidkit/vidkit/fx/contracts/map_style.py
from abc import ABC, abstractmethod
from vidkit.core import Colour, Theme

class MapStyle(ABC):
    """Colour palette strategy for MapPlate (FX-08)."""

    @abstractmethod
    def plate_fill(self, theme: Theme) -> Colour:
        """Outer plate background fill colour."""

    @abstractmethod
    def sea_fill(self, theme: Theme) -> Colour:
        """Map window (sea/water) fill colour."""

    @abstractmethod
    def land_fill(self, theme: Theme) -> Colour:
        """Land polygon fill colour."""

    @abstractmethod
    def coastline(self, theme: Theme) -> Colour:
        """Land polygon outline and graticule colour."""

    @abstractmethod
    def ink(self, theme: Theme) -> Colour:
        """Primary text, neatline, borders and scale bar primary colour."""

    @abstractmethod
    def route(self, theme: Theme) -> Colour:
        """Dashed route line colour."""

    @abstractmethod
    def eyebrow(self, theme: Theme) -> Colour:
        """Figure eyebrow ('FIG. 1') text colour."""
```

- **Quy tắc màu của `PaperMapStyle` (giữ khớp 100% điểm ảnh hiện tại):**
  - `plate_fill(theme)` -> `theme.paper`
  - `sea_fill(theme)` -> `theme.paper`
  - `land_fill(theme)` -> `(round(theme.paper[0] * 0.94), round(theme.paper[1] * 0.94), round(theme.paper[2] * 0.94))`
  - `coastline(theme)` -> `theme.rule`
  - `ink(theme)` -> `theme.ink`
  - `route(theme)` -> `theme.ink`
  - `eyebrow(theme)` -> `theme.accent_deep`
- **Quy tắc màu của `DarkMapStyle` (Battlefield Bronze cho phim tài liệu chiến tranh):**
  - `plate_fill(theme)` -> `(22, 25, 30)` (nền tấm than đậm)
  - `sea_fill(theme)` -> `theme.background` (biển đen than `(15, 18, 22)`)
  - `land_fill(theme)` -> `(36, 40, 46)` (đất liền xám đá tối)
  - `coastline(theme)` -> `theme.accent` (bờ biển và vạch chia màu đồng)
  - `ink(theme)` -> `theme.text` (chữ, khung viền và tên địa danh màu trắng ngà)
  - `route(theme)` -> `theme.accent` (tuyến hành quân nét đứt màu đồng sáng)
  - `eyebrow(theme)` -> `theme.accent` (nhãn `FIG. 1` màu đồng sáng)

| Input | Expected output |
|-------|-----------------|
| `Theme(map_style="paper")` | Hợp lệ; `standard_layer_registry` gắn `PaperMapStyle` cho `FX-08`; khung hình `MapPlate` khớp 100% byte với trước khi sửa |
| `Theme(map_style="dark")` | Hợp lệ; `standard_layer_registry` gắn `DarkMapStyle` cho `FX-08`; nền biển là `theme.background`, chữ là `theme.text`, tuyến và bờ biển là `theme.accent` |
| `Theme(map_style="neon")` | Ném `VidkitError("unknown map_style 'neon'", fix="use 'paper' or 'dark'")` |

## 5. Steps
1. Thêm `map_style: str = "paper"` vào `Theme` trong `tools/vidkit/vidkit/core/models/types.py` và kiểm tra hợp lệ `("paper", "dark")` trong `Theme.__post_init__`.
2. Tạo `tools/vidkit/vidkit/fx/contracts/map_style.py` và `tools/vidkit/vidkit/fx/impl/map_styles.py` (`PaperMapStyle`, `DarkMapStyle`), rồi export trong `tools/vidkit/vidkit/fx/__init__.py`.
3. Cập nhật `MapPlate` trong `tools/vidkit/vidkit/fx/impl/map_plate.py` nhận `style: MapStyle | None = None` (mặc định `PaperMapStyle()`), dùng các phương thức của `self._style` để lấy màu vẽ tấm, biển, đất, bờ biển, lưới tọa độ, thước tỉ lệ, tuyến đường và chữ tiêu đề.
4. Cập nhật `JourneyFactory` và `standard_layer_registry` trong `tools/vidkit/vidkit/project/impl/layer_factories.py` để tiêm `DarkMapStyle()` hoặc `PaperMapStyle()` theo `theme.map_style`.
5. Thêm `"map_style": "dark"` vào mục `"theme"` của `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json`.
6. Viết test trong `tools/vidkit/tests/unit/fx/test_map_style.py` cho: (a) `Theme(map_style=...)` hợp lệ và báo lỗi `VidkitError` khi sai; (b) `MapPlate` với `PaperMapStyle` cho ra đúng từng byte (`tobytes()`) như mặc định cũ; (c) `MapPlate` với `DarkMapStyle` có nền biển tối hơn nền giấy (`sea_fill` luma < 40) và chữ sáng; (d) `standard_layer_registry(Theme(map_style="dark"))` tạo `MapPlate` dùng `DarkMapStyle`.

## 6. Constraints
- Ngôn ngữ / phiên bản: Python >= 3.12.
- Thư viện được dùng: stdlib + `Pillow`. **Không thêm dependency mới.**
- Style: giữ mỗi file <= 400 dòng, mỗi hàm <= 40 dòng, đầy đủ docstring có doctest cho class mới.
- Quyết định đã chốt (không thay đổi): không rẽ nhánh chuỗi `map_style` trong `MapPlate`; phải tiêm `MapStyle` từ `standard_layer_registry`.

## 7. Pitfalls / Edge cases
- **Thanh thước tỉ lệ (`_draw_scale_bar`):** ở dòng 243 của `map_plate.py`, hai ô chẵn/lẻ đang dùng `ctx.theme.ink` và `ctx.theme.paper`; phải đổi sang `self._style.ink(ctx.theme)` và `self._style.sea_fill(ctx.theme)` với viền `self._style.ink(ctx.theme)`.
- **Khóa bộ đệm `cached_layer`:** trong `MapPlate.draw`, `deps` truyền vào `cached_layer` phải gồm `(ctx.theme, ctx.fonts, ctx.text, self._map_source, type(self._style))` để không trả nhầm ảnh khi đổi kiểu bản đồ.
- **Kiểm tra kiến trúc `test_classes.py`:** mọi lớp hợp đồng (`MapStyle`) có `@abstractmethod` sẽ tự động được `test_classes.py` công nhận là abstract contract; các lớp cài đặt (`PaperMapStyle`, `DarkMapStyle`) kế thừa `MapStyle` cũng tự động hợp lệ.

## 8. Acceptance criteria
- [ ] `Theme(map_style="dark")` hợp lệ, giá trị lạ ném `VidkitError` có `fix`.
- [ ] `MapPlate` dùng `PaperMapStyle` mặc định giữ 0 điểm ảnh khác biệt so với trước.
- [ ] `MapPlate` dùng `DarkMapStyle` vẽ nền tấm và nền biển tối, đất xám than, bờ biển/tuyến màu `accent`, chữ màu `text`.
- [ ] Không có phép so chuỗi `map_style` nào trong `tools/vidkit/vidkit/fx/`.
- [ ] `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json` có `"map_style": "dark"` và đọc được qua `JsonNichePackLoader`.
- [ ] Test mới pass.
- [ ] Test cũ không vỡ.
- [ ] Không có file nào ngoài Scope bị thay đổi.

## 9. Verify
```bash
cd tools/vidkit && python -m unittest tests.unit.fx.test_map_style tests.module.architecture.test_classes tests.module.fx.test_layer_contract   # expected: OK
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
