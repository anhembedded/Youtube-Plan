# EPIC-028B — Ảnh xám tách nền giữ hồ sơ màu của nó

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Low — một nhánh mới ở một hàm, mã đã viết sẵn ở bước.
**Readiness:** Ready — DoR-1..7 đủ.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)); điểm còn mở của rà `D-070` vòng 2, EPIC-024.
**Risk:** 🟢 — chỉ đổi đường của ảnh xám.
**Size:** S
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
`StandardCutoutCommand._one` (`tools/vidkit/vidkit/project/impl/video_cutout_cli.py`, khoảng dòng 130 đến 142) chỉ lấy `icc_profile` khi ảnh là `RGB`, `RGBA` hay `P`, rồi lưu PNG `RGBA`. Ảnh xám (`L`, `LA`, `1`) qua `StandardArtifactMatter._source` thành `RGB` với `R = G = B`, và hồ sơ màu xám bị bỏ (không gắn được hồ sơ xám vào PNG màu). Người rà vòng 2 của EPIC-024 ghi điểm này là còn mở.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ảnh xám ra không còn hồ sơ màu | Đầu ra luôn là `RGBA`, hồ sơ xám không gắn vào ảnh màu | VK-93, D-177 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_cutout_cli.py` | `StandardCutoutCommand._one` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/assets/impl/standard_artifact_matter.py` | `LOSSLESS_MODES` (dòng 12), `_source` | Reference | `27711f60` |
| `tools/vidkit/tests/module/project/test_video_cutout.py` | cách dựng lệnh với `tests/fakes/matting.py` | Reference | `27711f60` |
| `tools/vidkit/tests/module/architecture/test_traceability.py` | `KNOWN_DEFECTS` (dòng 58) | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** `_one`; một test hồi quy trong `test_video_cutout.py`; một dòng `KNOWN_DEFECTS`; một câu trong `tools/vidkit/docs/modules/assets.md` (mục Bất biến) và `tools/vidkit/docs/USAGE.md` (hàng `video-cutout`).
- **Out-of-scope:** ảnh màu; `PillowCutoutSheet`.
- **Invariants to preserve:** pixel `alpha == 255` của đầu ra bằng giá trị của ảnh gốc (D-177); ảnh màu ra giống hệt như trước; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hồ sơ còn | `Image.open(out).info["icc_profile"]` bằng byte của hồ sơ gốc | PRB-1 |
| CR-2 | Pixel giữ nguyên | Mọi pixel đục: giá trị xám ra bằng giá trị gốc | D-177 |

## 3. Acceptance criteria
- [x] 1. Ảnh `L` có hồ sơ màu cho ra PNG `LA` mang đúng hồ sơ đó, pixel đục bằng ảnh gốc. (CR-1)
- [x] 2. Ảnh màu ra như trước (test có sẵn xanh). (CR-1)
- [x] 3. Test hồi quy có trong `KNOWN_DEFECTS`; tài liệu ghi điều này. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** ảnh gốc ở mode `L`, `LA` hay `1` thì lưu `cut.image.convert("LA")` kèm `icc_profile` của ảnh gốc.
- **Rationale:** PNG xám có kênh alpha mang được hồ sơ xám; với `R = G = B = v`, `convert("LA")` của Pillow cho lại đúng `v` (hệ số 299 + 587 + 114 = 1000), nên pixel đục không đổi.
- **Decision / authority reference:** [D-177](../../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md) (pixel đục giữ nguyên).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `_one` | Thêm `grey = opened.mode in ("L", "LA", "1")` trước `cut = ...`; đổi dòng lấy hồ sơ thành `icc = opened.info.get("icc_profile") if opened.mode in ("RGB", "RGBA", "P") or grey else None`; khi lưu: `(cut.image.convert("LA") if grey else cut.image).save(part, format="PNG", icc_profile=icc)` | Ảnh xám ra `LA` |
| 2 | `test_video_cutout.py` | Thêm `test_regression_a_grey_photograph_keeps_its_colour_profile` (docstring: "a grey photograph lost its colour profile when cut out (second D-070 review of EPIC-024, 2026-11-29)"): tạo ảnh `L` 64 × 64 (nền 20, ô vuông giữa 200), lưu PNG với `icc_profile=b"grey-profile-test"` (Pillow ghi byte như được đưa, không kiểm); chạy lệnh với fake matter như các test bên cạnh; kiểm `Image.open(out).mode == "LA"`, `info["icc_profile"]` bằng byte đã gắn, và mọi pixel có alpha 255 có giá trị bằng ảnh gốc | Test xanh |
| 3 | `test_traceability.py` | Thêm vào `KNOWN_DEFECTS`: `"a grey photograph lost its colour profile when cut out (second D-070 review of EPIC-024, 2026-11-29)": ("test_regression_a_grey_photograph_keeps_its_colour_profile", None),` | Test truy vết xanh |
| 4 | `docs/modules/assets.md` mục Bất biến; `docs/USAGE.md` hàng `video-cutout` | Thêm câu: "Ảnh xám ra PNG xám có kênh alpha (`LA`), giữ hồ sơ màu." | Tài liệu khớp |
| 5 | `tools/vidkit` | `python run_tests.py` | unit, module, integration OK; regression như trước |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu `Image.open(out).info` không trả lại đúng byte đã gắn, kiểm khóa `icc_profile` có mặt thay cho so byte và ghi lý do vào Notes.
- **Stop conditions:** một test có sẵn của `video-cutout` đỏ; pixel đục khác ảnh gốc.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_cutout_cli.py` | Nhánh ảnh xám |
| `tools/vidkit/tests/module/project/test_video_cutout.py`, `tests/module/architecture/test_traceability.py` | Test hồi quy |
| `tools/vidkit/docs/modules/assets.md`, `tools/vidkit/docs/USAGE.md` | Một câu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_cutout -v` (trong `tools/vidkit`) | Test mới OK | `test_regression_a_grey_photograph_keeps_its_colour_profile` OK | Pass |
| 2 | `python -m unittest tests.module.project.test_video_cutout -v` | Mọi test cũ OK | 12/12 OK | Pass |
| 3 | `python -m unittest tests.module.architecture.test_traceability -v`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | 3/3 `test_traceability` OK; `check_docs.py` 0 phát hiện trên tệp đổi | Pass |

- **Independent review:** PASS — [EPIC-028D](../completed/EPIC-028D_review-a-to-c.md).

## Notes (written when done)
- `StandardCutoutCommand._one` giữ `icc_profile` và xuất PNG mode `LA` cho ảnh gốc `L`/`LA`/`1`; đã cập nhật `docs/modules/assets.md` và `docs/USAGE.md`.
