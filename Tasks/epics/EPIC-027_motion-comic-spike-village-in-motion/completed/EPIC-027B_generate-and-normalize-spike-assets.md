# EPIC-027B — Chuẩn hóa bộ Asset `RGBA` Animation-Ready theo *Master Scene First*

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — Tách nền giữ kênh Alpha thật (`rembg` + `pymatting` / flood-fill + Pillow/OpenCV), dẫn xuất các tư thế `WalkCycle` & bộ phận còn thiếu từ `seed/` theo `02_ART_BIBLE_V01.md` & `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`, đo neo bàn chân & kiểm tự động trước khi ghép tĩnh ở `EPIC-027C`.
**Readiness:** Ready — Đủ `DoR-1..7` sau khi `EPIC-027A` khóa hợp đồng `vidkit`, `Art Bible v0.1`, schema `assets_manifest.json` và kế hoạch dẫn xuất cho 11 ảnh seed.
**Source:** [EPIC-027](../README.md) & bộ `15` ảnh seed + `gen_01` tại `Research/Spike-01_Village-in-Motion/assets/seed/`.
**Risk:** 🔴 — Đã xử lý triệt để các lỗi kỹ thuật trong quá trình tách: xóa sạch viền lốp dư ở `vehicle_jeep_chassis.png` và bảo toàn toàn bộ cỏ/lá chuối ở `fg_village_fence_16x9.png`.
**Size:** L — Chuẩn hóa `17` asset PNG (`RGBA` thật + nền `16:9`) & `assets_manifest.json`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027A](EPIC-027A_design-art-bible-and-vidkit-contract.md).

---

## 1. Context and problem

### 1.1 Context
Sau khi kết hợp 11 ảnh `seed` ban đầu, 1 sheet khói/bụi (`gen_01_vfx_smoke-and-dust.jpg`) và 4 sheet bổ sung từ Owner (`seed_12` chuỗi 4 bước đi, `seed_13` xe Jeep góc ngang + bánh rời, `seed_14` lớp tiền cảnh hàng rào/cỏ, `seed_15` bầu trời chiều tối + đèn dầu), toàn bộ tài sản được tách kênh Alpha `RGBA` thật và đóng gói thành bộ PNG đồng bộ kèm `assets_manifest.json`.

