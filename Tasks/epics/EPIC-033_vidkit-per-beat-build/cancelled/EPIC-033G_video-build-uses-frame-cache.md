# EPIC-033G — `video-build` dùng đệm khung theo beat; đo lại trên một video thật

**Hủy (2026-11-29):** cổng [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 không đạt: tiết kiệm ước lượng khi sửa một beat là 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 % ([số đo](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md) §3). Giữ tệp làm hồ sơ; làm tiếp cần một thiết kế mới.

**Status:** ❌ Cancelled (2026-11-29; cổng D-188 §3.6 không đạt)
**Task type:** Execution
**Reasoning demand:** Medium — nối dây ở một lệnh, ba tùy chọn, một khóa manifest, một lần đo.
**Readiness:** Blocked — đã hủy.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đệm sai mà không kiểm thì video giao sai; có `--verify-frame-cache` và test so byte.
**Size:** M
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-033F; [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.2, §3.4, §4

---

## 1. Context and problem

### 1.1 Context
`project/impl/video_build_cli.py`: `StandardBuildCommand` chọn bộ dựng ở dòng 202 (`self._renderer(options.workers)`) trước khi có `built`; đệm chuyển động dọn ở dòng 179 đến 184 chỉ khi `profile.delivers`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Sửa một beat vẫn vẽ lại cả video | Lệnh dựng chưa dùng đệm khung | VK-103 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.2 (thư mục, trần, dọn), §3.4 (`video-build`), §4 (hàng `VK-103`) | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `add_build_arguments`, `StandardBuildCommand` (dòng 136 đến 231), `run_video_build` | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/render_adapters.py` | `add_motion_arguments`, `motion_settings` (mẫu cho `--frame-cache-gb`), `make_sampler`, `make_blender` | Reference | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | chỗ ghi manifest | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/models/options.py` | `BuildOptions` | Authoritative | `bf8938bc` |
| `tools/vidkit/tests/integration/test_sample_project.py` | dựng dự án mẫu | Reference | `bf8938bc` |

### 1.4 Scope
- **In-scope:** các tệp trên; test `tests/integration/test_frame_cache_build.py`; `SPEC.md` (hàng `VK-103`); `USAGE.md` §2 (ba tùy chọn); `CONTRACTS.md` (cổng `SegmentCache`, khóa manifest `frame_cache`); `docs/modules/render.md`, `media.md`, `project.md`; hướng dẫn `use-vidkit` bước 5; tệp đo `tools/vidkit/docs/benchmarks/2026-12_frame-cache.md`.
- **Out-of-scope:** `video-scene`, `video-make --audio-only`.
- **Invariants to preserve:** `--no-frame-cache` cho video như trước; `--audio-only`, `--lint-only` không đụng đệm; manifest chỉ thêm khóa; bản preview không dọn đệm final; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng | Dự án mẫu: byte vào bộ mã hóa có đệm bằng không đệm | PRB-1 |
| CR-2 | Nhanh hơn | `VP-022_en --quality final`: sửa một beat rồi dựng, thời gian pha vẽ và mã hóa so với không đệm (đo thật) | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-build` dùng đệm mặc định; `--no-frame-cache` tắt; `--frame-cache-gb` đặt trần; `--verify-frame-cache` so và thoát 1 khi khác. (CR-1)
- [ ] 2. Manifest có `frame_cache: {cached, rendered}`. (CR-1)
- [ ] 3. Test tích hợp: dựng mẫu hai lần, lần hai `rendered` chỉ còn vùng chuyển cảnh nếu có; đổi một cảnh thì chỉ cảnh đó và vùng kề được vẽ; byte vào bộ mã hóa giống hệt. (CR-1)
- [ ] 4. Tệp đo có số thật trên `VP-022_en` final: lần đầu, lần không đổi gì, lần sửa một beat. (CR-2)
- [ ] 5. Hàng `VK-103` có trong `SPEC.md`; tài liệu và hướng dẫn ghi tùy chọn mới. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-188 §3.2, §3.4.
- **Rationale:** D-188 §2.
- **Decision / authority reference:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `options.py` `BuildOptions` | Thêm `frame_cache: bool = True`, `frame_cache_gb: float = 20.0`, `verify_frame_cache: bool = False` | Trường |
| 2 | `add_build_arguments` | `--no-frame-cache` (`dest="frame_cache"`, `action="store_false"`), `--frame-cache-gb` (kiểm hữu hạn và ≥ 0 như `--motion-cache-gb`), `--verify-frame-cache`; truyền vào `BuildOptions` ở `run_video_build` | Tùy chọn |
| 3 | `StandardBuildCommand` | Sau `compose_video` và trước khi dựng khung: nếu `options.frame_cache` và không `audio_only`/`lint_only`: `cache = LosslessSegmentCache(project.output / "frame_cache" / profile.quality)`; `segments = beat_segments(built, project, pack, profile, sampler_name, blender_name)`; `renderer_inst = CachedSegmentRenderer(renderer_inst, cache, segments, stopwatch)`. Sau khi dựng: nếu `profile.delivers` thì `cache.prune(int(options.frame_cache_gb * 2**30), pinned=[s.key for s in segments if s.key])`; ghi `renderer_inst.stats` vào manifest dưới `frame_cache` | Nối dây |
| 4 | `--verify-frame-cache` | Dựng bằng bộ dựng thường vào bộ mã hóa giả, đồng thời đọc từng đoạn có trong đệm và so; in `"<tên>: frame <i> differs"` cho chỗ khác đầu tiên; thoát 1 nếu có khác, 0 nếu không; không ghi video | Lệnh kiểm |
| 5 | `test_frame_cache_build.py` | Dự án mẫu ở thư mục tạm (như `test_sample_project.py`), bộ mã hóa giả ghi byte khi có thể tiêm, không thì giải mã MP4 `--encoder cpu` ra khung để so. Test: `test_second_build_reuses_every_pure_frame`; `test_changing_one_scene_redraws_it_and_its_joins`; `test_cached_and_uncached_builds_feed_the_same_bytes`; `test_no_frame_cache_and_audio_only_leave_the_cache_alone`; `test_preview_build_does_not_prune_final_segments`; `test_verify_reports_a_tampered_segment` (sửa một byte trong tệp `.nut` qua một lần ghi lại khác: dùng `put` với khung khác cùng khóa) | 6 test |
| 6 | Tài liệu | `SPEC.md` thêm hàng `VK-103` chép từ D-188 §4; `USAGE.md` §2 ba tùy chọn và "Đệm khung nằm ở `build/frame_cache/<quality>/`; xóa thư mục là về như cũ"; `CONTRACTS.md` cổng `SegmentCache`, khóa `frame_cache` của manifest; `modules/render.md`, `media.md`, `project.md`; `use-vidkit` bước 5 một câu: "Sửa một beat rồi `video-build`: chỉ beat đó được vẽ lại; nghi đệm sai thì `--verify-frame-cache`." | Tài liệu |
| 7 | Đo | Trên `VP-022_en --quality final`: dựng lần đầu (đệm khung lạnh), dựng lại không đổi gì, sửa `title.text` của một cảnh rồi dựng; ghi thời gian từng pha, `frame_cache` của manifest, dung lượng `build/frame_cache/final/` vào `tools/vidkit/docs/benchmarks/2026-12_frame-cache.md`; hoàn lại sửa đổi | Số thật |
| 8 | Repo | `python tools/vidkit/run_tests.py`; `python .github/scripts/status_page.py`; `python .github/scripts/check_docs.py` | OK; 0 phát hiện |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** không tiêm được bộ mã hóa giả vào `StandardBuildCommand`: so khung bằng cách giải mã video dựng với `--encoder cpu` (libx264 có `-qp`/`-crf` cố định cho cùng đầu vào thì cho cùng byte; nếu không ổn định thì so khung giải mã với sai số 0 trên bản `--quality sample`).
- **Stop conditions:** byte khác khi có đệm; lần sửa một beat ở bước 7 không nhanh hơn lần không đệm (ghi số, báo owner, không đổi mặc định sang bật).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py`, `json_build_manifest.py`, `project/models/options.py` | Nối dây |
| `tools/vidkit/tests/integration/test_frame_cache_build.py` | Mới |
| `tools/vidkit/docs/SPEC.md`, `USAGE.md`, `CONTRACTS.md`, `modules/*.md`, `.agents/skills/use-vidkit/SKILL.md` | Ghi |
| `tools/vidkit/docs/benchmarks/2026-12_frame-cache.md` | Số đo |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.integration.test_frame_cache_build -v` (trong `tools/vidkit`) | `test_verify_reports_a_tampered_segment`, `test_no_frame_cache_and_audio_only_leave_the_cache_alone` OK | Not done | Not done |
| 2 | Cùng lệnh: `python -m unittest tests.integration.test_frame_cache_build -v` | `test_second_build_reuses_every_pure_frame` OK (đọc manifest) | Not done | Not done |
| 3 | `python -m unittest tests.integration.test_frame_cache_build -v` | ba test còn lại OK | Not done | Not done |
| 4 | `Get-Content tools/vidkit/docs/benchmarks/2026-12_frame-cache.md` | Ba lần dựng có số | Not done | Not done |
| 5 | `python -m unittest tests.module.architecture.test_traceability -v`; `python .github/scripts/check_docs.py` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-033H](EPIC-033H_review-f-to-g.md).

## Notes (written when done)
