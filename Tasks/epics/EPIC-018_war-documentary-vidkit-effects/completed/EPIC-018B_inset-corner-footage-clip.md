# EPIC-018B: Hỗ trợ hiển thị lớp clip thu nhỏ ở góc khung (PiP / Inset) cho FootageLayer FX-17

> **Executor rules (đọc trước khi làm):**
> - Chỉ làm đúng những gì ghi trong file này. Không refactor, không "tiện tay" sửa thêm.
> - Chỉ sửa/tạo các file liệt kê trong mục Scope.
> - Gặp gì không rõ hoặc mâu thuẫn → DỪNG và báo cáo theo mục "If stuck". Không đoán.

---

## 0. Meta
- **Depends on:** none
- **Blocks:** EPIC-018E
- **Estimated size:** M: 70–120 dòng

## 1. Goal
Mở rộng `FootageLayer` (`FX-17`), `FootageLayerSpec`, `SceneFileReader` và `FootageFactory` để hỗ trợ vẽ clip thu nhỏ ở một vùng chữ nhật trong khung (`rect: tuple[float, float, float, float] | None = None`, tỉ lệ `0.0..1.0` của khung hình) kèm viền mảnh, phục vụ cảnh tàu chạy có màn hình radar hiện nhỏ ở góc khung (S07, S23 của `gulf-of-tonkin-1964`).

## 2. Context

- **Files liên quan:**
  - `tools/vidkit/vidkit/fx/impl/footage_layer.py`: lớp `FootageLayer` (`FX-17`) hiện vẽ toàn khung (`canvas.size`).
  - `tools/vidkit/vidkit/project/models/scene_model.py`: `FootageLayerSpec` (dòng 240–256, đã có trường `box: tuple[float, float, float, float] | None = None`).
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: `FX_FIELDS` dòng 53 và `_build_footage_spec` dòng 201–211.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: `FootageFactory.make` dòng 221–250.
- **Code hiện tại cần biết:**
  ```python
  # tools/vidkit/vidkit/fx/impl/footage_layer.py
  class FootageLayer(Overlay):
      fx_id, title = "FX-17", "Footage clip"
      kind, text = LayerKind.IMAGE, ""

      def __init__(self, clip: FootageClip, sampler: ImageSampler, source: str, span: Span | tuple[float, float], speed: float = 1.0, fit: str = "cover",
                   focus: tuple[float, float] = (0.5, 0.5), push: float = 0.0, grain: float = 0.0, vignette: float = 0.0, fade: tuple[float, float] = (0.0, 0.0), seed: int = 0) -> None:
          ...
      def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
          n = self.index(t)
          frame = self._clip.frame(n)
          picture = Picture(frame.convert("RGBA"), (0, 0, 0))
          shown = self._shade(self._sampler.sample(picture, self._crop(canvas.size, frame.size, t), canvas.size).convert("RGB"), n)
          a = self.amount(t)
          if a >= 1.0:
              canvas.paste(shown, (0, 0))
          else:
              canvas.composite(shown.convert("RGBA"), a)
  ```
  ```python
  # tools/vidkit/vidkit/project/impl/layer_factories.py
  class FootageFactory(LayerFactory):
      def make(self, spec: FootageLayerSpec | dict, scope: SceneScope) -> Layer:
          ...
          return FootageLayer(clip, scope.sampler, scope.source, span, speed=speed, fade=spec.fade, seed=spec.seed, **extra)
  ```
- **Quy ước của project:**
  - Khi `rect` (hoặc `box` trong `scenes.json`) là `None`, `FootageLayer` giữ nguyên 100% hành vi toàn khung hiện tại (`kind = LayerKind.IMAGE`, `canvas.paste` khi `a >= 1.0`).
  - Khi `rect` được truyền vào: 4 số `(x0, y0, x1, y1)` là tỉ lệ của khung hình (`0.0 <= x0 < x1 <= 1.0` và `0.0 <= y0 < y1 <= 1.0`), `FootageLayer` vẽ clip vừa khít kích thước hộp `(rw, rh)` tại tọa độ `(px0, py0)`, vẽ khung viền mảnh màu `ctx.theme.accent` (khi `border=True`), và ghép lên `canvas` qua `ImagePatch`. Khi ở chế độ inset (`rect is not None`), `kind` là `LayerKind.OVERLAY` nếu `source == ""` hoặc `LayerKind.IMAGE` nếu có `source` (giữ `LayerKind.IMAGE` khi có `source` để lint nguồn ảnh hợp lệ).

