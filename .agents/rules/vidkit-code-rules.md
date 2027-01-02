# vidkit code rules

Apply these rules to every line of code under `tools/vidkit/` (D-067, D-068, D-069, D-072). They sit below the Constitution and `CLAUDE.md` and above skills (Constitution §4). The requirements they serve are in [SPEC](../../tools/vidkit/docs/SPEC.md) (`VK-nn`); the architecture is in [SAD](../../tools/vidkit/docs/SAD.md). A rule marked **[test]** is enforced by a test that fails the guard; a rule without it is checked by reading.

## 1. SOLID, as it applies in Python

| Principle | Rule | Check |
| :--- | :--- | :--- |
| **S** Single responsibility | A module does only what its row in SAD §4 says; a class or function has one reason to change. A function that does two jobs (draw and measure, render and write a file) is split. A file has at most 400 lines (owner, D-072); a function has at most 40 lines (set at M0 from measured code, longest 22) and the limit only falls | [test] file and function size; reading |
| **O** Open/closed | Add an effect, transition, use case or niche by adding a class and registering it (VK-14). Never edit `core` or `scene` for that, and never write an `if name == "..."` chain over effect names | Reading; the "dummy effect" test of VK-14 |
| **L** Liskov | Every implementation of `Layer`, `Transition`, `Encoder` or another port passes the shared contract tests of its port. A test base class (the contract) runs against every registered implementation automatically, so a new effect is checked the moment it is registered | [test] contract tests (VK-47) |
| **I** Interface segregation | Ports are small abstract classes (`abc.ABC`, never `typing.Protocol`, D-072) with only what the consumer calls (for example `Clock`, `ImageSource`, `Encoder`, `MediaProbe`). A consumer depends on the narrowest port, never on a concrete class or a fat interface | Reading |
| **D** Dependency inversion | See §2 | [test] import direction (VK-43) |

## 2. Dependency injection

1. **A port is declared by the module that needs it**, as an abstract class in that module's `contracts/`. A concrete adapter lives in the module that owns the technology (the ffmpeg adapter in `media`, the Pillow canvas in `core`, file access in `assets`). A port used by several modules (for example `Reporter`) is declared in `core`, the one module every other module may import; say so in its design.
2. **Constructor injection only.** A class receives its collaborators as constructor arguments. No module-level instances, no singletons, no mutable module-level state, no reaching into `os.environ`, the clock, the file system or a subprocess from inside logic (`ctx` of SAD §5 is the injected context for a render).
3. **One composition root: `project`.** Only `project` (the CLI and the build pipeline) and tests may import a concrete adapter and wire it to the modules that need it. Every other module imports only the modules its row in SAD §4 allows (the arrows), through their module root, and never a concrete adapter (`media`, `assets`, `audio`). An adapter imports the module that declares the abstract class it implements (D-072); the declaring module never imports the adapter.
4. **`core`, `scene` and `fx` are pure.** They do no file, process or network input or output; frames depend only on `t` and `ctx` (VK-01).
5. **Determinism is injected too.** Random numbers come from a seeded generator passed in; time comes from a `Clock`; neither is read from the environment.
6. **Test doubles are hand-written fakes** kept in `tools/vidkit/tests/fakes/`, one per port, reused by every test. `unittest.mock` is allowed only for a single call that is too small for a fake; a test that mocks the thing it claims to test is a defect.

## 1b. Abstract by default (owner, D-072)
1. **Every class that has behaviour is an abstract class plus an implementation.** The abstract class (`abc.ABC`, methods marked `@abstractmethod`) lives in `contracts/`; each implementation in `impl/` subclasses it. Code that uses a behaviour depends only on the abstract class.
2. **The only exceptions are things that are 100% certain never to need a second form:** immutable value types (frozen dataclasses without behaviour that could vary) and exception classes, both in `models/`. When unsure, make it abstract.
3. **The exception list is mechanical [test]:** the architecture test lists every allowed concrete-only class with its reason; adding to the list needs the owner.
4. **Free functions** are allowed only as stateless helpers inside `impl/`; a helper that could be replaced or extended becomes a class behind an abstract class.

