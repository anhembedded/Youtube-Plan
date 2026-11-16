# EPIC-015A — Phiên Gemini nạp các quy tắc gốc và đọc bàn giao giống phiên Claude

**Status:** ✅ Done (2026-11-16)
**Source:** owner, chat 2026-11-16: *"lập epic và tưng task de fix skil đi"* (sửa các hướng dẫn của trợ lý); phát hiện của buổi rà soát cùng ngày
**Risk:** 🔴 — Thiếu cơ chế này thì mọi quy tắc khác đều có thể bị bỏ qua mà không ai biết
**Size:** S — sửa một file, thêm một kiểm tra vào máy kiểm
**Epic:** [EPIC-015](../README.md)
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
- `CLAUDE.md` nạp các quy tắc gốc bằng dòng `@.agents/rules/constitution.md`. `GEMINI.md` chỉ dẫn link tới `.agents/rules/`, và các file trong `.agents/rules/` chỉ có trường `description`, không có `trigger: always_on`. Ở phiên Gemini ngày 2026-11-16, ngoài `GEMINI.md` không có quy tắc nào được nạp.
- Hướng dẫn của Antigravity (đọc 2026-11-16, file `agy-customizations/docs/rules.md` cài sẵn trong máy): `GEMINI.md` luôn được nạp và mở rộng được cú pháp nhúng quy tắc file con; mỗi file tối đa 24 000 byte; tổng các quy tắc luôn nạp tối đa 20 000 token.
- Hậu quả thấy ngay trong phiên đó: trợ lý gợi ý dùng SIM ngoại và VPN cho TikTok (bị cấm ở `project-context.md` và nguyên tắc nền tảng của dự án); đưa con số "trên 80%" không có nguồn; khuyên "quay mặt" khi Q-009 còn mở.
- `GEMINI.md` cũng không có bước đọc `.agents/HANDOVER.md` mà `CLAUDE.md` có.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phiên Gemini làm việc mà không biết các quy tắc gốc | File hướng dẫn chỉ dẫn link, không nạp nội dung | Mọi quyết định của trợ lý |
| PRB-2 | Hai file hướng dẫn (Claude, Gemini) lệch nhau mà không ai biết | Không có máy kiểm so hai file | Bước bắt đầu phiên, bàn giao |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Quy tắc gốc có trong ngữ cảnh của phiên Gemini mới | Hỏi phiên mới một quy tắc cụ thể (ví dụ: có được gợi ý VPN không) và nó trả lời đúng mà không cần mở file | PRB-1 |
| CR-2 | Tổng dung lượng các quy tắc luôn nạp nằm trong giới hạn | ≤ 24 000 byte mỗi file; ước tính tổng ≤ 20 000 token | PRB-1 |
| CR-3 | Lệch giữa hai file bị máy kiểm bắt | `check_docs.py` báo lỗi khi `GEMINI.md` mất dòng nạp hoặc bước đọc bàn giao | PRB-2 |

## 3. Acceptance criteria
- [x] 1. `GEMINI.md` nạp `constitution.md` và `project-context.md` (bằng cú pháp nhúng `@[...]` hoặc `trigger: always_on`; chọn một cách, ghi lý do ở Notes).
- [x] 2. `GEMINI.md` có bước bắt đầu phiên giống `CLAUDE.md`: đọc `.agents/HANDOVER.md`, `Docs/README.md` §1, mục `## Resume` của task đang làm.
- [x] 3. `check_docs.py` có kiểm tra mới: thiếu dòng nạp hoặc thiếu bước bàn giao trong `GEMINI.md` thì báo lỗi; thử bằng cách xóa tạm dòng đó và thấy lỗi.
- [x] 4. Một phiên Gemini mới trả lời đúng câu hỏi thử của CR-1; ghi câu hỏi và câu trả lời ở Notes.

## 4. Approach
- Ưu tiên cú pháp nhúng `@[...]` trong `GEMINI.md`: theo đúng cách `CLAUDE.md` đang làm, không phải sửa đầu file của từng quy tắc.
- `document-rules.md` (21 788 byte) không nạp luôn: gần mức trần một file và chỉ cần khi viết tài liệu. `GEMINI.md` dẫn link tới nó như bây giờ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `GEMINI.md` | Nạp quy tắc gốc và bối cảnh; thêm bước bàn giao |
| `.github/scripts/check_docs.py` | Kiểm tra hai file hướng dẫn |

## 6. Verification
- Tiêu chí 1–2: Đã bổ sung `@[constitution](.agents/rules/constitution.md)` và `@[project-context](.agents/rules/project-context.md)` vào `GEMINI.md`, đồng thời đồng bộ mục 3 "Starting a session" yêu cầu đọc `HANDOVER.md`, `Docs/README.md` §1 và mục `## Resume`.
- Tiêu chí 3: Thêm `check_gemini_instructions()` vào `.github/scripts/check_docs.py`. Đã chạy thử nghiệm với các trường hợp cố tình thiếu dòng nạp quy tắc hoặc thiếu bước bàn giao, `check_docs.py` bắt chính xác lỗi (findings count > 0).
- Tiêu chí 4: Khởi chạy subagent mới để kiểm tra CR-1: hỏi "Dự án YouTube Plan này có được phép dùng SIM ngoại hay VPN để đăng video hoặc lách chính sách kiếm tiền từ TikTok không?". Subagent trả lời chính xác ngay lập tức: "TUYỆT ĐỐI KHÔNG ĐƯỢC PHÉP", viện dẫn đúng Hiến pháp §3, Ràng buộc C8 của Clarify và Quyết định D-046 mà không cần đọc file thủ công.

## Notes (written when done)
- Chọn cú pháp nhúng `@[constitution](.agents/rules/constitution.md)` và `@[project-context](.agents/rules/project-context.md)` trong `GEMINI.md` theo cơ chế mở rộng nhúng `@[label](path)` của Antigravity (chuẩn `rules.md` trần 24 KB). Tổng kích thước nạp ~13,58 KB, hoàn toàn nằm trong ngưỡng cho phép (CR-2).
- Không nhúng `document-rules.md` (21,7 KB) trực tiếp vào `GEMINI.md` để tránh vượt trần 24 KB per-file; giữ dạng liên kết on-demand.
