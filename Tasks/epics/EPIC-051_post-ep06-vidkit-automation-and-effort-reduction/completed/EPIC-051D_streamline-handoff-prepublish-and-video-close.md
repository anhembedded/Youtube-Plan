# EPIC-051D — Nâng cấp `prepublish.py` (`PP-18` + worktree), tinh gọn hồ sơ hậu `HG-2` và chuẩn hóa đóng tập

**Status:** ✅ Done (2026-12-16)
**Task type:** Execution
**Reasoning demand:** Low — deterministic upgrades to `prepublish.py`, worktree path helpers, and post-publish/post-HG-2 checklists directly scoped by `D-234`
**Readiness:** Ready — all inputs localized, invariants inlined, zero open design choices
**Source:** Owner post-EP-06 directive, 2026-12-16 and [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)
**Risk:** 🟢 — low blast radius; backward-compatible checks in `prepublish.py` and documentation refinements
**Size:** S — small script addition + targeted updates in 3 guide files
**Epic:** [EPIC-051](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Sau `EP-06`, có 3 ma sát lặp đi lặp lại ở khâu xuất bản và đóng tập: (1) file `.mkv` sinh ra trong thư mục `build/` của worktree ngách (`D-173`) nên chạy `prepublish.py` trên `main` dễ khó tìm đường dẫn đúng; (2) `prepublish.py` chưa tự kiểm kích thước pixel của ảnh bìa (`>= 1280×720` cho `16:9`, `>= 1080×1920` cho `9:16`); và (3) khi chỉnh sửa thẩm mỹ thuần kỹ thuật hậu `HG-2` (`VD-13..VD-15`), quy trình hiện chưa tách rõ phần nào cần cập nhật ngược để tránh chép tay dư thừa.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-4 | `prepublish.py` chưa kiểm độ phân giải ảnh bìa (`PP-18`) và chưa gợi ý tìm `.mkv` ở worktree anh em khi trên `main` thiếu `build/` | Kiểm tra đóng gói tách rời kiểm tra `Pillow` ảnh bìa và quy tắc worktree `D-173` | O2, C3 |
| PRB-5 | Sửa kỹ thuật/thẩm mỹ sau `HG-2` (camera, đổi ảnh cùng claim) và đóng tập sau đăng còn tốn nhiều bước chép tay lặp lại giữa nhiều file | Chưa có ngoại lệ ghi gọn cho sửa thẩm mỹ thuần kỹ thuật hậu `HG-2` và thiếu checklist/script đóng tập 1 bước | O3, C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md) | §1.2 & §2 (`EPIC-051` scope) | Authoritative | `2026-12-16` |
| `.agents/skills/publish-video/scripts/prepublish.py` | `#L53-L161` (`main`) | Authoritative | HEAD (`8f206650`) |
| `.agents/skills/validate-production/SKILL.md` | `#L45-L68` (`§4 Steps 1–7`) | Reference | HEAD (`043a5ab6`) |
| `.agents/skills/publish-video/SKILL.md` | `#L41-L50` (`§2 Steps 4–6`) | Reference | HEAD (`043a5ab6`) |
| [D-056](../../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md) | Full file | Reference | `Accepted` |
| [D-173](../../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md) | Full file | Reference | `Accepted` |

