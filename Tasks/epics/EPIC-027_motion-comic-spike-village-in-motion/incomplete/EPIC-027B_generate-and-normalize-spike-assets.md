# EPIC-027B — Chuẩn hóa bộ Asset `RGBA` Animation-Ready theo *Master Scene First*

**Status:** ⏸️ Blocked (`2026-11-29` — đã tách xong `8` asset `RGBA` từ `seed/` + khói/bụi; kẹt quota `generate_image` ~`4h59m`)
**Task type:** Execution
**Reasoning demand:** Medium — Tách nền giữ kênh Alpha thật (`rembg` + `pymatting` / Pillow / OpenCV), dẫn xuất các tư thế `WalkCycle` & bộ phận còn thiếu từ `seed/` theo `02_ART_BIBLE_V01.md` & `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`, đo neo bàn chân & kiểm tự động trước khi ghép tĩnh ở `EPIC-027C`.
**Readiness:** Blocked — Chờ reset quota `generate_image` (~5 giờ từ `2026-11-29T03:05+07:00`) hoặc Owner cấp thêm asset còn thiếu (`WalkCycle` 02..04, xe tách bánh, tiền cảnh, đèn dầu).
**Source:** [EPIC-027](../README.md) & 11 ảnh seed tại `Research/Spike-01_Village-in-Motion/assets/seed/`.
**Risk:** 🔴 — Nếu asset rời thiếu đồng nhất nét/tỉ lệ hoặc bánh xe/chân bị dính khối, code animation sau đó sẽ lộ lỗi trượt hoặc giả.
**Size:** L — Chuẩn hóa các file `seed/` dùng được, gen dẫn xuất các phần thiếu (`WalkCycle`, xe tách bánh, tiền cảnh, khói/bụi/đèn dầu), xuất `normalized/` PNG `RGBA` + `assets_manifest.json`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027A](../completed/EPIC-027A_design-art-bible-and-vidkit-contract.md).

---

## 1. Context and problem

### 1.1 Context
Trong 11 ảnh seed do Owner cung cấp, nền sạch (`seed_02`), cây (`seed_11`), nhà (`seed_04`), 2 dáng đơn (`seed_06`, `seed_08`) và xe Jeep `3/4` (`seed_10`) đã có tạo hình *Ligne-Claire* đồng bộ, nhưng vẫn thiếu: (1) chuỗi bước đi `4–6` tư thế liên hoàn (`WalkCycle`) cho cùng nhân vật `seed_06`; (2) xe Jeep góc chạy khớp mặt đường `seed_02` với thân xe + 2 bánh tách rời (`chassis` + `wheel`) để quay trục thật; (3) lớp tiền cảnh (`Foreground RGBA`), tách mây trời (`sky_layer`), khói bếp/bụi đường kênh Alpha thực, và ánh sáng đèn dầu (`20–30s`).

