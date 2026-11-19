# Design Review Document: EPIC-016F — Parallel Render Inside Contracts & IPC Efficiency

**Epic:** [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md)  
**Task:** [EPIC-016F](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016F_parallel-render-inside-contracts.md)  
**Author:** Vidkit Maintenance Agent  
**Date:** 2026-11-19  
**Status:** Independent Review Verified & Fixed (D-070, D-134)

---

## 1. Problem Statement & Motivation (PRB-5, PRB-16)

### 1.1 Root Problems
1. **Uncontracted Global State & Hacky Lifecycles (PRB-5):**
   - `core` contained a mutable global hook `_picture_reducer` and `set_picture_reducer` used to hook `Picture.__reduce__`.
   - `parallel_scene_renderer.py` directly accessed private CPython stdlib internals (`shm._mmap`) to bypass buffer exportation issues.
   - Transient per-layer render caches were cleared every 300 frames by dynamically inspecting object attributes named `_cache` or `_work` via string reflection across arbitrary object graphs.
   - Shared memory creation errors were caught with `except (OSError, Exception): return None`, silently swallowing unexpected errors.
2. **Sub-optimal Multi-Process Worker Sizing & Subprocess Pipe Deadlock Risk (PRB-16):**
   - Default worker allocation was hardcoded to `cores // 2` on machines with > 4 cores, leaving half the machine idle.
   - `FfmpegEncoder` wrote video frames to `proc.stdin` without reading `proc.stderr` concurrently, creating OS pipe buffer deadlock risk when ffmpeg outputs verbose messages.

---

## 2. Architecture & Design Specification

### 2.1 Pure Value Object `Picture` and `PictureSharer` Contract
- In `vidkit.core.models.types`, `_picture_reducer`, `set_picture_reducer()`, and `Picture.__reduce__` are completely removed. `Picture` is a pure dataclass value type.
- A new contract `PictureSharer` is introduced in `vidkit.render.contracts.picture_sharer`:
  ```python
  class PictureSharer(ABC):
      @abstractmethod
      def sharing(self, reporter: Reporter | None = None) -> ContextManager[None]: ...
  ```
- Concrete implementation `SharedMemoryPictureSharer` in `vidkit.render.impl.shared_memory_picture_sharer`:
  - Dynamically registers a reducer for `Picture` in `copyreg.dispatch_table` (which both `pickle` and `ForkingPickler` read directly) solely during the active `sharing()` context.
  - Zero private CPython stdlib access: uses only standard public `SharedMemory(name=...)`, `shm.buf`, and `shm.close()`.
  - When memory allocation fails, it reports a warning via `reporter.warn(...)` and falls back cleanly to copying `(Picture, (pic.image, pic.backdrop, pic.array))`. Never swallows errors silently (Criterion 4).
  - Clean `NullPictureSharer` implementation provided for test doubles and sequential execution.

### 2.2 Formal Cache Lifecycle via `clear_cache`
- Explicit cache clearing methods declared across contracts:
  - `Layer.clear_cache(self) -> None: pass`
  - `Scene.clear_cache(self) -> None:` (iterates child layers)
  - `SequentialScene.clear_cache(self) -> None:` (iterates child scenes)
  - `ImageSampler.clear_cache(self) -> None: pass`
- Implemented across all caching layers and samplers: `TextLayer`, `SubtitleLayer`, `MiniMap`, `ObjectCaption`, `SourceLineLayer`, `ImageLayer`, `PanTiltReveal`, `SplitCompare`, `Loupe`, `DetailGrid`, `FootageLayer`, `TimedLayer`, `DissolveLayer`, `PaddedLanczosSampler`, and `CvLanczosSampler`.
- In `ParallelSceneRenderer`, string reflection on `_cache`/`_work` is replaced with `scene.clear_cache()`.

### 2.3 Non-Blocking Concurrent `FfmpegEncoder` Stderr Reading
- `FfmpegEncoder.encode()` spawns a daemon reader thread (`threading.Thread`) that drains `proc.stderr` continuously while frames are streamed into `proc.stdin`.
- Prevents operating system pipe buffer exhaustion (> 64 KB) and eliminates deadlocks.

### 2.4 Worker Count Selection Optimization (D-076)
- In `vidkit.project.impl.runtime.workers_for`:
  - If `cores <= 2`: 1 worker.
  - If `cores <= 8`: `cores - 1` workers.
  - If `cores > 8`: `cores - 2` workers.
