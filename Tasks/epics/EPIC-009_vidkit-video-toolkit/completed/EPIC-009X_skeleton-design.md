# EPIC-009X — Thiết kế walking skeleton: lát cắt mỏng nhất chạy xuyên mười mô-đun

**Status:** ✅ Done (2026-11-11)
**Source:** Owner, chat 2026-11-11: *"tui muốn build walking skeleton trước sau đó mới đi sau từng module"*
**Risk:** 🟡 — chọn lát cắt quá to thì không còn là skeleton, quá nhỏ thì không lộ ra lỗi ở chỗ giao nhau
**Size:** S — một tài liệu ngắn
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Owner muốn dựng bộ khung chạy được xuyên suốt trước, rồi mới đào sâu từng mô-đun (D-071). Hiến pháp cũng yêu cầu làm nhỏ nhất đầu cuối trước (bất biến 6). Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069, D-070, D-071.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thiết kế mười mô-đun trên giấy có thể sai ở chỗ giao nhau mà không ai biết cho tới khi chạy | Ranh giới, cổng và kiểu dùng chung chưa từng được chạy xuyên suốt | R-14, C1, D-071 |
| PRB-2 | Dựng lại video bằng công cụ mới có thể làm hình lệch bản đang dùng | Không có lát cắt nhỏ để thử trước khi chuyển video thật | R-19, D-067 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chạy xuyên suốt | Một lệnh dựng ra `.mp4` qua đủ mười mô-đun, ffprobe đúng khổ, fps, thời lượng | PRB-1 |
| CR-2 | Có test bốn tầng | Mỗi tầng có ít nhất một test xanh | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [x] 1. Tệp `tools/vidkit/docs/SKELETON.md` mô tả kịch bản của lát cắt: lệnh `python -m vidkit build --image … --caption … --source … --out …` (tham số trên dòng lệnh thay cho thư mục ví dụ, vì khai báo bằng tệp là VK-39 mức Sau) dựng clip 2 giây, 1080 × 1920, 30 fps từ một ảnh có màu nền (VK-03, VK-07), đẩy chậm (`FX-01`), một dòng chữ có viền (VK-05), một dòng nguồn (VK-16) và âm thanh im lặng; ra `.mp4`, manifest và một dòng kiểm của `qa`.
- [x] 2. Bảng mười mô-đun: phần nào là thật trong skeleton, phần nào giả (stub) và task nào nâng cấp nó (EPIC-009B đến K); mỗi mô-đun có ít nhất một hàm hoặc class thật chạy trong lát cắt.
- [x] 3. Kiểu dùng chung tối thiểu cho skeleton (`Frame`, `Composition`, `Rect`, `Affine` tối thiểu, `ctx`, `VidkitError` gốc) và phần EPIC-009A sẽ mở rộng; không chốt sớm điều skeleton chưa cần.
- [x] 4. Danh sách cổng được nối trong skeleton và lớp cụ thể do `project` tiêm vào từng cổng (VK-43, VK-44).
- [x] 5. Kế hoạch test của lát cắt ở cả bốn tầng: unit, module, integration (dựng clip rồi `ffprobe`), regression (khung giữa và khung cuối khớp ảnh vàng) (VK-45, VK-48).
- [x] 6. Định nghĩa "skeleton xong" bằng số đo: build chạy trên Linux; ffprobe đúng khổ, fps, thời lượng; bốn tầng test và test hướng phụ thuộc xanh; thời gian dựng ghi lại. Chạy trên Windows là việc của owner, ghi rõ là chưa kiểm cho tới khi owner chạy (VK-34).
- [x] 7. Rà soát độc lập đã xong (D-070) và ghi trong tài liệu; phục vụ R-14, R-19 và C1 qua D-067.
- [x] 8. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết lát cắt từ SPEC §3 và SAD §4: lấy một yêu cầu thật mỏng của mỗi mô-đun, nối bằng cổng, không thêm tính năng. Các điều còn mở (đẩy khung qua ống hay tệp tạm, ranh giới giữa `core` và `scene`) ghi lại để skeleton trả lời bằng chạy thật.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/SKELETON.md` | thiết kế lát cắt |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký |

## 6. Verification
Mỗi tiêu chí kiểm bằng cách đọc đối chiếu SPEC và SAD, rồi `check_docs.py`. Chưa làm: Not done.

## Notes (written when done)
- **Kết quả:** [`tools/vidkit/docs/SKELETON.md`](../../../../tools/vidkit/docs/SKELETON.md) v0.3: kịch bản lát cắt, kiểu dùng chung tối thiểu (`Frame`, `Composition`, `Rect`, `Affine`, `Picture`, `Theme`, `Ctx`, `VidkitError`), bảng phần thật và phần giả của mười mô-đun, sáu cổng được nối, kế hoạch test ở cả bốn tầng, định nghĩa "xong" bằng số đo, sáu câu hỏi để skeleton trả lời bằng chạy thật.
- **Rà soát độc lập (D-070):** hai lượt, mỗi lượt do một agent mới với ngữ cảnh riêng (cùng loại mô hình với người viết). Lượt 1: 2 chặn, 12 cần sửa, 7 nhỏ. Lượt 2: 1 chặn, 9 cần sửa, 6 nhỏ. Tất cả đã sửa ở v0.3. **Hết hai vòng nên không có lượt ba**: các sửa của lượt 2 chưa được xác nhận độc lập lần nữa. Phép kiểm tiếp theo là EPIC-009Y dựng bằng mã thật và owner xem ở EPIC-009Z.
- **Thay đổi kèm theo:** quy tắc mã §2.1 (cổng dùng chung khai báo ở `core`) và §2.3 (nhập theo mũi tên SAD, chỉ lấy kiểu và cổng); SAD §4 thêm mũi tên `niche` đến `scene` và ghi mọi mô-đun được nhập `core`; SPEC §4 dòng M0 mở rộng; tiêu chí 1 và 5 của task ghi lại cho khớp (lệnh dùng cờ dòng lệnh, ảnh vàng ở khung giữa và cuối).
- **Chưa kiểm:** chạy trên Windows (VK-34), việc của owner.