### 1.2 Core problems
Xem [EPIC-027A](../completed/EPIC-027A_design-art-bible-and-vidkit-contract.md#12-core-problems-prb-1prb-3) (`PRB-2`, `PRB-3`).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/02_ART_BIBLE_V01.md` | Bảng màu, quy chuẩn *Master Scene First*, schema `assets_manifest.json` (`#L1-L78`) | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Kế hoạch 3 cảnh & danh sách cần dẫn xuất từ `seed/` (`#L1-L40`) | Authoritative | Khóa ở `EPIC-027A` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/README.md` | 11 ảnh seed gốc (`seed_01..seed_11`) | Reference | Tạo `2026-11-29` |

### 1.4 Scope
- **In-scope:** (1) Tách Alpha thật (`RGBA`, `rembg` `birefnet-general` + `pymatting`) cho `seed_04` (nhà sàn), `seed_11` (cây dừa + bụi chuối/cỏ), `seed_06` (pose 1); (2) dùng `image-generator` theo đúng ảnh neo `seed_06`/`seed_03`/`seed_02` để gen dẫn xuất chuỗi `4–6` khung `WalkCycle` cùng nhân vật, xe Jeep góc chạy ngang tách thân/bánh (`chassis` + `wheel`), lớp `sky_layer` / `foreground` hàng rào & bụi cỏ, sprite khói/bụi `RGBA` và mặt nạ ánh sáng đèn dầu (`seed_07`); (3) viết script Python kiểm tra tự động kênh Alpha (`mode == "RGBA"`, `min_alpha == 0`, không còn viền trắng) + xuất `assets/normalized/*.png` & `assets/normalized/assets_manifest.json` kèm `foot_anchor_px`, `wheel_pivot_px` và nhật ký số lượt gen.
- **Out-of-scope:** Ghép tĩnh toàn cảnh cho Owner duyệt (thuộc `EPIC-027C`) hoặc viết code animation Remotion (thuộc `EPIC-027D`).
- **Invariants to preserve:** Không dùng file nền trắng giả làm Alpha; mọi ảnh gen bổ sung phải truyền `seed` gốc làm ảnh tham chiếu để giữ chung nét *Ligne-Claire*; mọi file nhỏ hơn `50 MiB` (`D-028`); không gán tên sự kiện lịch sử thật (`D-097`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | 100% PNG động có kênh Alpha thật & chuẩn neo | Script kiểm Python PASS toàn bộ file trong `normalized/` (`RGBA`, `min_alpha == 0`) | Quy chuẩn asset `02_ART_BIBLE_V01.md` |
| CR-2 | Đủ thành phần cho 3 đoạn `0–8s`, `8–20s`, `20–30s` + log chi phí | Đủ background/sky/foreground/vegetation/huts/4–6 walk frames/vehicle parts/smoke/lamp + đếm số lượt gen | `A33`, `R-40` |

## 3. Acceptance criteria
- [ ] 1. Mọi asset động (`Background`, `Foreground`, `Character` + `WalkCycle`, `Vehicle` tách bộ phận, `Vegetation`, `Smoke/Dust`, `Lighting`) đều ở dạng PNG chuẩn hóa, kiểm qua script Alpha thật của Python (`O2`, `AC3`).
- [ ] 2. Có `assets_manifest.json` chứa đủ kích thước chuẩn, điểm neo bàn chân (`foot_anchor_px`), tâm xoay (`wheel_pivot_px` / `root_anchor_norm`) và nhật ký số lượt gen (`C3`, `R-40`).
- [ ] 3. Mọi tệp trong repo nhỏ hơn `50 MiB` (`D-028`) và bám `Art Bible v0.1` (`C1`, `R-14`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** (a) Chạy pipeline tách nền `BiRefNet + pymatting` (cùng giải pháp đã chứng minh trên `VP-022_en`) lên các ảnh rời `seed_04`, `seed_06`, `seed_11` và các ảnh mới gen; (b) sinh bổ sung có kiểm soát bằng `image-generator` (luôn truyền ảnh `seed` làm reference) để có `WalkCycle` 4–6 bước cùng 1 người phụ nữ áo bà ba/nón lá/rổ, xe Jeep tách thân + bánh, lớp `Foreground`, `Sky`, `Smoke` và tầng ánh sáng đèn dầu; (c) chạy script Python kiểm Alpha + đo bounding box & gắn tọa độ neo vào `assets/normalized/assets_manifest.json`.
- **Rationale:** Đảm bảo đầu vào sạch 100% trước cổng duyệt ghép tĩnh `EPIC-027C`, tránh vừa làm animation vừa sửa ảnh chắp vá.
- **Decision / authority reference:** `02_ART_BIBLE_V01.md`, `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`, [D-097](../../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `assets/seed/seed_02,04,06,11` → `assets/normalized/` | Tách `sky_layer` từ `seed_02`; tách Alpha `RGBA` nhà (`seed_04`), cây dừa/chuối (`seed_11`), nhân vật (`seed_06`) bằng `rembg` + `pymatting` | Các lớp tĩnh & cây/nhà có Alpha sạch |
| 2 | `image-generator` + `seed_03,06,10` | Sinh dẫn xuất dùng reference: chuỗi `WalkCycle` (4–6 tư thế cùng nhân vật `seed_06`), xe Jeep + bánh rời (`chassis`, `wheel`), lớp `Foreground` hàng rào/cỏ, khói/bụi & ánh sáng đèn dầu (`seed_07`) | Đủ toàn bộ danh mục trong `03_SPIKE01_SHOT_AND_ASSET_PLAN.md` |
| 3 | `assets/normalized/` & script Python kiểm chứng | Chạy script Python tách Alpha + khử viền trắng + đo bbox/anchor (`foot_anchor_px`, `wheel_pivot_px`, `root_anchor_norm`) → ghi `assets_manifest.json` + bảng số lượt gen | `100%` file qua kiểm tra Alpha, file `< 50 MiB` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `image-generator` không gen được bánh xe tách rời chuẩn nét từ 1 lượt, tách thủ công/chương trình Python một hình bánh xe hoàn chỉnh từ xe đã gen để nhân bản dùng chung cho bánh trước và bánh sau nhằm giữ đồng nhất nét vẽ 100%.
- **Stop conditions:** Dừng ngay nếu quá `15` lượt gen cho một chuỗi `WalkCycle` mà nhân vật vẫn biến dạng khuôn mặt/trang phục nghiêm trọng — báo Owner xem xét phương án điều chỉnh tư thế hoặc cắt phạm vi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/normalized/` | Bộ asset PNG `RGBA` animation-ready & `assets_manifest.json` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy script Python kiểm tra `img.mode == "RGBA"` và `min_alpha == 0` trên toàn bộ `assets/normalized/*.png` | 100% PASS | Not done | Not done |
| 2 | Kiểm `assets_manifest.json` có đủ `foot_anchor_px`, `wheel_pivot_px` & tổng `generation_count` | Đủ trường & tọa độ hợp lệ | Not done | Not done |
| 3 | Kiểm dung lượng `< 50 MiB` + `python .github/scripts/check_docs.py --diff --skip-tests` | 0 lỗi | Not done | Not done |

- **Independent review:** Chuyển sang [EPIC-027C](EPIC-027C_static-composite-and-owner-gate.md) (ghép tĩnh + kiểm duyệt nhất quán thị giác trước khi viết code animation).

## Notes (written when done)
Đang tạm dừng do `generate_image` báo `RESOURCE_EXHAUSTED (HTTP 429)`, reset sau `4h59m27s` (từ `2026-11-29T03:05+07:00`).

## Resume
- **Last verified result:** Đã viết `scripts/normalize_spike_assets.py` và xuất + kiểm tra `RGBA` thành công `8` asset vào `assets/normalized/` (`assets_manifest.json` ghi `DONE 8`): `bg_village_16x9.png` (`1920x1080`), `prop_stilt_huts.png`, `char_woman_walk_f01.png`, `char_woman_buckets_idle.png`, `veg_coconut_palm.png`, `vfx_smoke_plume.png`, `vfx_dust_puff.png`, `vehicle_jeep_3q.png` (từ `seed/` + 1 sheet khói/bụi mới gen `gen_01_vfx_smoke-and-dust.jpg`).
- **Unchecked criteria:** AC 1 (thiếu `WalkCycle` pose `02..04`, xe Jeep tách thân/bánh `chassis` + `wheel`, lớp `Foreground RGBA`, lớp `sky_layer` / ánh sáng đèn dầu), AC 2 (chỉ mới có `assets_manifest.json` bản tạm 8 mục), AC 3.
- **Blocker:** **Execution blocker** — Quota `generate_image` đã hết (`RESOURCE_EXHAUSTED`, reset sau `~4h59m` từ `03:05` sáng `2026-11-29`). Ghi chú thực nghiệm thêm từ `86552f4b`: khi đưa `seed_06` làm ảnh tham chiếu, mô hình lặp lại đúng dáng sải chân gốc ở 2 lần thử đầu trước khi chạm 429 — lần chạy lại nên gen dạng sprite sheet hoặc nới mô tả tư thế không khóa chặt dáng chân.
- **Next action:** Sau khi quota `generate_image` hồi (hoặc Owner cung cấp thêm ảnh), gen tiếp `WalkCycle` `02..04`, `jeep_side` (tách `chassis` + `wheel`), `foreground_fence_grass`, `lamp_glow`, chạy lại `normalize_spike_assets.py --verify-only` và hoàn tất `assets_manifest.json` để mở `EPIC-027C`.
