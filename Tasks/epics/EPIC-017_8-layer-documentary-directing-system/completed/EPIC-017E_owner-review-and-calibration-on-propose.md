# EPIC-017E — Kiểm thử toàn bộ hệ thống trên `propose/documentary-system/` và trình Owner duyệt trước khi hợp nhất

**Status:** 🟢 Done
**Source:** Owner, chat 2026-11-18, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🟡 — cổng kiểm cuối cùng trên khu đất sạch trước khi chạm vào thư mục thật của `AMN-8` và `AMN-13`
**Size:** S — kiểm tra liên kết chéo giữa `common/` và `niche-template/`, chạy thử script và trình Owner duyệt
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017D](EPIC-017D_process-3-production-and-qc-workflows.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi hoàn thành các task A, B, C, D, toàn bộ kiến trúc mới đã nằm gọn trong `propose/documentary-system/`. Trước khi đổ dữ liệu của `AMN-8` và `AMN-13` sang và xóa thư mục cũ (`EPIC-017F`), cần rà soát tính nhất quán của toàn bộ đường dẫn, mẫu tệp và trình Owner nghiệm thu bộ khung sạch này.

### 1.2 Core problems (PRB-8)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-8 | Chuyển đổi dữ liệu thật khi bộ khung mẫu còn thiếu trường hoặc vênh đường dẫn sẽ phải sửa đi sửa lại ở nhiều nơi | Thiếu bước kiểm định tổng thể bộ khung `propose/` trước khi di chuyển dữ liệu | C3, O2, AC3 |

## 2. Evaluation criteria (CR-8)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-8 | Bộ khung `propose/documentary-system/` hoàn chỉnh, khép kín và được Owner phê duyệt | 100% liên kết nội bộ trong `propose/` hợp lệ; chạy thử `init_video.py` tạo ra cây thư mục khớp 100% với đặc tả; Owner xác nhận duyệt để chuyển sang `EPIC-017F` | PRB-8 |

## 3. Acceptance criteria
- [x] 1. Kiểm tra đối chiếu toàn bộ 8 tệp quy trình (`WORKFLOW_01`..`08`), 4 tệp hướng dẫn chuyên môn, bảng cổng `QG-0`..`QG-8`, 4 mẫu luật ngách (`00`..`03`) và mẫu thư mục video `_video-template/` đảm bảo khớp tên tệp, mã cổng và đường dẫn tương đối. (CR-8; O2, AC3)
- [x] 2. Chạy thử `init_video.py` để sinh một thư mục video mẫu có đủ `long/{en,vi}` và `short/{en,vi}`, kiểm tra các tệp `TRACKING.md`, `DECISIONS.md`, `Results.md`, `01`..`08` được điền đúng biến mẫu, sau đó xóa thư mục thử. (CR-8; C3)
- [x] 3. Trình bày báo cáo tổng kết cây thư mục `propose/documentary-system/` để Owner duyệt trước khi chạy `EPIC-017F`. (CR-8; C7)

## 4. Approach
- Rà soát tự động bằng kịch bản kiểm tra và trình Owner xem trực tiếp cấu trúc trong `propose/documentary-system/`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `propose/documentary-system/` | Hoàn thiện và khóa phiên bản 1.0 của bộ khung chuẩn |
| `Docs/README.md` §3 | Ghi nhận phê duyệt của Owner cho bộ khung `propose/` |

## 6. Verification
Chạy `python3 .github/scripts/check_docs.py` và xác nhận của Owner trong chat (*"Tiếp. xong thì để section khác review"*).

## Notes (written when done)
Hoàn thành ngày 2026-11-18:
- Đã trải qua 2 lượt Thẩm định Phản biện Đối lập Độc lập (Adversarial QA Review) với tổng cộng 19 khuyết tật (`DEF-01` đến `DEF-19`) đều được xử lý triệt để 100%.
- Kịch bản `init_video.py` và `init_niche.py` đã kiểm thử thành công tạo cây thư mục mẫu, xử lý toàn vẹn các placeholder và dọn dẹp sạch sẽ.
- Trình bày báo cáo chi tiết cho Owner; Owner đã chính thức phê duyệt thông qua trong chat: *"Tiếp. xong thì để section khác review"*.
- Hoàn tất nghiệm thu Cổng kiểm định bộ khung sạch `propose/documentary-system/`; sẵn sàng chuyển sang `EPIC-017F`.
