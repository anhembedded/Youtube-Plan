# EPIC-009Y — Dựng walking skeleton: lát cắt chạy được, test bốn tầng xanh

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"tui muốn build walking skeleton trước sau đó mới đi sau từng module"*
**Risk:** 🟡 — mã mới lần đầu, dễ phình to; giữ đúng lát cắt đã thiết kế
**Size:** L — mười mô-đun mỏng, khung test bốn tầng, lát cắt đầu cuối
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009X

---

## 1. Context and problem

### 1.1 Context
Dựng đúng lát cắt của EPIC-009X bằng mã thật. Mỗi mô-đun chỉ có phần mỏng nhất cần cho lát cắt; phần còn lại để các task thiết kế và cài đặt sau. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069, D-070, D-071.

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
- [ ] 1. Cấu trúc `tools/vidkit/vidkit/` với đủ mười gói (`core`, `scene`, `fx`, `assets`, `audio`, `media`, `render`, `qa`, `niche`, `project`) và `tools/vidkit/tests/` với `unit`, `module`, `integration`, `regression`, `fakes`; mỗi gói có `__all__` (VK-45, quy tắc mã §5).
- [ ] 2. Lệnh dựng của lát cắt chạy và tạo `.mp4`: ffprobe cho 1080 × 1920, 30 fps, thời lượng 2,0 s sai không quá một khung (VK-03).
- [ ] 3. Gốc ghép nối ở `project` là nơi duy nhất nhập lớp cụ thể và tiêm vào mô-đun khác; test quét `import` xanh, không có vòng hay đi ngược (VK-43, VK-44).
- [ ] 4. Test bốn tầng xanh, mỗi tầng ít nhất một ca: unit (hình học hoặc ghép lớp), module (hiệu ứng với ảnh vàng), integration (dựng clip, `ffprobe`), regression (khung giữa và khung cuối khớp ảnh vàng); guard chạy cả bốn tầng, thiếu ffmpeg thì fail trừ khi đặt `VIDKIT_SKIP_MEDIA=1` (VK-41, VK-45).
- [ ] 5. Lát cắt dùng đúng yêu cầu của nó: khung dựng riêng bằng khung trong chuỗi (VK-01), vị trí dưới điểm ảnh (VK-04), chữ trong suốt không lỗ (VK-05), dòng nguồn bắt buộc (VK-16), dựng hai lần cho cùng khung (VK-12 sơ bộ).
- [ ] 6. Không thêm gói ngoài Pillow và ffmpeg (D-067); giới hạn kích thước hàm và tệp và phiên bản Python tối thiểu được chốt từ mã thật (quy tắc mã §1, §5 mục 8).
- [ ] 7. Số đo ghi lại: thời gian dựng clip, kích thước tệp, thời gian chạy bốn tầng test.
- [ ] 8. Rà soát độc lập đã xong (D-070) và ghi ở Notes; phục vụ R-14, R-19 và C1.
- [ ] 9. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết test trước cho từng mảnh (đỏ rồi xanh), mỗi mô-đun một lớp mỏng, nối ở `project`. Chạy trên Linux ở môi trường này; không có Windows để kiểm.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/`, `tools/vidkit/tests/` | mã và test của skeleton |
| `.github/scripts/check_docs.py` hoặc quy trình guard | chạy bốn tầng test |

## 6. Verification
Mỗi tiêu chí kiểm bằng lệnh chạy thật (dựng clip, `ffprobe`, bốn lệnh `unittest`, `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-11. Thiết kế: [SKELETON.md](../../../../tools/vidkit/docs/SKELETON.md) v0.3. Môi trường: Python 3.13, Pillow 12.3, ffmpeg 6.1 trên Linux; CI dùng Python 3.12. Việc kế tiếp: dựng `tools/vidkit/vidkit/` (mười gói) và `tools/vidkit/tests/` bốn tầng, chạy bốn tầng, nối vào guard và workflow, đo, rà soát độc lập (D-070), đóng.