## 1c. Layout of the code (owner, D-072)
1. **One level per directory.** In each module (a directory under `vidkit/`) the root holds only `__init__.py`; code goes in `contracts/` (abstract classes), `models/` (value types and errors) or `impl/` (implementations). Abstract classes never sit in `models/` or `impl/`; concrete classes never sit in `contracts/`. A subfolder of `impl/` groups implementations of one concern when `impl/` grows. **[test]**
2. **At most 400 lines per file**, comments and blank lines included. A file that grows past that is split by concern, not squeezed. **[test]**
3. **Imports across modules go through the module root** (`from vidkit.core import X`), never into `contracts/`, `models/` or `impl/` of another module; inside a module, nothing imports `impl/` except the module's own `__init__.py`. **[test]**
4. **Tests mirror the source tree** under `tests/<level>/<module>/`; files of different levels never share a directory (§3).

## 3. Tests: four levels, each with its own job

Tests use `unittest` from the standard library (VK-41) and live in `tools/vidkit/tests/` in four folders that mirror the package: `unit/`, `module/`, `integration/`, `regression/`.

| Level | What it proves | What it may touch | Examples |
| :--- | :--- | :--- | :--- |
| **Unit** | One function or class behaves, edge cases included | Nothing outside the unit: all collaborators are fakes; no file, no ffmpeg; runs in milliseconds | Affine sub-pixel steps (VK-04), alpha composition has no holes (VK-05), easing at the ends (VK-09) |
| **Module** | One module works through its public API with its real internal parts | Real Pillow, its own classes, a temporary folder; ports of other modules are fakes; no ffmpeg | Each `FX-nn` against its golden image (VK-13), `audio` retime with a fake `Media` (VK-21), lint on a sample scene (VK-28) |
| **Integration** | Modules work together through the real composition root | Real ffmpeg and ffprobe, a small fixture folder created at run time | Render a 2 s scene to `.mp4` and probe it; run the build pipeline end to end on a tiny video folder (VK-31) |
| **Regression** | A past defect or past output does not come back | Whatever the original defect needs | Per-second golden frames of video 07 (VK-30); one test per fixed bug (§4) |

Rules for all four:
1. **Placement:** a test goes to the lowest level that can prove it. A bug found at a higher level is first reproduced at the lowest level that shows it.
2. **Independence:** no test depends on another test, on run order, on a shared file or on the network. Temporary data is created and removed by the test.
3. **Traceability [test]:** every `VK-nn` marked B or N in the SPEC is named in at least one test (in its name or docstring); a test finds a requirement with no test and fails the guard (VK-46). A requirement marked S (later) is exempt until it is built. A requirement of a later milestone that has no test yet is listed in `PENDING` of `tests/module/architecture/test_traceability.py` with the epic that will build it; the list only shrinks (a requirement with a test that is still listed fails) and adding to it needs the owner. Known defects (section 4) are tracked the same way in `KNOWN_DEFECTS` (VK-48).
4. **Golden files:** stored under `tests/regression/golden/` (explicit tiny binary exception kept in Git under D-253; each under 50 MiB per D-028), with a reason log `GOLDEN.md`. Updating a golden file needs the reason in the same commit (VK-29). **A tolerance may only tighten** (Constitution invariant 7); loosening it needs the owner.
5. **Fixtures are generated** (synthetic tones, drawn images) rather than stored, unless a real file is the point of the test.
6. **Speed budget:** unit and module tests run together in seconds on the owner's machine; the measured time is recorded at milestone 1 and a rise is reported.
7. **No silent skip.** An integration or regression test that needs ffmpeg fails when ffmpeg is missing. It is skipped only when `VIDKIT_SKIP_MEDIA=1` is set on purpose, and the guard then prints that the media levels were not run (Constitution invariant 4: green proves only what was tested).
8. **Run scope:** For a module-local change, run that module's unit and module tests. Automatic selection also checks architecture for source changes, traceability for test-only changes, and runs contract tests for the SPEC and FX references they validate. Use the full suite for shared infrastructure or cross-module behavior. The full runner executes unit, module, integration and regression in order. The documentation guard runs independently.

