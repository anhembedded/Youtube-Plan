# Design Review Document: EPIC-016G — Tight Layer Contract, CardStyle Strategy, and CanvasFactory

**Epic:** [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md)  
**Task:** [EPIC-016G](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016G_layer-contract-and-theme-strategies.md)  
**Author:** Vidkit Maintenance Agent  
**Date:** 2026-11-19  
**Status:** Independent Review Verified & Fixed (D-070, D-134)

---

## 1. Problem Statement & Motivation (PRB-9)

1. **`Layer.kind` was a free-form string:** 5+ string values were used (`image`, `text`, `source_line`, `overlay`, `transition`, `legacy`) while the contract docstring only listed 3, and QA lint rules filtered by raw strings.
2. **`Layer.span` & `Scene.layers` were loose:** `Layer.span` returned `tuple[float, float]` instead of the existing `Span` value object, and `SequentialScene.layers` returned `()` while `placed_layers()` held the real layers.
3. **`card_style` string branching inside `fx` (5 places):** `cards.py`, `dateline.py` (2 places), and `source_tag.py` (2 places) inspected `ctx.theme.card_style == "label"` directly instead of receiving an injected strategy from the composition root (`project`).
4. **Concrete `PillowCanvas` coupled inside `scene` (2 places):** `layered_scene.py` and `dissolve_layer.py` imported `PillowCanvas` directly instead of using an abstract `CanvasFactory`.

---

## 2. Architecture & Design Specification

1. **Closed `LayerKind(str, Enum)` (`vidkit.scene.models.layer_kind`):**
   - Declares all 6 valid roles (`IMAGE`, `TEXT`, `SOURCE_LINE`, `OVERLAY`, `TRANSITION`, `LEGACY`).
   - Enforced across all `Layer` implementations, `qa` lint rules (`SourceLineRule`, `TextOverlapRule`), and `test_layer_contract.py`.
2. **Typed `Span` & Single Canonical `Scene.placed_layers()`:**
   - `Layer.span` returns `Span` (`core/models/span.py`, with `__iter__`, `__getitem__`, and `Span.from_value` for ergonomic construction and unpacking).
   - `Scene.layers` is a concrete property derived from `placed_layers()`, eliminating `SequentialScene.layers == ()`.
3. **Injected `CardStyle` & `CardPainter` Strategies (`vidkit.fx.contracts.card_style`):**
   - `CardStyle(ABC)` with `PanelCardStyle` and `LabelCardStyle` (`fx/impl/card_styles.py`) encapsulates `fill`, `outline`, `ink`, `accent`, `stripe_width`, and `detail_font_role`.
   - `standard_layer_registry` in `project/impl/layer_factories.py` inspects `theme.card_style` once and injects `CardPainter` (`LabelCardPainter` / `PanelCardPainter`) into `CardFactory` and `CardStyle` (`LabelCardStyle` / `PanelCardStyle`) into `SourceTagFactory` and `DatelineFactory`.
   - Zero `card_style` attribute accesses remain in `fx`. Proven extensible via `FakeCardStyle` and `FakeCardPainter` in `tests/unit/fx/test_fake_card_style.py`.
4. **Injected `CanvasFactory` (`vidkit.core.contracts.canvas_factory`):**
   - `CanvasFactory(ABC)` implemented by `PillowCanvasFactory` (`core/impl/pillow_canvas.py`), carried on `Ctx.canvas_factory` (wired at all `project` composition roots and `make_ctx`).
   - `LayeredScene` and `DissolveLayer` accept optional `canvas_factory` or read `ctx.canvas_factory`; zero imports of `PillowCanvas` remain in `scene`.

---

## 3. Independent Review Findings (D-070, Reviewer Subagent `072be0e4`)
- **Blocker (1 — resolved):**
  1. Existing `"label"`-style regression & module tests (`test_label_card_goldens.py`, `test_source_tag_dateline_goldens.py`, `test_regression_label_layout.py`, `test_source_tag_dateline.py`) constructed `InfoCard`/`QuestionCard`/`TwoLayerCard`/`SourceTag`/`Dateline` with `Theme(card_style="label")` without injecting `LabelCardPainter()` / `LabelCardStyle()` — **Fixed:** injected `LabelCardPainter()` / `LabelCardStyle()` in all 4 test files and verified `LabelCardStyle` vs `PanelCardStyle` pixel differences.
- **To Fix (5 — all resolved):**
  1. Stale pre-EPIC-016G statements in `tools/vidkit/docs/modules/scene.md` (§3.2b, §3.3, §5.5) — **Fixed.**
  2. Incomplete `CONTRACTS.md` tables (§2 `Span`, §3 `Ctx.canvas_factory`, §5.2 `CanvasFactory`) — **Fixed.**
  3. Remaining `tuple[float, float]` / raw-string leftovers (`source_tag.py:71`, `cards.py:71,84`, `factory_helpers.py:38`, `doubles.py`, `tests/module/scene/layer_contract.py`) — **Fixed.**
  4. Missing `check_samples` contract tests for `CardStyle` and `CanvasFactory` — **Fixed:** added `tests/module/fx/test_card_style_contract.py` and `TestEveryCanvasFactory` in `tests/unit/core/test_port_contracts.py`.
  5. `tools/vidkit/docs/modules/core.md` missing `CanvasFactory` / `PillowCanvasFactory` — **Fixed.**
- **Minor (addressed where applicable):**
  - Exercised shared `LayerContract` against `UndeclaredKindLayer` in `tests/unit/scene/test_epic016g_architecture.py`.
  - Updated `CanvasFactory.create` docstring with even-size `>= 2` precondition.
- **Conclusion:** All blocker and to-fix findings resolved and re-verified; ready for merge into `main`.
