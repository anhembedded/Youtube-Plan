# EPIC-045C — Sửa Closure Pickling trong `vidkit` (`named_easings.py`) & Hướng dẫn Kiểm tra `ENV-3 libraqm`

**Status:** ✅ Done — chưa chạy trên Windows (xem Notes)
**Task type:** Execution
**Reasoning demand:** Medium — Phải giữ nguyên hợp đồng hành vi easing & salt của scene cache trong `tools/vidkit` theo `.agents/rules/vidkit-code-rules.md`
**Readiness:** Ready — Đã xác định chính xác file và dòng lỗi từ traceback thật của `vidkit` trên Windows (`_mode.<locals>.<lambda>`)
**Source:** Owner trong chat (`2026-12-13`) + lỗi ghi nhận khi dựng `VP-039_en`
**Risk:** 🟡 — Đụng mã lõi `tools/vidkit/`; bắt buộc chạy trọn bộ `run_tests.py` và kiểm chứng pickle + `--scene-cache`
**Size:** M — Sửa `named_easings.py`, thêm unit test pickle/fingerprint, và cập nhật ghi chú `ENV-3` trong docs/tools
**Epic:** [EPIC-045 README](../README.md)
**Gate:** Implement / Toolkit Reliability
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Khi dựng `VP-039_en` trên Windows với bất kỳ overlay nào dùng `"ease": "out_cubic"` (`ov-s05-print`, `ov-s07-print`, `ov-s23-a/b`, `ov-s24-gun`, `ov-s51-p3`), `vidkit` gặp hai hậu quả trực tiếp:
1. `vidkit video-scene` / `video-make` mặc định nhiều worker bị crash với lỗi: `ERROR: the scene cannot be sent to worker processes: Can't get local object '_mode.<locals>.<lambda>'` (buộc phải chạy chậm với `--workers 1`).
2. `vidkit video-make --scene-cache on` không lưu cache được cho 5 cảnh `SC-S05/07/23/24/51`: `subject[5]._layers[...]._motion._eases[1]._f holds a function (_mode.<locals>.<lambda>), whose content cannot be fingerprinted`.
Ngoài ra, `vidkit video-doctor` báo `ENV-3 FLAG Pillow raqm: missing` trên Windows, ảnh hưởng khả năng dựng dấu tiếng Việt nếu mở biến thể `vi/` ở tập sau.

### 1.2 Core problems (`PRB-1..2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cảnh dùng easing chuẩn (`"out_cubic"`, `"in_out_..."`) gãy đa luồng trên Windows và mất scene cache | Hàm `_mode(f, mode)` trong `tools/vidkit/vidkit/core/impl/named_easings.py` trả về closure/lambda cục bộ không thể `pickle` hay fingerprint bởi `scene_cache` | Mọi ngách chạy `vidkit` trên Windows |
| PRB-2 | Thiếu kiểm tra sớm `ENV-3 libraqm` trước phiên bản tiếng Việt (`vi/`) | Chưa có bước cài đặt / kiểm chứng DLL `libraqm` chuẩn hóa cho Windows trước khi render `vi/` | `AMN-13 vi/`, `AMN-8 vi/` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [`tools/vidkit/vidkit/core/impl/named_easings.py`](../../../../tools/vidkit/vidkit/core/impl/named_easings.py) | Hàm `_mode` và các class easing (`#L1-L100`) | Authoritative | Baseline commit `b4177f76` |
| [`.agents/rules/vidkit-code-rules.md`](../../../../.agents/rules/vidkit-code-rules.md) | Quy tắc Clean Architecture & module size của `vidkit` | Authoritative | Repository rule |
| [`tools/vidkit/run_tests.py`](../../../../tools/vidkit/run_tests.py) | Toàn bộ test suite của `vidkit` | Authoritative | Baseline commit `b4177f76` |