## 4. Regression: every bug leaves a test
A fix is not done until the same commit adds a regression test named `test_regression_<defect>` whose docstring cites the incident (a video, a date or a decision). The defects already known are the first tests (VK-48): sub-pixel jitter, hole under translucent text, spotlight offset, near-black frames, silent chunk after cutting, stale subtitles, backslash paths in a manifest, font not found, source line hidden under subtitles.

## 5. Code style
1. **Names and docstrings are in English**, comments in English; project documents stay Vietnamese. (Default until the owner says otherwise.)
2. Type annotations on every public function and method; `from __future__ import annotations`; value objects are frozen dataclasses.
3. Every public class and function has a docstring with a short runnable example (VK-40 **[test]**). A module declares `__all__`; names starting with `_` are internal (AD-8).
4. No wildcard imports; no module-level code with side effects; no `print` in library code (reports go through an injected reporter; only `project` prints).
5. Paths are built with `pathlib` and saved with `/` (VK-34); never a shell-specific command.
6. Errors are subclasses of one `VidkitError` and name the file, scene and second at fault and how to fix it (VK-42).
7. A new third-party package is a Tier C decision: never add it in a code change (D-067).
8. The minimum Python version is written once in `tools/vidkit/pyproject.toml` (3.12, the version of CI; tested locally on 3.13; lower versions untested).
9. **Design docs cite symbols, not line numbers:** documents under `tools/vidkit/docs/` cite code as `` `<path>.py` → `<symbol>` `` (class, function, method, constant), never bare line numbers that drift on unrelated edits. Point-in-time records (bug findings, commit bodies, task notes) may cite `file:line` when paired with the commit SHA read.

## 6. Definition of done for a change in `tools/vidkit/`
A change is done only when: it cites the `VK-nn` it serves; its tests exist at the right level and pass in the scope in §3; a fixed bug has its regression test (§4); the full suite includes import-direction and public API checks; the SPEC and SAD change in the same commit if the change touches them; and `python3 .github/scripts/check_docs.py` passes.

## 7. Independent review
1. **A design or a code change is reviewed by someone other than its writer** (Constitution §1, QA hat: never verify your own work). Design: one review per module, right after it is written. Code: one review per group of up to three tasks, ending at a milestone boundary (D-070).
2. **Independent means a separate read with its own context:** a fresh agent given only the SPEC, the SAD, these rules, the contracts already approved and the artifact under review, never the writer's reasoning. This is independent in context, not in model: state that limit in the log, and the owner's approval at EPIC-009L is the human check.
3. **The reviewer checks, in this order:** the contract is complete (pre/post conditions, invariants, errors, units); every `VK-nn` it claims has a named test; dependency direction and ports follow §2; no hidden global state; the four test levels are planned or run; migration notes keep the behaviour that fixed a past bug.
3a. **Visual Output Review Gate (mandatory for visual/motion/FX changes):** For any change touching `comic`, `fx`, `render`, `scene`, or `timeline` visual output, code review alone is **never** sufficient. The writer must render a **time-stepped visual contact sheet (`>= 3 fps` across transitions/effects on real project assets)**, and the independent reviewer must inspect the rendered images directly (`read_file`) for subject framing (no accidental face/body bisection), accurate focal center coordinates, panel/gutter containment, natural hand-drawn aesthetics (no sterile CAD-grid artifacts), and clean edges before closing.
4. **The review leaves a log** (design: section 10 of the module design; code: Notes of the task) with findings sorted into blocking, needs fixing and minor. A blocking finding stops the task; it is fixed and re-reviewed.

