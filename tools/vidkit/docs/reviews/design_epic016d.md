# Design Review — EPIC-016D: Scene File Model, Single-Pass Validation, and Builder Separation

**Date:** 2026-11-18  
**Author:** vidkit maintainer  
**Status:** In review (Iteration 2 — addressing independent QA architectural audit)  
**Task:** [EPIC-016D](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016D_scene-file-model-and-validation.md)  
**Directly addresses:** PRB-7, CR-1, CR-2, CR-5, VK-42, D-069, D-076  

---

## 1. Context and Problem Statement

### 1.1 Context
In `vidkit`, `scenes.json` is the primary authoring interface for video creators. Currently, it is parsed by `json.loads`, passed through `localize()`, and consumed directly as raw untyped dictionaries throughout `ProjectVideoBuilder` and 17 layer factories (`layer_factories.py`, `caption_factories.py`, `factory_helpers.py`).

### 1.2 Core Problems (PRB-7)
1. **Untyped Dictionaries & Scattered Defaults:** Over 110 calls to `spec.get(...)` and `need(spec, ...)` across `project/impl`. Default values (e.g., zoom speeds, font sizes, dim percentages, music offsets) are duplicated or scattered at the site of use rather than defined in an authoritative model.
2. **Silent Failure & Single-Error Stoppage:** A misspelled key (e.g. `"pictrue": "VA-01"`, `"camra": "main"`) is silently ignored by `spec.get()` and falls back to a default, or throws an unhelpful error on the first failure. The creator must re-run `video-build` multiple times to discover errors one by one.
3. **Broad Error Masking:** `scene_file_guard.py` catches `KeyError`, `ValueError`, `TypeError`, and `IndexError` indiscriminately, converting even internal programming bugs within layer/camera code into `"a value in the scene file is not usable"`.
4. **Monolithic Builder:** `ProjectVideoBuilder` (261 lines, 14 constructor dependencies) conflates visual scene graph construction (Pillow/cameras/layers/transitions) with audio cue scheduling (voice/music bed/scene music/SFX/loudness). Audio cue planning cannot be unit-tested without instantiating image sources and visual registries.

---

## 2. Evaluation Criteria & Objectives

| ID | Criterion | Target & Measurement |
| :--- | :--- | :--- |
| **CR-1** | Zero visual difference | 0 pixels changed on golden images and sampled video frames of `VP-001_en` |
| **CR-2** | Existing projects continue working | All existing projects in `Docs/Niches/**/produce/` compose without modification; cues and layers match 100% |
| **CR-5** | Explicit contracts & typed models | Raw `dict` accesses in layer factories reduced from 136 to 0; typed value objects represent all scene elements; single composition root |

---

## 3. Architecture & Detailed Design

### 3.1 Immutable Value Objects for Scene Model (`vidkit/project/models/scene_model.py`)

All scene elements are represented by frozen dataclasses with typed attributes. No raw dictionary access occurs in layer factories.

#### Camera & Timing Specifications
```python
@dataclass(frozen=True)
class CameraKeySpec:
    time: object  # float or {"say": ..., "plus": ...}
    x: float
    y: float
    w: float

@dataclass(frozen=True)
class CameraSpec:
    name: str
    picture: str
    keys: tuple[CameraKeySpec, ...]
    ease: str = "smooth"
    through: float = 0.0

@dataclass(frozen=True)
class TitleSpec:
    text: str
    at: object = 0.0
    until: object = None
    size: int = 64

@dataclass(frozen=True)
class SubtitleOverrideSpec:
    size: int | None = None
    bottom: float | None = None
    edge: float | None = None
    highlight: bool | None = None
```

#### Typed Effect Specifications (One Per Effect Family)
Each effect has a dedicated frozen dataclass that defines its schema, required fields, and single-source-of-truth defaults:

