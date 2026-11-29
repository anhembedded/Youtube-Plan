# EPIC-025B — Cài đặt `--quality preview` (`480p @ 10 fps`), pre-warm cache, `gl="angle"` và nâng cấp lint/compositor

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — Cài đặt dựa trên hợp đồng `DoR-1..7` đã được `EPIC-025A` khóa sẵn, viết đủ 4 tầng test và bảo đảm tương thích ngược 100% cho `--quality final`.
**Readiness:** Ready — hợp đồng thiết kế khóa trong cùng phiên (SPEC, D-177/D-176); đã thực thi.
**Source:** [EPIC-025](../README.md) & hậu kiểm `VP-022_en`.
**Risk:** 🟡 — Đụng vào `scaled_project`, `RemotionMotionRenderer` và bộ ghép khung chính `CvFrameBlender`.
**Size:** L — Sửa `project`, `media`, `qa`, `core` (nếu có fast-path copy), `render_bridge.mjs`, `USAGE.md` và test 4 tầng.
**Epic:** [EPIC-025](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [EPIC-025A](EPIC-025A_design-preview-profile-and-gpu-pipeline.md).

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-025A` chốt thiết kế `VK-94..97`, `EPIC-025B` thực hiện cài đặt đồng bộ bộ 4 cải tiến hiệu năng và chất lượng dựng video cho `vidkit`.

### 1.2 Core problems (`PRB-1..PRB-5`)
Xem [EPIC-025A](EPIC-025A_design-preview-profile-and-gpu-pipeline.md#12-core-problems-prb-1prb-5).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/incomplete/EPIC-025A_design-preview-profile-and-gpu-pipeline.md` | Thiết kế đã chốt | Authoritative | Chờ `EPIC-025A` khóa |
| `tools/vidkit/docs/SPEC.md` | `VK-94..97` | Authoritative | Chờ `EPIC-025A` cập nhật |

### 1.4 Scope
- **In-scope:** Cài đặt `--quality preview` (`480p @ 10 fps`), pre-warm tuần tự `MotionCache` + `auto_prune_entries` động, `gl_backend` trong `RemotionMotionRenderer` + `render_bridge.mjs`, kiểm va chạm `stop_*` trong `TextOverlapRule`, và fast-path compositor kèm test 4 tầng + cập nhật `USAGE.md`.
- **Out-of-scope:** Thay đổi đầu ra pixel của `--quality final`.
- **Invariants to preserve:** `vidkit-code-rules.md`, 4 tầng test `run_tests.py` xanh, test Node `remotion` (`typecheck`/smoke) xanh, output `--quality final` giữ nguyên 100%.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chế độ `--quality preview` hoạt động xuyên suốt CLI | `video-build` / `video-make` / `video-scene` xuất `_preview.mp4` (`854×480` hoặc `480×854`, `10 fps`) không chạm file final | PRB-1 |
| CR-2 | Pre-warm, GPU `angle`, lint `stop_*` & fast-path có test chứng minh | 4 tầng test `vidkit` PASS; test `LINT-OVERLAP` bắt được va chạm `stop_*` ↔ `title_cartouche` | PRB-2..PRB-5 |

## 3. Acceptance criteria
- [x] 1. Lệnh `--quality preview` chạy thông suốt không làm mất hay ghi đè `.mp4` / `build-manifest.json` chính (`O2`, `C3`).
- [x] 2. `MotionCache` pre-warm tuần tự và tự mở rộng `auto_prune_entries`; `RemotionMotionRenderer` truyền `gl_backend` sạch theo DI (`R-40`, `D-171`).
- [x] 3. `TextOverlapRule` bắt được va chạm nhãn `stop_*` nội bộ bản đồ; fast-path compositor qua kiểm tra byte-equivalence; toàn bộ test & `USAGE.md` xanh (`AC3`, `D-146`).

> Tiêu chí 2 và 3 được viết lại bởi thiết kế `EPIC-025A` ([D-176](../../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md), owner cho phép thiết kế lại, **chờ owner xác nhận**): "`auto_prune_entries` động" thành trần đệm theo dung lượng có ghim; fast-path nằm ở FX-17 chứ không viết lại compositor.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Phương án `D-176` và hợp đồng `VK-94..97` do `EPIC-025A` khóa.
- **Rationale:** xem so sánh phương án và số đo trong quyết định bên dưới.
- **Decision / authority reference:** [D-176](../../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project`: `RenderProfile`, ba lệnh dựng | Cài đặt và kiểm | `test_render_profile.py` xanh |
| 2 | `core`, `media`, `project`, `render_bridge.mjs`: pha chuyển động, đệm theo dung lượng, backend GL | Cài đặt và kiểm | `test_motion_cache_budget.py` xanh |
| 3 | `qa`, `fx`: cảnh báo nhãn bản đồ, đường tắt FX-17 | Cài đặt và kiểm | `test_map_chrome_overlap.py`, `test_footage_fast_path.py` xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Backend GL lỗi: thử lại với `null`.
- **Stop conditions:** Dừng nếu `preview` ghi đè bản chính hoặc đường tắt làm đổi byte.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/` (`project/`, `media/`, `qa/`, `core/`) & `remotion/scripts/render_bridge.mjs` | Mã nguồn `VK-94..97` |
| `tools/vidkit/tests/` & `tools/vidkit/docs/USAGE.md` | Bộ kiểm thử 4 tầng và tài liệu CLI |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `test_render_profile.py`; dựng thật `VP-022_en` preview: `matches its composition` | PASS | `test_render_profile.py`, `test_motion_cache_budget.py`, `test_map_chrome_overlap.py`, `test_footage_fast_path.py`, dựng thật `VP-022_en`. `run_tests.py` ngày 2026-11-29 trên máy owner: unit 301 OK, module 658 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa (máy thiếu `libraqm`, `GOLDEN.md`); sau đó thêm 1 test đơn vị hồi quy cho mặt nạ. | Pass |
| 2 | `test_motion_cache_budget.py`, `test_render_profile.py` | PASS | Như hàng 1 | Pass |
| 3 | `test_map_chrome_overlap.py`, `test_footage_fast_path.py`, `run_tests.py` | PASS | Như hàng 1 | Pass |

- **Independent review:** Chuyển cho [EPIC-025C](../incomplete/EPIC-025C_benchmark-and-review-pipeline.md).

## Notes (written when done)
- Đo `--quality preview` trên `VP-022_en` (RTX 3060, 2026-11-29): đệm lạnh 321 giây (pha chuyển động 244 giây, dựng khung 52 giây), đệm ấm 66 giây; mốc so sánh 1.737 giây là bản 1080p đã ghi trong epic. RAM toàn máy đỉnh 98,8% (lạnh, nền 13,5 GiB đang dùng) và 99,1% (ấm, nền 11,3 GiB): **đỉnh RAM chưa giảm**, ở pha dựng khung là các tiến trình Python (tổng working set công cụ 4,1 GiB, cộng trùng bộ nhớ chia sẻ).
- Lỗi có sẵn đã sửa: `video-make --draft-scale` xóa manifest bản chính; đệm tự dọn có thể xóa chuỗi đang cần.
- Lint mới tìm 1 va chạm thật trên `VP-022_en` `SC-16` (`stop_dunhuang` chạm phụ đề của tiêu đề bản đồ); `scenes.json` không sửa (ngoài phạm vi).
- Chưa đo: bản 1080p `final` sau thay đổi.
- Lỗi có sẵn chưa sửa: lần chạy integration đầu trước khi sửa mã đỏ vì `PermissionError` khi đổi tên thư mục cắt footage trên Windows (lần sau xanh khi đã có đệm).
- Rà soát độc lập `D-070` **chưa chạy**: chuyển cho tác vụ `C`.
- Rà độc lập vòng 1 (2026-11-29): **FAIL**; đã sửa `video-make` làm lại phụ đề, dọn đệm đụng lần dựng khác, khung `null` lưu dưới khóa `angle`, và thêm test cho phần nối dây. Việc dọn đệm và đường lùi GL khác ghi chú ở trên: xem D-176 và `VK-95`, `VK-96`.
- Remotion: chỉ chạy `tsc --noEmit` và test tích hợp, không có bước smoke riêng.
- Sau các sửa ngày 2026-11-29: unit 305 OK, module 678 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa.
- `check_docs.py` trong worktree này còn 6 liên kết hỏng tới `build/*.mp4` (tệp không nằm trong Git, thiếu ở worktree, thuộc tài liệu mà thay đổi này không đụng). Tiêu chí 3 được đánh dấu khi chưa tính điểm này.
