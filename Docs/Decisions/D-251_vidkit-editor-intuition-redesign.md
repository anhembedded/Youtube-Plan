# D-251 — Thiết kế lại triết lý dựng phim user-end của `vidkit` theo mô hình NLE-native (`OPT-B`)

**Scope:** [EPIC-057](../../Tasks/epics/EPIC-057_vidkit-editor-intuition-redesign/README.md)
**Date:** 2026-12-30
**Status:** Accepted
**Decided by:** Owner (`Nathan Tran`) trong chat ngày 2026-12-30: *"ok B"* (chốt đổi thẳng mặc định mới `OPT-B`, không nuôi 2 chế độ song song)
**Answers:** Kết quả kiểm toán [EPIC-057A — Editor-Intuition-Audit.md](../Evidence/EPIC-057/Editor-Intuition-Audit.md) (`RF-01..RF-25`)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🔵 Proposed | an option awaiting a decision |
| 🟢 Owner decision | decided by the owner; quoted, then translated |
| ❓ Open | blocks the named phase until answered |

## 1. Context

Sau sự cố giật giây 4 khi thoát cảnh hero 2.5D ngày 2026-12-30, kiểm toán [Editor-Intuition-Audit.md](../Evidence/EPIC-057/Editor-Intuition-Audit.md) (đã qua review độc lập `PASS WITH FIXES`) xác nhận **25 red flags** (`4` Critical, `6` High, `12` Medium, `3` Low):
- **Gốc mô hình:** mỗi clip video là một hộp kín có camera/parallax `u: 0 → 1` riêng (`RF-01`, `RF-09`, `RF-10`); `parallax_px` ngầm căn giữa `-0.5..+0.5` lệch khỏi gốc `0` (`RF-08`); `transition` bỏ trống ≠ hard cut (`RF-17`).
- **Gốc fail-silent / bug:** `LINT-CAM-CONT` trên `HEAD` chỉ là `WARNING` (`RF-19`); `MaskSubjectRule` và `LookDriftRule` truyền sai thứ tự đối số `Finding` gây crash `AttributeError` (`RF-21`); `easing` khác `"linear"` đổi luôn hành vi giữ khung khi dissolve (`RF-04`); `zoom`/`pan`/`focal`/`grain` clamp im lặng (`RF-05`); `LINT-GLYPH` và `unknown key` chỉ cảnh báo (`RF-20`).
- **Ràng buộc:** không thêm gói thư viện ngoài, giữ ranh giới module `core`/`scene`/`fx` thuần, không phá vỡ ngay các timeline/test `EPIC-056` đang chạy.

## 2. Options

| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **OPT-A** — Chỉ vá an toàn tại chỗ (`fail-loud + *_from/*_to`) | Rủi ro schema thấp nhất; sửa nhanh `RF-04`, `RF-05`, `RF-09`, `RF-12`, `RF-19..RF-21` | **Không giải quyết gốc** `RF-01` (clip hộp kín), `RF-08` (lệch tâm `-0.5..+0.5`), `RF-10` (`depth_stack` gắn theo clip); editor vẫn phải tự tính biên tay | Audit §4 (2026-12-30) |
| **OPT-B** — Viết lại ngay thành NLE-native (continuous shot mặc định, phá schema cũ) | Mô hình sạch nhất từ đầu (`1 shot = 1 camera/depth`, `parallax_anchor: origin`, bỏ trống `transition` = hard cut) | Breaking change lớn, có thể làm hỏng các video đang dựng và toàn bộ test cũ cùng lúc | Audit §4 (2026-12-30) |
| **OPT-C** — Lai hai tầng: Đợt 1 nền an toàn (`057C1`), Đợt 2 continuous shot & origin-anchored tương thích ngược (`057C2`) *(Đề xuất)* | Chặn ngay mọi lỗi im lặng/crash ở Đợt 1 mà không phá timeline cũ; mở đúng mô hình NLE ở Đợt 2 với migration seam rõ ràng | Cần quản lý 2 slice thực thi tách biệt để không dừng lại mãi ở Đợt 1 | Audit §4 (2026-12-30) |

## 3. Decision (🟢 Owner decision — `OPT-B` accepted 2026-12-30)

Owner chốt **`OPT-B`**: đổi thẳng mặc định mới theo đúng trực giác editor NLE, không nuôi 2 chế độ song song (`"center"` vs `"origin"`). Thực thi qua 3 task độc lập (`EPIC-057C1`, `C2`, `C3`):

