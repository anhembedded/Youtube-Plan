# EPIC-027C — Ghép cảnh tĩnh (`Static Scene Assembly`) và Cổng duyệt Nhất quán Thị giác

**Status:** 📝 Draft — Chờ [EPIC-027B](EPIC-027B_generate-and-normalize-spike-assets.md) hoàn thành bộ asset `RGBA`
**Task type:** Review
**Reasoning demand:** High — Áp dụng nguyên tắc chặn cứng *"Không bắt đầu animation cho đến khi ghép các asset tĩnh lại mà chúng đã trông giống như cùng một bức tranh"*: lắp 3 khung `0–8s`, `8–20s`, `20–30s` từ các lớp `normalized/` ở đúng tỉ lệ/ánh sáng trước khi lập trình Remotion.
**Readiness:** Draft — Chờ `EPIC-027B` xong.
**Source:** [EPIC-027](../README.md) (§3 quy trình Master Scene First & §8 bước 4).
**Risk:** 🟡 — Bỏ qua cổng tĩnh sẽ dẫn tới tốn công viết code animation trên bộ tranh chắp vá lệch ánh sáng/tỉ lệ.
**Size:** S — Xuất 3 khung ghép tĩnh `1920×1080` + trang xem so sánh cho Owner phê duyệt.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027B](EPIC-027B_generate-and-normalize-spike-assets.md).

---

## 1. Context and problem

### 1.1 Context
Trước khi bỏ công lập trình `LayeredScene`, `WalkCycle`, `VehicleMotion` hay ánh sáng động ở `EPIC-027D`, toàn bộ asset rời phải chứng minh được rằng khi ghép chồng lên nhau theo đúng Z-order, kích thước và sắc độ, chúng hòa thành một bức tranh *Ligne-Claire* thống nhất — không giống ghép nhiều nét vẽ rời từ nhiều họa sĩ.

### 1.2 Core problems
Ngăn lỗi phổ biến nhất trong Motion Comic AI: vừa sinh ảnh xong đã lao vào animation rồi mới phát hiện nhân vật quá to/quá nhỏ so với nhà, viền nét lệch độ dày, hoặc ánh sáng nhân vật không khớp bối cảnh chiều tối.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/assets/normalized/` | Bộ PNG `RGBA` & `assets_manifest.json` | Authoritative | Tạo ở `EPIC-027B` |

### 1.4 Scope
- **In-scope:** Viết script hoặc render 3 khung tĩnh `1920×1080` (đầu đoạn `0–8s` làng quê, đoạn `8–20s` người đi bộ + xe ngang + tiền cảnh che khuất, đoạn `20–30s` chiều tối + đèn dầu) từ đúng các file PNG `normalized/` và `assets_manifest.json`; kiểm viền Alpha (không còn viền trắng halo); trình Owner duyệt cổng `Static Composite`.
- **Out-of-scope:** Code chuyển động theo thời gian (`frame`) hoặc xuất video `.mp4`.
- **Invariants to preserve:** Không sửa tay asset bằng Photoshop bên ngoài chuỗi lặp lại được; mọi tinh chỉnh tỉ lệ/màu ghi lại vào `assets_manifest.json`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đồng bộ nét vẽ, tỷ lệ, ánh sáng & sạch viền Alpha | 3 khung ghép tĩnh đạt mắt Owner: trông như cùng 1 bức tranh | *Art consistency*, *Character identity* |

## 3. Acceptance criteria
- [ ] 1. Xuất đủ 3 khung ghép tĩnh `1920×1080` (`static_01_village.png`, `static_02_motion_layers.png`, `static_03_evening_lamp.png`) dựng trực tiếp từ `normalized/` (`O2`, `R-14`).
- [ ] 2. Không còn viền trắng halo quanh cutout, tỷ lệ người/xe/nhà hợp lý theo phối cảnh, và nhận được xác nhận **Duyệt ghép tĩnh** của Owner trước khi mở `EPIC-027D` (`C7`, `AC3`).

## 4. Approach
Chờ `EPIC-027B` xong để khóa đầu vào và thực hiện ghép tĩnh.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/preview/static_*.png` | 3 khung ghép tĩnh & ghi nhận phản hồi Owner |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–2 | Trình 3 khung tĩnh cho Owner kiểm mắt trực tiếp & xác nhận cho phép sang code animation | Owner duyệt `OK` | Not done | Not done |

## Notes (written when done)
Chưa thực hiện — chờ `EPIC-027B`.
