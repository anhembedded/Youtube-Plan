# EPIC-013E — Thang thời gian kiểu thước (FX-15)

**Status:** 🟢 Done
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B

---

## 1. Context and problem

### 1.1 Context
Hình mẫu: [B2c](../../../proposal/PRO-003_assets/B2c_timeline-ruler.jpg) và hai thang `VA-08a`, `VA-08b` vẽ bằng `museum_plates.py` (tạm thời). `fx/impl/timeline.py` hiện có kiểu riêng.
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thang thời gian hiện tại không vẽ được đoạn đứt, vùng gạch chéo và đường kích thước | Chỉ một kiểu vẽ | D-111 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hai thang mẫu (`VA-08a`, `VA-08b`) dựng lại từ dữ liệu, khớp ảnh mẫu | So ảnh vàng, dung sai chỉ siết | PRB-1 |
| CR-2 | Cỡ chữ tối thiểu | Khung dọc >= 40 px, khung ngang >= 28 px | PRB-1 |

## 3. Acceptance criteria
- [x] 1. FX-15 nhận kiểu `ruler` qua tham số hoặc `theme`, có: vạch chia, nhãn năm, đoạn đứt, vùng gạch chéo có nhãn, đường kích thước có mũi tên, nhãn sự kiện xếp tầng. (O3, PB-48)
- [x] 2. Kiểu cũ giữ nguyên; thêm lớp, không sửa lớp cũ. (O3, PB-48)
- [x] 3. Ảnh vàng cho hai thang mẫu; mọi số và chữ từ dữ liệu cảnh, không hằng số (mục 9). (O3, PB-48)

## 4. Approach
Cùng nguyên tắc với EPIC-013C; dùng vai trò chữ của EPIC-013B. Thêm lớp `RulerTimeline` cài hợp đồng `Layer` trong `tools/vidkit/vidkit/fx/impl/ruler_timeline.py`. Điều hướng qua `TimelineFactory.make` trong `layer_factories.py` khi có `style: "ruler"` hoặc `start_year`.

## 5. Output
- `tools/vidkit/vidkit/fx/impl/ruler_timeline.py` (lớp `RulerTimeline`)
- `tools/vidkit/vidkit/project/impl/layer_factories.py` (mở rộng `TimelineFactory`)
- `tools/vidkit/tests/unit/fx/test_ruler_timeline.py`
- `tools/vidkit/tests/module/fx/test_ruler_timeline.py`
- `tools/vidkit/tests/regression/test_ruler_timeline_goldens.py`
- Ảnh vàng: `tools/vidkit/tests/regression/golden/ruler_timeline/timeline_silence.png`, `timeline_two_sets.png`
- Tài liệu: `SPEC.md` (VK-71), `SAD.md`, `USAGE.md`, `modules/fx.md`, `GOLDEN.md`, `VOCABULARY/README.md`.

## 6. Verification
Bốn tầng test (`run_tests.py`):
- Unit: 120 tests OK (`test_ruler_timeline.py` xác thực tham số, properties, bounds, amount)
- Module: 439 tests OK (`test_ruler_timeline.py` kiểm CR-1 tái hiện VA-08a/VA-08b, CR-2 cỡ chữ dọc/ngang, theme pixels, TimelineFactory điều hướng; `test_layer_contract.py` pass)
- Integration: 41 tests OK
- Regression: 25 tests OK (`test_ruler_timeline_goldens.py` so khớp byte chính xác với 2 ảnh vàng)
- `check_docs.py` pass.

## 7. Notes
- Rà soát độc lập (D-070, `vidkit-code-rules` mục 7) cho Nhóm 2 (EPIC-013D và EPIC-013E): **PASS 🟢**.
- Kiểm tra toàn diện: SOLID, abstract-by-default, không giả định cứng D-076, tương thích ngược 100% với video 06 & 07.
- Kiểm thử 4 tầng: unit 120 OK, module 439 OK, integration 41 OK, regression 25 OK. `check_docs.py` 542 file OK.
- Không có lỗi blocking hay needs fixing.

## Resume
Hoàn thành toàn bộ EPIC-013E và rà soát độc lập Nhóm 2. Dừng tại EPIC-013E theo đúng yêu cầu (không làm EPIC-013F vì bị chặn bởi bản đồ, không làm EPIC-013G/H vì thuộc về phiên ngách).
