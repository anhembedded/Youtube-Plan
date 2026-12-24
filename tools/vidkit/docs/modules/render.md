# vidkit — Thiết kế mô-đun `render`

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009O nhóm 3; chưa qua rà soát độc lập (gộp với nhóm M, N, O, D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** [CONTRACTS](../CONTRACTS.md).

## At a glance
- **Việc của mô-đun:** biến một cảnh (`Scene`) thành khung hình và thành tệp: dựng một khung, một đoạn khung, cả cảnh; báo tiến độ và thời gian từng khung; dựng song song nhiều tiến trình vì khung là hàm thuần của `t` (VK-01).
- **Không làm:** chạy ffmpeg (`media` cài `Encoder`), chọn hồ sơ chất lượng, kiểm trần tệp (quy tắc kiểm định, D-076), quyết định có dựng song song hay không và bao nhiêu tiến trình (`project`: `cores <= 2 -> 1`, `cores <= 8 -> cores - 1`, `cores > 8 -> cores - 2`).
- **Phụ thuộc:** `core` và `scene` qua gói gốc, thư viện chuẩn. Không nhập `media`; `media` nhập `render` để cài `Encoder` (D-072). Chỉ `project` ghép.
- **Yêu cầu phục vụ:** VK-01, VK-02, VK-32, VK-42; theo D-072, D-073, D-076.
- **Giới hạn:** không bộ nhớ đệm giữa các lần dựng; không dựng lại chỉ khung đổi; chia việc theo khoảng khung liền nhau, không theo cảnh.
- **Xong khi:** mọi hợp đồng có test ở bốn tầng và tốc độ trên nội dung thật được đo (đã đo một cảnh đơn, xem 5.3); khung của video 07 khớp bản vàng qua `render` (VK-30, EPIC-009R).
- **Chờ:** rà soát độc lập chung của M, N, O; owner xem ở EPIC-009L.
- **Tiếp theo:** các test còn thiếu của `scene`, rà soát, đóng EPIC-009O.

## 1. Trách nhiệm và ranh giới
| Thuộc `render` | Không thuộc `render`, nhận bởi |
| :--- | :--- |
| `SceneRenderer`: `frame`, `frames`, `render` | Mã hóa ra tệp: `media` (`Encoder` do `render` khai báo) |
| Tiến độ và thời gian từng khung qua `Reporter` và `Stopwatch` | In ra màn hình: `project` (`ConsoleReporter`) |
| Dựng song song theo khoảng khung (`ParallelSceneRenderer`) | Số tiến trình: `project` quyết (`workers_for`): `cores <= 2 -> 1`, `cores <= 8 -> cores - 1`, `cores > 8 -> cores - 2` để tận dụng >= 85% CPU mà vẫn chừa nhân cho ffmpeg và hệ điều hành; cờ `--workers` ghi đè (EPIC-016F, D-076, D-116) |
| `RenderError` | Lỗi khác: mô-đun đó |

## 2. Sơ đồ
```mermaid
classDiagram
  class SceneRenderer { <<abstract>> frame(scene, i, ctx) frames(scene, ctx, first, count) render(scene, ctx, encoder, audio, out) }
  class Encoder { <<abstract>> encode(frames, composition, audio, out) }
  class Stopwatch { <<abstract>> seconds() }
  SceneRenderer <|-- FrameSceneRenderer
  FrameSceneRenderer <|-- ParallelSceneRenderer
  Stopwatch <|-- MonotonicStopwatch
  FrameSceneRenderer --> Stopwatch
  FrameSceneRenderer --> Encoder
```

```mermaid
flowchart LR
  S["Scene.frame(t, ctx)"] --> R["_raw: byte RGB từng khung"]
  P["ParallelSceneRenderer._raw: các tiến trình chia khoảng khung"] -. thay .-> R
  R --> G["_reported: tiến độ, tốc độ, ms mỗi khung"]
  G --> E["Encoder.encode (media)"]
  E --> F["tệp"]
```

## 3. Hợp đồng công khai
| Tên | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `SceneRenderer` (cổng) | `frame(scene, i, ctx)` | khung `i` dựng riêng bằng đúng khung trong lần dựng đầy đủ (VK-01, VK-02) | `ValueError` khi `i` ngoài `0 <= i < frames` |
| | `frames(scene, ctx, first, count)` | trình sinh `count` khung từ `first` (một đoạn giây, VK-02) | `ValueError` khi đoạn ra ngoài cảnh |
| | `render(scene, ctx, encoder, audio, out)` | đưa mọi khung RGB theo thứ tự vào `encoder.encode`; báo tiến độ và thời gian từng khung (VK-32) | lỗi của `Encoder` giữ nguyên |
| `LayerProfiler` (cổng, VK-79) | `record_layer`, `record_frame`, `record_convert`, `layer_timings`, `frame_timings` | thu thập số đo chi tiết thời gian vẽ từng lớp, từng khung và thời gian chuyển đổi byte RGB | — |
| `SceneInstrumenter` (cổng, VK-79) | `instrument(scene, stopwatch, profiler)` | bọc các lớp của cảnh bằng `TimedLayer` để đo hiệu năng, giữ nguyên 100% điểm ảnh (CR-1) | — |
| `BenchmarkRunner` (cổng, VK-79) | `profile_frames`, `render_benchmark`, `sweep_workers` | chạy đo đếm lặp lại được cho 1 tiến trình và dãy worker đa tiến trình; mốc đo ghi tại [2026-11_baseline](../benchmarks/2026-11_baseline.md) | — |
| `Stopwatch` (cổng) | `seconds()` | số giây trên đồng hồ chỉ đi tới; chỉ hiệu hai lần đọc có nghĩa | — |
| `PictureSharer` (cổng, VK-79, EPIC-016F) | `sharing(reporter=None)` | bộ quản lý ngữ cảnh serialize `Picture` qua shared memory hoặc copyreg không dùng biến toàn cục | — |
| `SharedMemoryPictureSharer()` | `sharing(reporter=None)` | cài đặt shared memory cho `Picture`; báo warning qua `Reporter` khi cấp phát thất bại và lùi về copy (CR-5) | — |
| `NullPictureSharer()` | `sharing(reporter=None)` | cài đặt no-op giữ nguyên serialization mặc định cho test hoặc đơn tiến trình | — |
| `FrameSceneRenderer(stopwatch, report_every=30)` | như `SceneRenderer` | tuần tự; cứ `report_every` khung một dòng "đã dựng/tổng, khung/giây"; dòng cuối "N khung trong X s, Y ms mỗi khung" | `ValueError` khi `report_every < 1` |
| `ParallelSceneRenderer(stopwatch, workers, chunk=8, report_every=30, sharer=None)` | `render` | `workers` tiến trình, mỗi việc `chunk` khung liên tiếp; kết quả trả **đúng thứ tự**, **không quá `2 × workers` khoảng đang chờ** nên bộ nhớ có giới hạn với video bao dài; cảnh và `ctx` gửi một lần cho mỗi tiến trình; **ảnh `Picture` được chia sẻ qua `PictureSharer` tiêm vào**, xóa cache định kỳ qua hợp đồng `Scene.clear_cache()` không dùng reflection (PRB-5, EPIC-016F) | `RenderError` khi cảnh không gửi được (đóng gói `pickle` lỗi, ví dụ hàm lambda trong lớp, `FnLayer`); `ValueError` khi `workers` hay `chunk` dưới 1 |
| `MonotonicStopwatch` | `seconds` | `time.perf_counter` | — |
| `RenderError` | — | lớp con `VidkitError`, nêu cảnh và cách sửa | — |

## 4. Phụ thuộc
Nhập `core` (`Ctx`, `Frame`, `VidkitError`), `scene` (`Scene`) và thư viện chuẩn (`concurrent.futures`, `pickle`, `time`). Nhận `Stopwatch` qua hàm khởi tạo (không đọc đồng hồ hệ thống trong logic, quy tắc mã 2.5). `Encoder` do `project` đưa vào từng lần gọi `render`.

## 5. Hành vi và thuật toán
0. **Dòng tiến độ (VK-32, D-195).** Mỗi `report_every` khung một dòng `done/total frames, R frames/s`; từ khi đã vẽ `ETA_AFTER` (5%) số khung, dòng thêm `about N s left` = số khung còn lại chia tốc độ đo từ khi khung đầu tiên ra (thời gian khởi động tiến trình vẽ không tính). Trước 5% chưa in. Đo 2026-12-02 trên `VP-021_en` `preview`: lệch +22% ở 5%, +59% ở 10% (phần đầu video vẽ chậm hơn phần sau), -12% ở 50%, -3% ở 75%.
1. **Một khung và một đoạn (VK-02).** `frame` và `frames` gọi `Scene.frame(time_of(i))`, nên khung dựng riêng bằng khung trong cả video (VK-01).
2. **Song song.** Khung là hàm thuần của `t` nên chia khoảng khung liền nhau cho các tiến trình mà không đổi kết quả (test so từng byte với bản tuần tự). Mỗi tiến trình nhận cảnh một lần qua `initializer`; trạng thái đó là thuộc tính của hàm làm việc, chỉ tồn tại trong tiến trình con, là chỗ duy nhất cần trạng thái sống lâu hơn một lần gọi. Cửa sổ `2 × workers` khoảng đang chờ giữ bộ nhớ có giới hạn (một khung 1080 × 1920 RGB là 6 MB).
   Với ảnh của timeline, cây cảnh gửi `PictureReference` và worker mở các ảnh cần vẽ. `PictureSharer` vẫn phục vụ các ảnh được tạo sẵn trong bộ nhớ.
3. **Đo tốc độ trên nội dung thật (2026-11-12).** Máy 4 nhân, Linux, ffmpeg 6.1.1; cảnh đơn hiện vật: ảnh 3400 × 4800, một lớp ảnh có đẩy nhẹ, chữ tiêu đề, dòng nguồn; khung 1080 × 1920, 90 khung, hồ sơ `sample`: **tuần tự 274 ms mỗi khung (24,7 s), bốn tiến trình 88 ms mỗi khung (7,9 s), nhanh gấp 3,1 lần.** Ngoại suy tuyến tính (chưa đo): video 10 phút, 18.000 khung, ước chừng 82 phút tuần tự hay 26 phút với bốn tiến trình trên máy này. **Giới hạn của số đo:** một cảnh đơn giản, một máy, một lần chạy, ảnh nguồn lớn (lấy mẫu từ ảnh 3400 × 4800 mỗi khung có thể chiếm phần lớn thời gian, chưa tách); cảnh có nhiều lớp, hiệu ứng và chuyển cảnh sẽ chậm hơn; số của máy owner (Windows, `spawn`) chưa có. Việc làm nhanh hơn nữa (bộ nhớ đệm, ảnh thu nhỏ sẵn) là quyết định sau khi đo video 07 thật (EPIC-009R).
4. **Khởi động bằng `spawn` trên mọi hệ điều hành.** Tiến trình con khởi động bằng `spawn` (trước TASK-024, Linux dùng `fork`: tiến trình cha đã dùng luồng OpenCV rồi `fork` làm tiến trình con treo mãi; cả bộ test và một lần dựng sau ước lượng đã treo, 2026-12-01). Vì vậy cảnh phải đóng gói được và mã gọi phải nằm sau `if __name__ == "__main__"` (`project` đã làm vậy). Đã chạy và kiểm tra toàn diện trên Windows của owner (EPIC-014).
5. **Lỗi.** Cảnh không đóng gói được: `RenderError` nêu cảnh và cách sửa (một tiến trình, hay thay lambda bằng lớp). Lỗi trong tiến trình con nổi lên ở bên gọi qua `Future.result()`; các khoảng đang chờ bị hủy.
6. **Đo tốc độ dựng thực tế với tăng tốc phần cứng và thư viện (EPIC-014, D-116 - 2026-11-15).** Máy Windows 11, Intel Core i7-11800H 8C/16T, 16 GB RAM, NVIDIA GeForce RTX 3060 Laptop GPU (6 GB VRAM); dự án đa cảnh hoàn chỉnh `hello-object-2026/produce/VP-901_en` (351 khung hình, 11,7 giây video 30 fps, khổ dọc 1080 × 1920, chuyển động camera, chữ tiêu đề, phụ đề, âm thanh và nhạc nền):

| Chỉ số đo | Mốc cơ sở (EPIC-009R, thuần CPU, đơn luồng/đa tiến trình cũ) | Chế độ tăng tốc đầy đủ (`--encoder auto --accel auto`, NVENC + OpenCV + SharedMemory) | Chế độ lùi thuần CPU (`--encoder cpu --accel pillow`, libx264 + Pillow, Linux/không GPU) |
| :--- | :--- | :--- | :--- |
| **Thời gian mỗi khung hình** | ~124 ms/khung | **21 - 24 ms/khung** (46,4 khung/giây) | **22 ms/khung** (45,0 khung/giây) |
| **Thời gian dựng khung** | ~43,5 s (quy đổi 351 khung) | **7,4 s - 8,3 s** | **7,8 s** |
| **Thời gian toàn bộ `video-make`** | ~65 s (cả video 72s mất 305 s / 5m 5s) | **10,75 s** (nhanh hơn **~5,9 lần**) | **10,97 s** (nhanh hơn **~5,8 lần**) |
| **Bộ mã hóa H.264** | `libx264` | `h264_nvenc` (tự động dò tìm 1 khung) | `libx264` (đường lùi an toàn) |
| **Bộ lấy mẫu & hòa trộn** | Pillow Lanczos + Alpha blend | `CvCubicSampler` + `CvFrameBlender` | `PaddedLanczosSampler` + `PillowFrameBlender` |
| **Hậu kiểm chất lượng QA** | 16 tiêu chí (AU, VI, MO, TX) | 16/16 ĐẠT, 0 dòng `FLAG` | 16/16 ĐẠT, 0 dòng `FLAG` |
| **Tờ ghép kiểm định 12 khung** | Tuần tự ffmpeg (~4 s) | `FrameGrabber.grab_many` song song (~1,2 s) | `FrameGrabber.grab_many` song song (~1,2 s) |
| **Dung lượng tệp `.mp4`** | ~1,2 MB | 1,73 MB | 1,17 MB |

Kết luận: Toàn bộ quy trình `video-make` từ đầu vào tới kiểm định chất lượng hoàn tất trong ~10-11 giây. Cả hai chế độ đều đạt chuẩn chất lượng giống nhau, bảo đảm tính tất định và khả năng chạy độc lập trên máy không có GPU rời.

## 6. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| Cảnh hay `ctx` không gửi được tới tiến trình con | `RenderError` | cảnh, cách sửa |
| Khung hay đoạn ngoài cảnh, thiết đặt không hợp lệ | `ValueError` | lỗi lập trình |
| Lỗi của `Encoder` hay của lớp trong cảnh | giữ nguyên | — |

## 7. Kế hoạch test
| Tầng | Ca kiểm | Yêu cầu |
| :--- | :--- | :--- |
| Module | `test_frame_alone_equals_frame_in_the_sequence`, `test_a_run_of_frames_has_the_asked_count_and_matches_the_full_render`, `test_frames_outside_the_scene_are_refused`, `test_two_renders_give_identical_frames` (đã có) | VK-01, VK-02, VK-12 |
| Module | `test_progress_and_time_per_frame_are_reported` (đã có) | VK-32 |
| Module | `test_parallel_render_gives_the_same_bytes_in_the_same_order_as_sequential`, `test_parallel_render_reports_progress_like_the_sequential_one`, `test_a_scene_that_cannot_be_pickled_is_a_render_error_with_a_fix`, `test_parallel_renderer_rejects_bad_settings` (đã có) | VK-01, VK-32, VK-42 |
| Integration | `test_parallel_and_sequential_renders_give_clips_of_the_same_size_and_length` (đã có, ffmpeg thật) | VK-03, VK-32 |
| Contract (VK-47) | `test_every_renderer_satisfies_the_contract` (tự tìm hai cài đặt; khung `i` bằng khung của lần dựng đầy đủ, ngoài cảnh báo lỗi, đúng số khung và số byte cho bộ mã hóa) (đã có) | VK-47 |

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng | Test |
| :--- | :--- | :--- |
| VK-01, VK-02 | `frame`, `frames` | `test_frame_alone_equals_frame_in_the_sequence`, `test_a_run_of_frames_has_the_asked_count_and_matches_the_full_render` |
| VK-32 | `render`, `ParallelSceneRenderer`, `Stopwatch` | các ca ở mục 7; **hai mức chất lượng ở `media`** |
| VK-42 | `RenderError` | `test_a_scene_that_cannot_be_pickled_is_a_render_error_with_a_fix` |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `render` | Giữ, tránh |
| :--- | :--- | :--- |
| `run`, `encode`, `nframes` | `FrameSceneRenderer.render` | đếm khung bằng `Composition.frames`; không `sys.exit` |
| `jobs`, `_parallel`, biến môi trường `_RENDER_WORKER`, `_RENDER_QUALITY` | `ParallelSceneRenderer` | chia theo khoảng khung và trả đúng thứ tự; không dùng biến môi trường để truyền việc |
| kiểm 50 MiB sau khi mã hóa | quy tắc kiểm định (`qa` hay gói ngách, D-076), không ở `render` | — |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Tách thời gian lấy mẫu ảnh lớn khỏi phần còn lại của khung | EPIC-009R | cần đo trên video 07 |
| Chạy song song trên Windows (`spawn`) | EPIC-009L | owner chạy lại |
| Chia việc theo cảnh khi `SequentialScene` có `Join` | EPIC-009R | khung phần chồng cần cả hai cảnh (scene.md mục 10) |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-15 | Rà soát độc lập EPIC-014 (D-070): kiểm tra tăng tốc phần cứng, bộ nhớ dùng chung IPC và đường lùi CPU | 0 chặn, 2 cần sửa, 3 nhỏ: (1) giải phóng `shared_memory` trong tiến trình con bằng `Image.frombytes` và `close()` ngay để tránh lỗi `BufferError` khi thoát tiến trình; (2) bổ sung `--accel` và `--encoder` vào tài liệu `USAGE.md`, `SPEC.md`, `SAD.md`; (3) đo kiểm thực tế trên dự án thật ở cả hai chế độ GPU và CPU | Đã sửa toàn bộ; bốn tầng test (636 tests) và check_docs xanh hoàn toàn |
| 2026-11-19 | Rà soát độc lập EPIC-016F (subagent `bb7113cd`, D-070, D-134): dựng song song nằm trong hợp đồng | 0 chặn, 3 cần sửa, 2 nhỏ: (1) cập nhật mô tả `workers_for` cũ trong `render.md`; (2) đo và ghi số đỉnh bộ nhớ worker trên `VP-001_en` (2.175 khung: RSS ổn định ~192 MB, đỉnh 389.1 MB từ epoch 3 không tăng); (3) thay nhật ký tự rà soát bằng kết quả rà soát độc lập thật; (4) bỏ `ForkingPickler._extra_reducers` ở `shared_memory_picture_sharer.py` (chỉ dùng `copyreg.dispatch_table`); (5) sửa link và số liệu `design_epic016f.md` | Đã sửa toàn bộ 5/5 phát hiện; test và `check_docs.py` xanh 100% |

## 12. Đệm theo cảnh (VK-145 đến VK-148, [D-205](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md), EPIC-039D)
- **Cổng mới (khai báo ở `render`).** `RangeFrameSource.raw_ranges(scene, ctx, ranges)` (cài bởi `FrameSceneRenderer` và `ParallelSceneRenderer`: vẽ các khoảng khung, trả byte RGB thô theo thứ tự), `SegmentStore` (`contains`, `writer`, `read`, `prune`, `clear`) và `SegmentWriter` (`write`, `commit`, `abort`). Bộ cài `Ffv1SegmentStore` ở `media` (ffv1, `-pix_fmt bgr0`, ghi vào `.part` rồi đổi tên); bộ giả `MemorySegmentStore` ở `tests/fakes/segments.py`.
- **`CachedSceneRenderer`** bọc một `RangeFrameSource`: khóa của cảnh k = dấu vân tay của (salt, khổ hình, tốc độ khung, số khung của vùng, cảnh k, và khi có `Join` ở đầu cảnh k thì `Join`, easing và dấu vân tay riêng của cảnh k−1). Trúng thì đọc từ kho, trượt thì vẽ bằng một luồng `raw_ranges` duy nhất rồi lưu sau khung cuối (lỗi giữa chừng không để lại đoạn nửa vời). Video không phải một dãy cảnh liền nhau thì vẽ nguyên. `verify` vẽ mọi cảnh và so băm từng khung (lệch là `RenderError` có `fix`). `plan` ghi cảnh nào trúng hay trượt.
- **Dấu vân tay** do `ReflectiveFingerprinter` ở `scene` (cổng `SceneFingerprinter`): đi qua thuộc tính của đối tượng; hàm hay đối tượng không đọc được là `UnfingerprintableError` (cảnh đó không vào đệm, vẫn dựng đúng). Chênh với thiết kế D-205 §3.2b: không có `fingerprint()` riêng từng lớp ở bản đầu.
- **Nối dây ở `project`** (`scene_cache_wiring.py`): salt (vidkit, Python, thư viện, ffmpeg, chất lượng, lớp lấy mẫu và hòa trộn, theme, phông), thư mục `build/cache/scenes/`, cờ `--scene-cache`.