## 3. Scope
- **Tạo mới:**
  - `tools/vidkit/tests/unit/fx/test_footage_inset.py`: unit test cho `FootageLayer(..., rect=...)` và `FootageFactory` với `rect` / `box`.
- **Được sửa:**
  - `tools/vidkit/vidkit/fx/impl/footage_layer.py`: thêm tham số `rect: tuple[float, float, float, float] | None = None, border: bool = True` vào `FootageLayer.__init__`, kiểm tra hợp lệ `rect`, thêm `bounds(self, t, ctx, size) -> Rect | None`, và vẽ inset trong `draw()`.
  - `tools/vidkit/vidkit/project/models/scene_model.py`: thêm `rect: tuple[float, float, float, float] | None = None` và `border: bool = True` vào `FootageLayerSpec`.
  - `tools/vidkit/vidkit/project/impl/scene_file_reader.py`: thêm `"rect"`, `"border"`, `"from"`, `"push"`, `"grain"`, `"vignette"`, `"fit"` vào `FX_FIELDS` của `"FX-17"`, và đọc `rect` (hoặc `box` nếu `rect` không khai) cùng `border` trong `_build_footage_spec`.
  - `tools/vidkit/vidkit/project/impl/layer_factories.py`: truyền `rect` (ưu tiên `spec.rect`, fallback sang `spec.box` nếu tất cả giá trị `<= 1.0`) và `border=spec.border` trong `FootageFactory.make`.
- **KHÔNG được động vào:**
  - `tools/vidkit/vidkit/core/`
  - Các lớp hiệu ứng khác ngoài `FootageLayer`.
  - Không đổi public API hiện có ngoài những gì ghi ở mục 4.

## 4. Interface / Contract

```python
# tools/vidkit/vidkit/fx/impl/footage_layer.py
class FootageLayer(Overlay):
    def __init__(
        self,
        clip: FootageClip,
        sampler: ImageSampler,
        source: str,
        span: Span | tuple[float, float],
        speed: float = 1.0,
        fit: str = "cover",
        focus: tuple[float, float] = (0.5, 0.5),
        push: float = 0.0,
        grain: float = 0.0,
        vignette: float = 0.0,
        fade: tuple[float, float] = (0.0, 0.0),
        seed: int = 0,
        rect: tuple[float, float, float, float] | None = None,
        border: bool = True,
    ) -> None: ...

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None: ...
```

| Input | Expected output |
|-------|-----------------|
| `FootageLayer(clip, sampler, "NARA", (0, 2), rect=None)` | Vẽ toàn khung như cũ, 0 điểm ảnh khác biệt; `bounds(...)` trả về `Rect(0, 0, w, h)` khi `amount(t) > 0` |
| `FootageLayer(clip, sampler, "NARA", (0, 2), rect=(0.65, 0.08, 0.94, 0.36))` | Vẽ clip thu nhỏ trong hộp `(round(0.65*w), round(0.08*h), round(0.94*w), round(0.36*h))`, có viền `ctx.theme.accent`, phần ngoài hộp giữ nguyên ảnh nền bên dưới |
| `FootageLayer(..., rect=(0.8, 0.2, 0.5, 0.4))` hoặc giá trị ngoài `0.0..1.0` | Ném `VidkitError` nêu `"FX-17"` và `fix="write rect as [x0, y0, x1, y1] between 0 and 1 with x1 > x0 and y1 > y0"` |

