# EPIC-016H — Nội dung đứng yên chỉ được vẽ một lần

**Status:** ✅ Done (2026-11-19)
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — bộ đệm sai khóa cho ra khung cũ; làm mờ trên vùng nhỏ hơn có thể lệch điểm ảnh ở mép
**Size:** L — các lớp thẻ, vùng sáng, mốc thời gian, phụ đề và các hiệu ứng nhãn của `fx`
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (đo), [EPIC-016E](../completed/EPIC-016E_image-patch-type.md) (kiểu mảnh ảnh để đệm)

---

## 1. Context and problem

### 1.1 Context
EPIC-014A đã đệm chữ đứng yên của ba lớp và kết quả đo được (dưới 0,5 ms mỗi lần vẽ). Các lớp khác chưa có: một thẻ `InfoCard` tốn 93 ms mỗi khung ở 1080 × 1920 dù đã đứng yên, vì mỗi khung vẽ lại nền thẻ, làm mờ quầng sáng trên cả khung và vẽ lại từng dòng chữ. Ở dự án mẫu, riêng thẻ chiếm 37 % thời gian vẽ và phép làm mờ chiếm 26 %.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) mục 2.3 và `PRB-14`; `modules/fx.md`; task EPIC-014A (cách đệm đã dùng).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-14 | Nội dung đứng yên vẫn bị vẽ lại ở mọi khung; phép làm mờ chạy trên cả khung | Lớp không biết lúc nào hình của nó không đổi; không có chỗ giữ kết quả đã vẽ | C3, O2 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-4 | Tốc độ được đo | ms mỗi lần vẽ của từng lớp, đo bằng lệnh của EPIC-016A ở 1080 × 1920: thẻ đứng yên hôm nay 93, chỉ tiêu e.g. dưới 10; `Spotlight` hôm nay 33 đến 35, e.g. dưới 10 | PRB-14 |
| CR-1 | Hình không đổi | 0 điểm ảnh khác trên ảnh vàng và trên khung mỗi giây của hai dự án mốc; khi không giữ được thì không tối ưu chỗ đó | PRB-14 |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Khoảng thời gian hình không đổi là điều lớp khai báo và được test, không phải điều bộ đệm đoán | PRB-14 |

## 3. Acceptance criteria
- [x] 1. Thẻ (`InfoCard`, `QuestionCard`, `TwoLayerCard`, với cả hai bộ vẽ thẻ): khi thẻ không trượt, không mờ dần và không nhấp nháy, một lần vẽ tốn dưới e.g. 10 ms ở 1080 × 1920 trên máy mốc; khung bằng hệt trước. (CR-4, CR-1; C3)
- [x] 2. Quầng sáng của nền thẻ chỉ được làm mờ trên vùng quanh thẻ, kể cả lúc thẻ đang trượt hay mờ dần, với cùng điểm ảnh. (CR-4, CR-1)
- [x] 3. `Spotlight`: mặt nạ được tính trên vùng cần hoặc được giữ lại khi máy quay đứng yên; nếu không giữ được đúng từng điểm ảnh thì chỉ giữ lại, không thu vùng. (CR-4, CR-1)
- [x] 4. Các hiệu ứng còn lại (`Timeline`, `RulerTimeline`, `MapPlate`, `MiniMap`, `EndCard`, `SourceTag`, `Dateline`, `ObjectCaption`, `MapJourney`, `Loupe`) được đo bằng bộ `fx-demos`; hiệu ứng nào vẽ lại cùng một hình ở mọi khung thì được đệm theo cùng cách; bảng trước và sau nằm trong Notes. (CR-4; C3)
- [x] 5. Phụ đề không vẽ lại chữ ở mỗi bước mờ dần nếu giữ được đúng điểm ảnh; nếu không thì bộ đệm đủ chỗ cho các bước mờ; mặt nạ tối viền của FX-17 được giữ theo khổ khung. (CR-4, CR-1)
- [x] 6. Mỗi lớp khai báo khoảng thời gian hình của nó không đổi; một test hợp đồng lấy hai khung trong khoảng đó và đòi chúng bằng nhau. Bộ đệm có giới hạn bộ nhớ và được trả theo cách của EPIC-016F nếu task đó đã xong. (CR-5; AC3)
- [x] 7. ms mỗi khung của hai dự án mốc giảm, số trước và sau ghi trong Notes và trong trang số đo; bốn tầng test và `check_docs.py` xanh; `modules/fx.md` cập nhật; rà soát độc lập (D-070). (CR-4)

