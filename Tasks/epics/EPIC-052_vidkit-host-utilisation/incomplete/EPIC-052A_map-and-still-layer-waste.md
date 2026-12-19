# EPIC-052A — Cảnh bản đồ và lớp phủ đứng yên không còn vẽ thừa

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** Medium — cách sửa đã thử và khớp điểm ảnh, nhưng chạm khóa đệm cảnh và ảnh vàng
**Readiness:** Ready — đủ DoR-1 đến DoR-7; cách sửa đã chạy thử trên `VP-040_en` và `VP-039_en`
**Source:** Owner, chat 2026-12-16: *"tạo epic push, tui sẽ làm sau"*, sau khi đọc bản soát hiệu năng
**Risk:** 🟢 — hình phải trùng từng byte nên sai lệch bị bắt bằng máy
**Size:** M — ba tệp mã sửa, một tệp mới và test của chúng
**Epic:** [EPIC-052](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
[Bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3 đo được hai chỗ vẽ thừa lớn nhất sửa được mà không cần GPU. Chúng che các điểm nghẽn khác, nên làm trước.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cảnh `SC-S03` của `VP-040_en` có 9 % số khung nhưng chiếm 32,5 trong 66,2 s vẽ và mã hóa (`PF-1`) | `ImageDraw.polygon(width > 1)` tạo mặt nạ bằng cả khung cho từng đa giác (khoảng 350 ảnh tạm mỗi khung); hai lần làm mờ cả khung; `CachedNaturalEarthSource.features` đọc lại JSON hai lần mỗi khung | O3, C3 |
| PRB-2 | Lớp phủ đứng yên vẫn warp cả khung ở mọi khung (`PF-3`) | Nhánh `transparent` của `ImageLayer.draw` không giữ kết quả khi chuyển động đứng yên | O3, C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) | §1, §3 `PF-1`, `PF-3` | Authoritative | 2026-12-16, commit `eb76d33e` |
| `tools/vidkit/vidkit/fx/impl/map_relief.py` | `_hatch_land`, `paint_clean_dark_chart` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/assets/impl/cached_natural_earth_source.py` | `CachedNaturalEarthSource.features` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/fx/impl/image_layer.py` | `ImageLayer.draw`, `clear_cache` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/fx/impl/ink_cache.py` | `cached_layer` | Reference | `eb76d33e` |
| `tools/vidkit/vidkit/scene/impl/reflective_fingerprinter.py` | `_walk_object` (móc `__scene_cache_fingerprint__`) | Reference | `eb76d33e` |

### 1.4 Scope
- **In-scope:** `map_relief.py`, `cached_natural_earth_source.py`, `image_layer.py`, tệp mới `tools/vidkit/vidkit/fx/impl/local_raster.py`, test của chúng, một mục mới trong bản soát hiệu năng.
- **Out-of-scope:** đường trả khung và RAM (`EPIC-052C`), GPU (`EPIC-052E`), lớp phủ đang chuyển động.
- **Invariants to preserve:** hình trùng từng byte, không sửa tệp nào trong `tools/vidkit/tests/regression/golden/`; khóa đệm cảnh của một cảnh không đổi sau khi cảnh được vẽ; `core`, `scene`, `fx` không đọc tệp; không có trạng thái ở mức mô-đun; tệp tối đa 400 dòng, hàm tối đa 40 dòng; hàm và lớp công khai có docstring kèm ví dụ chạy được; không thêm gói.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Nhanh hơn ở đúng chỗ nghẽn | `SC-S03` ≤ 290 ms mỗi khung trên một tiến trình (hôm nay 550 ms; bản thử 238 đến 283 ms) | PRB-1, PRB-2 |
| CR-2 | Hình không đổi | Băm SHA-256 của khung trùng trước và sau | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Cảnh `SC-S03` vẽ trung bình ≤ 290 ms mỗi khung trên một tiến trình ở máy owner (CR-1, C3).
- [ ] 2. Băm khung của `VP-040_en` (bước 30) và `VP-039_en` (bước 150) trùng với băm lấy ở commit cha (CR-2, AC3).
- [ ] 3. Khóa đệm cảnh tính trước và sau khi vẽ bằng nhau cho một cảnh có lớp phủ đứng yên và một cảnh bản đồ, có test giữ điều này (AC3).
- [ ] 4. Tệp GeoJSON bị sửa giữa hai lần đọc thì `features` trả nội dung mới, có test (AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** (a) vẽ viền dày của từng đa giác trong một ô bằng hộp bao của nó rồi dán lại; (b) làm mờ chỉ phần có mực cộng lề `4 x bán kính + 4`; (c) `features` giữ kết quả theo `(đường dẫn, mtime_ns, size)` trong chính đối tượng và bỏ phần này khi `pickle`; (d) nhánh `transparent` của `ImageLayer` dùng `cached_layer` khi `motion.moving` là sai, khóa `(kích thước khung, tỉ lệ)`, phụ thuộc `(ctx.theme, ctx.warper)`.
- **Rationale:** bản thử của cả bốn việc trùng 169/169 khung và đưa `VP-040_en` từ 56,0 xuống 40,4 s (8 tiến trình); riêng (d) làm `VP-039_en` nhanh 1,5 lần (5 tiến trình).
- **Decision / authority reference:** bản soát §6 bước 1; [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) §3 tầng 1 (đệm lớp tĩnh, làm mờ theo hộp bao).

Cách vẽ của (a), đã thử trùng điểm ảnh; tọa độ lùi đi một số nguyên nên cách tô không đổi:

```python
p = width * 2 + 2
x0, y0 = max(0, floor(min_x) - p), max(0, floor(min_y) - p)
x1, y1 = min(W, ceil(max_x) + p), min(H, ceil(max_y) + p)
# an empty box draws nothing; a box over 60 % of the frame is drawn directly, as before
tile = image.crop((x0, y0, x1, y1))
ImageDraw.Draw(tile).polygon([(x - x0, y - y0) for x, y in pts], outline=ink, width=width)
image.paste(tile, (x0, y0))
```

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `frame_hash.py` ở mục 6, để ngoài kho | Chạy trên commit cha cho hai video, lưu đầu ra | Hai tệp băm gốc |
| 2 | `tools/vidkit/vidkit/fx/impl/local_raster.py` | Viết hàm vẽ viền đa giác (a) và hàm làm mờ theo vùng (b) | Test mức module so với cách cũ: trùng từng byte, gồm đa giác chạm mép và nằm ngoài khung |
| 3 | `map_relief.py`: `_hatch_land`, `paint_clean_dark_chart` | Gọi hai hàm mới thay cho `polygon(width=...)` và `filter(GaussianBlur)` | Ảnh vàng bản đồ vẫn xanh |
| 4 | `cached_natural_earth_source.py`: `features` | Thêm bộ nhớ (c) và `__getstate__` bỏ bộ nhớ đó | JSON đọc một lần cho mỗi tệp không đổi |
| 5 | `image_layer.py`: `draw`, `clear_cache` | Thêm bộ nhớ (d), xóa nó trong `clear_cache`, loại nó khỏi khóa bằng `__scene_cache_fingerprint__` | Lớp đứng yên warp một lần; khóa đệm không đổi sau khi vẽ |
| 6 | `tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md` | Thêm mục đo lại `SC-S03` và thời gian dựng | Số trước và sau cùng một máy |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu làm mờ theo vùng lệch ở mép khung thì tăng lề; vẫn lệch thì giữ cách làm mờ cũ và ghi lại, các phần khác vẫn làm.
- **Stop conditions:** một khung lệch dù chỉ một byte mà không tìm ra nguyên nhân; một ảnh vàng phải ghi lại; có nơi gọi `features` rồi sửa danh sách trả về.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/fx/impl/`, `tools/vidkit/vidkit/assets/impl/` | Bốn thay đổi (a) đến (d) |
| `tools/vidkit/tests/module/fx/`, `tools/vidkit/tests/module/assets/` | Test của từng thay đổi và của khóa đệm |
| `tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md` | Mục đo lại sau `EPIC-052A` |

## 6. Verification
Đặt `PYTHONPATH=tools/vidkit` trước khi chạy. `<VP-040_en>` và `<VP-039_en>` là hai thư mục trong `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/produce/`.

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m vidkit video-bench <VP-040_en> --profile-only --every-k 6`, cộng ms mỗi lần gọi của `MapPlate` và `ImageLayer` | ≤ 290 ms (hôm nay 532 ms) | Not done | Not done |
| 2 | `python frame_hash.py . <VP-040_en> 30` và `python frame_hash.py . <VP-039_en> 150`, so với tệp băm gốc | Không có dòng nào khác | Not done | Not done |
| 3 | `python tools/vidkit/run_tests.py --module fx scene` | Xanh, gồm test khóa đệm mới | Not done | Not done |
| 4 | `python tools/vidkit/run_tests.py --full` | Xanh, gồm test GeoJSON bị sửa | Not done | Not done |

```python
# frame_hash.py <repo> <project folder> <step>: one SHA-256 per sampled final-quality frame
import hashlib, sys
from pathlib import Path
from vidkit.project.impl.json_project_loader import JsonProjectLoader
from vidkit.project.impl.video_build_cli import compose_video, load_pack

repo, folder, step = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3])
project = JsonProjectLoader(repo).load(folder)
built, ctx, _ = compose_video(project, load_pack(project, repo), quality="final")
comp = built.scene.composition
for i in range(7, comp.frames, step):
    print(i, hashlib.sha256(built.scene.frame(comp.time_of(i), ctx).convert("RGB").tobytes()).hexdigest())