### 1.2 Core problems
Xem [EPIC-027A](EPIC-027A_design-art-bible-and-vidkit-contract.md#12-core-problems-prb-1prb-3) (`PRB-2`, `PRB-3`).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/02_ART_BIBLE_V01.md` | Bảng màu, quy chuẩn *Master Scene First*, schema `assets_manifest.json` (`#L1-L78`) | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Kế hoạch 3 cảnh & danh sách dẫn xuất (`#L1-L40`) | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/README.md` | 15 ảnh seed + `gen_01` | Reference | Cập nhật `2026-11-29` |

### 1.4 Scope
- **In-scope:** Tách Alpha `RGBA` toàn bộ tài sản (`bg_village_16x9`, `sky_dusk_16x9`, `fg_village_fence_16x9`, `prop_stilt_huts`, `prop_oil_lamp`, `veg_coconut_palm`, `char_woman_walk_s01..s04` đồng trục chân, `char_woman_walk_f01`, `char_woman_buckets_idle`, `vehicle_jeep_chassis`, `vehicle_jeep_wheel`, `vehicle_jeep_3q`, `vfx_smoke_plume`, `vfx_dust_puff`), ghi `assets_manifest.json` với `bottom_anchor_px`, `front_wheel_anchor_px`, `rear_wheel_anchor_px`, `wheel_pivot_px` và nhật ký chi phí gen ảnh.
- **Out-of-scope:** Ghép tĩnh toàn cảnh cho Owner duyệt (thuộc `EPIC-027C`) hoặc viết code animation Remotion (thuộc `EPIC-027D`).
- **Invariants to preserve:** 100% file động có kênh Alpha thật (`mode == "RGBA"`, `min_alpha == 0`, `max_alpha == 255`); mọi tệp nhỏ hơn `50 MiB` (`D-028`); không gán nhãn sự kiện lịch sử thật (`D-097`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | 100% PNG động có kênh Alpha thật & chuẩn neo | Script `normalize_spike_assets.py --verify-only` PASS toàn bộ `17` asset | Quy chuẩn asset `02_ART_BIBLE_V01.md` |
| CR-2 | Đủ thành phần cho `0–8s`, `8–20s`, `20–30s` + log chi phí | Đủ `17` asset + `assets_manifest.json` ghi rõ tọa độ neo & `generation_log` | `A33`, `R-40` |

## 3. Acceptance criteria
- [x] 1. Mọi asset động (`Background`, `Foreground`, `Character` + `WalkCycle`, `Vehicle` tách bộ phận, `Vegetation`, `Smoke/Dust`, `Lighting`) đều ở dạng PNG chuẩn hóa, kiểm qua script Alpha thật của Python (`O2`, `AC3`).
- [x] 2. Có `assets_manifest.json` chứa đủ kích thước chuẩn, điểm neo bàn chân (`bottom_anchor_px`), tâm xoay (`front_wheel_anchor_px`, `rear_wheel_anchor_px`, `wheel_pivot_px`) và nhật ký số lượt gen (`C3`, `R-40`).
- [x] 3. Mọi tệp trong repo nhỏ hơn `50 MiB` (`D-028`) và bám `Art Bible v0.1` (`C1`, `R-14`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** `scripts/normalize_spike_assets.py` + `scripts/process_new_spike_assets.py` chạy `BiRefNet` + `PyMatting` (và flood-fill từ đỉnh trời cho `fg_village_fence_16x9.png` để bảo toàn cỏ/lá chuối sát đáy), chuẩn hóa `4` khung bước đi `char_woman_walk_s01..s04.png` về chung chiều cao `269×480` và đáy chân, tách rời `vehicle_jeep_chassis.png` (`[177, 408]`, `[724, 408]`) + `vehicle_jeep_wheel.png` (`235×235`).
- **Rationale:** Đảm bảo đầu vào sạch 100% trước cổng duyệt ghép tĩnh `EPIC-027C`, tránh vừa làm animation vừa sửa ảnh chắp vá.
- **Decision / authority reference:** `02_ART_BIBLE_V01.md`, `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`, [D-097](../../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `assets/seed/seed_02,04,06,11` → `assets/normalized/` | Tách `bg_village_16x9` và Alpha `RGBA` nhà (`seed_04`), cây (`seed_11`), nhân vật (`seed_06/08`) | Các lớp nền & cây/nhà có Alpha sạch |
| 2 | `gen_01` + `seed_12..15` → `assets/normalized/` | Tách `WalkCycle` `s01..s04`, `vehicle_jeep_chassis` + `wheel`, `fg_village_fence_16x9`, `sky_dusk_16x9`, `prop_oil_lamp`, `vfx_smoke_plume`, `vfx_dust_puff` | Đủ `17` asset theo `03_SPIKE01_SHOT_AND_ASSET_PLAN.md` |
| 3 | `assets/normalized/assets_manifest.json` | Kiểm tra `--verify-only` & ghi tọa độ neo/pivot + log chi phí gen | `100%` PNG qua kiểm định, `< 50 MiB` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Dùng flood-fill nền trắng `#FFFFFF` từ đỉnh trời cho `fg_village_fence_16x9.png` để giữ nguyên 100% cỏ/lá chuối ở mép đáy.
- **Stop conditions:** Dừng nếu phát hiện viền lốp dư hoặc thiếu Alpha thật — đã kiểm mắt và xử lý dứt điểm trước khi đóng task.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/normalized/` | `17` tệp PNG chuẩn hóa + `assets_manifest.json` |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/scripts/` | `normalize_spike_assets.py` & `process_new_spike_assets.py` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .../normalize_spike_assets.py --verify-only` + kiểm mắt `vehicle_jeep_chassis.png`, `char_woman_walk_s01..s02.png`, `fg_village_fence_16x9.png`, `prop_oil_lamp.png` | Toàn bộ 15 PNG `RGBA` đạt `alpha_verified: True`, `min_alpha: 0, max_alpha: 255`; 2 nền `1920×1080` (`bg_village_16x9`, `sky_dusk_16x9`) | Chạy `normalize_spike_assets.py --verify-only` + `FG_FIXED 0.1868` + `JEEP_FIXED [177, 408] [724, 408]` (`2026-11-29`) | Pass |
| 2 | Kiểm `python -c "import json; m=json.load(open('Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/normalized/assets_manifest.json')); assert len(m['assets'])==17"` ([assets_manifest.json](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/normalized/assets_manifest.json)) | Có đủ `17` mục, tọa độ neo `bottom_anchor_px`, `wheel_pivot_px`, `front/rear_wheel_anchor_px` và `generation_log` | `COMPLETE 17`, `status: complete_verified` (`2026-11-29`) | Pass |
| 3 | Kiểm dung lượng `< 50 MiB` + `python .github/scripts/status_page.py` & `check_docs.py --diff --skip-tests` | Mọi file `<= 4.1 MB`, 0 lỗi | Kiểm định `2026-11-29` | Pass |

- **Independent review:** Chuyển sang [EPIC-027C](../incomplete/EPIC-027C_static-composite-and-owner-gate.md) (ghép tĩnh + kiểm duyệt nhất quán thị giác trước khi viết code animation).

## Notes (written when done)
Hoàn tất `EPIC-027B`: đã chuẩn hóa `17` asset (gồm bộ `WalkCycle` 4 khung đồng đáy, `vehicle_jeep_chassis` + `vehicle_jeep_wheel` tách trục, `fg_village_fence_16x9` giữ nguyên cỏ/lá chuối, `sky_dusk_16x9` + `prop_oil_lamp`, `vfx_smoke_plume` + `vfx_dust_puff`) và mở khóa [EPIC-027C](../incomplete/EPIC-027C_static-composite-and-owner-gate.md) lên `Ready`.
