# Design Review Document: EPIC-016E — ImagePatch Type & Contract Decoupling

**Epic:** [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md)  
**Task:** [EPIC-016E](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016E_image-patch-type.md)  
**Author:** Vidkit Maintenance Agent  
**Date:** 2026-11-18  
**Status:** Under Independent Review — Iteration 2 (D-070)

---

## 1. Problem Statement & Motivation (PRB-4)

### 1.1 Root Problem
In EPIC-014, performance optimizations introduced monkey-patched private attributes directly onto Pillow `Image.Image` instances:
- `image._patch = (image.crop(box), box[:2])` in `ink_cache.py:29`, `mini_map.py:163,173`
- `image._opaque = True` in `cv_lanczos_sampler.py:88`, `padded_lanczos_sampler.py:76`
- `image._ink_bounds = Rect(...)` in `pillow_text.py:110-119`
- `img._shm_array = np.ndarray(...)` in `parallel_scene_renderer.py:35`, `cv_lanczos_sampler.py:53`

### 1.2 Consequences
1. **Implicit Contracts & Violation of Liskov Substitution Principle:** Neither `Canvas`, `TextRenderer`, nor `ImageSampler` declare these attributes in their contracts (`core/contracts/`). An alternative `Canvas` implementation cannot function correctly without reverse-engineering these undocumented attributes.
2. **Silent Loss of Metadata:** Any call to `image.copy()`, `image.convert()`, or third-party image manipulation drops attributes silently, causing `PillowCanvas` to silently fall back from fast blit/crop compositing to full-frame alpha blending.
3. **Severe Memory Inefficiency in Text Rendering:** `TextRenderer.render` and `render_lines` allocate two full-frame transparent RGBA images (e.g. 1080 × 1920 × 4 bytes = 8.3 MB per image, total 16.6 MB) just to render a short 1-line subtitle or caption.

---

## 2. Architecture & Design Specification

### 2.1 The `ImagePatch` Value Object (`vidkit.core.models.patch`)
An immutable, frozen dataclass representing a bounded pixel region positioned on a canvas:

```python
@dataclass(frozen=True)
class ImagePatch:
    """An immutable image patch positioned at integer coordinates on a canvas (VK-05)."""
    image: Image.Image
    position: tuple[int, int]
    opaque: bool = False
    ink_bounds: Rect | None = None
    full_size: tuple[int, int] | None = None

    def __post_init__(self) -> None:
        if not (isinstance(self.position, tuple) and len(self.position) == 2 and all(isinstance(v, int) for v in self.position)):
            raise ValueError(f"ImagePatch position must be a tuple of 2 ints, got {self.position!r}")

    @property
    def width(self) -> int:
        return self.image.width

    @property
    def height(self) -> int:
        return self.image.height

    @property
    def size(self) -> tuple[int, int]:
        return self.image.size

    @property
    def empty(self) -> bool:
        return self.width == 0 or self.height == 0

    def to_image(self, size: tuple[int, int] | None = None) -> Image.Image:
        """Reconstructs a full-frame RGBA Image for legacy consumers."""
        pos_x, pos_y = self.position
        if size is not None:
            tw, th = size
        elif self.full_size is not None:
            tw, th = self.full_size
        else:
            tw = max(1, pos_x + self.width if pos_x >= 0 else self.width)
            th = max(1, pos_y + self.height if pos_y >= 0 else self.height)
        out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        if not self.empty:
            dest_x, dest_y = max(0, pos_x), max(0, pos_y)
            src_x = max(0, -pos_x)
            src_y = max(0, -pos_y)
            sub_w = min(self.width - src_x, tw - dest_x)
            sub_h = min(self.height - src_y, th - dest_y)
            if sub_w > 0 and sub_h > 0:
                sub = self.image if (src_x == 0 and src_y == 0 and sub_w == self.width and sub_h == self.height) else self.image.crop((src_x, src_y, src_x + sub_w, src_y + sub_h))
                if self.opaque or sub.mode == "RGB":
                    out.paste(sub, (dest_x, dest_y))
                else:
                    out.alpha_composite(sub if sub.mode == "RGBA" else sub.convert("RGBA"), (dest_x, dest_y))
        return out

    def composite_onto(self, target: Image.Image, opacity: float = 1.0) -> None:
        """Composite this patch directly onto another Pillow Image (e.g. intermediate fx layers)."""
        if self.empty or opacity <= 0.0:
            return
        tw, th = target.size
        pos_x, pos_y = self.position
        dest_x, dest_y = max(0, pos_x), max(0, pos_y)
        src_x = max(0, -pos_x)
        src_y = max(0, -pos_y)
        sub_w = min(self.width - src_x, tw - dest_x)
        sub_h = min(self.height - src_y, th - dest_y)
        if sub_w <= 0 or sub_h <= 0:
            return
        sub = self.image if (src_x == 0 and src_y == 0 and sub_w == self.width and sub_h == self.height) else self.image.crop((src_x, src_y, src_x + sub_w, src_y + sub_h))
        if self.opaque and opacity >= 1.0:
            target.paste(sub, (dest_x, dest_y))
            return
        if sub.mode != "RGBA":
            sub = sub.convert("RGBA")
        if opacity < 1.0:
            sub = sub.copy()
            sub.putalpha(sub.getchannel("A").point(lambda v: round(v * max(0.0, opacity))))
        target.alpha_composite(sub, (dest_x, dest_y))
```

