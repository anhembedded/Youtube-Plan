# EPIC-056A — Chốt hợp đồng ngữ nghĩa depth, anchor/coverage, named profiles & design seams

**Status:** ✅ Done (2026-12-25)  
**Task type:** Design  
**Reasoning demand:** High  
**Readiness:** Ready — Đã đối chiếu toàn bộ mục Critical/High tại [Bug-Report-Evaluation.md](../../../../Docs/Evidence/EPIC-056/Bug-Report-Evaluation.md).  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** Không có.

## 1. Context and problem

Khóa hợp đồng trước khi sửa runtime để tránh chắp vá (`VK-DEPTH-01..08`, `VK-PERF-01..03`, `VK-AUD-01`, `VK-QC-01`), đảm bảo các seam mở rộng & thay thế hạ tầng (đổi CPU/OpenCV/GPU, thêm profile, đổi backend audio).

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-056/Bug-Report-Evaluation.md` | Toàn bộ | Authoritative | `8b13ea6e` |
| `Docs/Evidence/EPIC-055/Contracts.md` | §0–§4 | Authoritative | `8b13ea6e` |
| `tools/vidkit/vidkit/fx/impl/cinematic_depth.py` | `composite_depth`, `resolve_plate` | Reference | `8b13ea6e` |
| `tools/vidkit/vidkit/project/impl/cinematic_factory.py` | `_depth_params`, `_depth_layers` | Reference | `8b13ea6e` |

### 1.4 Scope

- **In-scope:** Viết `Docs/Evidence/EPIC-056/Design.md` khóa ngữ nghĩa `parallax_px` (1 đồng hồ `u`), `scale_anchor`, clamp `tx`/`ty`, role order, chuẩn `blur_px` 720p, bảng named profiles, và seam mở rộng cho `056B..056F`.
- **Invariants to preserve:** Giữ `vidkit.fx` `PURE`, hàm `<= 40` dòng, file `<= 400` dòng, không phá `VP-905`/`VP-906`, không thêm `@dataclass` vào `models/` khi chưa duyệt `DATA_ALLOWLIST`, và mọi thay đổi schema/docs phải đi cùng feature.
- **Out-of-scope:** Không sửa code runtime; không làm trùng `EPIC-052`.

## 3. Acceptance criteria

- [ ] 1. `Docs/Evidence/EPIC-056/Design.md` khóa đủ 6 mục (`VK-DEPTH-01..05`, `06/08`, `VK-PERF-01..03`, `VK-DEPTH-07`, `VK-AUD-01`, `VK-QC-01`) kèm design seams thay thế hạ tầng và ma trận test mở khóa `056B..056F`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu `Design.md` với `Bug-Report-Evaluation.md` và `test_dependencies.py`/`test_classes.py`. | Đủ seam mở rộng, không xung đột ràng buộc. | [Pattern-Review.md](../../../../Docs/Evidence/EPIC-056/Pattern-Review.md) | PASS (`26/26` kiến trúc + `21/21` chức năng xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
