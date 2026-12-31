# Resource Broker & Cross-Platform Allocation — Architecture Design & SA Guide

- **Epic:** [EPIC-061](../../../Tasks/epics/EPIC-061_vidkit-resource-broker/README.md)
- **Status:** Draft v0.1 — ready for owner review & approval
- **Audience:** Solo owner (Solutions Architect track) & future `vidkit` executors
- **Scope:** Windows & Linux · 8 GB / 16 GB / 32 GB+ RAM · CPU-only & discrete GPU (CUDA / NVENC / DirectML)

---

## 1. Why Think About This Like a Solutions Architect (SA)?

A developer typically asks: *"How do I fix the `MemoryError` at `image_store.py:50`?"*
A **Solutions Architect (SA)** asks: *"Why is every domain module guessing host RAM using magic numbers (`96 MiB`, `30 s`, `min(4, cpu)`)? What breaks when the same code runs on an 8 GB Windows laptop, a 32 GB workstation, or an 8 GB Linux Docker container?"*

**SA Lesson #1 — Push Infrastructure Decisions Out of Domain Logic (Separation of Concerns):**
- **Domain modules** (`project_scene_builder`, `parallel_scene_renderer`, `stem_accumulator_mixer`) should only describe **their workload**:
  - *"I am about to render N scenes with 2K plates; each active unit peaks at ~35 MB."*
  - *"I am about to mix 57 minutes of audio in chunks."*
- **The Resource Broker** (a single infrastructure module) owns **host reality** and makes the allocation decision:
  - How many **workers** should run concurrently?
  - How many **MB of cache** does each worker get?
  - How large should each **audio chunk** be?
  - Is there enough **VRAM / GPU headroom** to enable hardware acceleration, or should it fall back to CPU?

---

## 2. The Real Hardware Matrix `vidkit` Must Handle

| Dimension | Low Tier | Mid Tier | High Tier | Architecture Trap If Ignored |
| :--- | :--- | :--- | :--- | :--- |
| **OS & Process Model** | Windows (`spawn`) | Windows (`spawn`) / Linux (`fork`) | Linux container (`cgroup v2`) | Windows `spawn` **duplicates** Python + NumPy/OpenCV (~120 MB/worker). A Linux container may report 64 GB host RAM while its cgroup caps it at 8 GB. |
| **RAM** | **8 GB** (~0.7–2 GB free) | **16 GB** (~4–8 GB free) | **32 GB+** (~16+ GB free) | `workers × cache_bytes` exceeds available memory → Windows `MemoryError` / `WinError 1455`; Linux OOM-Killer `SIGKILL (137)`. |
| **GPU** | None / iGPU (CPU) | 4–6 GB VRAM | 8–24 GB VRAM (NVENC/CUDA) | Multiple workers spawning CUDA/NVENC sessions at once can exhaust VRAM even when system RAM looks fine. |
| **Disk** | HDD / tight SSD | SSD | NVMe | A 57-minute `.f32` stem takes ~1.3 GB on disk; streaming avoids RAM crashes, but temp space must still be considered. |

> **SA Lesson #2 — Never Trust `TotalRAM` Alone**
> - `TotalRAM` is a **static vanity metric**. On an 8 GB laptop running a browser and an IDE, `AvailableRAM` can easily drop to **0.7 GB**.
> - On Linux Docker/CI, **always take `min(host_available_ram, cgroup_remaining_ram)`** (`/sys/fs/cgroup/memory.max - memory.current`).
> - On Windows, in addition to `ullAvailPhys`, **always check `ullAvailPageFile`** (the Windows commit limit). `WinError 1455` and `MemoryError` happen when the **commit charge hits the pagefile ceiling**, even if some physical RAM is still free.

---

## 3. Target Architecture (UML Diagrams)

### 3.1 UML Class Diagram (`vidkit/runtime/`)

