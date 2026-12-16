# EPIC-052E — Phóng và dịch ảnh trên GPU, tự lùi về CPU

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — bộ nhớ GPU chia cho nhiều tiến trình và hình lệch nhẹ so với bản chuẩn
**Readiness:** Draft — owner đã duyệt ([D-235](../../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md)); chờ `EPIC-052A`, `EPIC-052C` và việc chốt cách cài ở mục 4.2
**Source:** Owner, chat 2026-12-16: *"mục đích vẫn là phải tận dụng được hết phần cứng của host hiện tại"*
**Risk:** 🟡 — hình bản final lệch tối đa 2/255; GPU có thể hết bộ nhớ khi chạy nhiều tiến trình
**Size:** M — hai bộ thích ứng mới, chỗ chọn và test
**Epic:** [EPIC-052](../README.md)
**Gate:** Implement
**Depends on:** [D-235](../../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md) (đã duyệt), [EPIC-052A](EPIC-052A_map-and-still-layer-waste.md), [EPIC-052C](EPIC-052C_implement-frame-transport-and-ram.md)

---

## 1. Context and problem

### 1.1 Context
RTX 3060 chỉ bận 5 % khi dựng. `cv2.warpAffine` bậc ba chiếm 45 % thời gian vẽ của `VP-040_en` và 67 % của `VP-039_en` ([bản soát](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3, `PF-2`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phóng và dịch ảnh mất 47 ms mỗi lần trên một luồng CPU, trong khi GPU làm cùng việc trong 3,2 ms | Chưa có bộ thích ứng nào chạy phép này ngoài CPU | C3 |
| PRB-2 | Kết quả trên GPU không trùng từng byte: 63 khung `VP-040_en` lệch tối đa 1/255, 106 khung `VP-039_en` tối đa 2/255 | Cách làm tròn khác nhau | AC3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) | §1, §3 `PF-2` | Authoritative | 2026-12-16, `eb76d33e` |
| [D-146](../../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md) | §3 | Authoritative | Bộ lấy mẫu chuẩn của bản final |
| [D-235](../../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md) | §3 | Authoritative | 2026-12-16 |
| [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) | §3 tầng 2 và 3 | Authoritative | Đường lùi CPU |
| `tools/vidkit/vidkit/core/impl/cv_lanczos_sampler.py` | `CvCubicSampler._sample_with` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/core/impl/cv_image_warper.py` | `CvImageWarper.warp` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/project/impl/render_adapters.py` | `make_sampler`, `make_warper` | Authoritative | `eb76d33e` |

### 1.4 Scope
- **In-scope:** bộ lấy mẫu và bộ warp dùng OpenCL của OpenCV đã cài, chỗ chọn chúng, tên bộ đã dùng trong manifest, test.
- **Out-of-scope:** ghép lớp, vẽ chữ, làm mờ trên GPU; thư viện mới.
- **Invariants to preserve:** máy không có GPU dựng ra hình như hôm nay; một bản dựng không trộn hai bộ lấy mẫu; tên bộ lấy mẫu và bộ warp nằm trong khóa đệm cảnh.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tốc độ | `VP-040_en`, 8 tiến trình, ≤ 31 s (bản thử 28,2 s) | PRB-1 |
| CR-2 | Hình | Lệch tối đa 2/255, trung bình dưới 0,001/255 | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. `VP-040_en` vẽ và mã hóa bằng 8 tiến trình, không đệm cảnh, ≤ 31 s (CR-1, C3).
- [ ] 2. Trên các khung của `EPIC-052A` tiêu chí 2: lệch tối đa 2/255 (CR-2, AC3).
- [ ] 3. OpenCL vắng mặt hoặc lỗi lúc khởi động: bản dựng dùng CPU cho mọi khung và báo một dòng, có test (AC3).
- [ ] 4. Owner đã xem tờ ảnh đối chiếu CPU và GPU (AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** GPU cho mọi mức chất lượng, tự lùi về CPU (D-235, phương án B); cách thử GPU lúc khởi động chưa chốt. Bản thử dùng `cv2.UMat` và `cv2.warpAffine`, giữ tối đa bảy ảnh trên GPU mỗi tiến trình; 8 tiến trình dùng tới khoảng 2,5 GB bộ nhớ GPU (gồm cả phần của Windows). Bản thử chỉ đổi bộ lấy mẫu, chưa đổi bộ warp.
- **Rationale:** không thêm gói. Khi thử riêng phần này trước `A` và `C` thì chỉ lợi khoảng 10 % ở 5 tiến trình, nên task đứng sau chúng.
- **Decision / authority reference:** [D-235](../../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md), bổ sung cho D-146.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Task này | Chọn cách thử GPU lúc khởi động và cách chọn bộ thích ứng, rồi đổi sang `Ready` | Đủ DoR-1 đến DoR-7 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** GPU vắng mặt hoặc lỗi lúc khởi động thì cả bản dựng dùng CPU.
- **Stop conditions:** lệch quá 2/255; cần cài thư viện mới.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/impl/`, `tools/vidkit/vidkit/project/impl/render_adapters.py` | Hai bộ thích ứng và chỗ chọn |
| `build-manifest.json`, khóa đệm cảnh | Có tên bộ lấy mẫu và bộ warp đã dùng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m vidkit video-build <VP-040_en> --quality final --workers 8` | `phase render and encode` ≤ 31 s | Not done | Not done |
| 2 | So từng khung CPU và GPU | Tối đa 2/255 | Not done | Not done |
| 3 | `python tools/vidkit/run_tests.py --full` | Xanh, gồm test đường lùi | Not done | Not done |
| 4 | Owner xem tờ ảnh | Owner đồng ý | Not done | Not done |

- **Independent review:** Pending fresh reviewer context, ở [EPIC-052F](EPIC-052F_independent-review-and-remeasure.md).

## Notes (written when done)
Not done.