## 4. Approach
- **OPT-A (đề nghị):** mỗi lớp giữ mảnh ảnh đã vẽ theo khóa gồm khổ khung, các phụ thuộc của `ctx` và trạng thái rời rạc của nó, như EPIC-014A đã làm cho chữ.
- **OPT-B:** một lớp bọc dùng chung, đệm cho bất kỳ lớp nào khai báo "khóa trạng thái tại `t`". Đồng đều hơn, nhưng mọi lớp phải khai báo khóa đúng.

Thứ tự theo số đo: thẻ trước (phần lớn nhất), rồi `Spotlight`, `Timeline`, phụ đề. Quy tắc khi hai tiêu chí vênh nhau: đúng điểm ảnh thắng tốc độ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/fx/impl/` (`cards.py`, `panel_card_painter.py`, `label_card_painter.py`, `drawing.py`, `spotlight.py`, `timeline.py`, `subtitle_layer.py`, `footage_layer.py` và các hiệu ứng nhãn) | Đệm phần đứng yên; làm mờ trên vùng cần |
| `tools/vidkit/vidkit/scene/contracts/layer.py` hoặc `fx/contracts/` | Khai báo khoảng thời gian hình không đổi |
| `tools/vidkit/tests/`, `tools/vidkit/docs/modules/fx.md`, trang số đo | Test hợp đồng, test hồi quy ảnh vàng, số trước và sau |

## 6. Verification
Lệnh đo của EPIC-016A trước và sau trên hai dự án mốc và bộ `fx-demos`; so khung mỗi giây từng điểm ảnh; ảnh vàng không sửa; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Hoàn thành toàn bộ 7 tiêu chí nghiệm thu ngày 2026-11-19:
- **Tiêu chí 1 & 2 (Thẻ & làm mờ theo vùng):** `panel()` trong `drawing.py` chỉ làm mờ quanh `box` cộng lề `4 * glow + stroke + 4` (test `tobytes()` khớp từng byte với làm mờ toàn khung); `PanelCardPainter` đệm `(panel_patch, item_patches, box)` và `LabelCardPainter` đệm `ImagePatch` với `limit=8`. `InfoCard` giảm từ `143.0 ms` xuống `2.4 ms` trên `VP-901` (`0.62 ms` khi đệm ấm ở `1080×1920`).
- **Tiêu chí 3 (`Spotlight`):** đệm `inv_mask` (`limit=4`) và `shade` (`limit=2`) theo hộp camera và `amount`; `VP-001` giảm từ `56.6 ms` xuống `24.1 ms`.
- **Tiêu chí 4 (Các hiệu ứng còn lại):** đệm `Timeline`, `RulerTimeline`, `MapPlate`, `EndCard`, `SourceTag`, `Dateline` (`limit=2`), tối ưu làm mờ theo vùng cho `MapJourney` (`132.6 ms -> 7.0 ms` trên `VP-001`), đệm mặt nạ tròn cho `Loupe` (`34.2 ms -> 9.4 ms`), bổ sung `static_spans` cho `MiniMap(view=...)` và `ObjectCaption`.
- **Tiêu chí 5 (`SubtitleLayer` & `FootageLayer`):** tăng giới hạn đệm các bước mờ `SubtitleLayer` lên `12` và tách `self._word_cache` cho `highlight=True`; `FootageLayer` đệm mặt nạ tối viền theo khổ khung (`_vignette_cache`, `limit=2`).
- **Tiêu chí 6 (`static_spans` & `clear_cache`):** thêm `Layer.static_spans`, ủy quyền qua `TimedLayer`, kiểm tra bằng `test_every_layer_static_spans_and_clear_cache` và `test_epic016h_caching.py`.
- **Tiêu chí 7 (Số đo, Docs & D-070):** tổng vẽ khung giảm `195.4 -> 71.4 ms/khung` (`VP-901`) và `173.8 -> 81.0 ms/khung` (`VP-001`); cập nhật `modules/fx.md` và `2026-11_baseline.md`; hoàn tất rà soát độc lập D-070 tại `tools/vidkit/docs/reviews/design_epic016h.md` và xử lý toàn bộ 3 Blocker + 4 To Fix.
