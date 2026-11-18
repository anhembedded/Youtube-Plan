# Design Review Document: EPIC-016E — ImagePatch Type & Contract Decoupling

**Epic:** [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md)  
**Task:** [EPIC-016E](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016E_image-patch-type.md)  
**Author:** Vidkit Maintenance Agent  
**Date:** 2026-11-18  
**Status:** Under Independent Review (D-070)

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
        target_size = size or self.full_size or (self.position[0] + self.width, self.position[1] + self.height)
        out = Image.new("RGBA", target_size, (0, 0, 0, 0))
        if not self.empty:
            if self.opaque:
                out.paste(self.image, self.position)
            else:
                out.alpha_composite(self.image, self.position)
        return out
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
    def sample(self, picture: Picture, crop: Crop, frame_size: tuple[int, int]) -> Frame | ImagePatch:
        """An opaque RGBA frame or opaque ImagePatch positioned at (0, 0) of frame_size."""
```

### 2.4 Canvas Implementation (`core/impl/pillow_canvas.py`)
Handling `ImagePatch` in `PillowCanvas.composite`:
1. **Empty patch:** if `patch.empty`: return immediately.
2. **Opaque fast-path:** if `patch.opaque` and `opacity >= 1.0`:
   Clip `patch.image` to canvas intersection; call `self._image.paste(sub, (cx, cy))`.
3. **Translucent patch:**
   - Clip patch bounding box to canvas bounds `Rect(0, 0, w, h)`. If intersection is empty, return.
   - If clipped, crop `patch.image` to visible sub-region and compute canvas destination coordinate `(dest_x, dest_y)`.
   - Scale alpha by `opacity` if `opacity < 1.0`.
   - `self._image.alpha_composite(sub, (dest_x, dest_y))`.
4. **Whole-frame `Image.Image`:** keeps existing full-frame alpha composite logic for backward compatibility.

### 2.5 Text Renderer Implementation (`core/impl/pillow_text.py`)
1. Calculate line metrics and text block width/height.
2. If `style.shadow`: compute shadow blur margin `reach = math.ceil(s.radius * BLUR_REACH)` and shadow offsets `(s.x, s.y)`.
3. Calculate canvas-space ink envelope `(box_x0, box_y0, box_x1, box_y1)` covering glyphs and shadow.
4. Allocate a minimal canvas of size `(box_w, box_h)` where `box_w = box_x1 - box_x0`, `box_h = box_y1 - box_y0`.
5. Draw text and shadow relative to local origin `(-box_x0, -box_y0)`.
6. Compute precise `ink_bounds = Rect(...)` in canvas coordinates.
7. Return `ImagePatch(image=patch_img, position=(box_x0, box_y0), opaque=False, ink_bounds=ink_bounds, full_size=size)`.

### 2.6 Effects Refactoring (`fx/impl/` and `scene/impl/`)
- `ink_cache.py`: `cached_layer` stores and returns `ImagePatch`.
- `mini_map.py`: uses `ImagePatch` directly instead of reading `_patch`.
- `detail_grid.py`, `panel_card_painter.py`, `scale_bracket.py`, `source_line_layer.py`, `split_compare.py`, `subtitle_layer.py`, `text_layer.py`, `timeline.py`:
  Draw methods pass `ImagePatch` returned by `TextRenderer` directly to `canvas.composite(patch)`.

---

## 3. Invariants & Acceptance Verification Plan

1. **Architecture Enforcement (CR-5, AC2):**
   - New architecture test `test_no_private_image_attributes` in `tools/vidkit/tests/module/architecture/test_classes.py` (or `test_dependencies.py`).
   - Scans AST of all Python files in `tools/vidkit/vidkit/` for assignments or attribute lookups of `_patch`, `_opaque`, `_ink_bounds`, `_shm_array`. Asserts count == 0.
2. **Contract Testing (AC4):**
   - Expand `tools/vidkit/tests/contracts.py:TestCanvasContract` to verify:
     - Compositing `ImagePatch` with `opacity < 1.0`.
     - Compositing `ImagePatch` extending outside canvas bounds (negative coordinates and coordinates past right/bottom edges).
     - Compositing opaque `ImagePatch` (verifying fast blit without alpha bleed).
3. **Memory Invariance (CR-4, AC3):**
   - Measure byte size of text layers before and after in unit tests.
   - For a 1-line subtitle (e.g. 50 characters, 36pt), memory allocated per layer drops from ~8.3 MB to < 100 KB (> 98% reduction).
4. **Visual Invariance (CR-1, AC5):**
   - 0 pixels changed on golden images (`test_golden_images.py`).
   - Frame-by-frame exact match on `VP-001_en` sample frames.
5. **Vocabulary Registration (AC1):**
   - Register `ImagePatch / Mảnh ảnh` in `Docs/VOCABULARY/README.md` §4.

---

## 4. Auditor Checklist

- [ ] Does `ImagePatch` solve all 4 occurrences of monkey-patching (`_patch`, `_opaque`, `_ink_bounds`, `_shm_array`)?
- [ ] Is `ImagePatch` an immutable value object deriving no state from globals?
- [ ] Are `Canvas`, `TextRenderer`, and `ImageSampler` contracts cleanly updated without breaking Liskov substitution?
- [ ] Are edge cases (patches partially or completely outside canvas) properly designed?
- [ ] Does the plan guarantee zero visual change (CR-1)?