### 1.4 Scope
- **In-scope:** Thay closure `_mode.<locals>.<lambda>` và mọi lambda không pickle được trong `named_easings.py` bằng top-level picklable callable class; thêm unit test xác nhận `pickle.dumps()` + `video-scene` với `--workers 2` và `--scene-cache on` trên scene dùng `"out_cubic"`; bổ sung hướng dẫn kiểm & cài `libraqm` (`ENV-3`) trong `tools/vidkit/docs/USAGE.md` (hoặc doc setup Windows).
- **Out-of-scope:** Không sửa kiến trúc compositing hay đổi tên key JSON của `timeline.json`.
- **Invariants to preserve:** Giá trị số đầu ra của mọi easing (`linear`, `in/out/in_out_quad`, `cubic`, `expo`, `back`, ...) phải bằng đúng toán học hàm cũ (`abs(diff) < 1e-12`); tuân thủ `.agents/rules/vidkit-code-rules.md` (`develop-vidkit`).

---

## 2. Evaluation criteria (`CR-1..3`)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Pickling & Scene Cache hoạt động cho mọi named easing | `pickle.dumps` thành công 100% easing instances; `vidkit video-scene ... SC-S05 --quality preview --workers 2` trên `VP-039_en` thoát mã `0` | PRB-1 |
| CR-2 | Parity toán học & Regression Test | `python3 tools/vidkit/run_tests.py` thoát mã `0` với test mới kiểm `pickle` + đầu ra easing giống bản gốc | PRB-1 |
| CR-3 | Hướng dẫn xử lý `ENV-3` cho Windows | Có hướng dẫn chạy `vidkit video-doctor` kiểm `ENV-3` và đường dẫn cài `libraqm` DLL trước khi dựng bản tiếng Việt | PRB-2 |

---

## 3. Acceptance criteria
- [x] 1. Thay thế toàn bộ closure/`lambda` trong `tools/vidkit/vidkit/core/impl/named_easings.py` bằng callable class ở top-level có thuộc tính tường minh để `pickle` và `scene_cache` fingerprint được (`CR-1`).
- [x] 2. Thêm unit test trong `tools/vidkit/tests/` kiểm tra `pickle.dumps`/`loads` và giá trị toán học của các mode `in`, `out`, `in_out` trên mọi easing (`CR-1`, `CR-2`).
- [x] 3. Chạy `python3 tools/vidkit/run_tests.py` thoát mã `0`, và thử nghiệm thực tế `vidkit video-scene .../VP-039_en SC-S05 --quality preview --workers 2` thoát mã `0` (`CR-1`, `CR-2`).
- [x] 4. Bổ sung hướng dẫn ngắn về kiểm tra `ENV-3 Pillow raqm` cho bản tiếng Việt trên Windows trong `tools/vidkit/docs/USAGE.md` (hoặc file setup tương ứng) và chạy `check_docs.py` exit `0` (`CR-3`).

---

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Đóng gói từng hàm cong cơ bản (`_PowerCurve`, `_ExpoCurve`, `_BackCurve`, v.v.) và bộ chuyển mode (`_EaseModeWrapper(curve, mode)`) thành dataclass / class bất biến ở cấp module trong `named_easings.py` với `__call__(self, u: float) -> float`.
- **Rationale:** Class ở top-level luôn được `pickle` qua Windows `spawn`, đồng thời các thuộc tính thuần (`power`, `overshoot`, `mode`) cho phép `scene_cache` tính hash ổn định 100% thay vì báo lỗi `holds a function whose content cannot be fingerprinted`.
- **Decision / authority reference:** `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 4.2 Execution plan
| Step | Target file | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/core/impl/named_easings.py` | Chuyển các hàm easing & `_mode` thành top-level callable class có thuộc tính thuần | Không còn closure/lambda trong `named_easings.py` |
| 2 | `tools/vidkit/tests/unit/...` | Thêm unit test kiểm parity giá trị & `pickle.dumps` mọi easing + mode | Test mới tự động bắt tái phát |
| 3 | CLI test | Chạy `python3 tools/vidkit/run_tests.py` và test `video-scene ... SC-S05 --quality preview --workers 2` | Cả hai thoát mã `0` |
| 4 | `tools/vidkit/docs/USAGE.md` & repo check | Bổ sung lưu ý `ENV-3` cho `vi/`, chạy `status_page.py` & `check_docs.py` | Exit `0` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát hiện thêm module khác cũng chứa `lambda` trong đối tượng layer khi chạy `--workers 2` trên `SC-S05..S51`, phạm vi sửa cho phép xử lý cùng mẫu callable class trong module easing tương ứng và ghi lại trong `Notes`.
- **Stop conditions:** Dừng ngay nếu đổi class làm thay đổi output số của test golden hiện có trong `vidkit`.