Backward-compatibility delegates on `ImagePatch`:
- `getbbox(self)`: computes canvas-space bounding box `(x0 + b0, y0 + b1, x0 + b2, y0 + b3)`.
- `getpixel(self, xy)`: inspects canvas-space coordinate `xy`.
- `tobytes(self)`: delegates to `to_image().tobytes()`.

### 2.2 Shared Memory / Array in `Picture` (`vidkit.core.models.types`)
To eliminate `_shm_array` monkey-patching:
Add field `array: object | None = None` to `Picture`:
```python
@dataclass(frozen=True)
class Picture:
    image: Image.Image
    backdrop: Colour
    array: object | None = None
```
In `parallel_scene_renderer.py`, instead of `img._shm_array = np.ndarray(...)`, the renderer replaces the `Picture` instance via `dataclasses.replace(pic, array=np.ndarray(...))`.
In `cv_lanczos_sampler.py`, `_array_of` checks `picture.array` directly.

### 2.3 Updated Contracts

#### `Canvas` (`core/contracts/canvas.py`)
```python
class Canvas(ABC):
    @abstractmethod
    def composite(self, layer: Image.Image | ImagePatch, opacity: float = 1.0) -> None:
        """Alpha-composite a same-size RGBA layer or positioned ImagePatch on top, scaling its alpha by opacity."""

    @abstractmethod
    def paste(self, image: Image.Image | ImagePatch, origin: tuple[int, int] | None = None) -> None:
        """Replace the region at origin with an opaque image or opaque patch; what falls outside is cut off."""
```

#### `TextRenderer` (`core/contracts/text.py`)
```python
class TextRenderer(ABC):
    @abstractmethod
    def render(self, size: tuple[int, int], text: str, font: Font, centre: tuple[float, float], style: TextStyle) -> ImagePatch:
        """An ImagePatch containing only the text bounding box and shadow margin, positioned at its canvas coordinates."""

    @abstractmethod
    def render_lines(self, size: tuple[int, int], lines: Sequence[str], font: Font, centre: tuple[float, float], style: TextStyle,
                     line_height: float = 1.15) -> ImagePatch:
        """An ImagePatch containing the multi-line block and shared shadow, positioned at its canvas coordinates."""

    @abstractmethod
    def ink_bounds(self, layer: Image.Image | ImagePatch) -> Rect | None:
        """The bounding box of the pixels with alpha above 32, or None."""
```

#### `ImageSampler` (`core/contracts/image_sampler.py`)
```python
class ImageSampler(ABC):
    @abstractmethod
    def sample(self, picture: Picture, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        """An opaque ImagePatch of frame_size positioned at (0, 0) with opaque=True."""
```

### 2.4 Canvas Implementation (`core/impl/pillow_canvas.py`)

#### Handling in `PillowCanvas.composite`:
1. If `isinstance(layer, ImagePatch)`:
   - If `layer.empty` or `opacity <= 0.0`: return.
   - Use `layer.composite_onto(self._image, opacity)`.
   - Return immediately.
2. If `isinstance(layer, Image.Image)`:
   - Check `layer.size == self._image.size`.
   - If `opacity <= 0.0`: return.
   - If `opacity < 1.0`:
     - Crop bounding box `b = layer.getbbox()`.
     - Scale alpha and composite onto `self._image` at `b[:2]`.
   - Else: `self._image.alpha_composite(layer)`.

