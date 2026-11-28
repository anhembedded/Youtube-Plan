# EPIC-027B — Chuẩn hóa bộ Asset `RGBA` Animation-Ready theo *Master Scene First*

**Status:** 📝 Draft — Chờ [EPIC-027A](EPIC-027A_design-art-bible-and-vidkit-contract.md) khóa `Art Bible v0.1` & danh sách asset thiếu
**Task type:** Execution
**Reasoning demand:** Medium — Tách nền giữ kênh Alpha thật (`BiRefNet + pymatting` + Python Pillow/OpenCV), dẫn xuất các tư thế `WalkCycle`/bộ phận còn thiếu từ cùng Master Scene, đo neo bàn chân & kiểm tự động trước khi ghép tĩnh.
**Readiness:** Draft — Chỉ nâng lên `Ready` sau khi `EPIC-027A` hoàn thành.
**Source:** [EPIC-027](../README.md) & 11 ảnh seed tại `Research/Spike-01_Village-in-Motion/assets/seed/`.
**Risk:** 🔴 — Nếu asset rời thiếu đồng nhất nét/tỉ lệ hoặc bánh xe/chân bị dính khối, code animation sau đó sẽ lộ lỗi trượt hoặc giả.
**Size:** L — Chuẩn hóa các file `seed/` dùng được, gen dẫn xuất các phần thiếu (`WalkCycle`, xe tách bánh, tiền cảnh, khói/đèn dầu), xuất `normalized/` PNG `RGBA` + `assets_manifest.json`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027A](EPIC-027A_design-art-bible-and-vidkit-contract.md).

---

## 1. Context and problem

### 1.1 Context
Trong 11 ảnh seed do Owner cung cấp, nền sạch (`seed_02`), cây (`seed_11`), nhà (`seed_04`), 2 dáng đơn (`seed_06`, `seed_08`) và xe Jeep `3/4` (`seed_10`) đã sẵn làm điểm khởi đầu tốt, nhưng vẫn thiếu chuỗi bước đi nhiều frame (`WalkCycle`), xe tách bánh quay được, lớp tiền cảnh che khuất (`Foreground RGBA`), khói/bụi vòng lặp và toàn bộ ảnh cần chuyển thành PNG có **kênh Alpha thật** (`RGBA`) kèm tọa độ neo (`anchor`).

### 1.2 Core problems
Xem [EPIC-027A](EPIC-027A_design-art-bible-and-vidkit-contract.md#12-core-problems-prb-1prb-3).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/seed/README.md` | 11 ảnh seed | Reference | Có sẵn |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/incomplete/EPIC-027A_design-art-bible-and-vidkit-contract.md` | `02_ART_BIBLE_V01.md` & `03_SPIKE01_SHOT_AND_ASSET_PLAN.md` | Authoritative | Chờ `EPIC-027A` |

### 1.4 Scope
- **In-scope:** Tách nền & chuẩn hóa Python (`rembg`/`pymatting` hoặc `EPIC-024`, kiểm alpha thật không giữ nền trắng giả); dẫn xuất thêm từ Master Scene (`image-generator`) các thành phần còn thiếu (`WalkCycle` `4–6` khung cùng nhân vật, xe tách bánh/góc chạy hợp cảnh, khói/bụi alpha, foreground che khuất); xuất `assets/normalized/*.png` (`< 50 MiB/tệp`, `D-028`) và `assets_manifest.json` kèm metadata `anchor_foot`, `pivot`, `z_index` và **ghi nhật ký số lượt gen** (`R-40`, `A33`).
- **Out-of-scope:** Viết code Remotion chuyển động (thuộc `EPIC-027D`).
- **Invariants to preserve:** Không gán tên sự kiện lịch sử có thật (`D-097`); mọi ảnh dẫn xuất bám sát Master Scene & `Art Bible v0.1`; kiểm chứng Alpha bằng script Python thực tế (`alpha.min == 0` ở nền).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | 100% PNG thành phần có Alpha thật & chuẩn neo | Script kiểm tra Python báo `PASS` cho mọi lớp foreground/actor/vehicle/VFX | Quy chuẩn asset |
| CR-2 | Đủ thành phần cho 3 đoạn `0–8s`, `8–20s`, `20–30s` + đếm chi phí gen | Đủ asset + bảng log số lượt gen & thời gian | `A33`, `R-40` |

## 3. Acceptance criteria
- [ ] 1. Mọi asset động (`Background`, `Foreground`, `Character` + `WalkCycle`, `Vehicle` tách bộ phận, `Vegetation`, `Smoke/Dust`, `Lighting`) đều ở dạng PNG chuẩn hóa, kiểm qua script Alpha thật của Python (`O2`, `AC3`).
- [ ] 2. Có `assets_manifest.json` chứa đủ kích thước chuẩn, điểm neo bàn chân (`foot_anchor`), tâm xoay (`pivot`) và nhật ký số lượt gen (`C3`, `R-40`).
- [ ] 3. Mọi tệp trong repo nhỏ hơn `50 MiB` (`D-028`) và bám `Art Bible v0.1` (`C1`, `R-14`).

## 4. Approach
Chờ `EPIC-027A` khóa kế hoạch chi tiết và nâng cấp lên `Ready`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/normalized/` & `assets_manifest.json` | Bộ asset PNG `RGBA` animation-ready & báo cáo Alpha/Chi phí gen |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–3 | Chạy script kiểm PNG Alpha/Size + kiểm `assets_manifest.json` + `check_docs.py` | 100% PNG hợp lệ, 0 lỗi | Not done | Not done |

## Notes (written when done)
Chưa thực hiện — chờ `EPIC-027A`.
