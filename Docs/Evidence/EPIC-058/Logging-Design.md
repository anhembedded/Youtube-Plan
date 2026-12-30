# EPIC-058 — VidKit Rich Logging & Progress Design

**Status:** Approved by owner (Option B: `rich>=13.7` in main `dependencies`, 2026-12-30)

## 1. Problem Statement
During `video-build`, long blocking steps (`scene build`, `audio mix` on cache miss, `ffmpeg` mixing) printed **nothing** until completion, and no reporter attached wall-clock timestamps (`HH:MM:SS`) or elapsed time (`+mm:ss`). Additionally, `FrameSceneRenderer` formatted progress text directly into `info()`, preventing rich progress bars, and several CLI modules bypassed `Reporter` with raw `print()`.

## 2. Design Seams (Extensible & Swappable Infrastructure)
Every caller depends only on the abstract `Reporter` contract (`vidkit.core.contracts.reporter.Reporter`). Backends can be swapped (plain terminal, `rich` terminal, structured JSON, future GUI/WebSocket/OpenTelemetry sink) without changing business logic:

```mermaid
flowchart LR
    Callers["video-build / cached_mix /<br/>FfmpegSoundMixer / FrameSceneRenderer"] --> R["Reporter (ABC)<br/>info / warn / error<br/>phase_start / phase_end / progress"]
    R --> Rich["RichConsoleReporter<br/>(TTY + rich)"]
    R --> Plain["ConsoleReporter<br/>(non-TTY / NO_COLOR / fallback)"]
    R --> Json["JsonReporter<br/>(--json, ts + elapsed_s)"]
```

### 2.1 `Reporter` Contract Additions (Backward-Compatible)
Keep `info(message)`, `warn(message)`, `error(message)` and `record_*()`. Add optional methods with safe default implementations so existing subclasses/fakes never break:
- `phase_start(name: str, detail: str = "") -> None`: default calls `self.info(f"phase {name} start" + (f": {detail}" if detail else ""))`.
- `phase_end(name: str, seconds: float, detail: str = "") -> None`: default calls `self.info(f"phase {name}: {seconds:.2f} s" + (f" ({detail})" if detail else ""))`.
- `progress(label: str, done: float, total: float | None = None, detail: str = "") -> None`: default no-op (callers may still emit periodic `info()` only when they choose, or rely on `RichConsoleReporter`/`ConsoleReporter` to render updates).

### 2.2 Terminal Backends
- **`ConsoleReporter`** (`vidkit/project/impl/console_reporter.py`):
  - Adds `[HH:MM:SS +mm:ss]` prefix using `time.strftime("%H:%M:%S")` and `time.monotonic() - self._started`.
  - Formats `phase_start`, `phase_end`, and throttled `progress` lines cleanly to stdout/stderr with `flush=True`.
- **`RichConsoleReporter`** (`vidkit/project/impl/rich_console_reporter.py`):
  - Uses `rich.console.Console(highlight=False)` and `rich.progress.Progress` (transient or live bar on stderr/stdout TTY).
  - Semantic color palette: `INFO` (cyan/default), `WARNING` (yellow), `ERROR` (bold red), `phase` (bold green/blue), timestamp (dim).
  - Manages active spinner/progress tasks cleanly: stops/clears before printing warnings/errors or exiting a phase so output never corrupts.
  - Respects `NO_COLOR` / non-TTY: when disabled, `make_reporter()` returns `ConsoleReporter` instead.
- **`JsonReporter`** (`vidkit/project/impl/json_reporter.py`):
  - Keeps stdout strictly schema-1 JSON.
  - Adds `ts` (`HH:MM:SS`) and `elapsed_s` (float rounded to 2 decimals) to every entry in `messages` and mirrors timestamped text to stderr.

### 2.3 Eliminating Silent Phases
- **`StandardBuildCommand`** (`video_build_cli.py`): calls `phase_start` / `phase_end` around `scene build`, `lint`, `audio mix`, `motion render`, `render and encode`, and `file probe checks`.
- **`cached_mix`** (`audio_mix_cache.py`): logs `audio mix cache miss: <N> cues, <T:.1f> s -> <name>` before mixing, and passes `reporter` to `mixer.mix(...)` when supported.
- **`FfmpegSoundMixer.mix()`** (`ffmpeg_sound_mixer.py`): accepts optional `reporter=None` (default `None` preserves existing signature!). When a `reporter` is provided, injects `-progress pipe:1 -nostats` and streams `out_time_us=` via `subprocess.Popen` to `reporter.progress("audio mix", cur_s, seconds)` while capturing `stderr` on a reader thread for error diagnostics.
- **`FrameSceneRenderer`** (`frame_scene_renderer.py`): calls `ctx.reporter.progress(scene.name, done, total, f"{rate:.1f} fps...")` alongside existing milestone lines on non-rich reporters.

### 2.4 Stray `print()` Audit
- Keep `encoder_choice.py` `reporter=None` fallback intact (existing doctest checks `encoder: libx264`). Callers in `cli.py` and `video_build_cli.py` always pass `reporter`.
- Route error/info messages in `cli.py`, `fx_demo_cli.py`, `video_bench_cli.py`, `video_next_cli.py` through `ConsoleReporter` / `make_reporter()` where practical without breaking stdout JSON outputs (like `video_presentation_cli.py`).

## 3. Verification Plan
- Unit tests: `ConsoleReporter` timestamp format, `RichConsoleReporter` color/phase/progress rendering on fake `StringIO(tty)` / `NO_COLOR`, `JsonReporter` `ts`/`elapsed_s` fields, `cached_mix` miss log, `FfmpegSoundMixer` `-progress` parsing helper.
- Architecture tests: `test_classes.py`, `test_command_architecture.py`, `test_dependencies.py` (no new violations).
- Live smoke: run `video-build --lint-only` or sample build verifying colored timestamped output.
- Independent review (`EPIC-058F`) covering the entire diff.
