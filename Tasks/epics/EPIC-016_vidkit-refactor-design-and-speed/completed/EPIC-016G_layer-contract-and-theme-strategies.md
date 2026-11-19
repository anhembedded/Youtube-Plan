# EPIC-016G — Hợp đồng `Layer` chặt, và kiểu thẻ được chọn ở nơi nối dây thay vì rẽ nhánh theo chuỗi

**Status:** ✅ Done (2026-11-19)
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — đổi hợp đồng mà mọi hiệu ứng và quy tắc lint cài đặt; rủi ro là một quy tắc lint thôi không thấy một loại lớp
**Size:** M — `scene`, `fx`, `qa`, một phần `project`
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016E](../completed/EPIC-016E_image-patch-type.md) (cùng đổi hợp đồng của `core` mà `Layer` dùng)

---

## 1. Context and problem

### 1.1 Context
`Layer` là hợp đồng trung tâm của bộ công cụ, nhưng còn lỏng ở mấy chỗ: `kind` là chuỗi tự do (5 giá trị đang dùng, hợp đồng ghi 3) mà quy tắc lint lọc theo; `span` là bộ hai số dù đã có kiểu `Span`; `Scene.layers` trả về rỗng với chuỗi cảnh. Diện mạo thẻ của ngách (`panel` hay `label`) được hiệu ứng tự rẽ nhánh theo chuỗi ở năm chỗ, và `cards.py` tạo bộ vẽ thẻ mới ở mỗi khung. `scene` nhập thẳng lớp cụ thể `PillowCanvas`.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-9`; `CONTRACTS.md` mục 5; `modules/scene.md`, `modules/fx.md`, `modules/qa.md`.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-9 | Hợp đồng `Layer` lỏng; hiệu ứng rẽ nhánh theo chuỗi kiểu thẻ; `scene` phụ thuộc lớp cụ thể | Loại lớp và kiểu thẻ là chuỗi, không phải kiểu; nơi nối dây không chọn chiến lược vẽ | O2, AC3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Giá trị `kind` ngoài tập đã khai báo: 0, test hợp đồng giữ; chỗ so chuỗi `card_style` trong `fx`: từ 5 về 0; chỗ `scene` nhập lớp cụ thể của `core`: từ 2 về 0 | PRB-9 |
| CR-1 | Hình không đổi | 0 điểm ảnh khác trên ảnh vàng của cả hai kiểu thẻ | PRB-9 |
| CR-2 | Dự án đã có vẫn chạy | Kết quả lint của mọi dự án dựng được bằng hệt trước | PRB-9 |

## 3. Acceptance criteria
- [x] 1. Loại lớp là một tập đóng có kiểu, mỗi giá trị có mô tả trong hợp đồng; quy tắc lint dùng kiểu này; test hợp đồng chạy trên mọi lớp đã đăng ký và fail với loại chưa khai báo. (CR-5; AC3)
- [x] 2. `span` của lớp là kiểu `Span`; `Scene` có một cách duy nhất để hỏi các lớp cùng vị trí thời gian của chúng, đúng nghĩa với mọi cài đặt. (CR-5)
- [x] 3. Không hiệu ứng nào so chuỗi kiểu thẻ: cách vẽ theo kiểu thẻ được chọn một lần ở nơi nối dây từ `Theme` và tiêm vào; thêm một kiểu thẻ thứ ba không phải sửa hiệu ứng nào đang có, chứng minh bằng test với một kiểu thẻ giả (như test "hiệu ứng giả" của VK-14). (CR-5; O2)
- [x] 4. `scene` không nhập lớp cụ thể: mặt vẽ được tạo qua một nhà máy được tiêm; test kiến trúc giữ điều này. (CR-5)
- [x] 5. Kết quả lint của mọi dự án dựng được và 0 điểm ảnh khác trên ảnh vàng; bốn tầng test và `check_docs.py` xanh; `CONTRACTS.md` và tài liệu ba mô-đun cập nhật; rà soát độc lập (D-070). (CR-1, CR-2)

## 4. Approach
- **Loại lớp, OPT-A (đề nghị):** một `Enum` trong `scene/models` (kiểu giá trị, được phép là lớp cụ thể theo quy tắc mã 1b).
- **OPT-B:** mỗi loại một lớp trừu tượng con của `Layer`. Nặng hơn mức cần.
- **Kiểu thẻ:** mở rộng `CardPainter` đã có thành chiến lược cho cả `Dateline` và `SourceTag`, hoặc thêm một cổng "diện mạo nhãn"; chọn khi thiết kế, điều kiện là tiêu chí 3.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/scene/contracts/`, `scene/models/`, `scene/impl/` | Loại lớp có kiểu, `Span`, nhà máy mặt vẽ |
| `tools/vidkit/vidkit/fx/impl/` (`cards.py`, `dateline.py`, `source_tag.py`), `project/impl/` | Chiến lược kiểu thẻ được tiêm |
| `tools/vidkit/vidkit/qa/impl/` | Quy tắc lint dùng kiểu |
| `tools/vidkit/tests/`, `tools/vidkit/docs/CONTRACTS.md`, `modules/` | Test hợp đồng và thiết kế |

