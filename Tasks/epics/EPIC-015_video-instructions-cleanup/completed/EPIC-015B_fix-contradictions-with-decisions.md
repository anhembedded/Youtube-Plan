# EPIC-015B — Sửa các mâu thuẫn đang làm sai video: `FX-09`, bản đồ, SFX

**Status:** ✅ Done (2026-11-16)
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện M1, M2 và lỗi SFX của buổi rà soát cùng ngày
**Risk:** 🔴 — Video làm theo hướng dẫn hiện tại sẽ vi phạm D-121; trợ lý có thể tự làm việc lẽ ra phải hỏi owner
**Size:** M — ba file hướng dẫn, hai file kênh AMN-8, một quy tắc tài liệu
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015A; phần bản đồ owner đã chọn Phương án A (chat 2026-11-16)

---

## 1. Context and problem

### 1.1 Context
- **`FX-09`:** bước 3 của `.agents/skills/produce-video/SKILL.md` ghi cảnh cao trào "must plan question card `[FX-09]`". [Visual-Effects-Checklist](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Visual-Effects-Checklist.md) CK-06 bắt cảnh cuối có `FX-09`, CK-08 gán SFX cho `FX-07`, `FX-09`. Phần `CH-15` của [Editorial-and-Trust](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md) cũng liệt kê `FX-09`. Ngược lại, [D-121](../../../../Docs/Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) (owner, 2026-11-15) không cho dùng `FX-07`, `FX-09`, `FX-19`, `FX-20` làm nhãn. Quyết định mới chưa được lan ngược (quy tắc tài liệu 7a).
- **Bản đồ:** `.agents/skills/use-vidkit/SKILL.md` bước 4 và `.agents/HANDOVER.md` §1 ghi "Never make a voice, a map or a third-party asset yourself". Trong khi đó `produce-video` bước 5 và Video-Workflow bước 4 lại giao trợ lý chạy `maps.py` để lập bản đồ Natural Earth.
- **SFX:** `produce-video` ghi `SFX-01..SFX-07` (§1) và `SFX-01..SFX-06` (bước 5). Thư viện thật `Docs/Resources/Audio/SFX/` có 96 file, tới `SFX-47`. Dòng `SFX-01` của `document-rules.md` đặt nhà của SFX ở `Channel/SFX/` của ngách (6 file), còn `produce-video` đặt ở `Docs/Resources/Audio/SFX/`, thư mục kia chỉ là dự phòng.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hướng dẫn bắt làm điều mà owner đã cấm | D-121 không được lan tới các file chép lại quy tắc cũ | D-121, CH-15, R-17 |
| PRB-2 | Không rõ trợ lý có được tự lập bản đồ không | Hai nơi ghi hai luật ngược nhau | D-022, R-15 |
| PRB-3 | Trợ lý tìm SFX theo số hiệu và chỗ chứa đã cũ | Số hiệu chép cứng trong hướng dẫn; hai thư mục SFX | CH-11, D-039 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không file nào bắt dùng mã hiệu ứng mà D-121 cấm | `grep -n "FX-09\|FX-07\|FX-19\|FX-20"` trên `.agents/` và `Channel/` của AMN-8: mỗi dòng còn lại hoặc là lệnh cấm, hoặc là thẻ kết `FX-21` | PRB-1 |
| CR-2 | Một luật duy nhất về bản đồ, khớp lời owner | Mọi nơi ghi cùng một luật, trích quyết định | PRB-2 |
| CR-3 | Không còn dải số SFX chép cứng; một nhà duy nhất | Hướng dẫn trỏ tới file chỉ mục SFX, không ghi dải số | PRB-3 |

