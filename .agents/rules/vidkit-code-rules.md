# vidkit code rules

Apply these rules to every line of code under `tools/vidkit/` (D-067, D-068, D-069). They sit below the Constitution and `CLAUDE.md` and above skills (Constitution §4). The requirements they serve are in [SPEC](../../tools/vidkit/docs/SPEC.md) (`VK-nn`); the architecture is in [SAD](../../tools/vidkit/docs/SAD.md). A rule marked **[test]** is enforced by a test that fails the guard; a rule without it is checked by reading.

## 1. SOLID, as it applies in Python

| Principle | Rule | Check |
| :--- | :--- | :--- |
| **S** Single responsibility | A module does only what its row in SAD §4 says; a class or function has one reason to change. A function that does two jobs (draw and measure, render and write a file) is split. Size limits, e.g. a function up to 40 lines and a file up to 400 lines, are set at milestone 1 from measured code and then only fall | [test] size limits; reading |
| **O** Open/closed | Add an effect, transition, use case or niche by adding a class and registering it (VK-14). Never edit `core` or `scene` for that, and never write an `if name == "..."` chain over effect names | Reading; the "dummy effect" test of VK-14 |
| **L** Liskov | Every implementation of `Layer`, `Transition`, `Encoder` or another port passes the shared contract tests of its port. A test base class (the contract) runs against every registered implementation automatically, so a new effect is checked the moment it is registered | [test] contract tests (VK-47) |
| **I** Interface segregation | Ports are small `typing.Protocol` classes with only what the consumer calls (for example `Clock`, `AssetStore`, `Encoder`, `Meter`). A consumer depends on the narrowest port, never on a concrete class or a fat interface | Reading |
| **D** Dependency inversion | See §2 | [test] import direction (VK-43) |

## 2. Dependency injection

1. **A port is declared by the module that needs it**, as a `Protocol` in that module. A concrete adapter lives in the module that owns the technology (the ffmpeg adapter in `media`, the Pillow canvas in `core`, file access in `assets`). A port used by several modules (for example `Reporter`) is declared in `core`, the one module every other module may import; say so in its design.
2. **Constructor injection only.** A class receives its collaborators as constructor arguments. No module-level instances, no singletons, no mutable module-level state, no reaching into `os.environ`, the clock, the file system or a subprocess from inside logic (`ctx` of SAD §5 is the injected context for a render).
3. **One composition root: `project`.** Only `project` (the CLI and the build pipeline) and tests may import a concrete adapter and wire it to the modules that need it. Every other module imports only the modules its row in SAD §4 allows (the arrows) and, from them, only types and ports, never a concrete adapter (`media`, `assets`, `audio`).
4. **`core`, `scene` and `fx` are pure.** They do no file, process or network input or output; frames depend only on `t` and `ctx` (VK-01).
5. **Determinism is injected too.** Random numbers come from a seeded generator passed in; time comes from a `Clock`; neither is read from the environment.
6. **Test doubles are hand-written fakes** kept in `tools/vidkit/tests/fakes/`, one per port, reused by every test. `unittest.mock` is allowed only for a single call that is too small for a fake; a test that mocks the thing it claims to test is a defect.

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
3. **Traceability [test]:** every `VK-nn` marked B or N in the SPEC is named in at least one test (in its name or docstring); a test finds a requirement with no test and fails the guard (VK-46). A requirement marked S (later) is exempt until it is built.
4. **Golden files:** stored under `tests/regression/golden/`, each under 50 MiB (D-028), with a reason log `GOLDEN.md`. Updating a golden file needs the reason in the same commit (VK-29). **A tolerance may only tighten** (Constitution invariant 7); loosening it needs the owner.
5. **Fixtures are generated** (synthetic tones, drawn images) rather than stored, unless a real file is the point of the test.
6. **Speed budget:** unit and module tests run together in seconds on the owner's machine; the measured time is recorded at milestone 1 and a rise is reported.
7. **No silent skip.** An integration or regression test that needs ffmpeg fails when ffmpeg is missing. It is skipped only when `VIDKIT_SKIP_MEDIA=1` is set on purpose, and the guard then prints that the media levels were not run (Constitution invariant 4: green proves only what was tested).
8. **Run order of the guard:** unit, module, integration, regression; stop at the first failing level.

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
8. The minimum Python version is fixed at milestone 1 after checking the owner's machine, and written once in the package metadata.

## 6. Definition of done for a change in `tools/vidkit/`
A change is done only when: it cites the `VK-nn` it serves; its tests exist at the right level (§3) and pass at all four levels; a fixed bug has its regression test (§4); the import-direction test and the public-API test pass; the SPEC and SAD change in the same commit if the change touches them; and `python3 .github/scripts/check_docs.py` passes.

## 7. Independent review
1. **A design or a code change is reviewed by someone other than its writer** (Constitution §1, QA hat: never verify your own work). Design: one review per module, right after it is written. Code: one review per group of up to three tasks, ending at a milestone boundary (D-070).
2. **Independent means a separate read with its own context:** a fresh agent given only the SPEC, the SAD, these rules, the contracts already approved and the artifact under review, never the writer's reasoning. This is independent in context, not in model: state that limit in the log, and the owner's approval at EPIC-009L is the human check.
3. **The reviewer checks, in this order:** the contract is complete (pre/post conditions, invariants, errors, units); every `VK-nn` it claims has a named test; dependency direction and ports follow §2; no hidden global state; the four test levels are planned or run; migration notes keep the behaviour that fixed a past bug.
4. **The review leaves a log** (design: section 10 of the module design; code: Notes of the task) with findings sorted into blocking, needs fixing and minor. A blocking finding stops the task; it is fixed and re-reviewed.
