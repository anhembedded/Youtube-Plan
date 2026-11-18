# EPIC-016L — Một đường dựng, một khái niệm ngách; mã không còn dùng được gỡ

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — gỡ mã có test đi kèm; rủi ro là mất một yêu cầu `VK-nn` chỉ còn được test qua đường bị gỡ
**Size:** M — `niche`, `project`, một phần `scene` và `fx`, tài liệu kiến trúc
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016C](../completed/EPIC-016C_commands-with-one-wiring-place.md), [EPIC-016D](../completed/EPIC-016D_scene-file-model-and-validation.md) (đường dựng thật ổn định rồi mới gỡ đường kia)

---

## 1. Context and problem

### 1.1 Context
vidkit lớn lên từ một lát cắt thử (walking skeleton, mốc M0). Lát cắt đó vẫn sống: lệnh `build` đi qua `StandardClipBuilder`, `NicheProfile` và các tình huống mẫu của mô-đun `niche`. Mọi video thật đi đường khác: các lệnh `video-*`, `ProjectVideoBuilder` và `NichePack`, mà `NichePack` lại nằm trong `project`. SAD mục 4 ghi `niche` giữ hồ sơ ngách, nhưng mã thật không ở đó. `project` chiếm 27 % số dòng. Ngoài ra `FnLayer` không còn mã sản xuất nào dùng, `ImageLayer` giữ một đường cũ, `ImageCamera` không có test, và dữ liệu trình diễn của một ngách nằm trong mã Python.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-8`; [SAD](../../../../tools/vidkit/docs/SAD.md) mục 4, 7 (AD-7) và 10; `tools/vidkit/docs/SKELETON.md`; `modules/niche.md`.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-8 | Hai đường dựng và hai khái niệm ngách sống song song; mã không dùng vẫn phải giữ xanh; gốc ghép nối chứa nghiệp vụ | Lát cắt thử không được gỡ khi đường thật thay nó; mô hình gói ngách được đặt ở `project` cho tiện | O2, AC3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Kiến trúc trên giấy khớp mã | Đường dựng: từ 2 về 1; khái niệm ngách: từ 2 về 1; SAD mục 4 đúng với mã, kiểm bằng đọc và bằng test phụ thuộc | PRB-8 |
| CR-2 | Dự án đã có vẫn chạy | Phép kiểm mọi dự án của EPIC-016B xanh; dự án mẫu và `TUTORIAL.md` chạy như trước | PRB-8 |
| CR-3 | Không mất yêu cầu | Test truy vết `VK-nn` xanh mà không thêm mục nào vào `PENDING` | PRB-8 |

## 3. Acceptance criteria
- [ ] 1. Có một khái niệm ngách duy nhất: mô hình gói ngách và các quy tắc của nó ở mô-đun `niche`, việc đọc tệp ở nơi được phép đọc tệp; SAD mục 4 và `modules/niche.md` khớp mã. (CR-5; O2)
- [ ] 2. Lệnh `build` của lát cắt thử, `StandardClipBuilder`, `NicheProfile` và các tình huống mẫu: gỡ, hoặc dựng lại trên cùng đường với `video-*`; chỉ còn một đường. `SKELETON.md` được ghi là tài liệu lịch sử. (CR-5)
- [ ] 3. Test chỉ chạy qua đường bị gỡ được gỡ theo, và mỗi `VK-nn` chúng nêu vẫn có test khác nêu; test truy vết xanh, `PENDING` không thêm mục. (CR-3; AC3)
- [ ] 4. `FnLayer`, đường không có bộ lấy mẫu của `ImageLayer`, `ImageCamera`: mỗi thứ hoặc được gỡ, hoặc có test và một lý do tồn tại ghi trong tài liệu mô-đun. (CR-5)
- [ ] 5. Dữ liệu trình diễn hiệu ứng của ngách rời khỏi mã Python sang tệp dữ liệu của ngách (AD-7); `fx-demos` đọc từ đó; danh sách ngoại lệ của `test_no_hard_assumptions.py` co lại tương ứng. (CR-5; O2)
- [ ] 6. Phần của `project` trong tổng số dòng được đo lại và ghi trong Notes; nghiệp vụ còn nằm ở `project` được liệt kê kèm lý do. (CR-5)
- [ ] 7. Giao diện công khai thay đổi được ghi trong `modules/*.md`; thuật ngữ thôi dùng chuyển sang mục đã bỏ của Vocabulary; phép kiểm mọi dự án, bốn tầng test và `check_docs.py` xanh; rà soát độc lập (D-070). (CR-2)

## 4. Approach
- **OPT-A (đề nghị):** gỡ lát cắt thử khỏi gói; không video nào dùng nó.
- **OPT-B:** chuyển nó thành một ví dụ dưới `examples/`, ngoài gói. Giữ được mẫu tối giản cho người mới, nhưng vẫn phải bảo trì.
- **OPT-C:** giữ nguyên. Không chọn: là gốc của `PRB-8`.

Trước khi gỡ: lập bảng "tệp test, `VK-nn` nó nêu, test khác nêu cùng `VK-nn`" để không mất yêu cầu nào.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/niche/`, `project/` | Mô hình gói ngách về `niche`; gỡ đường dựng thử |
| `tools/vidkit/vidkit/scene/impl/fn_layer.py`, `fx/impl/image_layer.py`, `core/impl/image_camera.py` | Gỡ hoặc thêm test và lý do |
| `Docs/Niches/*/` (tệp dữ liệu trình diễn), `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py` | Dữ liệu rời khỏi mã |
| `tools/vidkit/docs/SAD.md`, `SKELETON.md`, `modules/`, `Docs/VOCABULARY/README.md` | Kiến trúc, thuật ngữ |

## 6. Verification
Bảng truy vết trước khi gỡ; test phụ thuộc và test truy vết; chạy `TUTORIAL.md` trên dự án mẫu; phép kiểm mọi dự án; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Chưa làm.