```mermaid
classDiagram
    direction TB

    class HostCapacity {
        <<value object>>
        +str os_name
        +int cpu_cores
        +int total_ram_bytes
        +int available_ram_bytes
        +str? gpu_name
        +int gpu_vram_free_bytes
        +int gpu_sessions_max
    }

    class WorkloadSpec {
        <<value object>>
        +str name
        +int per_worker_base_bytes
        +int unit_peak_bytes
        +bool wants_gpu
        +int min_workers
        +int? max_workers_cap
    }

    class Allocation {
        <<value object>>
        +int workers
        +int cache_bytes
        +float chunk_seconds
        +bool use_gpu
        +str reason
    }

    class HostResourceProbe {
        <<interface>>
        +snapshot()* HostCapacity
    }

    class AllocationPolicy {
        <<interface>>
        +decide(capacity: HostCapacity, spec: WorkloadSpec, reserved_bytes: int)* Allocation
    }

    class ResourceBroker {
        <<interface>>
        +allocate(spec: WorkloadSpec)* Allocation
        +admit(spec: WorkloadSpec)* ContextManager~Allocation~
    }

    class WindowsMemoryProbe {
        +snapshot() HostCapacity
    }

    class LinuxCgroupProbe {
        +snapshot() HostCapacity
    }

    class NvidiaSmiGpuProbe {
        +probe_free_vram() tuple
    }

    class DefaultHostProbe {
        -HostResourceProbe _memory
        -NvidiaSmiGpuProbe _gpu
        +snapshot() HostCapacity
    }

    class StandardAllocationPolicy {
        -float _headroom_ratio
        -int _emergency_floor_bytes
        +decide(capacity, spec, reserved_bytes) Allocation
    }

    class HostResourceBroker {
        -HostResourceProbe _probe
        -AllocationPolicy _policy
        -int _reserved_bytes
        +allocate(spec: WorkloadSpec) Allocation
        +admit(spec: WorkloadSpec) ContextManager~Allocation~
    }

    class ProjectSceneBuilder {
        -ResourceBroker _broker
    }

    class ParallelSceneRenderer {
        -ResourceBroker _broker
    }

    class StemAccumulatorMixer {
        -float _chunk_seconds
        -int _workers
    }

    HostResourceProbe <|.. DefaultHostProbe : implements
    HostResourceProbe <|.. WindowsMemoryProbe : implements
    HostResourceProbe <|.. LinuxCgroupProbe : implements
    DefaultHostProbe o-- HostResourceProbe : delegates memory
    DefaultHostProbe o-- NvidiaSmiGpuProbe : optional GPU

    AllocationPolicy <|.. StandardAllocationPolicy : implements
    ResourceBroker <|.. HostResourceBroker : implements

    HostResourceBroker o-- HostResourceProbe : uses
    HostResourceBroker o-- AllocationPolicy : uses
    HostResourceBroker ..> WorkloadSpec : reads
    HostResourceBroker ..> Allocation : creates
    HostResourceProbe ..> HostCapacity : returns

    ProjectSceneBuilder --> ResourceBroker : depends on
    ParallelSceneRenderer --> ResourceBroker : depends on
    ProjectSceneBuilder ..> StemAccumulatorMixer : passes plain limits
```

### 3.2 UML Sequence Diagram (Admission Control Lifecycle)

```mermaid
sequenceDiagram
    actor Caller as Domain Module (e.g. StemAccumulatorMixer)
    participant Broker as HostResourceBroker
    participant Probe as DefaultHostProbe
    participant Policy as StandardAllocationPolicy

    Caller->>Broker: with broker.admit(WorkloadSpec)
    activate Broker
    Broker->>Probe: snapshot()
    Probe-->>Broker: HostCapacity(os, cpu, avail_ram, gpu_vram)
    Broker->>Policy: decide(capacity, spec, reserved_bytes)
    Policy-->>Broker: Allocation(workers, cache_bytes, chunk_s, use_gpu, reason)
    Broker->>Broker: reserved_bytes += estimated_cost
    Broker-->>Caller: yield Allocation
    Caller->>Caller: Execute phase within allocated limits
    Note over Caller,Broker: On normal exit OR exception (__exit__)
    Broker->>Broker: reserved_bytes -= estimated_cost
    deactivate Broker
```

### 3.3 Component Diagram (Module Boundaries & Provided/Required Ports)

