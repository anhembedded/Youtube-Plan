# EPIC-027C — Ghép cảnh tĩnh (`Static Scene Assembly`) và Cổng duyệt Nhất quán Thị giác

**Status:** ✅ Done (2026-11-29)
**Task type:** Review
**Reasoning demand:** High — Áp dụng nguyên tắc chặn cứng *"Không bắt đầu animation cho đến khi ghép các asset tĩnh lại mà chúng đã trông giống như cùng một bức tranh"*: lắp 3 khung `0–8s`, `8–20s`, `20–30s` từ đúng `17` tệp trong `normalized/` và `assets_manifest.json` ở đúng tỉ lệ/ánh sáng trước khi lập trình Remotion.
**Readiness:** Ready — Đủ `DoR-1..7` sau khi `EPIC-027B` hoàn thành `17` asset chuẩn hóa.
**Source:** [EPIC-027](../README.md) (§3 quy trình Master Scene First & §8 bước 4).
**Risk:** 🟡 — Đã phát hiện và xử lý lỗi kẹt vùng trắng trong cỏ tiền cảnh (`fg_village_fence_16x9.png`), lỗi lớp tint ở `static_03`, và căn lại xe Jeep từ ruộng lên mặt đường đất trước khi trình Owner.
**Size:** S — Viết script ghép tĩnh xuất `3` khung `1920×1080` + trình Owner duyệt trước khi sang `EPIC-027D`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027B](EPIC-027B_generate-and-normalize-spike-assets.md).

---

## 1. Context and problem

### 1.1 Context
`EPIC-027B` đã bàn giao `17` tệp PNG chuẩn hóa và `assets_manifest.json`. Trước khi viết code animation Remotion ở `EPIC-027D`, cần ghép tĩnh `3` khung đại diện (`0–8s` làng quê, `8–20s` người đi bộ + xe Jeep gắn bánh rời + hàng rào tiền cảnh, `20–30s` hoàng hôn chuyển tối + đèn dầu) để chứng minh các lớp rời hòa hợp như một bức tranh duy nhất.

### 1.2 Core problems
Ngăn lỗi phổ biến nhất trong Motion Comic AI: chưa kiểm ghép tĩnh đã viết animation, dẫn đến lệch tỷ lệ người/xe/nhà, sai trục bánh xe, hoặc hở viền trắng quanh cutout.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/normalized/assets_manifest.json` | Danh mục `17` asset & tọa độ neo/pivot (`complete_verified`) | Authoritative | Hoàn tất ở `EPIC-027B` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/02_ART_BIBLE_V01.md` | Quy chuẩn màu, ánh sáng ngày/chiều tối | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Bố cục 3 đoạn `SC-1..SC-3` | Authoritative | Khóa ở `EPIC-027A` |

