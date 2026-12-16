# EPIC-052 — `vidkit` dựng video tận dụng phần cứng của máy owner

- **Status:** 🔵 Planned (`EPIC-052A` và `EPIC-052B` đang `Ready`; owner sẽ bắt đầu sau)
- **Origin:** Owner, chat 2026-12-16: *"mục đích vẫn là phải tận dụng được hết phần cứng của host hiện tại"*, rồi *"tạo epic push, tui sẽ làm sau"*
- **North star:** [Soát hiệu năng 2026-12-16](../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) (mọi số đo và các điểm nghẽn `PF-1` đến `PF-8`)
- **Phases:** `Charter: skipped — phạm vi nằm ở mục 5 và 6 của bản soát · Discover: skipped — bản soát đã đo và bác bỏ các giả thuyết sai · De-risk: skipped — các bản vá thử đã chạy trên hai video thật · Tracking: TRACKING.md`
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions (optional):** [D-235](../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md), [D-236](../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md)
- **Dependencies:** [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-146](../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md), [D-205](../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md), [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md)

---

## 1. Decisions already made
1. [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md): được tăng tốc bằng GPU, bắt buộc có đường lùi thuần CPU.
2. [D-146](../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md): bộ lấy mẫu chuẩn của bản final là `CvCubicSampler`. [D-235](../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md) cho bản final dùng thêm GPU, lệch tối đa 2/255.
3. [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): mã `vidkit` được người khác rà, ở `EPIC-052F`.
4. [D-236](../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md): số tiến trình mặc định tính theo nhân thật và RAM trống.

## 2. Goals — measurable
Máy đo: Ryzen 5 5600G, RTX 3060, RAM 15,4 GiB. Cột mục tiêu suy từ bản vá thử, **chưa phải** số đo của mã thật.

| Metric | Today (measured 2026-12-16) | When the epic is done |
| :--- | :-: | :-: |
| Vẽ và mã hóa `VP-040_en` (1.893 khung, không đệm cảnh), 8 tiến trình | 56,0 s | ≤ 36 s không dùng GPU; ≤ 31 s có GPU |
| Cả lệnh `video-make VP-040_en --quality final --workers 5 --scene-cache on --accept`, đệm trống | 101,9 s | `EPIC-052B` đặt sau khi chọn cách hậu kiểm |
| Một khung của cảnh bản đồ `SC-S03`, một tiến trình | 550 ms | ≤ 290 ms |
| RAM riêng của một tiến trình vẽ lúc khởi động, `VP-039_en` | 1.060 MiB | ≤ 350 MiB |
| Điểm ảnh sau `A`, `C`, `D` | Bản gốc | Trùng từng byte với bản gốc |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-052A](incomplete/EPIC-052A_map-and-still-layer-waste.md) | Bỏ việc vẽ thừa ở cảnh bản đồ và lớp phủ đứng yên, hình trùng từng điểm ảnh (`Execution` · Reasoning: `Medium`) | None | 🟢 | 🔵 Planned (`Ready`) |
| [EPIC-052B](incomplete/EPIC-052B_design-frame-transport-ram-review.md) | Thiết kế đường trả khung, chia sẻ ảnh, số tiến trình, hậu kiểm và đệm cảnh (`Design` · Reasoning: `High`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-052C](incomplete/EPIC-052C_implement-frame-transport-and-ram.md) | Khung về tiến trình cha qua bộ nhớ chung, ảnh không bị chép theo tiến trình (`Execution` · Reasoning: `High`) | `EPIC-052B` | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-052D](incomplete/EPIC-052D_implement-review-passes-and-scene-cache.md) | Hậu kiểm ít tốn hơn, đệm cảnh vừa với video dài (`Execution` · Reasoning: `Medium`) | `EPIC-052B` | 🟢 | 🔵 Planned (`Draft`) |
| [EPIC-052E](incomplete/EPIC-052E_gpu-sampler-and-warper.md) | Phóng và dịch ảnh trên GPU, tự lùi về CPU (`Execution` · Reasoning: `High`) | `EPIC-052A`, `EPIC-052C` | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-052F](incomplete/EPIC-052F_independent-review-and-remeasure.md) | Rà soát độc lập và đo lại hai video (`Review` · Reasoning: `High`) | `EPIC-052A`, `C`, `D`, `E` | 🟢 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Không đổi hình (`A` đến `D`) | Các mục tiêu không dùng GPU ở mục 2 đạt | Bảng đo trước và sau trên cùng máy, băm khung trùng, bộ test xanh |
| GPU (`E`) | Mục tiêu GPU ở mục 2 đạt, máy không có GPU vẫn dựng được | Tờ ảnh đối chiếu owner đã xem, test đường lùi |
| Rà soát (`F`) | Không còn lỗi chặn | Bản ghi rà soát `EPIC-052F` |

## 5. Out of scope
- Viết lại việc ghép lớp và vẽ chữ để chạy trên GPU. Theo bản vá thử, sau epic này GPU vẫn chỉ bận khoảng 20 %; xét lại bằng số đo của `EPIC-052F`.
- Phần Remotion (`motion render`), vì hai video đo không dùng.
- Đổi chế độ nguồn Windows, mua thêm RAM, đổi cấu hình Git. Riêng `PF-8`: không chạy `git fetch` hay `git commit` trong lúc đang dựng.
- Luật lint và `--draft-fps 1`, thuộc [EPIC-051](../EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md). Không làm `EPIC-051C` cùng lúc với `EPIC-052C` hay `EPIC-052E`, vì có thể cùng sửa `render_adapters.py` và các lệnh dựng.

## Notes (newest first)
- **2026-12-16** — Owner duyệt `Q-055` và `Q-056`: D-235, D-236. `EPIC-052E` hết bị chặn, chuyển sang `Draft`.
- **2026-12-16** — Lập epic từ bản soát hiệu năng. Chưa sửa mã.
