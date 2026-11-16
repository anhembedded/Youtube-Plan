# EPIC-015D — Tách hướng dẫn làm video: đưa đường dựng cũ ra ngoài, đưa luật riêng của ngách về ngách

**Status:** 🟢 Done
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện phình dung lượng ở buổi rà soát cùng ngày
**Risk:** 🟡 — Đụng chạm tái cấu trúc file hướng dẫn lớn nhất (26 KB)
**Size:** M — di chuyển tài liệu, tinh gọn tài liệu thực thi, cập nhật tham chiếu
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015B, EPIC-015C

## Resume
- Last verified result: Tách tài liệu dựng cũ sang `references/legacy-render.md`; chuyển quy tắc AMN-8 sang `Editorial-and-Trust.md`; `produce-video/SKILL.md` giảm từ 26.4 KB xuống 8.5 KB (dưới trần 10 KB); thêm máy kiểm tra `check_skill_sizes()` trong `check_docs.py` (trần 15 KB); các tiêu chí AC1-5 hoàn thành.
- Unchecked criteria: Không còn.
- Blocker: Không có.
- Next action: Hoàn thành, chuyển task sang completed.

---

## 1. Context and problem

### 1.1 Context
- `produce-video/SKILL.md` hiện có dung lượng xấp xỉ 26 KB (quá mức trần khuyến nghị ~10 KB cho một tài liệu hướng dẫn cốt lõi). Nhiều đoạn văn bản quá dài, có đoạn lên tới hàng trăm từ chỉ để giải thích các bước dựng cũ.
- File này đang gánh đồng thời 2 quy trình song song:
  1. Quy trình hiện đại dùng `vidkit` (`scenes.json`, `video-make`, Storyboard gate D-119).
  2. Quy trình cũ (`segments.py`, `render_lib.py`, `maps.py`, các ví dụ `examples/` nặng ~200 KB trong thư mục hướng dẫn). Trong thực tế, toàn bộ video đang hoạt động đều đã chuyển hoặc đang dựng bằng `vidkit`.
- Khối "Rules added 2026-11-15 (AMN-8)" (8 quy tắc chi tiết về nhạc BGM, văn phong CH-16/17, text size 44, v.v.) bị nhét thẳng vào tài liệu chung thay vì đặt ở `Channel/` của AMN-8.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | File tài liệu quá nặng làm tràn ngân sách ngữ cảnh và tăng chi phí token | Nhồi nhét cả mã cũ lẫn mã mới vào một file hướng dẫn | Ngân sách context, tốc độ phản hồi |
| PRB-2 | Quy chuẩn riêng của một ngách làm rối hướng dẫn dùng chung của dự án | Vá vội các quyết định của AMN-8 vào hướng dẫn dùng chung | Tính trừu tượng của tài liệu, ngách AMN-13 |
| PRB-3 | Mã lệnh và ví dụ cũ không còn dùng nhưng vẫn nằm trong `.agents/` | Chưa lưu trữ (archive) các script dựng cũ sau khi `vidkit` ổn định | Cấu trúc thư mục `.agents/` |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Dung lượng file `produce-video/SKILL.md` giảm mạnh | Dung lượng file ≤ 10 000 byte | PRB-1 |
| CR-2 | Không còn quy tắc riêng của AMN-8 nằm trực tiếp trong tài liệu chung | Các quy tắc chuyển về `Channel/` hoặc `references/` | PRB-2 |
| CR-3 | Tài liệu và script dựng cũ được lưu trữ gọn gàng | Đưa vào thư mục lưu trữ (e.g. `Archive/legacy-pipeline/` hoặc `references/legacy/`), không cản trở luồng chính | PRB-3 |

## 3. Acceptance criteria
- [x] 1. Tách các hướng dẫn về quy trình cũ (`segments.py`, `render_lib.py`, `build.py`) ra file tài liệu tham khảo riêng `references/legacy-render.md` (CR-1, CR-3).
- [x] 2. Di chuyển khối "Rules added 2026-11-15 (AMN-8)" vào đúng vị trí quy chuẩn kênh tại `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md`, trong tài liệu chỉ giữ liên kết trỏ tới quy chuẩn của ngách đang làm (CR-2).
- [x] 3. Rút gọn thân bài `produce-video/SKILL.md` tập trung vào sơ đồ luồng công việc chuẩn với `vidkit`, các cổng kiểm duyệt (Gate), và kiểm tra truy vết (CR-1).
- [x] 4. Bổ sung kiểm tra giới hạn dung lượng file hướng dẫn trong `check_docs.py` (cảnh báo khi file vượt quá 15 KB).
- [x] 5. Chạy `python3 .github/scripts/check_docs.py` đạt kết quả xanh.

## 4. Approach
- Không xóa bỏ kiến thức lịch sử: đóng gói các ví dụ `examples/` và hướng dẫn `render_lib` cũ vào `references/` để nếu cần tham khảo video 01-05 vẫn có thể xem lại.
- Tinh giản luồng làm việc thành các bước mạch lạc: Brief -> Facts -> Script -> Storyboard Preview -> Vidkit Build -> Review -> Hand-off.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/produce-video/SKILL.md` | Rút gọn, đưa luồng chính về `vidkit`, giảm size từ 26.4 KB xuống 8.5 KB (≤ 10 KB) |
| `.agents/skills/produce-video/references/legacy-render.md` | Chứa tài liệu hướng dẫn quy trình dựng cũ |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md` | Nhận các quy tắc riêng bổ sung ngày 2026-11-15 |
| `.github/scripts/check_docs.py` | Bổ sung hàm `check_skill_sizes()` kiểm tra trần 15 KB |

## 6. Verification
- Dung lượng file `produce-video/SKILL.md` đo được: 8,548 bytes (đạt tiêu chí ≤ 10,000 bytes).
- Máy kiểm tra `check_skill_sizes()` chạy qua xanh toàn bộ 15 file kỹ năng.
- `check_docs.py` và `status_page.py` chạy qua xanh.

## Notes (written when done)
Hoàn thành tách các hướng dẫn dựng cũ sang `references/legacy-render.md`, đưa các quy tắc riêng của ngách về `Editorial-and-Trust.md`, rút gọn `produce-video/SKILL.md` xuống 8.5 KB và thiết lập chốt chặn 15 KB trong máy kiểm tra.