```python
@dataclass(frozen=True)
class BaseLayerSpec:
    fx: str
    source: str | None = None
    span: tuple[object, object] | None = None

@dataclass(frozen=True)
class PushLayerSpec(BaseLayerSpec):
    picture: str = ""
    dz: float = 0.03
    max_zoom: float | None = None
    backdrop: tuple[int, int, int] | None = None

@dataclass(frozen=True)
class PanLayerSpec(BaseLayerSpec):
    camera: str = ""
    picture: str = ""
    backdrop: tuple[int, int, int] | None = None

@dataclass(frozen=True)
class SpotlightLayerSpec(BaseLayerSpec):
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    dim: float = 0.6

@dataclass(frozen=True)
class BracketLayerSpec(BaseLayerSpec):
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    label: str = ""
    horizontal: bool = True

@dataclass(frozen=True)
class SplitLayerSpec(BaseLayerSpec):
    camera: str = ""
    pictures: tuple[str, str] = ("", "")
    split: float = 0.5
    backdrop: tuple[int, int, int] | None = None

@dataclass(frozen=True)
class LoupeLayerSpec(BaseLayerSpec):
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    zoom: float = 2.0
    edge_color: tuple[int, int, int] | None = None
    backdrop: tuple[int, int, int] | None = None

@dataclass(frozen=True)
class GridCellSpec:
    picture: str
    box: tuple[float, float, float, float]
    label: str = ""

@dataclass(frozen=True)
class GridLayerSpec(BaseLayerSpec):
    cells: tuple[GridCellSpec, ...] = ()

@dataclass(frozen=True)
class FootageLayerSpec(BaseLayerSpec):
    clip: str = ""
    mode: str = "fill"
    backdrop: tuple[int, int, int] | None = None

@dataclass(frozen=True)
class CardLineSpec:
    text: str
    style: str = "strong"

@dataclass(frozen=True)
class CardLayerSpec(BaseLayerSpec):
    lines: tuple[CardLineSpec | str, ...] = ()
    style: str = "card"
    position: str = "center"

@dataclass(frozen=True)
class TimelineEntrySpec:
    label: str
    active: bool = False

@dataclass(frozen=True)
class TimelineLayerSpec(BaseLayerSpec):
    entries: tuple[TimelineEntrySpec, ...] = ()
    current: int = 0

@dataclass(frozen=True)
class TrackPointSpec:
    x: float
    y: float
    time: object = 0.0

@dataclass(frozen=True)
class TrackLayerSpec(BaseLayerSpec):
    points: tuple[TrackPointSpec, ...] = ()
    camera: str = ""
    color: tuple[int, int, int] = (255, 255, 255)

@dataclass(frozen=True)
class MapDeclarationSpec:
    layers: tuple[str, ...] = ()
    names: tuple[str, ...] = ()

@dataclass(frozen=True)
class JourneyLayerSpec(BaseLayerSpec):
    map_declaration: MapDeclarationSpec | None = None
    route: tuple[tuple[float, float], ...] = ()
    camera: str = ""

# Caption & HUD Effects
@dataclass(frozen=True)
class DatelineLayerSpec(BaseLayerSpec):
    text: str = ""
    subtext: str = ""
    at: object = 0.0
    until: object = None

@dataclass(frozen=True)
class SourceTagLayerSpec(BaseLayerSpec):
    text: str = ""
    at: object = 0.0
    until: object = None

@dataclass(frozen=True)
class ObjectCaptionLayerSpec(BaseLayerSpec):
    name: str = ""
    subtext: str = ""
    details: tuple[str, ...] = ()

@dataclass(frozen=True)
class MiniMapLayerSpec(BaseLayerSpec):
    location: str = ""
    label: str = ""
    camera: str = ""

@dataclass(frozen=True)
class EndCardItemSpec:
    text: str
    subtext: str = ""

@dataclass(frozen=True)
class EndCardLayerSpec(BaseLayerSpec):
    title: str = ""
    subtext: str = ""
    items: tuple[EndCardItemSpec, ...] = ()
```