## 6. Verification
So kết quả lint của mọi dự án trước và sau; chạy ảnh vàng của thẻ `panel` và `label` mà không sửa tệp vàng; test kiểu thẻ giả; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Hoàn thành toàn bộ 5 tiêu chí nghiệm thu ngày 2026-11-19:
- **AC1 (`LayerKind`)**: Thêm `LayerKind(str, Enum)` (`IMAGE`, `TEXT`, `SOURCE_LINE`, `OVERLAY`, `TRANSITION`, `LEGACY`) trong `vidkit/scene/models/layer_kind.py`, cập nhật `Layer.kind`, các quy tắc QA (`source_line_rule.py`, `text_overlap_rule.py`), `timeline.py` và 19 lớp `fx/impl/`; kiểm tra hợp đồng qua `test_layer_contract.py` và `layer_contract.py`.
- **AC2 (`Span`, `Scene.placed_layers()`)**: Mở rộng `Span` (`__iter__`, `__getitem__`, `from_value`), chuẩn hóa `Layer.span -> Span` và `Scene.placed_layers()` là nguồn duy nhất cho `Scene.layers` (bỏ override rỗng của `SequentialScene.layers`).
- **AC3 (`CardStyle` & `CardPainter`)**: Tách chiến lược `CardStyle` (`PanelCardStyle`, `LabelCardStyle`) trong `vidkit/fx/contracts/card_style.py` và `vidkit/fx/impl/card_styles.py`; bỏ rẽ nhánh chuỗi `card_style` khỏi `cards.py`, `dateline.py`, `source_tag.py`; chọn một lần tại `standard_layer_registry` (`project/impl/layer_factories.py` & `caption_factories.py`). Chứng minh khả năng mở rộng bằng `tests/unit/fx/test_fake_card_style.py` và `tests/module/fx/test_card_style_contract.py`.
- **AC4 (`CanvasFactory`)**: Thêm `CanvasFactory` (`core/contracts/canvas_factory.py`) và `PillowCanvasFactory` (`core/impl/pillow_canvas.py`), tiêm qua `Ctx.canvas_factory`; loại bỏ import `PillowCanvas` khỏi `vidkit/scene/` (`layered_scene.py`, `dissolve_layer.py`), khóa bằng `tests/scene/test_epic016g_architecture.py` và `TestEveryCanvasFactory`.
- **AC5 (Docs, QA & Verification)**: Cập nhật `CONTRACTS.md`, `modules/core.md`, `modules/scene.md`, `modules/fx.md`, `modules/qa.md`; rà soát độc lập (D-070) lưu tại `tools/vidkit/docs/reviews/design_epic016g.md` và đã xử lý xong toàn bộ phát hiện Blocker/To Fix; chạy `check_docs.py --full` xanh sau cập nhật.
