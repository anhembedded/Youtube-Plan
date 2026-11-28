# EPIC-025B — Cài đặt `--quality preview` (`480p @ 10 fps`), pre-warm cache, `gl="angle"` và nâng cấp lint/compositor

**Status:** 📝 Draft — Chờ [EPIC-025A](EPIC-025A_design-preview-profile-and-gpu-pipeline.md) khóa đặc tả `VK-94..97`
**Task type:** Execution
**Reasoning demand:** Medium — Cài đặt dựa trên hợp đồng `DoR-1..7` đã được `EPIC-025A` khóa sẵn, viết đủ 4 tầng test và bảo đảm tương thích ngược 100% cho `--quality final`.
**Readiness:** Draft — Chỉ nâng lên `Ready` sau khi `EPIC-025A` hoàn tất và điền đủ bảng `DoR-1..7`.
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
- [ ] 1. Lệnh `--quality preview` chạy thông suốt không làm mất hay ghi đè `.mp4` / `build-manifest.json` chính (`O2`, `C3`).
- [ ] 2. `MotionCache` pre-warm tuần tự và tự mở rộng `auto_prune_entries`; `RemotionMotionRenderer` truyền `gl_backend` sạch theo DI (`R-40`, `D-171`).
- [ ] 3. `TextOverlapRule` bắt được va chạm nhãn `stop_*` nội bộ bản đồ; fast-path compositor qua kiểm tra byte-equivalence; toàn bộ test & `USAGE.md` xanh (`AC3`, `D-146`).

## 4. Approach
Chờ `EPIC-025A` điền phương án kỹ thuật chi tiết (`DoR-4..DoR-7`) trước khi chuyển `Readiness` sang `Ready`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/` (`project/`, `media/`, `qa/`, `core/`) & `remotion/scripts/render_bridge.mjs` | Mã nguồn `VK-94..97` |
| `tools/vidkit/tests/` & `tools/vidkit/docs/USAGE.md` | Bộ kiểm thử 4 tầng và tài liệu CLI |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–3 | `python tools/vidkit/run_tests.py` + `npm.cmd run typecheck` + `check_docs.py` | Toàn bộ PASS | Not done | Not done |

- **Independent review:** Chuyển cho [EPIC-025C](EPIC-025C_benchmark-and-review-pipeline.md).

## Notes (written when done)
Chưa thực hiện — chờ khóa thiết kế ở `EPIC-025A`.
