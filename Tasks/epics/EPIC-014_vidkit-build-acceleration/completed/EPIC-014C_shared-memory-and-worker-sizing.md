# EPIC-014C — Chia sẻ ảnh nguồn qua `shared_memory` giữa các tiến trình dựng và chọn số `workers` hợp lý trên Windows và Linux

**Status:** ✅ Done (2026-11-15)
**Source:** Owner, chat 2026-11-15: *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🟡 — liên quan tới quản lý vòng đời bộ nhớ chia sẻ đa tiến trình trên Windows (`spawn`) và Linux; chặn bằng khối `try/finally` giải phóng bộ nhớ và đường lùi tự động về `pickle`
**Size:** M — mã trong `render`, `assets`, `project` cùng test bốn tầng trên cả chế độ tuần tự và song song
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-014A](../completed/EPIC-014A_text-font-and-sampler-caching.md)

---

## 1. Context and problem

### 1.1 Context
Trên máy Windows của owner (AMD Ryzen 5 5600G: 6 nhân vật lý / 12 luồng xử lý, 16 GB RAM, SRC-418):
1. `available_cores()` (`tools/vidkit/vidkit/project/impl/cli.py`) đọc `os.cpu_count() = 12` và `workers_for` đặt mặc định **11 tiến trình dựng (`workers = 11`)**. Khi 11 tiến trình Python chạy đồng thời với tiến trình `ffmpeg` (`libx264` đa luồng) trên 6 nhân vật lý, các luồng SMT tranh chấp bộ nhớ đệm CPU và tốn gấp đôi RAM cho các tiến trình con.
2. Trong `ParallelSceneRenderer` (`tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py`), hàm `_sendable` gọi `pickle.dumps((scene, ctx))` một lần chỉ để thử lỗi, sau đó `ProcessPoolExecutor` trên Windows (`spawn`) lại đóng gói và gửi bản sao của toàn bộ các bức ảnh `Picture` (nhiều ảnh bảo tàng 3000×4000+ điểm ảnh RGBA ~ 48–80 MB/ảnh) sang từng tiến trình con một.

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), `tools/vidkit/docs/modules/render.md`, `tools/vidkit/docs/modules/project.md`, `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Toàn bộ ảnh gốc độ phân giải cao bị đóng gói và nhân bản nhiều lần trong RAM khi khởi tạo các tiến trình dựng trên Windows | Cơ chế tạo tiến trình con của Windows không chia sẻ trang nhớ như trên Linux, cộng thêm một lần đóng gói thử ở `_sendable` | C3, O3, D-116 |
| PRB-2 | Số tiến trình dựng mặc định tính theo tổng luồng ảo làm quá tải nhân vật lý khi vừa dựng khung vừa mã hóa video trên CPU | Hàm tính số tiến trình chưa tính tới chi phí tranh chấp luồng SMT và tiến trình mã hóa chạy song song | C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khung hình dựng song song khớp từng byte với dựng tuần tự | Bài kiểm hợp đồng `test_parallel_render_gives_the_same_bytes_in_the_same_order_as_sequential` xanh trên cả Linux và Windows | PRB-1, PRB-2 |
| CR-2 | Không rò rỉ vùng nhớ chia sẻ (`SharedMemory`) ngay cả khi tiến trình con gặp lỗi | Có bài kiểm chứng minh mọi khối `SharedMemory` được `unlink` trong khối `finally` khi dựng xong hoặc khi xảy ra ngoại lệ | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `ParallelSceneRenderer` không đóng gói thừa toàn bộ `(scene, ctx)` hai lần trước khi chạy, nhưng vẫn báo `RenderError` rõ tên cảnh và cách sửa khi cảnh chứa thành phần không gửi qua tiến trình con được (VK-32, VK-42). (C3, O3, D-116)
- [x] 2. Dữ liệu điểm ảnh của các `Picture` trong cảnh (hoặc bộ đệm làm phẳng RGB) có thể được đặt vào `multiprocessing.shared_memory` một lần ở tiến trình cha để các tiến trình con đọc chung trên cả Windows (`spawn`) và Linux mà không nhân bản bộ nhớ cho mỗi worker; mọi vùng nhớ chia sẻ được thu hồi (`close` và `unlink`) an toàn khi kết thúc hoặc khi lỗi (VK-01, VK-32). (C3, O3, D-116)
- [x] 3. `workers_for` chọn số tiến trình mặc định hợp lý cho cả máy nhiều luồng SMT và máy ít nhân (tôn trọng `--workers` khi người dùng chỉ định rõ), hoạt động ổn định trên cả Linux và Windows không có card rời. (C3, O3, D-116)
- [x] 4. Bốn tầng test của `tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` chạy xanh; cập nhật `render.md` và `project.md` cùng commit. (C3, O3, D-116)

## 4. Approach
Dùng mô-đun chuẩn `multiprocessing.shared_memory` (có sẵn trong thư viện chuẩn của Python trên cả Windows và Linux) kết hợp bộ đệm byte hoặc `numpy.ndarray` (nếu có) để ánh xạ vùng nhớ ảnh chỉ-đọc trong các tiến trình con; tự động lùi về truyền đối tượng `Picture` thường nếu môi trường hạn chế `/dev/shm`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | Bỏ lần `pickle.dumps` lặp và quản lý bộ nhớ chia sẻ cho tiến trình con |
| `tools/vidkit/vidkit/project/impl/cli.py` | Tinh chỉnh công thức chọn số `workers` mặc định |
| `tools/vidkit/tests/`, `tools/vidkit/docs/modules/render.md` | Test bốn tầng (gồm test thu hồi bộ nhớ khi lỗi) và cập nhật thiết kế |

## 6. Verification
Chạy `python3 tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` trên Windows và Linux. Done 2026-11-15: Bốn tầng test xanh; `SharedMemory` quản lý an toàn không rò rỉ; `workers_for` định cỡ tối ưu; tài liệu cập nhật.

## Resume
Xong. Việc kế: EPIC-014E (bộ thích ứng lấy mẫu và hòa trộn tăng tốc).