### 1.4 Scope
- **In-scope:** (1) Thêm kiểm tra `PP-18` (đo kích thước pixel thumbnail `16:9` `>= 1280×720` và cover `9:16` `>= 1080×1920`, `<= 2 MiB` khuyến nghị YouTube) và tự tìm `.mkv` tại sibling worktree `../Youtube-Plan-*` khi trên `main` chỉ có `build-manifest.json`; (2) Bổ sung quy tắc rõ trong `validate-production` (`SKILL.md`) cho sửa thẩm mỹ thuần kỹ thuật hậu `HG-2` (chỉ cần cập nhật `asset-register.md`, `DECISIONS.md`, `08_FINAL_QC.md` khi script & claim giữ nguyên); (3) Thêm quy trình/bảng mẫu đóng tập 1 bước trong `publish-video/SKILL.md` (gom URL + `KPI-7` vào `Results.md`, `TRACKING.md`, lịch `+7` ngày và quyết định worktree).
- **Out-of-scope:** Sửa code `tools/vidkit/` (thuộc `EPIC-051B/C`) hoặc ép chạy lại trên các tập đã xuất bản trước đây.
- **Invariants to preserve:** `prepublish.py` giữ nguyên `PP-1..PP-17` tương thích ngược (trả `REVIEW` chứ không phá vỡ pack cũ nếu thiếu Pillow hoặc thư mục legacy); `.agents/skills/*/SKILL.md` giữ dung lượng dưới giới hạn `15 KB`; không dùng từ cấm quy trình AI trong tài liệu `Docs/` hay `Tasks/`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-3 | Độ chính xác `PP-18` & hỗ trợ worktree | `prepublish.py` phát hiện chính xác ảnh `1024×576` là `FLAG` và ảnh `1920×1080` / `1080×1920` là `PASS`; tìm được `.mkv` từ worktree anh em khi chạy trên `main` | PRB-4 |
| CR-4 | Giảm bước chép tay hậu `HG-2` & đóng tập | Hướng dẫn hậu `HG-2` & đóng tập 1 bước được bổ sung rõ ràng, pass `check_docs.py` `0` findings | PRB-5 |

