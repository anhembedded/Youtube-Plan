# EPIC-061C — Wire Domain Consumers to ResourceBroker

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — clean constructor injection without breaking existing callers
**Readiness:** Blocked — depends on `EPIC-061B`
**Source:** [Resource-Broker-Design-and-SA-Guide.md](../../../../Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md)
**Risk:** 🟡 — keep full backward compatibility for existing constructors and tests.
**Size:** S — wire 3 callers with optional injected `broker: ResourceBroker | None = None`.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-061B](EPIC-061B_runtime-resource-broker-module.md)

---

## 1. Context and problem
Replace scattered hardcoded resource defaults (`96 MiB`, `30 s`, `min(4, cpu)`) with `ResourceBroker.allocate(...)` in `project_scene_builder.py`, `parallel_scene_renderer.py`, and `stem_accumulator_mixer.py` (while honoring explicit caller overrides).

## 2. Acceptance criteria
- [ ] 1. `project_scene_builder.py` gets `BoundedPictureCache` budget from `ResourceBroker` (`picture_cache`).
- [ ] 2. `stem_accumulator_mixer.py` gets default `chunk_seconds` & `max_workers` from `ResourceBroker` (`audio_mix`), honoring explicit args.
- [ ] 3. `parallel_scene_renderer.py` (or worker-resolution entry point) caps default workers via `ResourceBroker` (`video_render`).
- [ ] 4. Emits one clear log line with `Allocation.reason` at build start.

## 3. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | Targeted `vidkit` tests across `project`, `media`, `render` | All pass | Not done | Not done |

- **Independent review:** Required after implementation.