```mermaid
flowchart TB
    subgraph Core["vidkit.core (Shared Kernel)"]
        Reporter["«interface»<br/>Reporter"]
        Cancel["«component»<br/>CancellationToken"]
    end

    subgraph Domain["Domain Components (No OS / RAM logic)"]
        direction LR
        Proj["«component»<br/>vidkit.project<br/>(ProjectSceneBuilder)"]
        Render["«component»<br/>vidkit.render<br/>(ParallelSceneRenderer)"]
        Media["«component»<br/>vidkit.media<br/>(StemAccumulatorMixer)"]
    end

    subgraph Runtime["vidkit.runtime (New Infrastructure Component)"]
        direction TB
        IBroker(["«interface»<br/>ResourceBroker"])
        IProbe(["«interface»<br/>HostResourceProbe"])
        IPolicy(["«interface»<br/>AllocationPolicy"])
        Broker["«component»<br/>HostResourceBroker"]
        Policy["«component»<br/>StandardAllocationPolicy"]
        Adapters["«component»<br/>DefaultHostProbe<br/>(Win / Linux+cgroup / GPU)"]
    end

    subgraph OS["Host OS & Hardware"]
        WinAPI["Win32 API<br/>GlobalMemoryStatusEx"]
        LinuxFS["Linux /proc/meminfo<br/>+ cgroup v2"]
        GPU["NVIDIA Driver<br/>(nvidia-smi, optional)"]
    end

    Proj -- "uses" --> IBroker
    Render -- "uses" --> IBroker
    Proj -. "passes plain limits" .-> Media
    Proj -. "progress / logs" .-> Reporter
    Render -. "checks stop" .-> Cancel
    Media -. "checks stop" .-> Cancel

    Broker -. "realizes" .-> IBroker
    Policy -. "realizes" .-> IPolicy
    Adapters -. "realizes" .-> IProbe
    Broker --> IPolicy
    Broker --> IProbe

    Adapters --> WinAPI
    Adapters --> LinuxFS
    Adapters -. "optional, fail-safe" .-> GPU
```

> **Reading the boundary rule (Clean Architecture / Dependency Rule):**
> Notice that every arrow from **Domain** points inward to the **interface** `ResourceBroker` (`IBroker`), never to `HostResourceBroker` or `Host OS & Hardware`. Only `vidkit.runtime` knows about Win32, `/proc/meminfo`, cgroup v2, or `nvidia-smi`. *(In code, `vidkit.project` acts as the composition root and passes plain `chunk_seconds` / `max_workers` limits into `StemAccumulatorMixer` so `vidkit.media` stays strictly free of `vidkit.runtime` per `test_dependencies.py`.)*

---

## 4. Clean Contracts & Data Model

Place this in a small, focused module **`tools/vidkit/vidkit/runtime/`** (keep it out of `project/` and `media/`):

### 4.1 Value Objects (`models/resources.py`)
```python
@dataclass(frozen=True)
class HostCapacity:
    os_name: str                    # "windows" | "linux" | "other"
    cpu_cores: int
    total_ram_bytes: int
    available_ram_bytes: int        # min(phys, commit) on Win; min(MemAvailable, cgroup) on Linux
    gpu_name: str | None = None
    gpu_vram_free_bytes: int = 0
    gpu_sessions_max: int = 0       # safe concurrent NVENC/CUDA sessions

@dataclass(frozen=True)
class WorkloadSpec:
    name: str                       # "picture_cache" | "video_render" | "audio_mix"
    per_worker_base_bytes: int      # Python + libs baseline (higher for Windows spawn)
    unit_peak_bytes: int            # Peak RAM per active unit (e.g. 1 scene / 1 chunk)
    wants_gpu: bool = False
    min_workers: int = 1
    max_workers_cap: int | None = None

@dataclass(frozen=True)
class Allocation:
    workers: int
    cache_bytes: int
    chunk_seconds: float
    use_gpu: bool
    reason: str                     # Human-readable explanation for logs
```

### 4.2 Contracts (`contracts/resource_broker.py`)
- `HostResourceProbe(ABC)`:
  - `snapshot(self) -> HostCapacity` — reads live host capacity.
- `ResourceBroker(ABC)`:
  - `allocate(self, spec: WorkloadSpec) -> Allocation` — computes a safe budget for a workload.
  - `admit(self, spec: WorkloadSpec) -> AbstractContextManager[Allocation]` — reserves the allocation while active and releases it on exit (**admission control seam**).

> **SA Lesson #3 — Design for Observability (`reason: str`)**
> When someone on an 8 GB laptop asks *"why did it only use 1 worker today?"*, one clear log line answers immediately:
> `resource allocation [video_render]: workers=1 cache=48MiB gpu=off — constrained by available RAM (704 MiB < 1536 MiB safe floor)`
> Good observability removes guesswork in production.

### 4.3 Design Patterns & Architectural Patterns Used

Here is the exact pattern map so you can connect each SA concept to real code:

