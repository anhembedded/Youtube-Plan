# EPIC-015C — Sửa các lỗi nhỏ và lệch lạc kỹ thuật trong các tài liệu hướng dẫn

**Status:** 🟢 Done
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện lỗi nhỏ ở buổi rà soát cùng ngày
**Risk:** 🟡 — Lỗi nhỏ không làm hỏng video ngay nhưng gây nhầm lẫn khi thực thi và kiểm tra
**Size:** S — sửa câu chữ và tham chiếu trong 4 tài liệu hướng dẫn
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015A

## Resume
- Last verified result: AC1-5 hoàn thành 100%, check_docs.py và status_page.py xanh.
- Unchecked criteria: Không còn.
- Blocker: Không có.
- Next action: Hoàn thành, chuyển task sang completed.

---

## 1. Context and problem

### 1.1 Context
- **Đánh số bước trong `use-vidkit`:** Các bước workflow hiện bị đánh số lộn xộn: 1, 0, 0, 2 (dòng 35–38 của `.agents/skills/use-vidkit/SKILL.md`).
- **Mâu thuẫn mô tả trong `documentary-script-review`:** Phần frontmatter `description` ghi *"Audit and improve short documentary scripts..."*, nhưng trong thân bài mục 5 ghi *"do not rewrite"*. Điều này gây nhầm lẫn về việc reviewer có được phép sửa văn bản hay không.
- **API đồ họa cũ trong `documentary-script-review`:** Mục 5 vẫn kiểm theo cú pháp `render_lib` cũ (`R.move()`, `R.crossfade()`, `segments.py`) trong khi các video mới đã chuyển sang `vidkit` (khai báo lớp trong `scenes.json`).
- **Nền tảng đăng tiếng Anh:** `produce-video` bước 9a và `Video-Workflow.md` bước 9 vẫn nhắc tới TikTok cho bản tiếng Anh, trong khi [D-046](../../../../Docs/Decisions/D-046_drop-tiktok-from-validation.md) đã chính thức bỏ TikTok khỏi kiểm chứng bản tiếng Anh.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Đánh số bước không tuần tự gây khó theo dõi cho trợ lý | Lỗi đánh máy khi bổ sung lệnh `video-next` | `use-vidkit` |
| PRB-2 | Mô tả mâu thuẫn về quyền sửa kịch bản của reviewer | Trộn lẫn giữa vai trò biên tập (Producer) và kiểm độc lập (QA) | `documentary-script-review` |
| PRB-3 | Quy chuẩn review kiểm tra theo code cũ không còn dùng | Chưa cập nhật tiêu chí review theo cơ chế `scenes.json` của `vidkit` | `documentary-script-review` |
| PRB-4 | Hướng dẫn xuất bản nhắc nền tảng đã bị loại | Chưa đồng bộ quyết định D-046 vào bước 9a | `produce-video`, Publish-Pack |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Thứ tự các bước trong `use-vidkit` logic, tuần tự | Kiểm tra trực quan từ bước 0/1 đến kết thúc | PRB-1 |
| CR-2 | Phạm vi quyền hạn của `documentary-script-review` nhất quán | Thống nhất mô tả: Reviewer chỉ đánh giá và chỉ ra lỗi, không tự ý viết lại kịch bản | PRB-2 |
| CR-3 | Tiêu chí review khớp với kiến trúc `vidkit` | Tiêu chí kiểm chuyển động/hình ảnh dùng thuật ngữ `scenes.json`/effects của `vidkit` | PRB-3 |
| CR-4 | Danh sách nền tảng khớp D-046 và D-048 | Bản tiếng Anh: YouTube Shorts + FB Reels; Bản tiếng Việt: TikTok | PRB-4 |

## 3. Acceptance criteria
- [x] 1. Sửa lại số thứ tự các bước trong `.agents/skills/use-vidkit/SKILL.md` tuần tự từ 1 đến 8 (CR-1).
- [x] 2. Điều chỉnh `description` của `.agents/skills/documentary-script-review/SKILL.md` thành *"Audit and diagnose..."* để thống nhất với nguyên tắc không tự viết lại (CR-2).
- [x] 3. Cập nhật mục 5 (Visuals) của `documentary-script-review/SKILL.md` để dùng thuật ngữ `scenes.json` và FX của `vidkit`, đánh dấu phần `render_lib` là chỉ áp dụng cho video cũ chưa port (CR-3).
- [x] 4. Sửa bước 9a trong `produce-video/SKILL.md` và bước 9 trong `Video-Workflow.md`: gỡ TikTok khỏi bản tiếng Anh theo đúng D-046 (CR-4).
- [x] 5. Chạy `python3 .github/scripts/check_docs.py` đạt kết quả xanh.

## 4. Approach
- Sửa trực tiếp tại các tài liệu hướng dẫn liên quan. Không làm thay đổi logic cốt lõi mà chỉ làm sạch các điểm bất nhất về văn bản.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/use-vidkit/SKILL.md` | Đánh số lại các bước tuần tự 1–8 |
| `.agents/skills/documentary-script-review/SKILL.md` | Khớp mô tả không viết lại, cập nhật thuật ngữ `vidkit` |
| `.agents/skills/produce-video/SKILL.md` | Đồng bộ D-046 ở bước 9a (gỡ TikTok bản tiếng Anh) |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` | Đồng bộ D-046 và D-048 ở bước 9 (TikTok cho tiếng Việt, Shorts/Reels cho tiếng Anh) |

## 6. Verification
- `check_docs.py` và `status_page.py` chạy qua xanh.
- Kiểm tra thủ công câu chữ và tham chiếu tại các vị trí đã sửa.

## Notes (written when done)
Hoàn thành sửa các lỗi nhỏ và lệch lạc kỹ thuật trong 4 tài liệu hướng dẫn theo đúng các tiêu chí AC1-5.