### `EPIC-057C1` — Nền an toàn, sửa bug crash & đồng bộ hold-frame
1. **Giữ thiết kế bản vá working-tree ngày 2026-12-30 và bugfix 9-tuple:** giữ `parallax_from`/`parallax_to`, `plate_shift_bounds`/`plate_shift_px` là 1 nguồn sự thật, `_depth_problems()` kiểm hero ↔ phẳng, `LINT-CAM-CONT` là `ERROR`, và giữ fix `composite_depth()` truyền nguyên `entry` (9-tuple).
2. **Sửa bug crash `RF-21`:** sửa thứ tự đối số `Finding(...)` trong `MaskSubjectRule` (`ERROR`) và `LookDriftRule` (`WARNING`), kèm test hồi quy.
3. **Thống nhất hold-frame cho mọi `easing` (`RF-04`):** `CinematicFullbleedFactory` áp cùng quy tắc `camera_seconds = scope.slot_seconds` và kéo `span` đến `render_seconds` cho cả `"smooth"`, `"linear"`, `"through"`. *Lưu ý đánh đổi:* `"through"` có vận tốc `0.65` ở biên `u=1.0`, nên giữ khung cuối tại `slot_seconds` sẽ dừng vận tốc đúng lúc dissolve bắt đầu.
4. **Kiểm nhảy `scale` khi nối/thoát hero (`RF-12`):** `_depth_problems()` kiểm thêm `scale_from`/`scale_to`.
5. **Bỏ clamp im lặng (`RF-05`):** phát cảnh báo/lỗi rõ khi `zoom`/`pan`/`focal`/`vignette`/`letterbox` vượt trần (ngoại lệ legacy `grain > 1` giữ `WARNING`), cập nhật `test_cinematic_fullbleed.py` và doctest `zoom_range` (`VK-40`).
6. **Chuẩn hóa severity `ERROR`/`WARNING` (`RF-20`, `RF-22`):** nâng `LINT-GLYPH`, `unknown intent key`, `unknown layer key`, và `LINT-TEXT-MOTION` (tách khỏi `lint.bp08_level`) lên `ERROR`; giữ `LINT-UNKNOWN`, `LINT-LOOK-DRIFT`, `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-DWELL`, `LINT-BED-DB`, `LINT-DOUBLE-CROP` là `WARNING`; giữ `LINT-COMIC-SPLIT-ATTENTION` 2 mức hiện có; rà lại `LINT-BANDING` (`banding_rule.py:69`) đưa về `WARNING` mặc định (pack có thể nâng).

### `EPIC-057C2` — Đổi thẳng mặc định mới: `parallax_px` neo từ `0` & `transition` bỏ trống = hard cut
1. **`parallax_px` mặc định neo gốc `0 → parallax_px` (`RF-08`):** bỏ hẳn cơ chế tự kéo ngược `-0.5..+0.5`; `parallax_from`/`parallax_to` tường minh vẫn hỗ trợ khi cần nối đoạn hoặc trả về `0`. Cập nhật `tools/vidkit/vidkit/assets/impl/depth_prep.py` (`_suggested_stack()`), `USAGE.md`, và các test `EPIC-056`.
2. **Bỏ trống `transition` = hard cut (`RF-17`):** `SceneEditCompiler._join()` trả `None` (`Join(0)`) khi clip `k >= 1` không khai `transition`; muốn dissolve phải khai tường minh.

### `EPIC-057C3` — Continuous visual shot & pha liên tục `comic`
1. **Continuous visual shot (`RF-01`, `RF-02`, `RF-10`):** `SceneEditCompiler` tính `span_offset`/`total_seconds` cho chuỗi clip video kề nhau cùng shot (`master` + `depth_stack` + camera) để đồng hồ camera và parallax chạy liền mạch xuyên suốt nhiều beat thoại.
2. **Pha liên tục cho `comic` (`RF-23`):** bổ sung `span_offset` + `total_seconds` cho `MasterFrameMotionLayer` để không reset pha `sin()` giữa hai beat cùng plate.

### Bảng xử lý toàn bộ `RF-01..RF-25`

| Quyết định | Danh sách `RF-nn` |
| :--- | :--- |
| **Fix now (`EPIC-057C1`)** | `RF-04`, `RF-05`, `RF-09` (giữ bản vá + fix 9-tuple), `RF-12`, `RF-19` (giữ bản vá), `RF-20`, `RF-21`, `RF-22` |
| **Fix now (`EPIC-057C2`)** | `RF-08`, `RF-17` |
| **Fix now (`EPIC-057C3`)** | `RF-01`, `RF-02`, `RF-10`, `RF-23` |
| **Defer (ghi backlog sau `EPIC-057`)** | `RF-03` (overlap track video), `RF-06` (hợp nhất cú pháp `FX-02` vs `cinematic-fullbleed`), `RF-07` (đổi tên `through`), `RF-11` (hợp nhất 4 hệ đơn vị toàn engine), `RF-13` (đồng bộ mặc định easing `AnimatedLayer`), `RF-14` (sub-pixel `AnimatedLayer`), `RF-15` (preset px), `RF-16` (`span_offset` cho `AnimatedLayer`), `RF-18` (strict mặc định tại builder), `RF-24` (`ratio` + named move), `RF-25` (keyframe trực tiếp trên `adjust`) |

## 4. Consequences

- **Đổi thẳng mặc định mới** (`parallax_px: 0 → parallax_px`, bỏ trống `transition` = hard cut): sạch nhất cho user-end, không nuôi 2 chế độ song song.
- Các timeline cũ (nếu có video `AMN-16` đang dựng dựa vào hành vi cũ) và test `EPIC-054..056` cần cập nhật theo mặc định mới khi gặp.
- Cập nhật `tools/vidkit/docs/SPEC.md`, `USAGE.md`, và `Docs/VOCABULARY/README.md` (nếu thêm thuật ngữ mới) trong các slice `C1–C3`.

## 5. Open questions

| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| — | Không còn câu hỏi mở — owner đã chốt `OPT-B` ngày 2026-12-30. | — | — |
