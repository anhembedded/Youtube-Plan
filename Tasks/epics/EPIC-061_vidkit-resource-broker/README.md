# EPIC-061 — Cross-Platform Resource Broker (Windows/Linux, 8/16/32 GB RAM, GPU/CPU)

- **Status:** ✅ Done (2026-12-31) (`6/6` — `061A`..`061F` Done; `061E` review findings resolved)
- **Origin:** Owner's architecture insight (2026-12-31): *"đúng phải có 1 module lo vụ này, worker thì đăng ký với module đó, còn việc phân chia như nào là module đó quyết chứ?... lập epic. có task design. file đó vừa design vừa dạy lại cho tui để tui học luôn. tui muốn lên SA. và có các task implement. nhớ là vidkit run cả windows vs linux nhé. có máy 8gb có 16gb có 32gb. có máy có card rời. phải handle hết"*.
- **North star:** [Resource-Broker-Design-and-SA-Guide.md](../../../Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md) (design + SA learning guide).
- **Phases:** Charter: skipped — scoped from owner request & `EPIC-060` follow-up · Discover: skipped — OS/GPU APIs documented in Design Guide · De-risk: skipped — stdlib-only, zero paid/external dependency · Decisions: embedded in `EPIC-061A` (`OPT-B` vs `OPT-A`/`OPT-C`) · Tracking: written (`TRACKING.md`).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** Follows [EPIC-060](../EPIC-060_vidkit-bounded-memory-streaming/README.md) (bounded memory baseline).

---

## 1. Decisions already made
1. No domain module (`project_scene_builder`, `parallel_scene_renderer`, `stem_accumulator_mixer`) should hardcode `96 MiB`, `30 s`, or `min(4, cpu)` — resource allocation moves to `vidkit/runtime/` behind `ResourceBroker`.
2. Zero new third-party pip dependencies (Windows `GlobalMemoryStatusEx` via `ctypes`; Linux `/proc/meminfo` + cgroup v2; optional GPU via `nvidia-smi` with safe CPU fallback).

## 2. Goals — measurable
| Metric | Today (2026-12-31) | When the epic is done |
| :--- | :-: | :--- |
| Places hardcoding RAM/worker magic numbers | 3+ (`project_scene_builder`, `stem_accumulator_mixer`, `parallel_scene_renderer`) | `0` (all delegated to `ResourceBroker`) |
| Supported OS/RAM/GPU profiles | Windows-tuned manual flags | Windows (`spawn`) + Linux (`fork`/cgroup v2) · 8 / 16 / 32 GB+ · CPU & discrete GPU |
| Allocation observability | Silent magic defaults | Single structured log line with `Allocation.reason` |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-061A](completed/EPIC-061A_resource-broker-design-and-sa-guide.md) | Design `ResourceBroker` + SA learning guide (`Design` · Reasoning: `High`) | None | 🟢 | ✅ Done (2026-12-31) |
| [EPIC-061B](completed/EPIC-061B_runtime-resource-broker-module.md) | Implement `vidkit/runtime/` contracts, cross-platform `HostResourceProbe` (Win/Linux/cgroup/GPU), and `HostResourceBroker` (`Execution` · Reasoning: `High`) | EPIC-061A | 🟡 | ✅ Done (2026-12-31) |
| [EPIC-061C](completed/EPIC-061C_wire-domain-consumers-to-broker.md) | Wire `project_scene_builder`, `project/impl/runtime`, and `stem_accumulator_mixer` (plain limits via composition root) (`Execution` · Reasoning: `Medium`) | EPIC-061B | 🟡 | ✅ Done (2026-12-31) |
| [EPIC-061F](completed/EPIC-061F_chunked-segment-encode.md) | Chunked / Segment Encode (`segment_seconds` + lossless `concat -c copy`) streaming frames without buffering (`Execution` · Reasoning: `High`) | EPIC-061C | 🔴 | ✅ Done (2026-12-31) |
| [EPIC-061D](completed/EPIC-061D_profile-simulation-and-platform-tests.md) | Profile matrix tests (8 GB / 16 GB / 32 GB, Win/Linux/cgroup, GPU / CPU) + segment-encode real FFmpeg parity & live host smoke test (`Execution` · Reasoning: `Medium`) | EPIC-061F | 🟡 | ✅ Done (2026-12-31) |
| [EPIC-061E](completed/EPIC-061E_redesign-pattern-review.md) | Final independent redesign & pattern review (`Review` · Reasoning: `High`) | EPIC-061D | 🟡 | ✅ Done (2026-12-31 — all 5 findings resolved) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Design | Owner approves `OPT-B` & profile formulas in SA Guide | Owner confirmation in chat |
| Implementation | `vidkit/runtime/` implemented + 3 domain callers wired with zero magic defaults | `061B` & `061C` merged with `<= 400` lines/file, `<= 40` lines/fn |
| Verification | Matrix tests pass for 8/16/32 GB × Win/Linux/cgroup × GPU/CPU + real host run | `061D` test output + `061E` review `Keep` / `APPROVE` |

## 5. Out of scope
- Full daemon scheduler or `multiprocessing.shared_memory` pool (`OPT-C`, reserved for Phase 2 if measured).
- Adding `psutil` or `pynvml` pip dependencies.

## Notes (newest first)
- **2026-12-31** — Scaffolded `EPIC-061` and drafted SA-level design & learning guide (`Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md`).