| Pattern | Role in `vidkit/runtime/` | Concrete Benefit |
| :--- | :--- | :--- |
| **Resource Broker / Scheduler** *(Architectural)* | `ResourceBroker` mediates between workloads (`video_render`, `picture_cache`, `audio_mix`) and host hardware. | Removes magic numbers from domain code; one place controls the global budget. |
| **Ports & Adapters (Hexagonal) / Adapter** *(Structural)* | `HostResourceProbe` is the port (ABC); Windows (`GlobalMemoryStatusEx`), Linux (`/proc/meminfo` + cgroup v2), and GPU (`nvidia-smi`) probes are adapters. | Cross-platform support without `if sys.platform` scattered everywhere. Adding macOS or AMD later means adding one adapter. |
| **Dependency Injection (IoC)** *(Architectural)* | Domain classes accept `broker: ResourceBroker \| None = None` in `__init__()`. | Easy unit testing: inject a fake `HostResourceProbe` for 8 GB, 16 GB, 32 GB, or cgroup limits. |
| **Strategy Pattern** *(Behavioral)* | Allocation math sits behind a policy function/class separate from hardware probing. | You can tune formulas (e.g., 65% vs 75% headroom) without touching OS sensor code. |
| **Admission Control (RAII / Context Manager)** *(Concurrency)* | `broker.admit(spec)` reserves budget on entry and always releases it on exit (`__exit__`). | Prevents budget leaks on exceptions and gives us a clean hook for Phase 2 dynamic backpressure. |
| **Immutable Value Objects** *(DDD / Tactical)* | `HostCapacity`, `WorkloadSpec`, and `Allocation` use `@dataclass(frozen=True)`. | Thread-safe by default; no accidental mutation between workers. |
| **Graceful Degradation (Null Object)** *(Resilience)* | Missing `nvidia-smi` or GPU error returns `gpu_name=None, gpu_vram_free_bytes=0` instead of crashing. | CPU-only laptops work out of the box with zero special-case branching in callers. |

> **Why not a Singleton or global state?**
> A global `RESOURCE_BROKER = HostResourceBroker()` hides dependencies and breaks test isolation. Injecting it via constructor keeps every module explicit, deterministic, and easy to swap.

### 4.4 Class-by-Class & Attribute Breakdown (Why Each One Exists)

#### A. Value Objects (Immutable Data)

| Class | Attribute | What It Holds | Why We Need It |
| :--- | :--- | :--- | :--- |
| **`HostCapacity`** | `os_name` | `"windows"`, `"linux"`, or `"other"` | Selects process overhead (`spawn` costs ~120 MiB vs `fork` ~40 MiB). |
| | `cpu_cores` | Logical CPU core count | Caps parallelism so we never oversubscribe the CPU (we leave 1 core for FFmpeg/OS). |
| | `total_ram_bytes` | Physical RAM installed (8/16/32 GB) | Context for logs and sanity checks; **never** used directly to budget workers. |
| | `available_ram_bytes` | True usable RAM right now | Prevents crashes: `min(ullAvailPhys, ullAvailPageFile)` on Windows; `min(MemAvailable, cgroup_remaining)` on Linux. |
| | `gpu_name` | GPU model string or `None` | Observability + signals whether a discrete GPU exists at all. |
| | `gpu_vram_free_bytes` | Free VRAM in bytes (`0` if CPU-only) | Decides whether GPU acceleration is safe and how many GPU workers fit in VRAM. |
| | `gpu_sessions_max` | Safe concurrent GPU sessions (e.g. 2–3) | Consumer NVIDIA cards cap concurrent NVENC sessions even when VRAM is free. |
| **`WorkloadSpec`** | `name` | `"picture_cache"`, `"video_render"`, `"audio_mix"` | Identifies the caller in logs and policy tuning. |
| | `per_worker_base_bytes` | Fixed RAM per worker (Python + libs) | Models real worker startup cost so 4 workers don't silently eat 500 MB before doing any work. |
| | `unit_peak_bytes` | Peak RAM for 1 active scene or chunk | Scales budget with real asset size (e.g. 2K plates vs 4K plates). |
| | `wants_gpu` | `True` if this workload can use a GPU | Lets audio-only work ignore GPU checks while rendering/encoding opts in. |
| | `min_workers` | Lower bound (usually `1`) | Guarantees forward progress even under severe memory pressure. |
| | `max_workers_cap` | Optional upper bound (`int \| None`) | Prevents pointless over-parallelism on huge 64-core servers where disk I/O bottlenecks first. |
| **`Allocation`** | `workers` | Approved parallel worker count | Single source of truth telling the caller how many workers to spawn. |
| | `cache_bytes` | Approved cache ceiling per worker | Replaces the hardcoded `96 MiB` inside `BoundedPictureCache`. |
| | `chunk_seconds` | Approved audio chunk length (seconds) | Replaces the hardcoded `30.0 s` inside `StemAccumulatorMixer`. |
| | `use_gpu` | `True` to enable GPU, `False` for CPU | Explicit, testable switch with graceful CPU fallback. |
| | `reason` | Human-readable decision summary | Makes slow runs immediately explainable in logs (e.g. *"constrained by free commit memory"*). |

