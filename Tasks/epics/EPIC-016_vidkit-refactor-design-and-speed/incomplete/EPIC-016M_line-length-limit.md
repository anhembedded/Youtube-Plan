# EPIC-016M — Dòng mã có giới hạn độ dài, và có test giữ

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟢 — chỉ định dạng lại, không đổi hành vi; rủi ro là sửa nhầm một biểu thức khi ngắt dòng
**Size:** M — 383 dòng trong nhiều tệp; vài tệp phải tách vì vượt 400 dòng sau khi ngắt
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016L](EPIC-016L_one-build-path.md) (gỡ mã trước, đỡ phải định dạng mã sắp bỏ)

---

## 1. Context and problem

### 1.1 Context
Quy tắc mã giới hạn 400 dòng mỗi tệp và 40 dòng mỗi hàm (D-072), nhưng không giới hạn độ dài dòng. Hai giới hạn kia đang được giữ một phần bằng cách dồn dòng: 1.179 dòng dài hơn 120 ký tự, 383 dòng hơn 160, 74 dòng hơn 200, dòng dài nhất 884 ký tự. Một dòng 300 ký tự chứa ba bốn ý; khi nó đổi, người rà soát thấy cả dòng đổi và không biết ý nào đổi.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-11`; `.agents/rules/vidkit-code-rules.md` mục 1 và 1c; [D-072](../../../../Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-11 | Mã khó đọc và khó rà soát vì dòng quá dài | Có giới hạn số dòng nhưng không có giới hạn độ dài dòng | O2, AC3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Quy tắc được giữ bằng máy | Số dòng vượt giới hạn: 0, có test kiến trúc; danh sách ngoại lệ rỗng | PRB-11 |
| CR-1 | Hình không đổi | Commit định dạng không đổi hành vi: bốn tầng test xanh, ảnh vàng không sửa | PRB-11 |

## 3. Acceptance criteria
- [ ] 1. Owner đồng ý thêm một giới hạn độ dài dòng vào quy tắc mã (các giới hạn ở đó do owner đặt, D-072) và chọn con số (mục 4). (CR-5; O2)
- [ ] 2. Quy tắc mã có giới hạn mới và ghi rõ giới hạn chỉ được hạ; một test trong `tests/module/architecture/` fail với dòng dài hơn giới hạn, áp cho mã và test. (CR-5; AC3)
- [ ] 3. Mọi dòng vượt giới hạn được ngắt lại bằng tay, trong các commit chỉ định dạng, tách khỏi commit đổi lô-gic; tệp nào vì thế vượt 400 dòng thì được tách theo việc nó làm. (CR-5, CR-1)
- [ ] 4. Bốn tầng test và `check_docs.py` xanh; ảnh vàng không sửa; số dòng dài trước và sau ghi trong Notes. (CR-1)

## 4. Approach
Việc owner quyết (tiêu chí 1):
- **OPT-A (đề nghị):** tối đa 160 ký tự. Phải sửa 383 dòng; vẫn rộng rãi cho chuỗi báo lỗi dài.
- **OPT-B:** tối đa 120 ký tự. Phải sửa 1.179 dòng và tách nhiều tệp; mã đều hơn, công lớn hơn nhiều.
- **OPT-C:** không thêm giới hạn. Không tốn công; `PRB-11` giữ nguyên.

Không thêm công cụ định dạng tự động: đó là công cụ mới, việc owner quyết (D-067). Làm sau các task thiết kế để không định dạng mã sắp bị thay.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | Giới hạn độ dài dòng |
| `tools/vidkit/tests/module/architecture/` | Test độ dài dòng |
| `tools/vidkit/vidkit/`, `tools/vidkit/tests/` | Ngắt dòng, tách tệp khi cần |

## 6. Verification
Đếm lại bằng lệnh của bản soát xét (số dòng dài hơn giới hạn); `git diff -w` của commit định dạng chỉ có ngắt dòng; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Chưa làm.