```

- **Independent review:** Pending fresh reviewer context, ở [EPIC-052F](EPIC-052F_independent-review-and-remeasure.md).

## Resume
- **Last verified (2026-12-18, máy Linux 4 nhân, không GPU):** bốn thay đổi (a) đến (d) đã cài; `fx` `223` test và `assets` `30` test xanh, kiến trúc `26` OK; băm `63/63` khung `VP-040_en` và `30/30` khung `VP-041_en` trùng commit cha; số đo ở [bản soát](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §7 (`MapPlate` `342 → 228 ms`, `ImageLayer` `29 → 8 ms`).
- **Rà soát độc lập (2026-12-18):** *PASS WITH FIXES*; đã sửa cắt ô x-y lệch `1` điểm ảnh ở `0,3 %` đa giác (nay cắt dải hàng, `20 000` đa giác khớp, test hồi quy `test_regression_polygon_outline_shifted_in_x_differs_in_pillow`), điểm không hữu hạn trả về cho Pillow. Khóa đệm cảnh của mọi cảnh có `ImageLayer` đổi một lần (đệm cũ trên đĩa mất hiệu lực).
- **Chưa xong:** AC1 (`SC-S03` `<= 290 ms` **trên máy owner**) và băm `VP-039_en` (không dựng được ở đây, thiếu ffmpeg `>= 7`); rà soát độc lập; `--full`.
- **Next action:** rà soát độc lập, chạy `--full`, rồi đo AC1 và băm `VP-039_en` trên máy owner (gộp vào `EPIC-052F`).

## Notes (written when done)
Not done.