#### B. Interfaces (ABCs / Ports)

| Interface | Method | Why We Need It |
| :--- | :--- | :--- |
| **`HostResourceProbe`** | `snapshot() -> HostCapacity` | Separates OS/hardware reading from decision logic; lets tests inject fake 8 GB / 16 GB / 32 GB / cgroup hosts. |
| **`AllocationPolicy`** | `decide(capacity, spec, reserved_bytes) -> Allocation` | Separates the **math/rules** from OS probing so we can tune policies (conservative vs aggressive) without touching sensors. |
| **`ResourceBroker`** | `allocate(spec)` / `admit(spec)` | The single public boundary domain modules depend on. `admit()` adds reservation + guaranteed release (`__exit__`). |

#### C. Concrete Implementations (Adapters, Strategy & Broker)

| Class | Private Attributes | Responsibility & Why We Need It |
| :--- | :--- | :--- |
| **`WindowsMemoryProbe`** | *(none)* | Calls Win32 `GlobalMemoryStatusEx` via `ctypes` (stdlib, no `psutil`) to read **both** physical RAM and commit/pagefile headroom. |
| **`LinuxCgroupProbe`** | *(none)* | Reads `/proc/meminfo` (`MemAvailable`) and cgroup v2 (`memory.max`, `memory.current`) so Docker/CI containers never over-allocate. |
| **`NvidiaSmiGpuProbe`** | *(none)* | Runs `nvidia-smi` with a short timeout (2 s). On failure or missing binary, returns `(None, 0, 0)` so CPU-only hosts never crash. |
| **`DefaultHostProbe`** | `_memory`, `_gpu` | Composes the right OS memory probe with the optional GPU probe behind a single `HostResourceProbe` interface. |
| **`StandardAllocationPolicy`** | `_headroom_ratio` (`0.65`), `_emergency_floor_bytes` (`1.2 GiB`) | Implements the safe worker/cache/chunk/GPU formulas. Keeping ratios as constructor fields makes tuning easy and testable. |
| **`HostResourceBroker`** | `_probe`, `_policy`, `_reserved_bytes` | Coordinates snapshot → policy → reservation tracking. `_reserved_bytes` tracks active in-flight allocations (guarded by a lock) so concurrent phases don't double-spend the same RAM. |

#### D. Domain Consumers (Injected Callers)

| Class | Injected Attribute | What Changes |
| :--- | :--- | :--- |
| **`ProjectSceneBuilder`** | `_broker: ResourceBroker` | Requests `picture_cache` allocation instead of hardcoding `96 * 2**20`. |
| **`ParallelSceneRenderer`** | `_broker: ResourceBroker` | Requests `video_render` allocation (workers + GPU flag) instead of guessing from `cpu_count`. |
| **`StemAccumulatorMixer`** | `_broker: ResourceBroker` | Requests `audio_mix` allocation (`workers` + `chunk_seconds`) instead of hardcoding `30.0` / `min(4, cpu)`. |

### 4.5 Job Lifecycle, `Reporter`, and `CancellationToken` (Avoiding a God Object)

Three common SA questions come up as soon as a broker enters the picture:

1. **Do domain modules depend on `HostResourceBroker`?**
   **No.** They depend **only on the abstract `ResourceBroker` interface** (Dependency Inversion Principle). Tests inject a fake broker; Phase 2 can swap in a dynamic broker with zero changes to domain code.

