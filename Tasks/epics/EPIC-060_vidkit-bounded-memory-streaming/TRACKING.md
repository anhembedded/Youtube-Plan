# EPIC-060 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** ✅ Done (2026-12-31)
- **Target completion:** None — no deadline (bounded memory fix for 7.7 GB RAM laptops)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-060 - VidKit Bounded Memory Streaming
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Completed fixes
    EPIC-060A Lazy depth plates and RGBA load     :done,   a, 2026-12-31, 1d
    EPIC-060B Windowed WAV decode fast path       :done,   b, 2026-12-31, 1d

    section Audio redesign and verification
    EPIC-060C Audio streaming redesign            :done,   c, after b, 1d
    EPIC-060D Verification and memory tests       :done,   d, after c, 1d
    EPIC-060E Independent redesign review         :crit, done, e, after d, 1d
    Exit check                                    :milestone, m1, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Risk | Status | Target / Merged |
| :--- | :--- | :-: | :--- | :--- |
| [EPIC-060A](completed/EPIC-060A_lazy-depth-plates-and-rgba-load.md) | Lazy depth plates & zero-copy RGBA load | 🟢 | ✅ Done | 2026-12-31 |
| [EPIC-060B](completed/EPIC-060B_windowed-wav-decode-fast-path.md) | Windowed non-looping WAV decode fast path | 🟡 | ✅ Done | 2026-12-31 |
| [EPIC-060C](completed/EPIC-060C_audio-streaming-redesign.md) | Targeted audio streaming redesign | 🔴 | ✅ Done | 2026-12-31 |
| [EPIC-060D](completed/EPIC-060D_verification-and-memory-tests.md) | Verification & `tracemalloc` memory tests | 🟡 | ✅ Done | 2026-12-31 |
| [EPIC-060E](completed/EPIC-060E_redesign-pattern-review.md) | Final independent redesign & pattern review | 🟡 | ✅ Done | 2026-12-31 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-31 | EPIC-060A | Fixed `ImageStore.load()` RGBA copy and `_depth_layers()` eager pinning; independent review `PASS WITH MINOR`, 3 minor items fixed (`31/31` OK). |
| 2026-12-31 | EPIC-060B | Added `CueDecoder.decode_window()` and non-looping WAV slice read (`8/8` OK); independent review recommended targeted redesign for looping WAV, FFmpeg fallback & chunk budget. |
| 2026-12-31 | Scaffold | Epic created with `060C` (Ready), `060D` (Blocked), `060E` (Blocked). |
| 2026-12-31 | Verify `VP-907_vi` | Real 7.7 GB laptop measurements: `--lint-only` `py_peak=38.3 MB` / `rss_peak=237.4 MB`; 57-min `timeline_voice.wav` mix **`9.7 s`**, `py_peak=38.5 MB` / `rss_peak=79.9 MB` / `commit_peak=71.5 MB`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| `EPIC-060C` completion | `EPIC-060D` | Complete audio streaming redesign | ✅ Resolved |
| `EPIC-060D` completion | `EPIC-060E` | Run verification & memory tests | ✅ Resolved |
