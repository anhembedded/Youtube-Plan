# EPIC-033C — Đệm đoạn khung không suy hao: ghi một dãy khung và đọc lại đúng từng byte, đúng số khung

**Hủy (2026-11-29):** cổng [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 không đạt: tiết kiệm ước lượng khi sửa một beat là 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 % ([số đo](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md) §3). Giữ tệp làm hồ sơ; làm tiếp cần một thiết kế mới.

**Status:** ❌ Cancelled (2026-11-29; cổng D-188 §3.6 không đạt)
**Task type:** Execution
**Reasoning demand:** Medium — một cổng, một mô hình, một cài đặt gọi ffmpeg theo mẫu `FfmpegEncoder`.
**Readiness:** Blocked — đã hủy.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đọc sai số khung làm hình lệch tiếng; test bắt buộc đếm khung.
**Size:** M
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-033A (cổng), Q-043 (đã duyệt, SRC-527), [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.2

---

## 1. Context and problem

### 1.1 Context
D-188 §3.2. `media/impl/ffmpeg_encoder.py` là mẫu gọi ffmpeg (`shutil.which`, `ToolNotFound`, `subprocess.Popen` với `stdin=PIPE`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không có nơi giữ khung đã vẽ giữa các lần dựng | Chỉ có `motion_cache` cho chuỗi Remotion | VK-103 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.2, §3.7 | Authoritative | Accepted |
| `tools/vidkit/vidkit/media/impl/ffmpeg_encoder.py` | `_command`, `encode` (cách chạy ffmpeg, đóng luồng, báo lỗi) | Reference | `bf8938bc` |
| `tools/vidkit/vidkit/media/impl/motion_cache.py` | `ContentAddressedMotionCache.prune` (cách dọn theo dung lượng, ghim) | Reference | `bf8938bc` |
| `tools/vidkit/tests/contracts.py`, `tests/module/media/test_motion_cache_contract.py` | mẫu test hợp đồng | Reference | `bf8938bc` |
| `tools/vidkit/tests/module/architecture/test_classes.py` | `DATA_ALLOWLIST` | Authoritative | `bf8938bc` |
| Benchmark của EPIC-033A | lệnh ffmpeg đã thử, kích thước đoạn | Authoritative | sau A |

### 1.4 Scope
- **In-scope:** `render/models/segment.py` (`Segment`), `render/contracts/segment_cache.py` (`SegmentCache`), xuất ở `vidkit/render/__init__.py`; `media/impl/lossless_segment_cache.py` (`LosslessSegmentCache`), xuất ở `vidkit/media/__init__.py`; test `tests/module/media/test_lossless_segment_cache.py`, `tests/module/media/test_segment_cache_contract.py`; mục `DATA_ALLOWLIST`.
- **Out-of-scope:** khóa (D), dùng trong lần dựng (F, G).
- **Invariants to preserve:** `render` chỉ nhập `core`, `scene`; `media` được nhập `render`; không thêm gói; hàm ≤ 40 dòng; tệp ≤ 400 dòng; docstring có `>>>`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng byte | 60 khung ngẫu nhiên 64 × 36 ghi rồi đọc lại: bằng nhau từng byte, đủ 60 khung | PRB-1 |
| CR-2 | An toàn | Đóng sớm hay lỗi không để lại tệp; số khung khác là trượt đệm | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `put` rồi `get` và `read` cho lại đúng byte và đúng số khung. (CR-1)
- [ ] 2. Đóng generator của `put` giữa chừng: không còn `.part`, không có tệp đoạn; `read` với `count` sai trả `None`. (CR-2)
- [ ] 3. `prune` không xóa đoạn được ghim, trả số đoạn đã xóa. (CR-2)
- [ ] 4. Thiếu ffmpeg hay thiếu `libx264rgb`: `ToolNotFound` có `fix`. (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-188 §3.2.
- **Rationale:** D-188 §2.
- **Decision / authority reference:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `render/models/segment.py` | `@dataclass(frozen=True) class Segment: name: str; first: int; count: int; key: str \| None = None`; `__post_init__` ném `ValueError` khi `first < 0` hay `count < 0` | Mô hình |
| 2 | `render/contracts/segment_cache.py` | `class SegmentCache(ABC)` với bốn phương thức trừu tượng `get`, `put`, `read`, `prune` đúng chữ ký D-188 §3.2, docstring nêu hợp đồng | Cổng |
| 3 | `media/impl/lossless_segment_cache.py` | `LosslessSegmentCache(folder: Path, ffmpeg: str = "ffmpeg")`. `get`: `<folder>/<key>.nut` có thì trả, không thì `None`. `put`: mở `Popen` với lệnh ghi D-188 §3.2 vào `.nut.part`, `try`: với mỗi khung `stdin.write(frame)`, `yield frame`, đếm; sau vòng: đóng stdin, chờ, mã thoát 0 và đếm `== count` thì `replace` sang `.nut`; `except GeneratorExit` và mọi lỗi: `kill`, chờ, xóa `.part`, ném lại. `read`: chạy lệnh đọc D-188 §3.2 với `stdout=PIPE`, đọc từng khung `W*H*3` byte; số khung khác `count` hay mã thoát khác 0 thì `None`; trả `list[bytes]` khi đoạn ≤ 1 GiB thô, không thì đọc hai lượt (lượt đầu chỉ đếm) và trả iterator. `prune`: như `ContentAddressedMotionCache.prune` theo `max_bytes`, xếp theo `st_mtime`; `get`/`read` chạm `os.utime` để đánh dấu vừa dùng. `ffmpeg` không có hay `ffmpeg -hide_banner -encoders` không có `libx264rgb`: `ToolNotFound` (kiểm một lần khi `put` đầu tiên) | Cài đặt |
| 4 | `test_classes.py` | `DATA_ALLOWLIST` thêm `"render.Segment": "immutable value (EPIC-033, VK-103; owner Q-043)"` | Kiến trúc xanh |
| 5 | `test_lossless_segment_cache.py` | `test_frames_come_back_byte_for_byte_and_counted` (60 khung `os.urandom(64*36*3)`, `Composition(64, 36, 30, 2.0)`); `test_closing_put_early_leaves_no_file`; `test_a_wrong_count_is_a_miss`; `test_missing_encoder_names_the_fix` (giả `shutil.which` trả `None`). Bỏ qua (`skipTest`) cả tệp khi máy không có ffmpeg, như các test media khác. Docstring nêu `VK-103` | 4 test |
| 6 | `test_segment_cache_contract.py` | Theo mẫu `test_motion_cache_contract.py`: `check_samples(self, SegmentCache, SAMPLES)` với `LosslessSegmentCache` trên thư mục tạm; khẳng định AC 1 đến 3 cho mọi cài đặt | 1 test |
| 7 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** EPIC-033A ghi rằng máy dùng `ffv1` thay `libx264rgb`: dùng lệnh `ffv1` đã thử trong benchmark, ghi vào Notes.
- **Stop conditions:** test đúng byte đỏ với cả hai bộ mã hóa; test hướng phụ thuộc đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/render/models/segment.py`, `render/contracts/segment_cache.py`, `media/impl/lossless_segment_cache.py`, hai `__init__.py` | Mới |
| `tools/vidkit/tests/module/media/test_lossless_segment_cache.py`, `test_segment_cache_contract.py`, `tests/module/architecture/test_classes.py` | Test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.media.test_lossless_segment_cache -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 2 | Cùng lệnh: `python -m unittest tests.module.media.test_lossless_segment_cache -v` | `test_closing_put_early_leaves_no_file`, `test_a_wrong_count_is_a_miss` OK | Not done | Not done |
| 3 | `python -m unittest tests.module.media.test_segment_cache_contract -v` | OK | Not done | Not done |
| 4 | `python -m unittest tests.module.media.test_lossless_segment_cache -v` | `test_missing_encoder_names_the_fix` OK | Not done | Not done |

- **Independent review:** Pending — [EPIC-033E](EPIC-033E_review-b-to-d.md).

## Notes (written when done)