2. **How does the broker know when a job is done?**
   Through Python's **context manager (RAII / Lease)** pattern:
   ```python
   with broker.admit(spec) as alloc:
       run_phase(workers=alloc.workers, cache_bytes=alloc.cache_bytes)
   # __exit__ always runs here — success, exception, or cancellation —
   # so reserved budget is guaranteed to be released immediately.
   ```
   We avoid manual `broker.release()` or `notify_done()` callbacks because callers forget them on error paths.

3. **Where do `progress` and `cancel token` live?**
   **Keep them separate from `ResourceBroker`** to obey the **Single Responsibility Principle (SRP)** and avoid building a God Object:

   | Concern | Owner | Role |
   | :--- | :--- | :--- |
   | Capacity & admission | **`ResourceBroker`** (`vidkit/runtime/`) | Decides `workers`, `cache_bytes`, `chunk_seconds`, `use_gpu`; reserves and releases budget via `admit()`. |
   | Progress & logs | **`Reporter`** (existing `vidkit.core.Reporter`) | Prints timestamps, progress bars, `Allocation.reason`, and warnings. |
   | Cooperative stop | **`CancellationToken`** (tiny `threading.Event` wrapper) | Exposes `cancel(reason)`, `is_cancelled`, and `raise_if_cancelled()`; domain checks it between scenes or audio chunks. |

   In Phase 2, if a background memory monitor ever detects critical RAM pressure, it simply calls `token.cancel("critical RAM")` so workers exit cleanly instead of getting hard-killed (`SIGKILL` / `MemoryError`).

---

## 5. Allocation Formulas (8 GB / 16 GB / 32 GB+ & GPU)

### 5.1 Safe RAM Budget (Headroom)
Never allocate 100% of `available_ram_bytes`.
- **`safe_budget = int(available_ram_bytes * 0.65)`** (leaves 35% headroom for the OS, FFmpeg subprocesses, browser, and brief spikes).
- **Emergency Floor:** if `available_ram_bytes < 1.2 GiB` → force `workers = 1`, `cache_bytes = 32 MiB`, `chunk_seconds = 15.0`.

### 5.2 Worker Count Formula (`video_render` & `audio_mix`)
$$\text{worker\_cost} = \text{base\_overhead} + \text{unit\_peak} + \text{per\_worker\_cache}$$
- **Windows (`spawn`):** `base_overhead ≈ 120 MiB` (each worker loads Python + NumPy/OpenCV/Pillow from scratch).
- **Linux (`fork`):** `base_overhead ≈ 40 MiB` (copy-on-write shares read-only pages, with buffer for Python refcount churn).
- Memory-bound workers: `ram_workers = max(1, (safe_budget - main_reserve) // worker_cost)`.
- CPU-bound workers: `cpu_workers = max(1, cpu_cores - 1)` (leave 1 core for FFmpeg mux and OS responsiveness).
- Final result: `workers = clamp(min(ram_workers, cpu_workers, spec.max_workers_cap), spec.min_workers, ...)`.

### 5.3 Example Profiles (`video_render` with 2K plates)

| Machine Profile | Typical `AvailableRAM` | `safe_budget` (65%) | `workers` | `cache_bytes`/worker | Audio `chunk_seconds` | GPU Policy |
| :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| **8 GB laptop (current host)** | ~0.7–2.0 GB | ~0.45–1.3 GB | **`1`** | `32–48 MiB` | `15–30 s` | Enable only if free VRAM ≥ 1.5 GB (max 1 session) |
| **16 GB laptop/desktop** | ~5–8 GB | ~3.2–5.2 GB | **`2–4`** | `64–96 MiB` | `30–60 s` | Enable if free VRAM ≥ 2 GB (max 2 sessions) |
| **32 GB+ workstation** | ~16–24 GB | ~10–15 GB | **`4–8`** | `128–256 MiB` | `60–120 s` | Enable up to VRAM / NVENC session cap (2–3 sessions) |

### 5.4 Discrete GPU / VRAM Policy
- **Never assume a GPU exists.** Probe optionally using `nvidia-smi --query-gpu=name,memory.free --format=csv,noheader,nounits` with a short timeout (e.g. 2 s), and fail safe to CPU on any error.
- Enable `use_gpu=True` only when `spec.wants_gpu=True` and `gpu_vram_free_bytes >= 1.5 GiB`.
- Cap concurrent GPU workers by `min(gpu_vram_free // 1.5 GiB, gpu_sessions_max)` because consumer NVIDIA GPUs cap concurrent NVENC sessions.