## 8. Vocabulary
1. **Names follow the project Vocabulary** (`Docs/VOCABULARY/README.md` section 4): class, document and commit wording use the defined spelling; no second name for a defined term (document rules 15).
2. **A new term, class family or concept is added to Vocabulary section 4 in the same change** that introduces it; a renamed term is changed everywhere; a retired term moves to the retired section.
3. **Every design document and every `docs/` index links the Vocabulary** at its head; the `vidkit-dev` skill reads it first (`.agents/skills/vidkit-dev/SKILL.md`).

## 9. No hard assumptions (owner, D-076)
1. **The core only builds video.** `core`, `scene`, `fx`, `audio`, `media` and `render` know nothing about a channel, niche, platform, frame size or length.
2. **Every assumption is either a parameter or a validation rule.** A parameter has a default whose source is written next to it and arrives through a profile (`Theme`, `Composition`, `EncodeProfile`, the niche profile) or a constructor. A channel rule (mandatory source line, no still shot over a threshold, a file-size cap, a safe zone) is a switchable rule of `qa` or a field of the niche profile, never a constant in the core.
3. **Layout scales from the profile, not from literals.** A position or size is computed from the frame size and the reference size of the `Theme`; no `1080`, `1920` or `50 MiB` in the code outside the listed exceptions. **[test]** (`tests/module/architecture/test_no_hard_assumptions.py`; the exception list only shrinks and adding to it needs the owner).
4. **When adding a constant that looks like a number from the channel, ask: is it the tool's or the channel's?** The channel's goes to a profile or a rule.

## 10. AI-first (owner, Q-046, D-196)

1. **Intent first, coordinates last.** Scene authoring uses the `intent` layer (`IntentExpander` in `vidkit.intent`) so AI states what happens (`shots`, named moves, subjects, sources); raw coordinates (`cameras`, `layers`, `frame`) remain an escape hatch only. **[test]** (`intent_keys` two-way AST check).
2. **Defaults live in the niche pack.** Channel look, card/credit placement, map style, mood, and named camera/transition presets live in the niche pack, never duplicated per scene or hard-coded in `core`, `scene`, `fx`, or `intent`. **[test]** (`test_no_hard_assumptions.py`, pack schema check).
3. **Inspectable without eyes.** Every registered capability or FX must expose machine-readable output in at least one of `video-frame --info`, `video-frame --compare`, `qa` lint, or `video-motion`. **[test]** (`test_ai_first_capabilities.py`, to be added in `EPIC-035D`).
4. **Errors point to the fix.** Every validation diagnostic and `VidkitError` includes a `pointer` (file, scene, shot/layer) and an actionable `fix`; every key is typed in the key catalogue (`VK-98`). **[test]** (`IntentExpander` error contract test).
5. **Small edits stay small.** Data is separated into niche pack, video registry, and scene intent (`include` per scene, `VK-99`), so changing one shot or one source touches one line.

## 11. Resource allocation (`ResourceBroker`, EPIC-061)
1. **No ad-hoc host probing outside `vidkit/runtime/`.** New features that need parallel workers, RAM caches, audio chunk lengths, GPU/VRAM gating, or segmented encoding must obtain an `Allocation` from `vidkit.runtime.ResourceBroker` (passed via constructor/parameter injection, never by calling `os.cpu_count()` or `os.sched_getaffinity()` directly). **[test]** (`tests/module/architecture/test_resource_allocation_guard.py`; the legacy allowlist only shrinks).
2. **Typed intent at boundaries.** Prefer passing `Allocation` (or a required `ResourceBroker` at composition roots) instead of bare hardcoded `int`/`float` resource constants so the code itself documents where limits come from.
3. **Keep `media` pure of `runtime`.** `project` (the composition root) calls `ResourceBroker.allocate(...)` and passes plain limits or selects `SegmentedFfmpegEncoder` vs `FfmpegEncoder` (`encoder_choice.py`).


