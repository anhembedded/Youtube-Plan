# EPIC-060A — Lazy depth plates and zero-copy RGBA load

**Status:** ✅ Done (2026-12-31)
**Task type:** Execution
**Reasoning demand:** Low — surgical fix to two known files
**Source:** Owner pasted `MemoryError` traceback in `image_store.py:50` via `cinematic_factory.py:99` (2026-12-31).
**Risk:** 🟢 — isolated to `ImageStore.load()` and `cinematic_factory.py`.
**Size:** S — 2 production files, 1 regression test.
**Epic:** [README.md](../README.md)
**Depends on:** None

---

## 1. Context and problem
On a 646-scene / 422-image (2048×1152) build, `_depth_layers()` eagerly called `plate.resolve()` and stored decoded RGBA `Picture`s inside `DepthPlate`, bypassing `BoundedPictureCache` (96 MiB). Meanwhile, `ImageStore.load()` called `im.convert("RGBA")` unconditionally, triggering Pillow's `self.im.copy()` even when already `RGBA`.

## 2. Acceptance criteria
- [x] 1. `ImageStore.load()` uses `im.load()` directly when `im.mode == "RGBA"`.
- [x] 2. `_depth_layers()` preserves lazy `PictureReference` (`raw_plate` or `_BlurredPicture`) and skips eager resolve for `index == 0`.
- [x] 3. `_validate_background()` unwraps `_BlurredPicture._source` and skips redundant `convert("RGBA")`.
- [x] 4. Regression test `test_regression_depth_plates_stay_lazy_and_avoid_rgba_copy` passes and is registered in `KNOWN_DEFECTS`.

## 3. Output
| File | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/assets/impl/image_store.py` | Skip redundant RGBA copy via `im.load()` (60 lines, max fn 15). |
| `tools/vidkit/vidkit/project/impl/cinematic_factory.py` | Add `_BlurredPicture(PictureReference)` with `path` forwarding; keep `raw_plate` lazy (239 lines, max fn 37). |
| `tools/vidkit/tests/module/project/test_epic056_depth_semantics.py` | Add `test_regression_depth_plates_stay_lazy_and_avoid_rgba_copy` (32 lines). |
| `tools/vidkit/tests/module/architecture/test_traceability.py` | Register defect in `KNOWN_DEFECTS`. |

## 4. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.module.project.test_epic056_depth_semantics tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_camera tests.module.architecture.test_traceability` | All pass | `Ran 31 tests in 4.855s — OK` (2026-12-31) | Pass |

- **Independent review:** Completed (`Independent Memory Fix Reviewer`, `PASS WITH MINOR`; all 3 minor items fixed and re-verified 2026-12-31).
