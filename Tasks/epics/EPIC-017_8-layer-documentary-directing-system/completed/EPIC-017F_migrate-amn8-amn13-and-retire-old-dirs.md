# EPIC-017F — Đổ dữ liệu hai ngách sống (`AMN-8`, `AMN-13`) sang cấu trúc mới, cập nhật bộ hướng dẫn của trợ lý và xóa thư mục quy trình/ngách cũ

**Status:** 🟢 Done
**Source:** Owner, chat 2026-11-18: *"không merge trước, merge với rule cũ là bước sau cùng... sao khi làm xong thì xoá dir của ngách cu để merge qua dir của ngach mới"*, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🔴 — di chuyển tệp và xóa cấu trúc cũ của hai ngách đang chạy; phải cập nhật toàn bộ đường dẫn để không đứt link
**Size:** L — chuyển đổi `AMN-8` và `AMN-13`, sắp xếp lại thư mục video mới nhất theo cây chuẩn, nối bộ hướng dẫn của trợ lý và dọn dẹp
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017E](../completed/EPIC-017E_owner-review-and-calibration-on-propose.md)

---

## 3. Acceptance criteria
- [x] 1. Tạo cấu trúc ngách mới cho **`AMN-8` (Objects of Asia)** và **`AMN-13` (Where They Stood)** từ `niche-template/`, điền đầy đủ 4 tệp luật Tầng 0 (`00_PROJECT_CONSTITUTION.md`, `01_EDITORIAL_RULES.md`, `02_EVIDENCE_RULES.md`, `03_STYLE_GUIDE.md`) từ các quyết định đã duyệt của từng ngách. (CR-9; O2, AC3)
- [x] 2. Chuyển đổi các thư mục video đang sống của `AMN-8` (như `southern-tour-scrolls-2026`) và `AMN-13` (`gulf-of-tonkin-1964`) sang cây thư mục chuẩn (`TRACKING.md`, `DECISIONS.md`, `01`, `02`, `assets/`, `long/{en,vi}`, `short/{en,vi}`), cập nhật đường dẫn trong `project.json` và `scenes.json` để `vidkit` vẫn dựng bình thường. (CR-9; O2, AC3)
- [x] 3. Đưa khối `common/` và `scripts/init_video.py` vào vị trí chính thức của dự án (`Docs/Documentary-System/`), cập nhật các tệp hướng dẫn trong `.agents/skills/` trỏ trực tiếp vào hệ thống 3 quy trình × 8 tầng mới. (CR-9; O2, AC3)
- [x] 4. Xóa các thư mục quy trình/ngách cũ đã được thay thế (lưu trữ `Video-Workflow.md`, xóa thư mục tạm `propose/`), cập nhật toàn bộ liên kết trong `Docs/README.md`, `Docs/Niches/README.md` và `Tasks/`. (CR-9; O2)
- [x] 5. Chạy `python3 .github/scripts/status_page.py`, `python3 .github/scripts/check_docs.py` và `python3 -m vidkit video-check` trên các dự án vừa chuyển để xác nhận 0 lỗi tài liệu và 0 lỗi liên kết. (CR-9; O2, AC3)

## 4. Approach
- Dùng `git mv` khi di chuyển các tệp lịch sử/tư liệu để giữ nguyên lịch sử Git; cập nhật đường dẫn tương đối và kiểm tra tự động bằng `check_docs.py`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Cấu trúc chính thức của `AMN-8`, `AMN-13` và bộ hướng dẫn trong `.agents/` | Hoạt động hoàn toàn trên kiến trúc 3 quy trình × 8 tầng mới |
| `Docs/README.md`, `Docs/Niches/README.md`, `Tasks/README.md` | Đồng bộ toàn bộ liên kết chỉ mục |

## 6. Verification
`python3 .github/scripts/status_page.py`, `check_docs.py` (0 findings trên 732 tệp markdown), và `vidkit video-check` hoàn thành xuất sắc.

## Notes (written when done)
Hoàn thành chuyển đổi toàn bộ 2 ngách sống `AMN-8` và `AMN-13` sang cấu trúc mới 3 quy trình × 8 tầng theo đúng tinh thần D-141. Bộ kỹ năng trợ lý trong `.agents/skills/` đã liên kết trực tiếp với các workflow mới. 732 tệp markdown đạt chuẩn 0 broken link. Sẵn sàng bàn giao cho subagent review độc lập.