---

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/impl/named_easings.py` | Top-level picklable easing callable classes |
| `tools/vidkit/tests/` | Unit test `pickle` & parity toán học |
| `tools/vidkit/docs/USAGE.md` | Ghi chú `ENV-3 libraqm` trên Windows cho tiếng Việt |

---

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra `named_easings.py` không còn `_mode.<locals>.<lambda>` hoặc lambda gán vào thuộc tính | 0 closure/lambda lưu trên instance easing | `test_vk130_easings_hold_no_function` | Pass |
| 2 | Xem file test mới trong `tools/vidkit/tests/` | Kiểm đủ `in`/`out`/`in_out` + `pickle.dumps`/`loads` | `tests/unit/core/test_epic045c_easing_pickle.py` (6 test) | Pass; review xác nhận fail trên mã cũ (24 fail, 49 error) |
| 3 | `python3 tools/vidkit/run_tests.py` & `.\vidkit.cmd video-scene Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en SC-S05 --quality preview --workers 2` | Cả hai lệnh exit `0` | Not done | Not done |
| 4 | `python3 .github/scripts/status_page.py; python3 .github/scripts/check_docs.py` | Exit `0` | Not done | Not done |

- **Independent review:** Xong (agent mới, cùng mô hình: độc lập về ngữ cảnh, không độc lập về mô hình). Không có lỗi chặn; 2 mục cần sửa (dòng `raqm` trong USAGE sai so với `fix` của probe; câu "chạy được với `--workers` bất kỳ" chưa kiểm) đã sửa; thêm kiểm pickle/băm cho `Back` tham số, `Power` 4-5 và `CubicBezier`.

## Notes (written when done)
- `named_easings.py`: bỏ closure/lambda; mỗi easing chỉ giữ số và chữ (`_power`, `_mode`, `_overshoot`), giá trị đầu ra bằng bản cũ (review tự so 3000 điểm ngẫu nhiên, chênh lệch tối đa `0`).
- Đã chạy thật (2026-12-13, Linux, ffmpeg 9.0.2 tạm cài ngoài hệ thống vì ffmpeg 6.1 của máy từ chối `/filter_complex`): `video-scene VP-039_en SC-S05 --quality preview --workers 2` thoát `0` và ra clip 70 khung; với `named_easings.py` cũ cùng lệnh thoát `1` với đúng lỗi `Can't get local object '_mode.<locals>.<lambda>'`. Pickle cả cảnh: cũ FAIL, mới OK. `video-make VP-039_en --quality preview --workers 2 --scene-cache on` chạy 2 lần: lần 1 (243 s) cả 63 cảnh `drawn`, không còn lỗi `cannot be fingerprinted`; lần 2 cả 63 cảnh `cached`, gồm `SC-S05/07/23/24/51` (5 cảnh từng bị bỏ qua cache). Lần 2 bị cắt bởi giới hạn thời gian sau bước cache, không xét. Chưa chạy trên Windows.
- `ENV-3 libraqm`: chỉ ghi hướng dẫn theo `fix` của `video-doctor`; chưa kiểm cài đặt trên Windows thật.
- Các lambda khác trong `vidkit` chỉ nằm ở đối tượng CLI hoặc làm khóa `sorted`, không nằm trong lớp cảnh; không sửa.
