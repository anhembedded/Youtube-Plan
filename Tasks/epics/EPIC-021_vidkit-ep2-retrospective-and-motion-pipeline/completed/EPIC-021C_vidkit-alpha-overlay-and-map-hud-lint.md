# EPIC-021C — Cài đặt `ImageLayer` `RGBA` composite và nâng cấp viền/HUD `MapPlate` (`FX-08`)

**Status:** ✅ Done (2026-11-24)
**Task type:** Execution
**Reasoning demand:** Medium — Xử lý chính xác pha trộn alpha (`VK-05`) trên cả đường CPU Pillow lẫn accelerated sampler (`CvCubicSampler`), và mở rộng kiểm nhãn bản đồ.
**Readiness:** Ready — Đủ 7 cổng `DoR-1..DoR-7` sau khi `EPIC-021A` khóa `VK-87`, `VK-88` và `D-154`.
**Source:** Hậu kiểm Tập 2 (`VP-016_en` — sơ đồ `EP02_gfx*` phải nướng nền tĩnh và vi chỉnh nhãn bản đồ tránh HUD trên), 2026-11-24.
**Risk:** 🟡 — Xử lý alpha sai hoặc không bảo toàn nhánh mặc định sẽ làm hỏng ảnh vàng hiện có hoặc đục lỗ chữ/hình trên video.
**Size:** M — Sửa `fx/` và `qa/`, thêm test 4 tầng + ảnh mẫu kiểm trên `VP-016_en` (`VK-87`, `VK-88`).
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-021A](../completed/EPIC-021A_design-vidkit-ep2-upgrades.md), [D-154](../../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md).

---

## 1. Context and problem

### 1.1 Context
Ở Tập 2, vì `ImageLayer.draw` gọi `canvas.paste` đè kín khung, 6 sơ đồ `EP02_gfx*` không thể xuất PNG trong suốt đè trực tiếp lên clip `FX-17` chạy bên dưới mà phải nướng sẵn ảnh nền tĩnh hạ sáng. Trên `FX-08` `MapPlate`, tham số viền nét đứt mới thêm cho nền tối cần cấu hình được từ theme/options và linter cần tự kiểm va chạm nhãn trong bản đồ với vùng HUD `FX-19`/`FX-20`.