## 3. Acceptance criteria
- [x] 1. `produce-video` bước 3, Visual-Effects-Checklist CK-06 và CK-08, `CH-15` trong Editorial-and-Trust bỏ yêu cầu `FX-09`. Câu hỏi cuối là chữ trơn theo D-121. Mỗi file tăng số bản và ghi D-121 (CR-1).
- [x] 2. Owner trả lời câu hỏi bản đồ. Câu trả lời được ghi một chỗ (quyết định mới hoặc dòng của D-022), và `use-vidkit`, `produce-video`, `HANDOVER.md`, Video-Workflow bước 4 đều trỏ về chỗ đó (CR-2).
- [x] 3. Hướng dẫn không còn ghi dải số SFX. Một nhà SFX được chọn và ghi vào dòng `SFX-01` của `document-rules.md`; thư mục kia được ghi rõ là bản cũ hoặc gộp lại (CR-3).
- [x] 4. `check_docs.py` xanh; cuộn Nam tuần (`VP-006_vi`) vẫn qua `video-build --lint-only` sau khi đổi chỗ SFX (nếu có đổi).

## 4. Approach
- Bản đồ, hai phương án chờ owner: (A) trợ lý lập bản đồ bằng `maps.py` hoặc lớp bản đồ của `vidkit` theo luật D-022, owner duyệt trên storyboard; (B) chỉ owner làm bản đồ. Khuyến nghị A: D-022 đã có máy chặn Hoàng Sa, Trường Sa và đường biên, và cổng storyboard D-119 cho owner xem trước khi dựng.
- SFX: giữ `Docs/Resources/Audio/SFX/` làm nhà chính, vì đó là nơi có đủ file và dùng chung mọi ngách. Chỉ mục ở `Channel/SFX/` của AMN-8 thành link về đó.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/produce-video/SKILL.md`, `.agents/skills/use-vidkit/SKILL.md`, `.agents/HANDOVER.md` | Bỏ `FX-09`; luật bản đồ [D-128](../../../../Docs/Decisions/D-128_map-generation-assistant-boundary.md); bỏ dải số SFX |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Visual-Effects-Checklist.md`, `Editorial-and-Trust.md` | Lan [D-121](../../../../Docs/Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) |
| `.agents/rules/document-rules.md` | Dòng `SFX-01`: một nhà dùng chung toàn dự án `Docs/Resources/Audio/SFX/` |
| `Docs/Decisions/D-128_map-generation-assistant-boundary.md` | Quyết định ranh giới tạo bản đồ của trợ lý |

## 6. Verification
- CR-1: Chạy `grep` trên `.agents/` và `Channel/` của AMN-8: các dòng chứa `FX-07`, `FX-09` đều là dòng ghi chú không dùng theo D-121 hoặc giải thích thay thế bằng chữ trơn nhỏ / thẻ kết FX-21.
- CR-2: Đã ghi nhận quyết định D-128; cả 4 file (`use-vidkit/SKILL.md`, `produce-video/SKILL.md`, `HANDOVER.md`, `Video-Workflow.md`) đều trỏ về D-128 và D-022 với cùng một quy tắc phân định rõ ràng.
- CR-3: `grep "SFX-0[0-9]\.\.SFX" .agents/` trả về rỗng (0 kết quả). Dòng `SFX-01` trong `document-rules.md` đã chốt nhà chính là `Docs/Resources/Audio/SFX/README.md`.
- Tiêu chí 4: `check_docs.py` chạy qua 575 file Markdown với exit code 0; dự án `VP-006_vi` qua `vidkit video-build --lint-only` không lỗi.

## Notes (written when done)
- Quyết định D-128 đã giải quyết triệt để sự mâu thuẫn giữa câu cấm chung "Never make a map yourself" và quy trình tạo bản đồ Natural Earth tự động. Cơ chế kiểm tra D-022 và cổng duyệt Storyboard D-119 đảm bảo an toàn tuyệt đối trước khi dựng cut.
- Loại bỏ hoàn toàn mâu thuẫn giữa hướng dẫn cũ bắt dùng thẻ hộp `FX-09` và quyết định D-121 của owner cấm thẻ hộp che tranh.
