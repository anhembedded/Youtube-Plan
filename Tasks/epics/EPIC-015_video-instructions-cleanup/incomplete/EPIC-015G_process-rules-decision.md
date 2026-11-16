# EPIC-015G — Owner quyết các luật quy trình còn vênh

**Status:** 🔵 Backlog
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện M3 đến M6 của buổi rà soát cùng ngày
**Risk:** 🔴 — Đổi quy trình đã duyệt; chọn sai thì các file hướng dẫn được viết lại theo một quy trình owner không muốn
**Size:** M — một bản đề xuất có phương án, một quyết định, sửa bốn file hướng dẫn
**Epic:** [EPIC-015](../README.md)
**Depends on:** None; owner trả lời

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
- [ ] 1. Bản đề xuất gửi owner, mỗi mục có 2–3 phương án và một khuyến nghị (§4).
- [ ] 2. Một quyết định mới (số kế tiếp sau D-123) ghi lời owner, thay phần tương ứng của D-041 mục 7, D-048, D-053; ghi vào `Docs/README.md` §4 (CR-1).
- [ ] 3. `produce-video`, `adapt-video-vietnamese`, `review-video`, `documentary-script-review` sửa theo quyết định; tên file kịch bản đọc từ quy ước hoặc từ `project.json`, không chép cứng (CR-3).
- [ ] 4. Nếu nhãn giọng đổi: `CH-9` và mẫu `publish-pack.md` đổi cùng commit, Publish-Pack của video chưa đăng được sửa (PRB-4).

## 4. Approach
Phương án đề xuất (chờ owner):
- **Ngôn ngữ nguồn:** (A) mỗi video khai ngôn ngữ nguồn, ngôn ngữ kia viết lại theo bản nguồn: khuyến nghị; (B) luôn tiếng Anh trước; (C) mỗi ngôn ngữ một kịch bản độc lập, chỉ dùng chung bảng dữ kiện.
- **Video ngắn và dài:** một quy trình, khai định dạng ở dự án video; các ngưỡng của khung dọc chỉ áp cho video dọc. Khuyến nghị.
- **Kiểm độc lập:** một bảng duy nhất "bước nào kiểm độc lập, bước nào tự kiểm" đặt trong quyết định mới. Khuyến nghị: kịch bản và mã `vidkit` kiểm độc lập; bản dựng và gói đăng tự kiểm có ghi rõ.
- **Nhãn giọng:** nhãn theo người làm giọng của từng video: "AI voice" khi tạo bằng công cụ, không ghi khi owner tự đọc (giống D-048 §4 đã ghi cho bản tiếng Việt).
- **Tên file:** `script_<lang>.md`, Short ở `short/`; hoặc khai trong `project.json`. Khuyến nghị khai trong `project.json`: không phải đổi tên file của các video cũ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-nnn_*.md`, `Docs/README.md` §4 | Quyết định mới |
| Bốn file hướng dẫn nêu ở tiêu chí 3 | Sửa theo quyết định |

## 6. Verification
Tiêu chí 1–2: lời owner trong quyết định. Tiêu chí 3–4: đọc file, `check_docs.py`. Chưa làm: Not done.

## Notes (written when done)