## 5. Steps
1. Cập nhật `FootageLayer.__init__` trong `tools/vidkit/vidkit/fx/impl/footage_layer.py`: nhận `rect: tuple[float, float, float, float] | None = None` và `border: bool = True`; kiểm tra `rect` phải gồm 4 số với `0.0 <= x0 < x1 <= 1.0` và `0.0 <= y0 < y1 <= 1.0` (nếu sai ném `VidkitError`).
2. Cài đặt `FootageLayer.bounds` và nhánh vẽ inset trong `FootageLayer.draw`: khi `self._rect is not None`, tính `px0, py0, px1, py1 = round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)`, `rw, rh = max(2, px1 - px0), max(2, py1 - py0)`, lấy mẫu clip về `(rw, rh)`, áp `_shade`, chuyển sang `RGBA`, vẽ viền chữ nhật `ImageDraw.Draw(rgba).rectangle((0, 0, rw - 1, rh - 1), outline=ctx.theme.accent + (255,), width=max(1, round(2 * w / ctx.theme.reference_width)))` khi `self._border` bật, rồi gọi `canvas.composite(ImagePatch(rgba, (px0, py0), False, None, canvas.size), a)`.
3. Cập nhật `FootageLayerSpec` trong `tools/vidkit/vidkit/project/models/scene_model.py`, `FX_FIELDS` + `_build_footage_spec` trong `tools/vidkit/vidkit/project/impl/scene_file_reader.py`, và `FootageFactory.make` trong `tools/vidkit/vidkit/project/impl/layer_factories.py`.
4. Viết unit test trong `tools/vidkit/tests/unit/fx/test_footage_inset.py` cho: (a) `rect=None` không đổi hành vi cũ; (b) `rect=(0.6, 0.1, 0.9, 0.4)` chỉ thay đổi pixel trong vùng `rect` và giữ nguyên nền ngoài `rect`; (c) `rect` sai biên ném `VidkitError`; (d) `FootageFactory` đọc được `rect` từ dict/spec.

## 6. Constraints
- Ngôn ngữ / phiên bản: Python >= 3.12.
- Thư viện được dùng: stdlib + `Pillow`. **Không thêm dependency mới.**
- Style: giữ mỗi file <= 400 dòng, mỗi hàm <= 40 dòng.
- Quyết định đã chốt (không thay đổi): tiếng của clip vẫn bị bỏ như `FX-17` gốc; khi `rect=None` phải giữ nguyên đường `canvas.paste(shown, (0, 0))` ở `a >= 1.0`.

## 7. Pitfalls / Edge cases
- **Bộ đệm `_vignette_cache` của `FootageLayer`:** `_vignette_cache` đã khóa theo `image.size`, nên khi `image.size` là `(rw, rh)` của inset nó tự động lưu đúng kích thước inset.
- **Làm tròn kích thước inset:** đảm bảo `rw = max(2, px1 - px0)` và `rh = max(2, py1 - py0)` để không gọi `sampler.sample` với kích thước 0.
- **Tránh cảnh báo khóa lạ trong `SceneFileReader`:** nhớ thêm `"rect"`, `"border"`, `"from"`, `"push"`, `"grain"`, `"vignette"`, `"fit"` vào tuple của `"FX-17"` trong `FX_FIELDS` tại `scene_file_reader.py`.

## 8. Acceptance criteria
- [ ] `FootageLayer` với `rect=(0.65, 0.08, 0.94, 0.36)` vẽ đúng clip trong hộp góc khung kèm viền mảnh, không đè phần khung ngoài hộp.
- [ ] `FootageLayer` với `rect=None` cho kết quả giống hệt trước từng byte.
- [ ] `rect` ngoài khoảng `0..1` hoặc `x1 <= x0` / `y1 <= y0` ném `VidkitError` có `fix`.
- [ ] `SceneFileReader` và `FootageFactory` đọc được `"rect"` và `"border"` từ `scenes.json` không sinh warning khóa lạ.
- [ ] Test mới pass.
- [ ] Test cũ không vỡ.
- [ ] Không có file nào ngoài Scope bị thay đổi.

## 9. Verify
```bash
cd tools/vidkit && python -m unittest tests.unit.fx.test_footage_inset tests.module.project.test_footage_clip tests.module.fx.test_footage_layer   # expected: OK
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