#### Handling in `PillowCanvas.paste`:
1. If `isinstance(image, ImagePatch)`:
   - Target position: `origin if origin is not None else image.position`.
   - If `image.opaque`: directly blit `self._image.paste(image.image, target_pos)`.
   - Else: verify opacity or raise `ValueError("paste needs an opaque image or opaque patch")`.
2. If `isinstance(image, Image.Image)`:
   - If `origin is None`: raise ValueError.
   - If `image.mode == "RGB"`: directly `self._image.paste(image, origin)`.
   - If `image.mode == "RGBA"`: check `rgba.getchannel("A").getextrema()[0] == 255`, then `self._image.paste(rgba, origin)`.

### 2.5 Text Renderer Implementation (`core/impl/pillow_text.py`)
1. Measure line dimensions and total height using font metrics.
2. If `style.shadow`: compute shadow blur margin `reach = math.ceil(s.radius * BLUR_REACH) + 2` and shadow offsets `(s.x, s.y)`.
3. Compute canvas-space bounding box `(raw_x0, raw_y0, raw_x1, raw_y1)`.
4. Integer bounds: `pos_x = math.floor(raw_x0)`, `pos_y = math.floor(raw_y0)`, `w = math.ceil(raw_x1) - pos_x`, `h = math.ceil(raw_y1) - pos_y`.
5. Allocate a minimal canvas of size `(w, h)` (typically 200–800 px wide, 40–120 px tall, ~50 KB memory).
6. Draw text and shadow relative to local origin `(centre[0] - pos_x, centre[1] - pos_y)`, keeping exact subpixel floating-point offsets for FreeType rasterization.
7. Compute precise `ink_bounds = Rect(...)` in canvas coordinates from the glyph bounds.
8. Return `ImagePatch(image=patch_img, position=(pos_x, pos_y), opaque=False, ink_bounds=ink_bounds, full_size=size)`.

### 2.6 Effects Refactoring (`fx/impl/` and `scene/impl/`)
- `ink_cache.py`: `cached_layer` stores and returns `ImagePatch`.
- `mini_map.py`: uses `ImagePatch` directly instead of reading `_patch`.
- Direct canvas compositors (`panel_card_painter.py`, `scale_bracket.py`, `source_line_layer.py`, `subtitle_layer.py`, `text_layer.py`):
  Pass `ImagePatch` returned by `TextRenderer` directly to `canvas.composite(patch)`.
- Intermediate image compositors (`split_compare.py:120`, `timeline.py:91`, `detail_grid.py:97`):
  Replace `layer.alpha_composite(ctx.text.render(...))` with:
  `patch = ctx.text.render(...)`  
  `patch.composite_onto(layer)`

---

## 3. Invariants & Acceptance Verification Plan

1. **Architecture Enforcement (CR-5, AC2):**
   - Register `"core.ImagePatch": "immutable value (EPIC-016E, PRB-4)"` in `DATA_ALLOWLIST` in `tools/vidkit/tests/module/architecture/test_classes.py` (VK-49).
   - Add new architecture test `test_no_private_image_attributes` in `tools/vidkit/tests/module/architecture/test_classes.py`:
     Scans AST of all Python files in `tools/vidkit/vidkit/` for assignments or attribute lookups of `_patch`, `_opaque`, `_ink_bounds`, `_shm_array`. Asserts count == 0.
2. **Contract Testing (AC4):**
   - Add `TestCanvasContract` to `tools/vidkit/tests/unit/core/test_port_contracts.py` verifying:
     - Compositing `ImagePatch` with `opacity < 1.0`.
     - Compositing `ImagePatch` extending outside canvas bounds (negative coordinates and coordinates past right/bottom edges).
     - Pasting opaque `ImagePatch` via `canvas.paste(patch)` (verifying fast blit without alpha scan).
3. **Memory Invariance (CR-4, AC3):**
   - Measure byte size of text layers before and after in unit tests.
   - For a 1-line subtitle (e.g. 50 characters, 36pt), memory allocated per layer drops from ~8.3 MB to < 100 KB (> 98% reduction).
4. **Visual Invariance (CR-1, AC5):**
   - 0 pixels changed on golden images (`test_golden_images.py`).
   - Frame-by-frame exact match on `VP-001_en` sample frames.
5. **Vocabulary Registration (AC1):**
   - Register `ImagePatch / Mảnh ảnh` in `Docs/VOCABULARY/README.md` §4.