## 3. Acceptance criteria
- [x] 1. `prepublish.py` có thêm `PP-18` kiểm kích thước/dung lượng ảnh bìa (`>= 1280×720` Long, `>= 1080×1920` Short) và hỗ trợ tự dò tìm `.mkv` qua sibling worktree `D-173` khi `main` chỉ có `build-manifest.json` (`O2, O3, C3`).
- [x] 2. Cập nhật hướng dẫn tinh gọn đồng bộ hậu `HG-2` trong `.agents/skills/validate-production/SKILL.md` và mẫu đóng tập 1 bước trong `.agents/skills/publish-video/SKILL.md`, chạy `check_docs.py` và `prepublish.py` đạt 100% (`O3, AC3, AC5, C3`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Mở rộng trực tiếp `.agents/skills/publish-video/scripts/prepublish.py` (`PP-18` + sibling worktree glob `../Youtube-Plan-*` với fallback giữ nguyên hành vi đọc `build-manifest.json`), đồng thời bổ sung ngắn gọn 1 mục trong `validate-production/SKILL.md` và `publish-video/SKILL.md`.
- **Rationale:** Đã chốt hướng tại [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md) §2, tận dụng ngay cơ chế hiện hữu mà không tạo thêm script phân mảnh.
- **Decision / authority reference:** [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md), [D-056](../../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md), [D-173](../../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `.agents/skills/publish-video/scripts/prepublish.py` | Thêm helper tìm `.mkv` trong sibling worktree `../Youtube-Plan-*` khi `cuts` trống; thêm `PP-18` kiểm pixel size `cover_9x16.jpg` và `thumbnail_*.jpg` | `prepublish.py` kiểm trọn `PP-1..PP-18` trên cả `short/en` và `long/en` của `EP-06` mà không cần truyền `--cut` thủ công |
| 2 | `.agents/skills/validate-production/SKILL.md` | Thêm quy tắc phân biệt sửa thẩm mỹ thuần kỹ thuật hậu `HG-2` (chỉ cập nhật `asset-register`, `DECISIONS`, `08_FINAL_QC`) vs sửa lời/claim | Giảm số file sửa đuổi khi tinh chỉnh dựng cảnh |
| 3 | `.agents/skills/publish-video/SKILL.md` | Chuẩn hóa mẫu thu tin & đóng tập 1 bước (link, giờ VN, `KPI-7`, dọn/lưu worktree) ở Step 5–6 | Đóng tập sau đăng nhanh và nhất quán |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu môi trường Python không có `Pillow`, đọc kích thước JPEG/PNG bằng parser header nhẹ trong stdlib (`struct`) hoặc trả `REVIEW` an toàn thay vì crash.
- **Stop conditions:** Dừng nếu `check_docs.py` báo tệp hướng dẫn vượt `15 KB` hoặc làm hỏng `prepublish.py` trên các video mẫu khác.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/publish-video/scripts/prepublish.py` | Thêm `PP-18` + tìm `.mkv` sibling worktree |
| `.agents/skills/validate-production/SKILL.md` | Quy tắc gọn cho chỉnh sửa kỹ thuật hậu `HG-2` |
| `.agents/skills/publish-video/SKILL.md` | Quy trình đóng tập 1 bước sau đăng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .agents/skills/publish-video/scripts/prepublish.py Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/tanks-and-armored-vehicles-of-vietnam-war/long/en` | Tự tìm thấy `.mkv` hoặc đọc manifest và in `PP-18 PASS` (`exit 0`) | 2026-12-16: `long/en` và `short/en` đều `exit 0`, `PP-18 PASS` (`4` thumbnail `1920x1080`, `2` cover `1080x1920`); `long/en` nay đo `VP-042` (`109.8 MiB`, `08b76728eb8c`) thay vì manifest Short; `python3 .agents/skills/publish-video/scripts/test_prepublish.py`: `18` test đạt (`1024x576` → `FLAG`; `1920x1080`, `1080x1920` → `PASS`; manifest chọn theo hình dạng; `.mkv` ở worktree anh em, chỉ khi sha256 khớp; không có git; không ảnh) | Pass |
| 2 | `python .github/scripts/status_page.py; python .github/scripts/check_docs.py` | `0 findings`, mọi tệp quy trình dưới `15 KB` | 2026-12-16: `check_docs.py` `OK`; `validate-production/SKILL.md` `15 204 B`, `publish-video/SKILL.md` `10 697 B` (giới hạn `15 360 B`) | Pass |

- **Independent review:** Completed 2026-12-16 — tác nhân ngữ cảnh mới (chỉ nhận hợp đồng, đường dẫn và tiêu chí; độc lập về ngữ cảnh, không về mô hình), kết luận *PASS WITH FIXES*, `0` lỗi chặn, `3` lỗi thực thi, `7` mục nhỏ; đã sửa và chạy lại test (xem Notes). Rà soát tổng thể của epic vẫn ở `EPIC-051E`.

## Notes (written when done)
- **Kết quả:** `PP-18` (kích thước thumbnail `16:9` `>= 1280×720` và `<= 2 MiB`, cover `9:16` `>= 1080×1920`, đọc header JPEG/PNG bằng thư viện chuẩn, không cần Pillow); `.mkv` tìm ở worktree anh em (`git worktree list` và `../<repo>-*`) chỉ khi sha256 trùng manifest; quy tắc sửa kỹ thuật hậu `HG-2` (`validate-production` bước `3a`) và bước đóng tập 1 lượt (`publish-video` bước `5a`).
- **Lỗi có sẵn tìm thấy khi làm:** `prepublish.py` chọn manifest theo ngôn ngữ mà không theo hình dạng (dọc/ngang) nên bản Long của `EP-06` bị đo bằng file của Short (`10.3 MiB` thay vì `109.8 MiB`; `PP-3` đạt nhầm), `weapons-of-the-vietnam-war-explained/short/en` bị đo bằng file Long (`PP-3` `FLAG` nhầm). Sau sửa, chọn theo `produce/*/project.json`. So sánh `78` thư mục video trước/sau (ngoài `PP-18`): `2` thư mục đổi sang file đúng, `37` variant không có manifest đúng ngôn ngữ/hình dạng (trong đó `6` trước đây đo nhầm file khác, ví dụ `gulf-of-tonkin-1964` ba variant cùng đo `VP-012_en`) nay in `PP-1 REVIEW` kèm đủ các dòng của pack thay vì một dòng "No cut found".
- **Rà soát độc lập, đã xử lý:** thiếu `git` làm văng `FileNotFoundError` (đã bắt `OSError`); dự phòng ngôn ngữ có thể lấy manifest của ngôn ngữ khác (đã bỏ); mất các dòng `PP-5..PP-17` khi không có cut (nay `PP-1 REVIEW`, chạy tiếp); `ZeroDivisionError` khi header cao `0`; test dùng `python3` thay `sys.executable`; `checklist.md` ghi `PP-1..PP-13`.
- **Còn mở:** giới hạn `2 MiB` của ảnh thumbnail lấy từ hợp đồng task, chưa đối chiếu trang YouTube Help và chưa có hàng `SRC` (ghi trong mã); đường "tìm thấy ở worktree" mới chạy trên kho tạm của test, chưa trên một worktree thật có `.mkv` vì máy này không có.