### 5.5 Chunked / Segment Encode Policy (Fixing FFmpeg `ENOMEM -12`)
Evidence from `TASK-046` (2026-12-31) proved that even after Python RAM was bounded (`EPIC-060`), feeding a full **57-minute (`34,177` frames + `656 MB` WAV + `1,223` SRT cues)** video into **one single FFmpeg process** triggers **`ENOMEM (-12)`** inside FFmpeg at ~60–75% on a 7.71 GB RAM laptop (`h264_qsv` 25,476; `libx264` 21,510; `ffv1` 20,460).

**Solution — Bounded Segment Encode + Lossless Concat:**
1. Add `segment_seconds: float | None` to `Allocation` (returned by `ResourceBroker` for `video_render`):
   - **8 GB laptop (low free RAM):** `segment_seconds = 300.0` (5-minute segments)
   - **16 GB host:** `segment_seconds = 600.0` (10-minute segments)
   - **32 GB+ workstation:** `segment_seconds = None` (single-shot encode is fine)
2. Encode **video-only** segments (each into its own fresh FFmpeg process that exits and returns 100% of its memory to the OS between segments), reusing `build/cache/scenes` when enabled.
3. Stitch all segments losslessly with **`ffmpeg -f concat -safe 0 -i list.txt -i mix.wav -i subs.srt -c:v copy -c:a aac -c:s srt`** (zero re-encoding, tiny memory footprint).
4. **Bonus resilience:** If a 57-minute encode stops on segment 8 of 12, segments 1–7 stay on disk and can resume instead of restarting from frame 0.

---

## 6. Trade-off Analysis (ADR Style)

| Option | Approach | Pros | Cons | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **OPT-A (Manual env flag)** | Users set `VIDKIT_LOW_RAM=1` | Trivial to build | Humans forget; cannot react when free RAM drops | ❌ Reject |
| **OPT-B (Stdlib `ResourceBroker`, phase-start allocation)** | New `vidkit/runtime/` module reads OS/cgroup/GPU capacity using stdlib only, computes `Allocation`, injected into 3 callers | Simple, testable, zero new pip deps, cross-platform Win/Linux, clean seams | Does not dynamically pause mid-scene if another app suddenly eats RAM | ✅ **Recommended (Phase 1)** |
| **OPT-C (Dynamic daemon + shared memory pool)** | Background RSS monitor + `multiprocessing.shared_memory` for decoded plates | Maximum throughput on 32 GB+ | High complexity, risky Windows shared-memory leak on crashes, overkill right now | ⏭ Phase 2 (only if measured) |

> **SA Lesson #4 — Evolvable Architecture**
> Ship **OPT-B** today, but design the seam (`ResourceBroker.admit(...)`) so upgrading to **OPT-C** (shared memory or dynamic backpressure) later only replaces the implementation inside `vidkit/runtime/impl/` — **zero changes to domain code**.

---

## 7. SA Self-Check Questions
Before approving `EPIC-061B`, try answering these three questions:
1. Why must Windows check **both** `ullAvailPhys` and `ullAvailPageFile` in `GlobalMemoryStatusEx`?
2. If `vidkit` runs inside a Docker container capped at 8 GB on a 64 GB host, what goes wrong if you only read `/proc/meminfo`?
3. If you later swap `StandardCueDecoder` for a Rust or GPU decoder, which contracts change and which stay untouched?

---

## 8. Pit of Success & Mechanical Enforcement (Why Docs Alone Fail)

Even a clean `ResourceBroker` fails over time if a new feature (or a fresh AI session) forgets to call it and falls back to `os.cpu_count()` or hardcoded MB limits.

To enforce the architecture mechanically (*Mechanism over memory*):

```mermaid
flowchart LR
    API["Ring 1: Pit of Success API<br/>Resource-bound factories accept<br/>typed Allocation / ResourceBroker"] --> Net["Ring 2: AST Architecture Guard<br/>test_resource_allocation_guard.py<br/>blocks new os.cpu_count / sched_getaffinity"]
    Net --> Rule["Ring 3: AI & Developer Rules<br/>vidkit-code-rules.md §11<br/>+ vidkit-dev/SKILL.md"]
```

1. **Ring 1 — Make Intent Visible in Types (`encoder_for_allocation`):**
   Resource-bound entry points expose typed `Allocation` factories (`encoder_for_allocation(allocation, ...)`) so readers immediately see that worker count, cache bytes, chunk size, and segment length come from `ResourceBroker`.