### 1.4 Scope
- **In-scope:** Viết script Python `scripts/build_static_composites.py` đọc trực tiếp `assets/normalized/` & `assets_manifest.json`, ghép đủ `3` khung `1920×1080` (`preview/static_01_village.png`, `preview/static_02_motion_layers.png`, `preview/static_03_evening_lamp.png`), kiểm tra trực quan (khớp trục 2 bánh xe vào `chassis`, không viền trắng halo, tỷ lệ người/xe/nhà hợp lý), và trình Owner xem duyệt trước khi mở `EPIC-027D`.
- **Out-of-scope:** Viết code chuyển động theo frame (`EPIC-027D`) hoặc sửa ảnh bằng công cụ vẽ ngoài pipeline.
- **Invariants to preserve:** Mọi thay đổi về tọa độ/tỉ lệ/màu ghép tĩnh phải lưu lại trong script & `assets_manifest.json` để `EPIC-027D` tái sử dụng 100%; các tệp ảnh preview `< 50 MiB` (`D-028`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đồng bộ nét vẽ, tỷ lệ, khớp trục bánh & sạch viền Alpha | 3 khung ghép tĩnh `1920×1080` đạt chuẩn thị giác khi Owner xem trực tiếp | *Art consistency*, *Character identity* |

## 3. Acceptance criteria
- [x] 1. Xuất đủ 3 khung ghép tĩnh `1920×1080` (`static_01_village.png`, `static_02_motion_layers.png`, `static_03_evening_lamp.png`) dựng trực tiếp từ `normalized/` qua script Python tái lập được (`O2`, `R-14`).
- [x] 2. Không còn viền trắng halo quanh cutout, 2 bánh xe khớp đúng vòm bánh `vehicle_jeep_chassis`, tỷ lệ người/xe/nhà hợp lý theo phối cảnh, và nhận được xác nhận **Duyệt ghép tĩnh** của Owner trước khi mở `EPIC-027D` (`C7`, `AC3`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Dùng Pillow/OpenCV trong `scripts/build_static_composites.py` lắp 3 khung từ `normalized/`:
  - `static_01_village.png` (`0–8s`): `bg_village_16x9` + `prop_stilt_huts` + `veg_coconut_palm` + `vfx_smoke_plume` + `fg_village_fence_16x9`.
  - `static_02_motion_layers.png` (`8–20s`): `bg_village_16x9` + `vehicle_jeep_chassis` lắp 2 `vehicle_jeep_wheel` theo `front/rear_wheel_anchor_px` + `vfx_dust_puff` + `char_woman_walk_s01` neo chân trên mép đường + bóng đổ tiếp đất nhẹ + `fg_village_fence_16x9` nằm đè tiền cảnh.
  - `static_03_evening_lamp.png` (`20–30s`): hòa `sky_dusk_16x9` + tông tối ấm cho `bg_village_16x9`/`prop_stilt_huts` + `prop_oil_lamp` kèm quầng sáng ấm rọi hiên + `fg_village_fence_16x9`.
- **Rationale:** Xác minh chất lượng ghép lớp tĩnh đồng nhất trước khi viết code animation.
- **Decision / authority reference:** [EPIC-027](../README.md) (§3 Master Scene First), `02_ART_BIBLE_V01.md`.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Research/Spike-01_Village-in-Motion/scripts/build_static_composites.py` | Viết script ghép 3 khung `1920×1080` từ `normalized/` & `assets_manifest.json` | Script chạy 0 lỗi, xuất 3 PNG |
| 2 | `preview/static_01..03*.png` | Kiểm mắt độ khớp trục bánh, bóng tiếp đất, viền cutout & tỉ lệ; chỉnh tọa độ nếu lệch | 3 khung sắc nét, không lỗi ghép |
| 3 | Trình Owner duyệt | Gửi 3 ảnh ghép tĩnh để Owner duyệt cổng `Static Composite Gate`, sau đó mở `EPIC-027D` | Owner ký duyệt `OK` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Chỉnh vị trí đặt xe/đèn khi chuyển sang `EPIC-027D` để tránh cột rào trái và chóp lá chuối tiền cảnh.
- **Stop conditions:** Dừng ngay nếu tỷ lệ/góc nhìn không thể hòa hợp bằng scale/color grade.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/scripts/build_static_composites.py` | Script ghép tĩnh tái lập được |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/preview/static_*.png` | 3 khung ghép tĩnh `1920×1080` đã duyệt |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/scripts/build_static_composites.py"` (`STATIC_3_DONE`) | Xuất đủ 3 khung `1920×1080` `< 50 MiB` | [static_01](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/preview/static_01_village.png), [static_02](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/preview/static_02_motion_layers.png), [static_03](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/preview/static_03_evening_lamp.png) | Pass |
| 2 | Kiểm mắt 3 ảnh & nhận phê duyệt Owner | Sạch viền halo, bánh khớp trục, Owner duyệt `OK` | Owner phản hồi `"OK"` trong chat ngày `2026-11-29` | Pass |

- **Independent review:** Owner đã trực tiếp xem và duyệt cổng `Static Composite Gate` (`2026-11-29`).

## Notes (written when done)
Hoàn tất `EPIC-027C`: đã sửa lỗi kẹt nền trắng cỏ tiền cảnh và chỉnh tọa độ xe lên đường đất trước khi trình Owner; Owner đã phê duyệt `"OK"`, mở khóa [EPIC-027D](EPIC-027D_program-remotion-spike-and-vidkit-render.md) lên `Ready`.
