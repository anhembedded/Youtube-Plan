# EPIC-051B — Cài đặt các rule kiểm tự động `BP-08` trong `tools/vidkit/`

**Status:** 🔵 Ready
**Task type:** Execution
**Reasoning demand:** Medium — implementing deterministic lint rules and audio/crop telemetry checks inside `tools/vidkit/` after design lock
**Readiness:** Ready — thiết kế khóa ở v0.3 sau hai vòng rà soát độc lập (`2026-12-16`)
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟡 — false-positive lint thresholds could block valid creative cuts if not verified on `EP-06` regression fixture
**Size:** M — lint module additions + unit tests in `tools/vidkit/`
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-051A](../completed/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md)

---

## 1. Context and problem

### 1.1 Context
Thực hiện phần cài đặt kiểm tự động `BP-08` theo bản thiết kế đã chốt ở `EPIC-051A`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem `EPIC-051A` `PRB-1` (`VA-nn` dwell Short `> 7 s`, double-crop `MO-13`) | Chưa có rule máy kiểm tra tự động | O2, AC3 |
| PRB-2 | Xem `EPIC-051A` `PRB-2` (chữ chung ảnh `zoompan`, `zoom-in > 45%`, `BGM > 15 dB`) | Chưa có rule máy kiểm tra tự động | O2, AC3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md` | §1, §3 (toàn bộ), §6, §7 (`VK-178`), §8 | Authoritative | v0.3 (2 vòng rà soát độc lập, `2026-12-16`) |
| `.agents/rules/vidkit-code-rules.md` | §1–§4, §6, §7, §9, §10 | Authoritative | HEAD |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | Thêm hàng `VK-nn`; hướng nhập (SAD §4) | Authoritative | HEAD |
| `tools/vidkit/vidkit/qa/`, `project/impl/video_build_cli.py`, `timeline_video_builder.py`, `json_niche_pack_loader.py`, `models/niche_pack.py`, `models/video_build.py` | Đã đọc trong thiết kế | Reference | HEAD |

### 1.4 Scope
- **In-scope:** `VK-178`: quy tắc timeline `qa` (`TimelineRule`, `TimelineRules`, mô hình `TimelineView`...), sáu luật `LINT-*`, `OriginResolver`, `TimelineViewBuilder`, `TimelineLinter`/`StandardTimelineLinter`, `BuiltVideo.plan`, tệp mới `lint_rule_set.py`, khóa `LintSettings` + `_lint_ranges`, hàng SPEC, tài liệu `qa.md`, `project.md`, `USAGE.md`, test bốn tầng theo [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §7.
- **Out-of-scope:** `--draft-fps`, `--safe-zone`, đầu dò fps (`EPIC-051C`); đổi `bed_below_db`/`bed_default_db` (cấm); đọc điểm ảnh của tấm có sẵn; sửa `timeline.json` đã phát hành.
- **Invariants to preserve:** mọi test hiện có của `run_tests.py` xanh; `TL-01..TL-14` không đổi; hợp đồng `timeline.json`/`pack.json` chỉ thêm khóa tùy chọn mặc định tắt; tệp ≤ `400` dòng, hàm ≤ `40` dòng; `video-build` không chặn dựng lại video cũ (mọi luật mới là `warning`).

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không báo động giả trên `EP-06` | `0` cảnh báo `BP-08` trên `timeline.json` + sổ của `VP-041_en`, `VP-042_en` (test hồi quy) | PRB-1, PRB-2 |
| CR-2 | Bắt đủ sáu lỗi mẫu | Mỗi lỗi một test `test_regression_<lỗi>` fail trước khi có luật, xanh sau | PRB-1, PRB-2 |
| CR-3 | Không tốn thêm pha | `analyse` được gọi đúng `1` lần (test đếm); lint `BP-08` chạy `<= 1 s` trên `VP-041_en` (đo, ghi vào Notes) | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Cài đủ sáu luật `LINT-DWELL`, `LINT-DOUBLE-CROP`, `LINT-TEXT-MOTION`, `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-BED-DB` đúng [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §3, `Finding` có `pointer` và `fix`, mức mặc định `warning` (`O2, AC3`).
- [ ] 2. Hàng `VK-178` ở `SPEC.md` có test có tên ở đúng tầng; toàn bộ `run_tests.py --full` xanh; hồi quy `EP-06` cho `0` cảnh báo và sáu lỗi mẫu đều bị bắt (`O2, AC5`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** `OPT-A` của [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md): cổng `TimelineRule` ở `qa` trên `TimelineView` dựng ở `project` từ kết quả `analyse` có sẵn; mặc định `warning`; khóa tư vấn `lint.bed_db_range` (không đổi `bed_below_db`).
- **Rationale:** [DESIGN_BP08_DRAFT1FPS](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §2–§3 (so sánh `SL-01..04` theo `CR-1..CR-7`), qua hai vòng rà soát độc lập.
- **Decision / authority reference:** [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md), [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), `vidkit-code-rules` §1–§2, §10.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/project/impl/video_build_cli.py` | Chuyển `lint_rules` sang `lint_rule_set.py`, nhập lại cùng tên | Còn chỗ trống dòng, `8` test cũ vẫn nhập được |
| 2 | `qa/contracts`, `qa/models`, `qa/impl`, `qa/__init__.py` | Thêm `TimelineRule(s)`, `TimelineView` + 4 mô hình, sáu luật, xuất qua `__all__` | Đơn vị xanh, test hướng nhập xanh |
| 3 | `project/models/niche_pack.py`, `json_niche_pack_loader.py` | Thêm khóa `LintSettings` (§3.3) và `_lint_ranges` | Khóa sai báo lỗi có `fix` |
| 4 | `project/models/video_build.py`, `timeline_video_builder.py` | `BuiltVideo.plan` gán từ `analyse` đã có | `analyse` một lần |
| 5 | `project/contracts`, `project/impl` | `OriginResolver`, `TimelineViewBuilder`, `TimelineLinter` + bản chuẩn; nối vào `StandardBuildCommand` qua hàm tạo | `--lint-only` in cảnh báo `BP-08` |
| 6 | `tests/module/architecture/test_classes.py` | Thêm dataclass mới vào `DATA_ALLOWLIST` (cần Owner duyệt, nêu lý do ở Notes) | Test cấu trúc xanh |
| 7 | `SPEC.md`, `modules/qa.md`, `modules/project.md`, `USAGE.md`, `Docs/VOCABULARY` | Hàng `VK-178` (`M4 · B`), mô tả, bảng mã `LINT-*`; từ vựng đã thêm ở `EPIC-051A` | `check_docs.py` sạch |
| 8 | AMN-13 `pack.json` | Khai các khóa `lint.*` của §3.3 | Dựng `VP-041_en` `--lint-only` cho `0` cảnh báo |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu `__init__` của `StandardBuildCommand` vượt `40` dòng, tách `_defaults`; nếu loader vượt `40` dòng, dùng `_lint_ranges`.
- **Stop conditions:** dừng, báo Owner nếu phải đổi trường bắt buộc của `timeline.json`/`pack.json`; `analyse` bị gọi hai lần mà không tránh được; `video_build_cli.py` vượt `400` dòng sau bước 1; hoặc `0` cảnh báo trên `EP-06` không đạt được mà không nới ngưỡng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/qa/`, `project/` | Mã `VK-178` |
| `tools/vidkit/tests/` | Test đơn vị, mô-đun, hồi quy (sáu lỗi + `EP-06` sạch) |
| `tools/vidkit/docs/`, `Docs/Niches/AMN-13*/` pack | `SPEC`, `qa.md`, `project.md`, `USAGE`, khóa pack |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py --module qa` và `--module project` | Đơn vị + mô-đun mới PASS | Not done | Not done |
| 2 | `python3 tools/vidkit/run_tests.py --full --jobs 4` | Toàn bộ PASS (sau khi có `opencv-python-headless`, `numpy`) | Not done | Not done |
| 2 | `video-build --lint-only` trên `VP-041_en` và `VP-042_en` | `0` cảnh báo `BP-08` | Not done | Not done |
| 1, 2 | `python3 .github/scripts/check_docs.py` | `0` findings | Not done | Not done |

- **Independent review:** một tác nhân ngữ cảnh mới rà riêng task này (D-070, `vidkit-code-rules` §7) trước khi đóng; `EPIC-051E` rà tổng thể sau cùng.

## Notes (written when done)
Not done.