#### Audio & Top-Level Specifications
```python
@dataclass(frozen=True)
class SfxSpec:
    id: str
    at: object
    until: object | None = None
    seconds: float | None = None
    loop: bool = False
    fade: tuple[float, float] = (0.0, 0.0)

@dataclass(frozen=True)
class SceneMusicSpec:
    id: str
    below_db: float | None = None
    from_moment: object = 0.0
    until_moment: object = "end"
    fade: tuple[float, float] = (1.5, 1.5)

@dataclass(frozen=True)
class JoinSpec:
    fx: str
    seconds: float

@dataclass(frozen=True)
class LoudnessSpec:
    lufs: float
    true_peak_db: float | None = None

@dataclass(frozen=True)
class SoundLevelSpec:
    offset_db: float
    file_mean_db: float | None = None

@dataclass(frozen=True)
class SceneSpec:
    name: str
    source: str = ""
    cameras: dict[str, CameraSpec] = dataclasses.field(default_factory=dict)
    layers: tuple[BaseLayerSpec, ...] = ()
    title: TitleSpec | None = None
    subtitles: bool = True
    subtitle_override: SubtitleOverrideSpec | None = None
    sfx: tuple[SfxSpec, ...] = ()
    music: tuple[SceneMusicSpec, ...] = ()

@dataclass(frozen=True)
class SceneFileSpec:
    version: int = 1
    tail: float = 0.0
    lang: str | None = None
    phrases: dict[str, dict[str, str]] = dataclasses.field(default_factory=dict)
    pictures: dict[str, str] = dataclasses.field(default_factory=dict)
    clips: dict[str, str] = dataclasses.field(default_factory=dict)
    scenes: tuple[SceneSpec, ...] = ()
    join: JoinSpec | None = None
    loudness: LoudnessSpec | None = None
    sound_levels: dict[str, SoundLevelSpec] = dataclasses.field(default_factory=dict)
    voice_mean_db: float | None = None
    music_below_db: float | None = None
```

---

### 3.2 Effect Schema Registry & Factory Typing

To ensure zero raw dictionary access (CR-5):
1. **Spec Class Registration:** Each `LayerFactory` registers its associated `spec_cls` (e.g. `PushFactory.spec_cls = PushLayerSpec`).
2. **Known Keys & Typos:** The allowed fields for each effect are derived directly from `dataclasses.fields(spec_cls)` plus base fields (`fx`, `source`, `span`).
3. **`LayerFactory.make` signature:**
   ```python
   class LayerFactory(ABC):
       @abstractmethod
       def make(self, spec: BaseLayerSpec, scope: SceneScope) -> Layer:
           """Make a layer from a typed spec object."""
   ```
   Inside `PushFactory.make(self, spec: PushLayerSpec, scope: SceneScope)`:
   - Attributes are accessed directly: `spec.dz`, `spec.max_zoom`, `spec.backdrop`, `spec.picture`.
   - `spec.get(...)` and `need(spec, ...)` calls become **0**!

---

### 3.3 Two-Phase Reader & Validator (`SceneFileReader`)

Validation occurs in two distinct phases:

1. **Phase 1: Fast-fail JSON Syntax & Localization:**
   - `json.loads` parsing: if malformed JSON, fails immediately with `VidkitError` identifying file and line number.
   - `localize(data, lang)` applies `$lang` substitutions.

2. **Phase 2: Semantic Schema Validation (Single-Pass Accumulator):**
   - Accumulates diagnostics in `diagnostics: list[Diagnostic]`.
   - Each diagnostic structure:
     ```python
     @dataclass(frozen=True)
     class Diagnostic:
         severity: str  # "error" | "warning"
         file: str
         scene: str | None
         entry_index: int | None
         key: str | None
         message: str
         fix: str
     ```
   - **Unknown Key Typos:** When an unrecognised key appears, `difflib.get_close_matches(key, allowed_keys, n=1, cutoff=0.6)` generates:
     - If matches: Warning with `fix=f"did you mean '{matches[0]}'?"`
     - If no matches: Warning noting unknown key will be ignored.
     - **Warnings do not abort the build**; they are reported to `Reporter.warn()`.
   - **Missing Required Fields / Bad Types / Out of Range:**
     - Recorded as severity `"error"`.
   - **Error Completion:**
     - If any errors exist after the full pass over `scenes.json`, raises a unified `VidkitError` formatted according to VK-42 listing all errors with their file, scene, entry index, key, and fix.