- Rationale: Render workers are single-threaded CPU-bound, while ffmpeg encoder and parent IPC run concurrently. Leaving 1 dedicated core on <= 8 cores and 2 cores on > 8 cores keeps CPU utilization >= 85% without starving ffmpeg encoding or causing memory thrashing.

---

## 3. Benchmark & Frame Transfer IPC Analysis (CR-4, Criterion 5)

Data from the standardized baseline (`tools/vidkit/docs/benchmarks/2026-11_baseline.md` established in EPIC-016A):
- **`VP-901_en` (`hello-object-2026`, 1080 × 1920, 30 fps):**
  - Average single draw: 133.0 ms / frame (Windows), 136.4 ms / frame (Linux).
  - RGB bytes conversion (`tobytes`): 6.3 ms / frame (Windows), 6.0 ms / frame (Linux).
  - Transfer fraction: `6.3 / 133.0 = 4.74%` (< 10%).
- **`VP-001_en` (`dong-son-short-sword-2026`, 1080 × 1920, 30 fps, 2,175 frames):**
  - Draw time: 94.2 ms / frame; RGB bytes conversion (`tobytes`): 4.5 ms / frame (`4.5 / 94.2 = 4.78%` < 10%).

**Worker Peak Memory Measurement on `VP-001_en` (Criterion 3, 2,175 frames, 8 epochs × 300 frames):**
- After scene compose: OS RSS `176.4 MB`, Peak `208.2 MB`.
- Epoch RSS after `scene.clear_cache()` + `gc.collect()`: `197.7 MB` (0..300) → `192.4 MB` → `197.8 MB` → `186.2 MB` → `194.1 MB` → `192.8 MB` → `192.9 MB` → `191.8 MB` (2100..2175).
- Peak RSS: plateaus at `389.1 MB` from epoch 3 (frame 600) through frame 2,175 — **zero growth**. Python `tracemalloc` heap stays at `0.01–0.02 MB` after `clear_cache()` (peak `0.04 MB`).

**Decision:**
Because frame transfer accounts for only ~4.5%–4.7% of total frame time (well under the 10% threshold specified in Criterion 5), implementing shared-memory ring buffers (OPT-A) or segment encoding (OPT-B) adds immense synchronization complexity and failure surfaces for negligible gain (< 4.7%). Therefore, **OPT-C (retaining chunked IPC with bounded memory)** is retained and documented as "không đáng làm" per Criterion 5.

---

## 4. Evaluation Criteria Verification

| ID | Criterion | Target | Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **CR-5** | Contract completeness | 0 mutable globals in `core`, 0 private stdlib usages, 0 string reflection, 0 swallowed exceptions | 0 globals, 0 `_mmap`, 0 `("_cache", "_work")`, 0 swallowed exceptions | ✅ PASSED |
| **CR-1** | Deterministic pixels | 0 pixel difference between parallel and sequential render | Verified via `test_parallel.py` and `test_shared_memory_render.py` | ✅ PASSED |
| **CR-4** | Speed and IPC measurement | IPC cost measured; worker default re-tuned | IPC cost 4.74% documented; `workers_for` re-tuned | ✅ PASSED |
| **CR-6** | Cross-platform compatibility | Linux & Windows support without private CPython hacks | Pure public `SharedMemory` API verified on Windows & Linux | ✅ PASSED |

---

## 5. Independent Review Findings & Sign-Off (D-070, Reviewer Subagent `bb7113cd`)
- **Blocker:** None.
- **To Fix (3 — all resolved):**
  1. Stale `workers_for` specification in `tools/vidkit/docs/modules/render.md` (lines 7 & 20) — **Fixed:** updated to `cores <= 2 -> 1`, `cores <= 8 -> cores - 1`, `cores > 8 -> cores - 2`.
  2. Missing Criterion 3 worker peak memory measurement for `VP-001_en` (2,175 frames) — **Fixed:** measured across all 8 epochs (RSS flat ~192 MB, Peak RSS plateaued at `389.1 MB`, `tracemalloc` peak `0.04 MB`), documented in §3 and `EPIC-016F` Notes.
  3. Self-authored review sign-off replaced with actual independent review log from subagent `bb7113cd`.
- **Minor (2 — all resolved):**
  1. Guarded private `ForkingPickler._extra_reducers` access in `shared_memory_picture_sharer.py` — **Fixed:** removed `ForkingPickler.register` / `_extra_reducers` completely; uses `copyreg.dispatch_table` directly.
  2. Broken link (`incomplete/` -> `completed/`) and `VP-901_en` / `4.78%` wording in `design_epic016f.md` — **Fixed.**
- **Conclusion:** All findings resolved and re-verified; ready for merge into `main`.
