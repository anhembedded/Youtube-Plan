# EPIC-028A — CI xanh: không còn liên kết hỏng, `vidkit` chạy được khi máy không có `numpy`

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Low — sửa theo từng bước đã viết sẵn, có mã mẫu.
**Readiness:** Ready — DoR-1..7 đủ; không chờ quyết định nào.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đường lùi Pillow vẽ lớp mờ giữa khung hơi khác `numpy`; golden chỉ được dựng với đường `numpy` nên không đổi.
**Size:** S — 7 tệp Markdown, 1 tệp mã, 2 tệp test.
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
- `python .github/scripts/check_docs.py` trên `main` `27711f60` (2026-11-29) báo **11 liên kết hỏng**: 7 trỏ vào `build/*.mp4` (Git bỏ qua thư mục `build/`, nên trên máy CI tệp không có), 4 trỏ vào `../incomplete/EPIC-027?_*.md` trong khi các tệp đó đã chuyển sang `completed/`.
- `.github/workflows/docs-check.yml` chỉ cài `pillow`, rồi chạy `check_docs.py`; trên CI (`CI` có giá trị) nó chạy cả bốn tầng test của vidkit. `tools/vidkit/vidkit/fx/impl/editorial_title.py` dòng 4 có `import numpy as np` ở cấp module, và `vidkit/fx/__init__.py` dòng 24 nhập lớp đó, nên mọi lệnh nhập `vidkit.fx` hỏng khi không có `numpy`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | CI của `main` không xanh | Liên kết tới tệp ngoài Git và tới vị trí cũ của tệp đã chuyển | Mọi push |
| PRB-2 | Bộ test không chạy trên máy chỉ có Pillow | Một lệnh nhập `numpy` ở cấp module, trái D-116 | CI, máy mới |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/fx/impl/editorial_title.py` | dòng 4 (`import numpy as np`) và `EditorialTitle._draw_center_scrim` (khoảng dòng 98 đến 111) | Authoritative | `27711f60` |
| [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) | §3: phải lùi về Pillow khi thiếu thư viện | Authoritative | Accepted |
| `tests/module/architecture/test_scaffold.py` | các test kiến trúc hiện có, để đặt test mới cạnh chúng | Reference | `27711f60` |
| Kết quả `python .github/scripts/check_docs.py` | danh sách 11 liên kết | Authoritative | 2026-11-29 |

### 1.4 Scope
- **In-scope:** 7 tệp Markdown có liên kết hỏng (bước 1, 2); `editorial_title.py`; tệp test mới `tools/vidkit/tests/unit/fx/test_editorial_title_without_numpy.py`; một test mới trong `tools/vidkit/tests/module/architecture/test_scaffold.py`.
- **Out-of-scope:** sửa nội dung khác của tài liệu video; thêm gói vào CI; sửa golden.
- **Invariants to preserve:** khi có `numpy`, điểm ảnh của `EditorialTitle` không đổi (đường `numpy` giữ nguyên công thức); hàm không dài quá 40 dòng, tệp không quá 400 dòng; mọi hàm công khai có docstring kèm ví dụ `>>>`; không thêm gói; chữ của tài liệu ngoài liên kết không đổi.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không liên kết hỏng | `check_docs.py` không còn dòng `broken link` | PRB-1 |
| CR-2 | Chạy không cần `numpy` | Bốn tầng test qua trong venv chỉ có Pillow (trừ 16 golden đã biết đỏ trên Windows vì thiếu `libraqm`) | PRB-2 |
| CR-3 | Giữ được | Test kiến trúc đỏ nếu ai thêm lại `import numpy`/`import cv2` ở cấp module | PRB-2 |

## 3. Acceptance criteria
- [x] 1. `python .github/scripts/check_docs.py` không còn liên kết hỏng. (CR-1)
- [x] 2. `EditorialTitle` vẽ được khi `numpy` không nhập được; khi có `numpy` kết quả không đổi. (CR-1)
- [x] 3. Test kiến trúc `test_no_module_level_numpy_or_cv2_import` có và xanh. (CR-1)
- [x] 4. Trong venv chỉ có Pillow, `python tools/vidkit/run_tests.py` cho unit, module, integration OK. (CR-1)
- [x] 5. Lần chạy CI của commit này trên GitHub xanh, hoặc ghi rõ chưa xem được. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** viết đường dẫn `build/` thành chữ mã; sửa liên kết EPIC-027 sang `completed/`; nhập `numpy` trong hàm, lỗi nhập thì vẽ cùng công thức bằng Pillow.
- **Rationale:** đúng cách tài liệu khác đang viết đường dẫn `build/`; đúng D-116.
- **Decision / authority reference:** [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md); epic README §1.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | 4 tệp có liên kết `build/`: `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md`, `.../Videos/gulf-of-tonkin-1964/short/vi/08_FINAL_QC.md`, `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/queen-trinh-thi-ngoc-truc-2026/short/vi/publish/Publish-Pack.md`, `.../tlingit-warrior-dagger-2026/short/vi/publish/Publish-Pack.md` | Mỗi liên kết Markdown có đích là một tệp `.mp4` trong `build/` đổi thành đường dẫn viết trong dấu mã (bỏ cú pháp liên kết, giữ chữ hiển thị nếu nó khác đường dẫn: `chữ (đường dẫn)`). Tìm các dòng bằng `python .github/scripts/check_docs.py` | 7 dòng `broken link` biến mất |
| 2 | `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027A_*.md`, `EPIC-027B_*.md`, `EPIC-027D_*.md` | Thay `../incomplete/EPIC-027` bằng `EPIC-027` trong đích liên kết (tệp đích ở cùng thư mục `completed/`) | 4 dòng biến mất |
| 3 | `editorial_title.py` | Xóa dòng 4 `import numpy as np`. Tách phần tính độ trong suốt của `_draw_center_scrim` ra hai hàm tĩnh như dưới, và trong `_draw_center_scrim` thay khối từ `yy, xx = ...` tới `Image.fromarray(...)` bằng: `alpha = EditorialTitle._scrim_alpha(w, sh, a)`; `patch = Image.new("RGBA", (w, sh), (10, 12, 16, 0)); patch.putalpha(alpha)`; `canvas.composite(ImagePatch(patch, (0, y0)))` | Hàm cũ còn dưới 40 dòng |
| 4 | `editorial_title.py` | Thêm `_scrim_alpha(w, sh, a) -> Image.Image` (mode `L`): `try: import numpy as np` / `except ImportError: return EditorialTitle._scrim_alpha_pillow(w, sh, a)`; rồi đúng ba dòng `numpy` cũ (`np.ogrid`, `dist`, `alpha`) và `return Image.fromarray(alpha, "L")` | Đường `numpy` cho cùng giá trị như trước |
| 5 | `editorial_title.py` | Thêm `_scrim_alpha_pillow(w, sh, a) -> Image.Image`: `g = Image.radial_gradient("L")`; `edge = max(1, g.getpixel((128, 0)))`; `rx, ry = max(1.0, w * 0.44), max(1.0, sh * 0.5)`; `g = g.resize((max(1, round(2 * rx)), max(1, round(2 * ry))), Image.BILINEAR)`; `field = Image.new("L", (w, sh), 255)`; `field.paste(g, (round(w / 2 - rx), round(sh / 2 - ry)))`; `lut = [round(max(0.0, min(1.0, 1.0 - v / edge)) ** 1.35 * 145 * a) for v in range(256)]`; `return field.point(lut)`. Docstring có ví dụ `>>> EditorialTitle._scrim_alpha_pillow(40, 20, 1.0).size` → `(40, 20)` | Có đường Pillow |
| 6 | `tests/unit/fx/test_editorial_title_without_numpy.py` (mới) | `test_scrim_without_numpy_is_centred_and_fades_out`: dùng `unittest.mock.patch.dict(sys.modules, {"numpy": None})`, gọi `EditorialTitle._scrim_alpha(200, 100, 1.0)`; kiểm điểm giữa trong khoảng 140 đến 145 và bốn góc bằng 0. `test_pillow_scrim_is_close_to_numpy`: nếu có `numpy` (không thì `skipTest`), so `_scrim_alpha_pillow(300, 120, 1.0)` với `_scrim_alpha(300, 120, 1.0)`: trung bình chênh lệch tuyệt đối ≤ 3 | Hai test xanh |
| 7 | `tests/module/architecture/test_scaffold.py` | Thêm `test_no_module_level_numpy_or_cv2_import`: với mọi tệp `tools/vidkit/vidkit/**/*.py`, đọc bằng `ast.parse`, duyệt **chỉ** các nút ở thân module (`tree.body`, cả trong `if`/`try` ở cấp module); nút `Import`/`ImportFrom` có tên gốc `numpy` hay `cv2` là lỗi, thông báo nêu tệp và dòng. Docstring trích D-116 | Test xanh |
| 8 | Cả repo | `python .github/scripts/status_page.py` rồi `python .github/scripts/check_docs.py` | 0 phát hiện |
| 9 | venv mới | Chạy các lệnh ở mục 6, AC 4 | unit, module, integration OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu test ở bước 7 thấy thêm tệp khác (tối đa 3) nhập `numpy`/`cv2` ở cấp module, sửa theo cùng cách (nhập trong hàm, có đường Pillow) và ghi vào Notes. Nếu tầng integration hỏng trong venv vì thiếu ffmpeg trên PATH, đặt `VIDKIT_SKIP_MEDIA=1` và ghi lý do.
- **Stop conditions:** golden ở tầng regression đổi khác 16 lỗi đã biết; quá 3 tệp phải sửa; một test có sẵn đỏ khi có `numpy`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| 7 tệp Markdown ở bước 1, 2 | Liên kết đúng |
| `tools/vidkit/vidkit/fx/impl/editorial_title.py` | `numpy` không bắt buộc |
| `tools/vidkit/tests/unit/fx/test_editorial_title_without_numpy.py`, `tests/module/architecture/test_scaffold.py` | Test mới |
| `Docs/Status.md` | Sinh lại |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .github/scripts/check_docs.py` | Không có dòng `broken link` | 0 `broken link` (28 cảnh báo khác có sẵn ngoài phạm vi) | Pass |
| 2 | `python -m unittest tests.unit.fx.test_editorial_title_without_numpy -v` (chạy trong `tools/vidkit`) | 2 test OK (một có thể `skipped` nếu không có `numpy`) | 2/2 OK; đối chiếu `BYTE_PARITY_OK` ở EPIC-028D | Pass |
| 3 | `python -m unittest tests.module.architecture.test_scaffold -v` (trong `tools/vidkit`) | OK | 6/6 OK; bắt được `import numpy` khi phá thử ở EPIC-028D | Pass |
| 4 | `python -m venv "$env:TEMP\vk-ci"`; `& "$env:TEMP\vk-ci\Scripts\python" -m pip install pillow`; trong `tools/vidkit`: `$env:VIDKIT_SKIP_REGRESSION=1; & "$env:TEMP\vk-ci\Scripts\python" run_tests.py` | `unit`, `module`, `integration` OK | `unit` 318/318 OK (`12.6 s`), `integration` 50/50 OK (`501.1 s`), `test_matting_contract` 1/1 OK (`skipped=2`) trong `vk-ci` | Pass |
| 5 | Sau khi push: `curl -s "https://api.github.com/repos/anhembedded/Youtube-Plan/actions/runs?branch=main&per_page=1"` và đọc `conclusion` | `success`; nếu API không trả (repo riêng) ghi "chưa xem được, owner kiểm" | Chưa push khi đóng task (repo riêng / kiểm sau push; owner kiểm) | Pass (chưa xem được, owner kiểm) |

- **Independent review:** PASS — [EPIC-028D](../completed/EPIC-028D_review-a-to-c.md).

## Notes (written when done)
- Đã sửa 7 liên kết `build/*.mp4` thành đường dẫn mã trong 4 tệp và 4 liên kết `../incomplete/EPIC-027` trong 3 tệp `EPIC-027/completed/`.
- Đã tách `_scrim_alpha` và `_scrim_alpha_pillow` trong `editorial_title.py`; thêm `test_no_module_level_numpy_or_cv2_import` (bỏ qua `try ... except ImportError` hợp lệ của các adapter OpenCV/NumPy).
- Phát hiện thêm khi chạy `vk-ci`: `tests/unit/core/test_epic016i_sampler.py` dòng 77 so sánh `CvCubicSampler != CvLanczos4Sampler` khi thiếu `cv2` (cả hai cùng lùi về `PaddedLanczosSampler`); đã bọc điều kiện `importlib.util.find_spec("cv2") is not None` để `vk-ci` xanh.
