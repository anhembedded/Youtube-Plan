# EPIC-027D — Lập trình `SPIKE-01` (`30s`) bằng Remotion & Phối âm/Xuất phim qua `vidkit`

**Status:** 📝 Draft — Chờ [EPIC-027C](EPIC-027C_static-composite-and-owner-gate.md) được Owner duyệt ghép tĩnh
**Task type:** Execution
**Reasoning demand:** High — Lập trình 100% bằng code các chuyển động có kiểm soát (parallax, `WindMotion`, `WalkCycle` gắn `foot_anchor` chống trượt, `VehicleMotion` quay bánh + bụi, `DynamicLighting` đèn dầu/hoàng hôn chiều tối, seed ngẫu nhiên tất định) trong `tools/vidkit/remotion/`, nối âm thanh môi trường/SFX và xuất file tái lập được qua `vidkit`.
**Readiness:** Draft — Chỉ bắt đầu sau khi `EPIC-027C` đạt cổng duyệt tĩnh.
**Source:** [EPIC-027](../README.md) (§4–§7 đề xuất `SPIKE-01`).
**Risk:** 🔴 — Rủi ro chuyển động trông như trượt ảnh tĩnh (*sliding cutout*) nếu đường đi không khớp nhịp `WalkCycle` hoặc thiếu bóng đổ tiếp đất.
**Size:** L — Xây tập component Spike trong `tools/vidkit/remotion/`, phối âm & render `SPIKE-01` (`30s`) + clip test VFX `5s` (tùy chọn), đo chi phí/hiệu năng thực tế.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027C](EPIC-027C_static-composite-and-owner-gate.md).

---

## 1. Context and problem

### 1.1 Context
Sau khi bộ asset tĩnh đã hòa hợp thành một bức tranh (`EPIC-027C`), `EPIC-027D` lập trình chuyển động 30 giây (`1920×1080`) cho `SPIKE-01 — A Village in Motion` trên cầu nối Remotion của `vidkit` (`D-171`), kiểm chứng đủ các năng lực:
- `0–8s`: Toàn cảnh làng quê (`LayeredScene` parallax, `CameraRig` pan/push, `WindMotion` lá cây đung đưa, `ParticleEmitter` khói bếp).
- `8–20s`: Người dân đi bộ + xe chạy ngang (`WalkCycle` có neo bàn chân chống trượt, `VehicleMotion` bánh xe + giảm xóc nhẹ, bóng đổ tiếp đất, che khuất qua lớp `Foreground RGBA`, bụi đường).
- `20–30s`: Chuyển dần sang chiều tối (`DynamicLighting` đèn dầu lập lòe, `ColorGrade` chuyển tông nắng sang chạng vạng, `AudioCue` âm thanh làng quê buổi tối).
- *(Tùy chọn tách biệt)* Clip VFX `5s` thử chớp sáng, khói, vụ nổ minh họa đồng bộ tiếng động, gắn nhãn thuần kỹ thuật (`D-097`).

### 1.2 Core problems
Chứng minh AI có thể viết code dựng một cảnh Motion Comic có chiều sâu điện ảnh, chuyển động tự nhiên và âm thanh khớp từng nhịp mà không cần Owner động vào bất kỳ phần mềm timeline/rig thủ công nào, đồng thời chạy qua `vidkit` tái lập được.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/incomplete/EPIC-027A_design-art-bible-and-vidkit-contract.md` | `01_VIDKIT_AND_PRO009_STATUS.md` & `03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Authoritative | Khóa ở `A` |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/normalized/` | Bộ asset PNG `RGBA` & `assets_manifest.json` đã duyệt ở `C` | Authoritative | Khóa ở `B`/`C` |
| `tools/vidkit/remotion/` & `tools/vidkit/docs/SPEC.md` | `VK-91`, `VK-92` | Authoritative | Hiện hành (`D-171`, `D-174`) |

### 1.4 Scope
- **In-scope:** Cài đặt các component gọn vừa đủ cho `SPIKE-01` trong `tools/vidkit/remotion/` (không xây framework cồng kềnh sớm), phối ambience + tiếng bước chân/xe/lửa đèn dầu, chạy lệnh `vidkit` xuất `SPIKE-01.mp4` (`30s`, `1920×1080`) kèm `--quality sample` (hoặc `preview` nếu `EPIC-025` đã xong), chạy `npm.cmd run typecheck` + `vidkit` test xanh, và ghi lại **giờ chạy, thời gian render, mã lệnh tái lập**.
- **Out-of-scope:** Không cài Godot hay Blender trong task này; không tái cấu trúc rộng toàn bộ thư viện `vidkit` nếu chưa cần.
- **Invariants to preserve:** Tái lập được từ đúng asset + code (`deterministic seed`), không sửa tay trên Premiere/AE, tuân thủ `vidkit-code-rules.md` với mọi phần chạm Python `vidkit`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Xuất được `SPIKE-01.mp4` `30s` (`1920×1080`) có tiếng đồng bộ bằng lệnh tái lập | File `.mp4` chạy đúng độ dài `30s`, tiếng khớp chuyển động, không nền trắng rác | *Motion quality*, *Integration* |
| CR-2 | Tối thiểu hóa trượt chân & giữ đúng ranh giới mã `vidkit` | `npm.cmd run typecheck` PASS; `python tools/vidkit/run_tests.py` PASS | *Foot contact*, *Reproducibility* |

## 3. Acceptance criteria
- [ ] 1. Xuất hoàn chỉnh `SPIKE-01` `30s` (`1920×1080`) trực tiếp bằng code Remotion + phối âm & đóng gói qua `vidkit` (`O2`, `AC3`, `D-171`).
- [ ] 2. Thể hiện đủ 3 lớp năng lực (`0–8s` parallax + gió + khói; `8–20s` đi bộ + xe + che khuất + bụi; `20–30s` đèn dầu + chuyển màu chiều tối) với số đo render và lệnh chạy lại (`C3`, `R-14`, `R-40`).
- [ ] 3. Bộ test `typecheck` (Node/TS) và kiểm thử `vidkit` hiện hành đều xanh (`AC3`, `D-069`).

## 4. Approach
Chờ `EPIC-027C` duyệt cổng tĩnh trước khi bắt đầu cài đặt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/remotion/src/` & dự án `Spike-01_Village-in-Motion/` | Mã component Spike, file cấu hình cảnh, bản render `.mp4` & số đo chi phí/thời gian |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–3 | Chạy lệnh build tái lập + `npm.cmd run typecheck` + `python tools/vidkit/run_tests.py` + Owner xem video `.mp4` | Toàn bộ PASS | Not done | Not done |

## Notes (written when done)
Chưa thực hiện — chờ `EPIC-027C`.