---

### 3.4 Authoritative Defaults (D-076)

- **Effect Defaults:** Declared on the dataclass fields (e.g. `dz: float = 0.03`, `dim: float = 0.6`).
- **Channel Defaults:** Passed explicitly from `NichePack` during builder coordination (e.g. default join transition, subtitle styling, bed below db).

---

### 3.5 Separation of `ProjectVideoBuilder` (Criterion 6)

`ProjectVideoBuilder` acts strictly as an orchestrator and composition root for video building:

```
                  ┌────────────────────────────────────────┐
                  │          ProjectVideoBuilder           │
                  └───────────────────┬────────────────────┘
                                      │
            ┌─────────────────────────┼─────────────────────────┐
            ▼                         ▼                         ▼
  ┌───────────────────┐    ┌────────────────────┐    ┌─────────────────────┐
  │  SceneFileReader  │    │ ProjectVisualBuilder│   │ ProjectAudioPlanner │
  │ (parse & validate)│    │ (cameras & layers) │    │  (voice, bed, sfx)  │
  └───────────────────┘    └────────────────────┘    └─────────────────────┘
```

1. **Pipeline Execution:**
   - Step 1: `SceneFileReader.read(file, lang)` produces `SceneFileSpec` (and emits typo warnings).
   - Step 2: `SubtitleReader` and `ScriptVoiceReader` read inputs; `SceneAligner` computes scene `spans`; `SpeechMomentResolver` is initialized.
   - Step 3: `ProjectVisualBuilder.build(...)` takes `spans`, `resolver`, `pictures`, `clips`, `scenes` and builds `SequentialScene`.
     - Has **no** dependencies on `SubtitleReader` or `ScriptVoiceReader`.
     - Has **no** audio or loudness logic.
   - Step 4: `ProjectAudioPlanner.plan(...)` takes `spans`, `resolver`, `sound_levels`, `voice_db`, `scenes` and plans `tuple[SoundCue, ...]`.
     - Has **no** image, Pillow, or visual layer dependencies.
     - Is 100% testable with mock data and zero image assets.
   - Step 5: `BuiltVideo` is returned.

---

### 3.6 Refined Error Boundary (Criterion 5)

- `scene_file_guard.py` is narrowed so that `guarded()` wraps only scene file reading / schema validation.
- Inside layer factories or visual rendering, internal exceptions (`KeyError`, `TypeError`, `AttributeError`, `ZeroDivisionError`) are **not** caught or masked as `"a value in the scene file is not usable"`.
- A regression test (`test_regression_unmasked_factory_error`) asserts that a buggy layer factory raising `KeyError("internal_bug")` propagates with its genuine traceback.

---

## 4. Verification & Baseline Execution Plan

1. **Step 0 — Freeze Baseline Fixtures (Pre-implementation Gate):**
   - Execute a baseline recorder script storing the exact scene count, layer types, spans, and audio cues for all 8 produce projects (`VP-001_en`, `VP-002_vi`, `VP-003_en`, `VP-004_vi`, `VP-006_vi`, `VP-007_vi`, `VP-008_en`, `VP-010_en`).
   - Save baseline data as reference in test fixtures.
2. **CR-1 Golden Frame Comparison:**
   - Verify 0 pixel delta across sampled frames of `VP-001_en` at 1s intervals.
3. **CR-2 Project Composition Verification:**
   - Run `test_all_projects_compose.py` to ensure all 8 projects compose and pass lint without changes.
4. **Multi-Error Accumulation Test:**
   - Author a malformed scene file with 3 intentional syntax/schema errors and verify all 3 are returned in one error output with keys and fixes.
5. **Typo Suggestion Test:**
   - Test `"pictrue": "VA-01"` generates warning `did you mean 'picture'?`.
6. **Isolated Audio Planner Test:**
   - Pure module tests for `ProjectAudioPlanner` verifying cues, bed, scene music, loops, and fades without Pillow.
7. **Unmasked Exception Regression Test:**
   - Mock factory raising `KeyError` propagates unmasked.
