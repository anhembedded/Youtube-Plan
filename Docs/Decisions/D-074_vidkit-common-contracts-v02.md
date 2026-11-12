# D-074 — `vidkit`: hợp đồng chung v0.2 (kiểu `Span` và `Rect` ở `core`, sổ đăng ký ở `core`, `Layer` có siêu dữ liệu, `Ctx` tối giản)

**Scope:** `tools/vidkit/` (EPIC-009A; sửa chi tiết của SAD §4 và §5 và D-068)
**Date:** 2026-11-12
**Status:** Accepted (mức B: trợ lý chọn và ghi; owner xem ở EPIC-009L và có thể đổi)
**Decided by:** Trợ lý, sau khi skeleton chạy và hai lượt rà soát độc lập `CONTRACTS.md` (EPIC-009A)

| Label | Meaning |
| :--- | :--- |
| 🟡 Trợ lý quyết, owner xem lại | chọn trong phạm vi đã duyệt; không đổi phạm vi, tiền hay công cụ |

## 1. Context
SAD §4 và §5 là bản nháp trước khi có mã. Skeleton cho thấy vài chỗ phải khác: `Composition` ở `core` (nhiều mô-đun cần), `Ctx` không cần bộ thu lỗi lint (lint tĩnh) hay bộ nhớ ảnh, `Layer` cần siêu dữ liệu để lint, và sổ đăng ký phải theo thể hiện để khỏi vi phạm quy tắc cấm trạng thái cấp mô-đun. Quy tắc §7.2 của `CONTRACTS.md` đòi mọi thay đổi hợp đồng có `D-nnn`.

## 2. Decision
🟡
1. **Kiểu `Span(start, end)` và `Rect` ở `core/models`**, thay bộ đôi số thực của `Layer.span`; `Composition` ở `core`.
2. **`Registry` là lớp trừu tượng ở `core/contracts/`**, mỗi loại một thể hiện riêng do `project` tạo; mục lưu là nhà máy; thêm hiệu ứng là một lớp ở `fx` cộng một dòng đăng ký ở `project`.
3. **`Layer` mở rộng** (đích): `bounds(t, ctx)`, `moving`, `min_luma`, `known`, `protected_regions(t)`, `plane`; `FnLayer` có `known = False`.
4. **`Ctx` chỉ có** `theme`, `fonts`, `reporter`, `text`: không bộ thu lint, không bộ nhớ ảnh.
5. **Hai hệ thời gian:** thời gian video (mốc phụ đề, số thực) và thời gian cảnh (`Scene.frame(t)`); độ lệch giữa chúng là số khung nguyên, không phải số giây thực.
6. **`Finding` ở lại `qa`** (chỉ `qa` và `project` dùng).
7. **`vidkit-manifest.json`** là tên manifest riêng cho tới khi `project` thay `build.py`.
8. **Bổ sung từ thiết kế `core` (EPIC-009B):** `Transform.map_rect`, `Canvas.paste(image, origin)`, `TextRenderer` có `TextStyle`, `TextShadow`, `render_lines`, `wrap`, `measure`, `ink_bounds`; các cổng mới `Easing`, `Interpolator`, `CropPlanner`, `CropPath`, `Camera`, `CameraFactory`, `ImageSampler`; ảnh nền camera đi qua `ImageSampler` (lề màu nền, lề là hàm thuần của yêu cầu) thay vì `Affine.warp`.
9. **Bổ sung từ thiết kế `scene` (EPIC-009C):** `SequentialScene` (một cài đặt của `Scene`, có `Join` và `placed_layers`), độ lệch bằng số khung nguyên; `DissolveLayer` cho chuyển cảnh trong một cảnh; cổng `Transition` và `Scheduler` (hai cài đặt `PerSceneRounding` giữ phép làm tròn cũ cho VK-30 và `CumulativeBoundary` không trôi); loại lớp `legacy` cho `FnLayer`; kiểu `Cue` ở `core`.

Các điểm 8 và 9 là thay đổi phá vỡ cho `TextRenderer`, `Canvas`, `Layer` và `Scene`: bộ cài đặt hiện có được cập nhật cùng commit cài đặt ở EPIC-009N.

## 3. Consequences
- `CONTRACTS.md` v0.3 và SAD §4, §5, AD-6 theo các điểm trên; mã skeleton chưa theo điểm 1 và 3 (EPIC-009B, 009C, 009D, 009I làm).
- Owner xem các thay đổi này cùng bộ thiết kế ở EPIC-009L.
- Ảnh hưởng (mã): R-14, R-19, C1, D-068, D-072.