2. **Ring 2 — Mechanical AST Guard (`tests/module/architecture/test_resource_allocation_guard.py`):**
   Scans `tools/vidkit/vidkit/` and **fails CI/tests** if any file outside `vidkit/runtime/` and a shrinking legacy allowlist calls `os.cpu_count()` or `os.sched_getaffinity()`.
3. **Ring 3 — Discoverable Rules (`.agents/rules/vidkit-code-rules.md` §11 & `vidkit-dev/SKILL.md`):**
   Every future AI session reads the rule automatically before editing `tools/vidkit/`, so it never has to hunt for `EPIC-061`.

---

## 9. Production Lessons Learned (`VP-907_vi`, 2026-12-31)

Real runs on a **7.71 GB RAM laptop (`i5-1145G7`, 4C/8T, ~960–1180 MiB free RAM)** uncovered five practical SA lessons now enforced in code:

### 9.1 Three-Tier OOM Defense Model
Software cannot invent RAM beyond physical + pagefile limits, so it must defend in three layers:
1. **Prevention:** `ResourceBroker` drops to `workers=1`, `cache=32 MiB`, `chunk=15 s`, `segment=300 s`, streams frames/audio instead of buffering, and releases finished scene caches.
2. **Resilience / Resume:** `SegmentedFfmpegEncoder` writes video-only segments to a persistent `.<stem>_segments` folder (deleted only after lossless `concat -c copy` succeeds) guarded by `manifest.json` (`width`, `height`, `fps`, `frames`, `seg_frames`, `codec`, `profile`, `zones`). Mismatched manifests wipe stale segments automatically.
   - *Trade-off:* iterator-based resume skips FFmpeg encoding only; skipping frame *rendering* requires a seekable `RangeFrameSource` API.
3. **Graceful Fail:** On Windows, a dying FFmpeg pipe may raise `OSError(errno.EINVAL)` instead of `BrokenPipeError`. `FfmpegEncoder` catches `EPIPE`/`EINVAL` **strictly around `proc.stdin.write(raw)`** (never masking generator errors) and surfaces the real exit code + `stderr`. At the CLI boundary, `cli.py` catches Python `MemoryError` and exits `1` with actionable resume guidance.

### 9.2 Per-Scene Cache Lifecycle & Shared-Cache Thrashing
- **Root cause of `task-4566`:** `ParallelSceneRenderer` cleared caches after each chunk, but `FrameSceneRenderer` (`workers=1`) never called `clear_cache()` across 646 child scenes inside `SequentialScene`.
- **Fix:** `SequentialScene.release_before(frame_index)` uses a **monotonic cursor (`_released_up_to`)** to clear each finished scene **exactly once** (keeping the outgoing dissolve join scene alive). Without the monotonic cursor, re-clearing old scenes every 30 frames thrashes the shared `ImageSampler` LRU cache; `gc.collect()` is also gated on newly released scenes only.

### 9.3 Single Source of Truth for FFmpeg/ffprobe Flags (`EPIC-062`)
- **`DEFAULT_FFMPEG_LOGLEVEL = "warning"`** balances clean output with visibility into OOM/timestamp warnings (`error` hides root causes; `info` floods the console).
- **`DEFAULT_FFPROBE_LOGLEVEL = "error"`** keeps machine-parsed JSON stdout clean.
- Centralizing flags in `vidkit/media/impl/ffmpeg_args.py` (including `DEFAULT_AUDIO_KBPS = 192` and `require_executable()`) eliminated 20 duplicated flag literals across 15 files, enforced by `tests/module/architecture/test_ffmpeg_single_source.py` (checking both `list` and `tuple` literals).

### 9.4 Tighter AST Guard Coverage
- `tests/module/architecture/test_resource_allocation_guard.py` now blocks `os.cpu_count`, `os.sched_getaffinity`, `os.process_cpu_count`, `multiprocessing.cpu_count`, and `from ... import ...` aliases outside `vidkit/runtime/`, and fails on stale entries left in `LEGACY_ALLOWLIST`.

### 9.5 Real-World Hardware Observation (Not a Bug)
- On ultrabook CPUs like `i5-1145G7` (15 W TDP), running `workers=1` keeps utilization around ~23% and thermal/power throttling + unplugged battery plans can lower clocks to ~1.1 GHz. Plug in AC power, select *Best performance*, ensure airflow, and reboot periodically if uptime exceeds several days.