### 1.2 Core problems (`PRB-3`, `PRB-4`)
Xem phân tích chi tiết `PRB-3` và `PRB-4` tại [EPIC-021A](../completed/EPIC-021A_design-vidkit-ep2-upgrades.md#12-core-problems-prb-1prb-4).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md` | `#2 Quyết định thiết kế` (`VK-87`, `VK-88`) | Authoritative | Khóa 2026-11-24 |
| `tools/vidkit/docs/SPEC.md` | `VK-87`, `VK-88` (`#L146-L147`) | Authoritative | `v0.5` |
| `tools/vidkit/docs/modules/fx.md` | `ImageLayer`, `MapPlate` (`#L106`, `#L113`) | Authoritative | `v0.1` |
| `tools/vidkit/vidkit/fx/impl/image_layer.py` | `ImageLayer.__init__`, `draw` (`#L29-L64`) | Reference | Hiện hành (`canvas.paste`) |
| `tools/vidkit/vidkit/fx/impl/map_plate.py` | `MapPlate.__init__`, `_draw_borders` (`#L55-L295`) | Reference | Bản đã có `draw_dashed_border` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule.check` | Reference | Hiện hành |

### 1.4 Scope
- **In-scope:** Thêm `transparent: bool = False` cho `ImageLayer` (cùng `scenes.json` `FX-01`/`FX-02` và `layer_factories.py`) để dùng `canvas.composite(...)` theo alpha thẳng khi `transparent=True`; thêm `border_colour`, `border_width` cho `MapPlate`; mở rộng `TextOverlapRule` kiểm va chạm `MapPlate.label_rects` với `FX-19`/`FX-20`; thêm test định danh `VK-87`, `VK-88` và cập nhật `USAGE.md`.
- **Out-of-scope:** Không chỉnh sửa ảnh vàng đã duyệt khi không khai tham số mới; không đụng tới pipeline HTML5/GSAP (`EPIC-021E`).
- **Invariants to preserve:** Tuân thủ `.agents/rules/vidkit-code-rules.md` (`fx` thuần túy không I/O, `alpha` thẳng, `test_no_hard_assumptions.py` xanh, 0 điểm ảnh khác biệt khi không dùng tính năng mới).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | `ImageLayer` `RGBA` composite trộn đúng kênh alpha trên clip nền | Test chứng minh pixel trong suốt giữ nguyên ảnh clip nền dưới, pixel đục che đúng ảnh trên (`VK-05`, `VK-87`) | PRB-3 |
| CR-2 | Linter bắt được va chạm nhãn bản đồ vs HUD & test 4 tầng xanh | Test đơn vị/mô-đun trên `TextOverlapRule` & `MapPlate`, ảnh vàng không hồi quy (`VK-88`) | PRB-4 |

## 3. Acceptance criteria
- [ ] 1. `ImageLayer` hỗ trợ `transparent: true` (hoặc composite trên layer nền) để ghép PNG trong suốt trực tiếp lên `FX-17` trên cả đường `Pillow` và `CvCubicSampler` (PRB-3, CR-1, R-14).
- [ ] 2. `MapPlate` nhận cấu hình viền (`border_colour`, `border_width`) từ options/profile và `qa` lint bắt được chồng lấp giữa nhãn/thẻ bản đồ với hộp `FX-19`/`FX-20` góc trên (PRB-4, CR-2, D-108).
- [ ] 3. Kiểm định 4 tầng `vidkit`, ảnh mẫu `video-frame` trên một cảnh Tập 2 (overlay PNG trên clip `VA-24f`), và tài liệu `modules/fx.md`/`USAGE.md` vượt qua hoàn toàn (CR-1, CR-2, D-069, D-075).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Trong `ImageLayer.draw`, khi `self._transparent=True`, giữ nguyên nội dung `canvas` bên dưới (không gọi `canvas.fill`), dùng `canvas.composite(...)` thay cho `canvas.paste(...)` trên cả đường `self._sampler` và đường `Pillow`; trong `MapPlate`, truyền `border_colour` và `border_width` xuống `draw_dashed_border`; trong `TextOverlapRule`, lấy thêm `label_rects` của `MapPlate` khi kiểm cùng cảnh với `FX-19`/`FX-20`.
- **Rationale:** Giải quyết tận gốc ghép overlay trong suốt cho cả sơ đồ tĩnh lẫn `PRO-007` sau này mà không phá bất kỳ ảnh vàng hiện có.
- **Decision / authority reference:** [D-154](../../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md) (`VK-87`, `VK-88`) và [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/fx/impl/image_layer.py` & `project/impl/layer_factories.py` | Thêm `transparent: bool = False` và nhánh `canvas.composite` bảo toàn alpha thẳng | PNG trong suốt hiển thị đè mượt trên `FX-17` |
| 2 | `tools/vidkit/vidkit/fx/impl/map_plate.py` & `project/impl/plate_options.py` | Truyền `border_colour`, `border_width` tùy chọn vào `_draw_borders` | Viền nét đứt cấu hình được qua `scenes.json` |
| 3 | `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | Kiểm giao hộp nhãn `MapPlate.label_rects` với `FX-19`/`FX-20` đang hiện | Phát hiện sớm nhãn bản đồ chạm HUD trên |
| 4 | `tools/vidkit/tests/` (`unit`, `module`) & `tools/vidkit/docs/USAGE.md` | Thêm test định danh `VK-87`, `VK-88` + chạy `video-frame` mẫu trên `VA-24f` | 4 tầng test & ảnh mẫu thực tế xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `CvCubicSampler.sample` trả về ảnh `RGB` làm mất kênh alpha khi `transparent=True`, bảo toàn kênh alpha qua `sample` hoặc rơi về đường `Pillow` `RGBA` riêng cho lớp `transparent=True`.
- **Stop conditions:** Dừng ngay nếu phát hiện làm lệch bất kỳ ảnh vàng mặc định nào ngoài phạm vi hoặc giảm hiệu năng dựng khung bất thường ở `CvCubicSampler`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/fx/impl/image_layer.py`, `map_plate.py`, `qa/impl/text_overlap_rule.py`, `project/impl/` | Mã nguồn cho `VK-87`, `VK-88` |
| `tools/vidkit/tests/` & `tools/vidkit/docs/USAGE.md` | Test và tài liệu khóa `transparent`, `border_colour`, `border_width` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tools/vidkit/tests/unit/fx/test_image_layer_alpha.py` & `.\vidkit.cmd video-frame` mẫu trên clip `VA-24f` | Pixel vùng trong suốt hiện clip nền bên dưới, chữ/đồ họa sắc nét không viền đen | Not done | Not done |
| 2 | `python -m unittest tools/vidkit/tests/unit/fx/test_map_plate.py tools/vidkit/tests/module/qa/test_lint_rules.py` | Linter trả cảnh báo/lỗi với cặp tọa độ đè HUD giả định, xanh với `VP-016_en` | Not done | Not done |
| 3 | `python tools/vidkit/run_tests.py` và `python .github/scripts/check_docs.py --skip-tests` | Kiểm định `vidkit` (ngoài sai lệch subpixel FreeType sẵn có đã ghi ở `fx/README.md`) và tài liệu 0 lỗi | Not done | Not done |

- **Independent review:** Chuyển cho [EPIC-021F](EPIC-021F_independent-vidkit-and-ep2-pilot-review.md) sau khi hoàn tất.

## Notes (written when done)
Chưa thực hiện — điền kết quả kiểm chứng khi đóng task.
