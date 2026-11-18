# EPIC-017F — Đổ dữ liệu hai ngách sống (`AMN-8`, `AMN-13`) sang cấu trúc mới, cập nhật bộ hướng dẫn của trợ lý và xóa thư mục quy trình/ngách cũ

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-18: *"không merge trước, merge với rule cũ là bước sau cùng... sao khi làm xong thì xoá dir của ngách cu để merge qua dir của ngach mới"*, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🔴 — di chuyển tệp và xóa cấu trúc cũ của hai ngách đang chạy; phải cập nhật toàn bộ đường dẫn để không đứt link
**Size:** L — chuyển đổi `AMN-8` và `AMN-13`, sắp xếp lại thư mục video mới nhất theo cây chuẩn, nối bộ hướng dẫn của trợ lý và dọn dẹp
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017E](EPIC-017E_owner-review-and-calibration-on-propose.md)

---

## 1. Context and problem

### 1.1 Context
Khi bộ khung sạch trong `propose/documentary-system/` đã được Owner nghiệm thu ở `EPIC-017E`, bước cuối cùng là áp dụng chính thức cho hai ngách đang sống (`AMN-8` và `AMN-13`), chuyển các quy tắc tinh túy của từng ngách vào bộ 4 tệp `rules/00..03`, sắp xếp lại thư mục video đang làm theo cây chuẩn (`long/{en,vi}`, `short/{en,vi}`, `TRACKING.md`, `DECISIONS.md`), cập nhật bộ hướng dẫn của trợ lý trỏ vào quy trình mới và xóa bỏ cấu trúc thư mục cũ.

### 1.2 Core problems (PRB-9)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-9 | Nếu giữ song song cả cấu trúc thư mục cũ lẫn cấu trúc mới sau khi chuyển đổi, trợ lý sẽ đọc nhầm quy tắc cũ | Không xóa dứt điểm cấu trúc cũ và không cập nhật đồng bộ bộ hướng dẫn cùng các liên kết trong chỉ mục dự án | O2, AC3, R-18 |

## 2. Evaluation criteria (CR-9)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-9 | Chuyển đổi hoàn toàn sang cấu trúc mới, một nguồn sự thật duy nhất | 100% quy tắc của `AMN-8` và `AMN-13` nằm trong `rules/00..03` của cấu trúc mới; thư mục video đang chạy khớp cây chuẩn (`long`/`short`, `en`/`vi`); thư mục quy trình cũ được xóa; `check_docs.py` xanh 100% | PRB-9 |

## 3. Acceptance criteria
- [ ] 1. Tạo cấu trúc ngách mới cho **`AMN-8` (Objects of Asia)** và **`AMN-13` (Where They Stood)** từ `niche-template/`, điền đầy đủ 4 tệp luật Tầng 0 (`00_PROJECT_CONSTITUTION.md`, `01_EDITORIAL_RULES.md`, `02_EVIDENCE_RULES.md`, `03_STYLE_GUIDE.md`) từ các quyết định đã duyệt của từng ngách. (CR-9; O2, AC3)
- [ ] 2. Chuyển đổi các thư mục video đang sống của `AMN-8` (như `southern-tour-scrolls-2026`) và `AMN-13` (`gulf-of-tonkin-1964`) sang cây thư mục chuẩn (`TRACKING.md`, `DECISIONS.md`, `01`, `02`, `assets/`, `long/{en,vi}`, `short/{en,vi}`), cập nhật đường dẫn trong `project.json` và `scenes.json` để `vidkit` vẫn dựng bình thường. (CR-9; O2, AC3)
- [ ] 3. Đưa khối `common/` và `scripts/init_video.py` vào vị trí chính thức của dự án, cập nhật các tệp hướng dẫn trong `.agents/` trỏ trực tiếp vào hệ thống 3 quy trình × 8 tầng mới. (CR-9; O2, AC3)
- [ ] 4. Xóa các thư mục quy trình/ngách cũ đã được thay thế và xóa thư mục tạm `propose/`, cập nhật toàn bộ liên kết trong `Docs/README.md`, `Docs/Niches/README.md` và `Tasks/`. (CR-9; O2)
- [ ] 5. Chạy `python3 .github/scripts/status_page.py`, `python3 .github/scripts/check_docs.py` và `python3 -m vidkit video-check` trên các dự án vừa chuyển để xác nhận 0 lỗi. (CR-9; O2, AC3)

## 4. Approach
- Dùng `git mv` khi di chuyển các tệp lịch sử/tư liệu để giữ nguyên lịch sử Git; cập nhật đường dẫn tương đối và kiểm tra tự động bằng `check_docs.py`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Cấu trúc chính thức của `AMN-8`, `AMN-13` và bộ hướng dẫn trong `.agents/` | Hoạt động hoàn toàn trên kiến trúc 3 quy trình × 8 tầng mới |
| `Docs/README.md`, `Docs/Niches/README.md`, `Tasks/README.md` | Đồng bộ toàn bộ liên kết chỉ mục |

## 6. Verification
`python3 .github/scripts/status_page.py`, `python3 .github/scripts/check_docs.py`, và `python3 -m vidkit video-check` xanh hoàn toàn.

## Notes (written when done)
Chưa làm.
