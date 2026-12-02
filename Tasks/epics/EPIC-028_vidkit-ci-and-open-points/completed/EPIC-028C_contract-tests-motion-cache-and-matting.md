# EPIC-028C — Mọi cài đặt của `MotionCache` và bốn cổng tách nền được kiểm bằng cùng một test hợp đồng

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — viết test theo mẫu có sẵn; phải đọc docstring cổng để viết đúng điều kiện.
**Readiness:** Ready — DoR-1..7 đủ.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)); điểm còn mở của rà `D-070` EPIC-024 và EPIC-025.
**Risk:** 🟢 — chỉ thêm test.
**Size:** M
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
`VK-47` đòi mọi cài đặt của một cổng qua cùng một test hợp đồng (`tests/contracts.py`, hàm `check_samples`). Cổng `core.MotionCache` có hai cài đặt (`ContentAddressedMotionCache`, `FallbackMotionCache`), các cổng `assets.AlphaPredictor`, `ForegroundEstimator`, `ArtifactMatter`, `CutoutSheet` có một cài đặt mỗi cổng; chưa cổng nào có test hợp đồng (hai lần rà `D-070` ngày 2026-11-29 ghi lại).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Một cài đặt mới có thể phá hợp đồng mà không test nào đỏ | Chỉ có test riêng từng lớp | VK-47, VK-91, VK-95, VK-93 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/core/contracts/motion_renderer.py` | `MotionCache` (dòng 39 đến 60): `resolve_sequence`, `resolve_still`, `prune` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/assets/contracts/matting.py` | bốn cổng và docstring | Authoritative | `27711f60` |
| `tools/vidkit/docs/CONTRACTS.md` | §5.5b | Authoritative | `27711f60` |
| `tools/vidkit/tests/contracts.py` | `check_samples` | Authoritative | `27711f60` |
| `tools/vidkit/tests/module/fx/test_card_style_contract.py` | mẫu một test hợp đồng | Reference | `27711f60` |
| `tools/vidkit/tests/module/media/test_motion_cache_budget.py`, `test_motion_cache_and_sequence.py` | cách dựng hai lớp đệm với `FakeMotionRenderer` (`tests/fakes/doubles.py`) và thư mục tạm | Reference | `27711f60` |
| `tools/vidkit/tests/fakes/matting.py` | `BoxAlphaPredictor`, `PaintingEstimator` | Reference | `27711f60` |
| Hàm khởi tạo (đọc ở tệp của từng lớp): `ContentAddressedMotionCache(cache_dir, renderer, keep_recent_seconds=3600.0)`; `FallbackMotionCache(primary, fallback, reporter)`; `StandardArtifactMatter(predictor, estimator)`; `PillowCutoutSheet(cell=480, square=16)`; `RembgAlphaPredictor(model, reporter)` | `__init__` của từng lớp | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** hai tệp test mới `tools/vidkit/tests/module/media/test_motion_cache_contract.py`, `tools/vidkit/tests/module/assets/test_matting_contract.py`; một hàng ở `docs/CONTRACTS.md` §8.
- **Out-of-scope:** sửa mã của các lớp; nếu test lộ lỗi thì dừng (§4.3).
- **Invariants to preserve:** test không cần mạng, không cần `rembg`, `pymatting` hay Node; adapter cần gói tùy chọn thì `skipTest` có lý do khi gói thiếu; mỗi test có docstring nêu `VK-nn`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Phủ | `check_samples` liệt kê đủ 6 cài đặt, không thiếu mẫu | PRB-1 |
| CR-2 | Có nghĩa | Mỗi điều kiện ở §4.2 có một khẳng định | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `test_every_motion_cache_satisfies_contract` xanh cho hai cài đặt. (CR-1)
- [x] 2. `test_every_matting_port_satisfies_contract` xanh (adapter thiếu gói được bỏ qua có lý do). (CR-1)
- [x] 3. `CONTRACTS.md` §8 ghi hai test. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** theo mẫu `test_card_style_contract.py`: bảng `SAMPLES` từ lớp tới hàm tạo, `check_samples(self, Port, SAMPLES)`, `subTest` từng lớp.
- **Rationale:** cơ chế có sẵn của `VK-47`; lớp mới không có mẫu thì test đỏ.
- **Decision / authority reference:** `VK-47` trong `tools/vidkit/docs/SPEC.md`; code rules §3.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `test_motion_cache_contract.py` | `SAMPLES` của `MotionCache`: `ContentAddressedMotionCache` dựng trên thư mục tạm với `FakeMotionRenderer`; `FallbackMotionCache` bọc hai `ContentAddressedMotionCache` (hai thư mục tạm) và một reporter giả. Mỗi mẫu trả `(cache, renderer_giả)` qua một hàm nhỏ nếu cần đếm số lần dựng | Có mẫu |
| 2 | cùng tệp | Với mỗi lớp, khẳng định: (a) `resolve_sequence(req)` hai lần trả cùng thư mục và thư mục có tệp PNG; (b) `resolve_still(req, 3)` nằm trong thư mục đó và tên `000003.png`; `resolve_still(req, -1)` tên `000000.png`; (c) `prune()` không tham số trả `0` và không xóa gì; (d) `prune(max_entries=0, pinned=[thư mục của req])` không xóa thư mục được ghim; (e) giá trị trả về của `prune` là `int` không âm | 5 khẳng định mỗi lớp |
| 3 | `test_matting_contract.py` | `SAMPLES`: `RembgAlphaPredictor: lambda: RembgAlphaPredictor("birefnet-general", None)`; `PymattingForegroundEstimator: lambda: PymattingForegroundEstimator()`; `StandardArtifactMatter: lambda: StandardArtifactMatter(BoxAlphaPredictor(...), None)` (tham số như ở `tests/unit/assets/test_artifact_matter.py`); `PillowCutoutSheet: lambda: PillowCutoutSheet(cell=64)` | Có mẫu |
| 4 | cùng tệp | Bốn khối `check_samples`. `AlphaPredictor.alpha(ảnh RGB 32 × 24)`: ảnh mode `L`, cùng khổ. `ForegroundEstimator.foreground(ảnh, alpha)`: mode `RGB`, cùng khổ. `ArtifactMatter.cut(ảnh RGB 8 bit, CutoutSettings())`: mọi pixel `alpha == 255` có `RGB` bằng ảnh gốc ở vị trí tương ứng (tính cả phần cắt); ảnh `CMYK` cho `AssetError`. `CutoutSheet.write(...)` (đối số như docstring của cổng): tệp tồn tại và mở được bằng `Image.open`. Khi gọi một adapter ném `MattingUnavailable` (thiếu gói), gọi `self.skipTest(f"{cls.__name__}: optional package missing")` trong `subTest` đó | 4 khối |
| 5 | `docs/CONTRACTS.md` §8 | Thêm hàng `Module` · `test_every_motion_cache_satisfies_contract`, `test_every_matting_port_satisfies_contract` · thư mục tạm, `FakeMotionRenderer`, `BoxAlphaPredictor` · `VK-47, VK-91, VK-93, VK-95` | Có hàng |
| 6 | `tools/vidkit` | `python run_tests.py` | unit, module, integration OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu `FallbackMotionCache` hay `ContentAddressedMotionCache` không dựng được với `FakeMotionRenderer` theo cách trên, dựng đúng như trong `test_motion_cache_budget.py` và ghi vào Notes. Nếu đối số của `CutoutSheet.write` khác mô tả ở `modules/assets.md`, theo docstring của cổng.
- **Stop conditions:** một khẳng định ở bước 2 hay 4 đỏ với lớp thật (đó là lỗi của lớp: ghi vào Resume, báo Planner, không sửa lớp trong task này).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/module/media/test_motion_cache_contract.py` | Mới |
| `tools/vidkit/tests/module/assets/test_matting_contract.py` | Mới |
| `tools/vidkit/docs/CONTRACTS.md` §8 | Một hàng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.media.test_motion_cache_contract -v` (trong `tools/vidkit`) | OK, 2 subTest | `ContentAddressedMotionCache`, `FallbackMotionCache` OK (`keep_recent_seconds=0.0` sau sửa rà soát D-070) | Pass |
| 2 | `python -m unittest tests.module.assets.test_matting_contract -v` | OK; subTest bỏ qua có lý do | `vk-ci` Pillow-only: `OK (skipped=2)` (`RembgAlphaPredictor`, `PymattingForegroundEstimator`); môi trường đủ gói: `OK` | Pass |
| 3 | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | unit, module, integration OK; 0 phát hiện | `unit` 318/318, `module` 719/719, `integration` 50/50 OK; `CONTRACTS.md` §8 đã ghi | Pass |

- **Independent review:** PASS — [EPIC-028D](../completed/EPIC-028D_review-a-to-c.md).

## Notes (written when done)
- Sau rà soát độc lập EPIC-028D: đã sửa `keep_recent_seconds=0.0` trong `test_motion_cache_contract.py` để chứng minh thật sự bảo vệ `pinned`, và tách `test_matting_contract.py` thành 4 helper ≤ 40 dòng.
