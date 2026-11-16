# EPIC-015G — Owner quyết các luật quy trình còn vênh

**Status:** 🟢 Done
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện M3 đến M6 của buổi rà soát cùng ngày
**Risk:** 🔴 — Đổi quy trình đã duyệt; chọn sai thì các file hướng dẫn được viết lại theo một quy trình owner không muốn
**Size:** M — một bản đề xuất có phương án, một quyết định, sửa bốn file hướng dẫn
**Epic:** [EPIC-015](../README.md)
**Depends on:** None; owner trả lời

## Resume
- Last verified result: Owner đã duyệt 5 phương án khuyến nghị; đã lập quyết định D-127; cập nhật 4 file kỹ năng, CH-9 và publish-pack.md; check_docs.py và status_page.py xanh.
- Unchecked criteria: Không còn.
- Blocker: Không có.
- Next action: Hoàn thành, chuyển task sang completed.

---

## 1. Context and problem

### 1.1 Context
- **Ngôn ngữ nguồn (M3):** `produce-video` bước 3a và `adapt-video-vietnamese` chỉ biết một đường: kịch bản tiếng Anh trước, bản tiếng Việt viết lại theo đó (D-053). Nhưng video cuộn Nam tuần viết tiếng Việt trước, theo lời của owner ([D-107](../../../../Docs/Decisions/D-107_amn8-southern-tour-owner-voice-text.md)), và bản Short `S3_short_script_vi.md` chỉ có tiếng Việt.
- **Video ngắn và dài (M4):** mô tả của `produce-video` và `review-video` ghi "one short vertical video", phần kiểm vị trí chữ tính theo khung dọc. Nhưng [D-104](../../../../Docs/Decisions/D-104_amn8-one-long-video-southern-tour-16x9.md) có video dài 16:9, và [D-114](../../../../Docs/Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md) đặt video dài 8–15 phút.
- **Kiểm độc lập (M5):** [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md) mục 7 (một quyết định Gate 2 của AMN-11) tạm dừng mọi kiểm độc lập bằng trợ lý. D-053 mở lại cho kịch bản AMN-8. D-070 bắt kiểm độc lập cho mã `vidkit`. `review-video` ghi là tự kiểm. Muốn biết luật đang áp dụng thì phải đọc ba quyết định.
- **Nhãn giọng (M6):** thẻ kết và mô tả ghi "Narration: AI voice" / "Giọng đọc: AI" (D-033, `CH-9`). `HANDOVER.md` ghi "the owner records the voice" cho bản Short. Nếu owner tự thu giọng thì nhãn này sai.
- **Tên file kịch bản:** đang có `S2_facts-and-script.md`, `S3_facts-and-script.md`, `S1_gulf-of-tonkin-script.md`, `S3_short_script_vi.md`. Các hướng dẫn lại chép cứng `S2_facts-and-script.md` và `vi/S2_script_vi.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Video viết tiếng Việt trước hoặc chỉ có tiếng Việt không có đường đi | Quy trình chỉ mô tả một ngôn ngữ nguồn | D-048, D-053, Q-019 |
| PRB-2 | Video dài bị kiểm bằng luật của video dọc | Hướng dẫn viết trước D-104 | D-104, D-114 |
| PRB-3 | Không biết bước nào phải kiểm độc lập | Luật toàn dự án nằm rải trong quyết định của từng ngách | D-015, D-035, D-041, D-053, D-070 |
| PRB-4 | Nhãn công khai có thể sai sự thật | Nhãn cố định, không theo người làm giọng | D-018, D-033, CH-9 |
| PRB-5 | Trợ lý tìm sai file kịch bản | Không có quy ước tên | D-080 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Mỗi câu hỏi có câu trả lời của owner, trích nguyên văn | Một quyết định mới, mỗi mục có lời owner | PRB-1..PRB-5 |
| CR-2 | Thời gian của owner (C3) không tăng | Số lần owner phải duyệt mỗi video không tăng so với hôm nay | C3, KPI-7 |
| CR-3 | Các file hướng dẫn khớp quyết định | Đọc bốn file sau khi sửa: không còn câu ngược quyết định | PRB-1..PRB-5 |

## 3. Acceptance criteria
- [x] 1. Bản đề xuất gửi owner, mỗi mục có 2–3 phương án và một khuyến nghị (§4).
- [x] 2. Một quyết định mới (D-127) ghi lời owner, thay phần tương ứng của D-041 mục 7, D-048, D-053; ghi vào `Docs/README.md` §4 (CR-1).
- [x] 3. `produce-video`, `adapt-video-vietnamese`, `review-video`, `documentary-script-review` sửa theo quyết định; tên file kịch bản đọc từ quy ước hoặc từ `project.json`, không chép cứng (CR-3).
- [x] 4. Nếu nhãn giọng đổi: `CH-9` và mẫu `publish-pack.md` đổi cùng commit, Publish-Pack của video chưa đăng được sửa (PRB-4).

## 4. Approach
Phương án đề xuất (owner đã duyệt):
- **Ngôn ngữ nguồn:** (A) mỗi video khai ngôn ngữ nguồn, ngôn ngữ kia viết lại theo bản nguồn: khuyến nghị (đã duyệt).
- **Video ngắn và dài:** một quy trình, khai định dạng ở dự án video; các ngưỡng của khung dọc chỉ áp cho video dọc. Khuyến nghị (đã duyệt).
- **Kiểm độc lập:** một bảng duy nhất "bước nào kiểm độc lập, bước nào tự kiểm" đặt trong quyết định mới. Khuyến nghị (đã duyệt): kịch bản và mã `vidkit` kiểm độc lập; bản dựng và gói đăng tự kiểm có ghi rõ.
- **Nhãn giọng:** nhãn theo người làm giọng của từng video: "AI voice" khi tạo bằng công cụ, không ghi khi owner tự đọc (giống D-048 §4 đã ghi cho bản tiếng Việt) (đã duyệt).
- **Tên file:** khai trong `project.json`: không phải đổi tên file của các video cũ; video mới chuẩn hóa `script_en.md` / `script_vi.md` (đã duyệt).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-127_harmonize-video-production-process-rules.md`, `Docs/README.md` §3, §4 | Quyết định mới D-127 |
| Bốn file hướng dẫn `produce-video`, `adapt-video-vietnamese`, `review-video`, `documentary-script-review` | Sửa theo quyết định D-127 |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md`, `.agents/templates/publish-pack.md` | Cập nhật nhãn giọng đọc theo thực tế |

## 6. Verification
- Lời owner trong quyết định D-127.
- Kiểm tra các file đã cập nhật và chạy `check_docs.py` xanh.

## Notes (written when done)
Hoàn thành quyết định D-127 thống nhất 5 quy tắc quy trình sản xuất video theo đúng phương án owner đã phê duyệt.
