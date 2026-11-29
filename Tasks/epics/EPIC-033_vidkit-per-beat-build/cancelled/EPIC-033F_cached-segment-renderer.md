# EPIC-033F — Bộ dựng lấy khung từ đệm cho beat không đổi và chỉ vẽ phần còn lại, trong một nhóm tiến trình

**Hủy (2026-11-29):** cổng [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 không đạt: tiết kiệm ước lượng khi sửa một beat là 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 % ([số đo](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md) §3). Giữ tệp làm hồ sơ; làm tiếp cần một thiết kế mới.

**Status:** ❌ Cancelled (2026-11-29; cổng D-188 §3.6 không đạt)
**Task type:** Execution
**Reasoning demand:** Medium — sửa vòng chia khối có sẵn để nhận danh sách khoảng; ghép theo thứ tự khung.
**Readiness:** Blocked — đã hủy.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — sai thứ tự khung hay mở nhiều nhóm tiến trình làm mất lợi ích.
**Size:** M
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-033C, EPIC-033D, EPIC-033E; [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.4, §3.5

---

## 1. Context and problem

### 1.1 Context
`render/impl/frame_scene_renderer.py` `_raw` vẽ mọi khung; `render/impl/parallel_scene_renderer.py` `_raw` (dòng 88 trở đi) mở một `ProcessPoolExecutor` và một lần chia sẻ ảnh (`self._sharer.sharing`) cho cả lần dựng, chia khối `self._chunk` khung. Người rà D-188 lưu ý: mở một nhóm mỗi khoảng sẽ ăn hết thời gian tiết kiệm.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bộ dựng chỉ biết vẽ mọi khung | Không có cách vẽ một phần | VK-103 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.4, §3.5 | Authoritative | Accepted |
| `tools/vidkit/vidkit/render/impl/frame_scene_renderer.py` | `frames`, `_raw`, `_reported`, `render` (dòng 40 đến 60) | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | `_start`, `_chunk`, `_result`, `_raw` | Authoritative | `bf8938bc` |
| `render.SegmentCache`, `render.Segment` | sau EPIC-033C | Authoritative | sau C |
| `tools/vidkit/tests/fakes/doubles.py` | bộ mã hóa giả (nếu có) | Reference | `bf8938bc` |

### 1.4 Scope
- **In-scope:** `raw_plan` ở hai bộ dựng; `render/impl/cached_segment_renderer.py` (mới), xuất ở `vidkit/render/__init__.py`; test `tests/module/render/test_cached_segment_renderer.py`.
- **Out-of-scope:** nối vào `video-build` (G).
- **Invariants to preserve:** `_raw` và `render` cũ không đổi; `raw_plan` với một khoảng `[(0, frames)]` cho cùng byte như `_raw`; `render` chỉ nhập `core`, `scene`; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng byte | Byte đưa vào bộ mã hóa giả giống hệt khi không đệm, ở 1 và 2 worker | PRB-1 |
| CR-2 | Chỉ vẽ phần cần | Lần thứ hai không đổi gì: 0 khung thuần được vẽ; đổi một beat: chỉ beat đó và hai vùng chuyển cảnh kề được vẽ | PRB-1 |
| CR-3 | Một nhóm | `ProcessPoolExecutor` được tạo đúng một lần mỗi lần dựng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `raw_plan` ở hai bộ dựng vẽ đúng các khoảng, theo thứ tự, một nhóm tiến trình. (CR-3)
- [ ] 2. `CachedSegmentRenderer` cho byte giống hệt khi không đệm (CR-1), lần hai đọc hết từ đệm, đổi một beat chỉ vẽ lại phần đó (CR-2).
- [ ] 3. Đoạn trong đệm hỏng (số khung sai) thì beat đó được vẽ lại, video vẫn đúng. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-188 §3.4.
- **Rationale:** D-188 §2; một nhóm tiến trình theo lời rà vòng 1.
- **Decision / authority reference:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `FrameSceneRenderer` | `raw_plan(self, scene, ctx, ranges)`: với mỗi `(first, count)` trả `frame.convert("RGB").tobytes()` của `self.frames(scene, ctx, first, count)` | Bản một tiến trình |
| 2 | `ParallelSceneRenderer` | `raw_plan`: giống `_raw` (một `sharing`, một `ProcessPoolExecutor`, cùng `_clear_caches`, `_sendable`), nhưng vòng `for first in range(0, total, self._chunk)` thay bằng vòng qua từng `(a, n)` của `ranges` rồi chia khối `self._chunk` trong `[a, a + n)`; giữ hàng đợi `pending` như cũ. Tách phần chung với `_raw` ra hàm nhỏ để mỗi hàm ≤ 40 dòng; `_raw` gọi `raw_plan(scene, ctx, [(0, total)])` | Một nhóm |
| 3 | `cached_segment_renderer.py` | `class CachedSegmentRenderer(FrameSceneRenderer)`: `__init__(self, inner, cache, segments, stopwatch)`; `_raw(scene, ctx)`: (a) với mỗi đoạn có `key`, `path = cache.get(key)`, `frames = cache.read(path, scene.composition, seg.count)` nếu có; (b) `todo = [(s.first, s.count) for s in segments if không có frames]`; (c) `drawn = inner.raw_plan(scene, ctx, todo)`; (d) duyệt `segments` theo thứ tự: có `frames` thì `yield from frames`; không thì lấy `seg.count` khung từ `drawn` (dùng `itertools.islice`), nếu `seg.key` có thì `yield from cache.put(seg.key, iter(khung đó), scene.composition, seg.count)`, không thì `yield from` thẳng; in `"<tên>: cached"` hay `"<tên>: rendered"` qua `ctx.reporter.info`. Trường `stats` (dict `cached`, `rendered`) để G ghi vào manifest | Bộ dựng có đệm |
| 4 | `test_cached_segment_renderer.py` | Dựng một `SequentialScene` nhỏ ba cảnh (16 × 9, 10 fps) với lớp giả vẽ màu theo thời gian và một chuyển cảnh, `Segment` tay, `LosslessSegmentCache` trên thư mục tạm, bộ mã hóa giả ghi byte (viết trong test nếu `tests/fakes` không có). Test: `test_bytes_match_an_uncached_render` (1 và 2 worker); `test_second_run_draws_no_pure_frame`; `test_changing_one_beat_draws_it_and_its_joins_only` (đếm khung mà lớp giả vẽ); `test_one_pool_per_build` (giả `ProcessPoolExecutor` đếm số lần tạo); `test_a_broken_segment_is_drawn_again`. Docstring nêu `VK-103` | 5 test |
| 5 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** ở 2 worker, lớp giả không đếm được qua tiến trình: đếm bằng số khung `raw_plan` nhận (`sum(n for _, n in todo)`).
- **Stop conditions:** byte khác khi có đệm; không giữ được một nhóm tiến trình mà không đổi `_start`/`_chunk` quá phạm vi (báo Planner).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/render/impl/frame_scene_renderer.py`, `parallel_scene_renderer.py` | `raw_plan` |
| `tools/vidkit/vidkit/render/impl/cached_segment_renderer.py`, `render/__init__.py` | Mới |
| `tools/vidkit/tests/module/render/test_cached_segment_renderer.py` | Mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.render.test_cached_segment_renderer -v` (trong `tools/vidkit`) | `test_one_pool_per_build` OK | Not done | Not done |
| 2 | Cùng lệnh: `python -m unittest tests.module.render.test_cached_segment_renderer -v` | ba test byte và vẽ lại OK | Not done | Not done |
| 3 | `python -m unittest tests.module.render.test_cached_segment_renderer -v` | `test_a_broken_segment_is_drawn_again` OK | Not done | Not done |

- **Independent review:** Pending — [EPIC-033H](EPIC-033H_review-f-to-g.md).

## Notes (written when done)
