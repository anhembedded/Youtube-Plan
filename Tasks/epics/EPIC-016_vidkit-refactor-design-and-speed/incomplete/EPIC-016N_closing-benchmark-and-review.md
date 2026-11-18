# EPIC-016N — Số đo cuối, rà soát độc lập, SAD bản 0.4 và đóng epic

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟢 — đo và ghi; rủi ro là báo "nhanh hơn" bằng số không cùng thước đo như lần trước
**Size:** S — chạy lệnh đo, cập nhật tài liệu, một lượt rà soát
**Epic:** [EPIC-016](../README.md)
**Gate:** Validate
**Depends on:** Mọi task từ [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) đến [EPIC-016M](EPIC-016M_line-length-limit.md)

---

## 1. Context and problem

### 1.1 Context
Epic đóng khi mỗi mục tiêu ở mục 2 của nó có một số đo sau, lấy bằng cùng lệnh, cùng dự án, cùng máy với số trước. EPIC-014 đã đóng bằng một phép so khác khổ ([bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-12`); task này có để không lặp lại điều đó, và để owner xem tận mắt rằng video dựng lại vẫn là video cũ.

Đọc trước: mục 2 và 4 của [EPIC-016](../README.md); trang số đo do EPIC-016A lập; quy tắc mã mục 7 (rà soát độc lập).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-12 | Kết quả của một đợt tối ưu được báo bằng số không so cùng thứ | Không có bước đóng buộc đo lại bằng cùng thước đo | C3, O2 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-4 | Tốc độ được đo, không ước | Mỗi hàng ở mục 2 của epic có số trước và số sau từ cùng lệnh đo, trên máy đám mây và trên máy owner | PRB-12 |
| CR-1 | Hình không đổi | Owner xem tờ ghép của một video dựng lại và xác nhận; ảnh vàng không sửa trong cả epic, trừ thay đổi owner đã duyệt | PRB-12 |
| CR-6 | Chạy trên Linux và Windows | Bốn tầng test xanh trên Linux; `video-make` của dự án mẫu chạy xong trên máy Windows của owner ở cả chế độ CPU và `auto` | PRB-12 |

## 3. Acceptance criteria
- [ ] 1. Lệnh đo được chạy lại trên máy đám mây và trên máy owner (chế độ thuần CPU và `auto`); bảng trước và sau cho từng hàng ở mục 2 của epic nằm trong Notes của epic và trong trang số đo; mục tiêu nào không đạt được ghi rõ kèm lý do. (CR-4; C3, O2)
- [ ] 2. Một lượt rà soát độc lập cho toàn bộ thay đổi của epic (người đọc mới, chỉ có SPEC, SAD, quy tắc mã và mã), nhật ký có phát hiện xếp theo mức, mọi phát hiện chặn đã đóng (D-070). (CR-1; AC3)
- [ ] 3. SAD lên bản 0.4; `CONTRACTS.md` và tài liệu mười mô-đun khớp mã; bản soát xét có thêm bảng đóng: mỗi `PRB-n`, task đã nhận, kết quả. (CR-4; AC3)
- [ ] 4. Owner xem tờ ghép của `VP-001_en` dựng lại sau epic, đặt cạnh tờ ghép trước epic, và xác nhận hình không đổi. (CR-1; O2)
- [ ] 5. `video-make` của dự án mẫu chạy xong trên máy Windows của owner ở hai chế độ; kết quả ghi trong Notes. (CR-6)
- [ ] 6. Bảng công việc, bảng theo dõi, trang trạng thái và tệp bàn giao được cập nhật; epic chuyển sang Done; bốn tầng test và `check_docs.py` xanh. (CR-4)

## 4. Approach
Đo trước rồi mới viết kết luận; số nào là ước tính thì ghi là ước tính. Rà soát độc lập do một người đọc mới làm, không nhận lập luận của người viết (quy tắc mã mục 7); giới hạn của cách rà soát này được ghi trong nhật ký, và lần xem của owner ở tiêu chí 4 là phép kiểm của con người.

Chờ owner: chạy lệnh đo và `video-make` trên máy của mình (tiêu chí 1, 5); xem tờ ghép (tiêu chí 4).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/` (trang số đo, `SAD.md`, `CONTRACTS.md`, `modules/`, bản soát xét) | Số cuối, kiến trúc 0.4, bảng đóng |
| `Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/` | Notes, bảng theo dõi, trạng thái Done |
| `Tasks/README.md`, `Docs/README.md`, `.agents/HANDOVER.md` | Bảng công việc, chỉ mục, bàn giao |

## 6. Verification
Bảng trước và sau do lệnh đo in ra; nhật ký rà soát; lời xác nhận của owner được trích trong Notes; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Chưa làm.
