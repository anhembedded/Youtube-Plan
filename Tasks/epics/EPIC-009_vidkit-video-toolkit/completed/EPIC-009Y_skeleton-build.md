# EPIC-009Y — Dựng walking skeleton: lát cắt chạy được, test bốn tầng xanh

**Status:** ✅ Done (2026-11-11)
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
- [x] 1. Cấu trúc `tools/vidkit/vidkit/` với đủ mười gói (`core`, `scene`, `fx`, `assets`, `audio`, `media`, `render`, `qa`, `niche`, `project`) và `tools/vidkit/tests/` với `unit`, `module`, `integration`, `regression`, `fakes`; mỗi gói có `__all__` (VK-45, quy tắc mã §5).
- [x] 2. Lệnh dựng của lát cắt chạy và tạo `.mp4`: ffprobe cho 1080 × 1920, 30 fps, thời lượng 2,0 s sai không quá một khung (VK-03).
- [x] 3. Gốc ghép nối ở `project` là nơi duy nhất nhập lớp cụ thể và tiêm vào mô-đun khác; test quét `import` xanh, không có vòng hay đi ngược (VK-43, VK-44).
- [x] 4. Test bốn tầng xanh, mỗi tầng ít nhất một ca: unit (hình học hoặc ghép lớp), module (hiệu ứng với ảnh vàng), integration (dựng clip, `ffprobe`), regression (khung giữa và khung cuối khớp ảnh vàng); guard chạy cả bốn tầng, thiếu ffmpeg thì fail trừ khi đặt `VIDKIT_SKIP_MEDIA=1` (VK-41, VK-45).
- [x] 5. Lát cắt dùng đúng yêu cầu của nó: khung dựng riêng bằng khung trong chuỗi (VK-01), vị trí dưới điểm ảnh (VK-04), chữ trong suốt không lỗ (VK-05), dòng nguồn bắt buộc (VK-16), dựng hai lần cho cùng khung (VK-12 sơ bộ).
- [x] 6. Không thêm gói ngoài Pillow và ffmpeg (D-067); giới hạn kích thước hàm và tệp và phiên bản Python tối thiểu được chốt từ mã thật (quy tắc mã §1, §5 mục 8).
- [x] 7. Số đo ghi lại: thời gian dựng clip, kích thước tệp, thời gian chạy bốn tầng test.
- [x] 8. Rà soát độc lập đã xong (D-070) và ghi ở Notes; phục vụ R-14, R-19 và C1.
- [x] 9. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết test trước cho từng mảnh (đỏ rồi xanh), mỗi mô-đun một lớp mỏng, nối ở `project`. Chạy trên Linux ở môi trường này; không có Windows để kiểm.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/`, `tools/vidkit/tests/` | mã và test của skeleton |
| `.github/scripts/check_docs.py` hoặc quy trình guard | chạy bốn tầng test |

## 6. Verification
Mỗi tiêu chí kiểm bằng lệnh chạy thật (dựng clip, `ffprobe`, bốn lệnh `unittest`, `check_docs.py`). Chưa làm: Not done.

## Notes (written when done)
- **Kết quả:** gói `tools/vidkit/vidkit/` mười mô-đun (`contracts/`, `models/`, `impl/`), `tools/vidkit/tests/` bốn tầng, `run_tests.py`, `pyproject.toml`. Lệnh `python -m vidkit build --image … --caption … --source … --out …` (chạy từ `tools/vidkit/`) dựng clip 2 giây 1080 × 1920, 30 fps, một luồng hình và một luồng tiếng, kèm `build-manifest.json` (và `silence.wav`). Xem một khung bằng mắt: nền đệm đúng màu ảnh, chữ ở vị trí tiêu đề, dòng nguồn ở trên.
- **Số đo (Linux, Python 3.13, Pillow 12.3, ffmpeg 6.1, 2026-11-11):** dựng clip 7,7 đến 9,3 s cho 60 khung; tệp `.mp4` khoảng 26 đến 29 KiB; bốn tầng test: unit 10 ca 0,2 s, module 39 ca 2,4 s, integration 4 ca khoảng 8 s, regression 3 ca 0,3 s (tổng khoảng 11 s); tệp dài nhất 108 dòng, hàm dài nhất 22 dòng (giới hạn 400 và 40 do test kiểm); dựng hai lần cho cùng khung (kiểm bằng băm khung).
- **Quy tắc mới của owner trong lúc làm (D-072):** lớp trừu tượng là mặc định, mỗi tệp tối đa 400 dòng, thư mục một cấp; đã vào quy tắc mã, SAD, SPEC (VK-49, VK-50), SKELETON §4b, và có test kiểm. Vì cổng là lớp trừu tượng, mũi tên SAD đổi chiều cho bộ cài đặt (`assets` nhập `niche`, `media` nhập `render` và `qa`).
- **Rà soát độc lập (D-070), hai lượt, mỗi lượt một agent mới (độc lập về ngữ cảnh, cùng loại mô hình):** lượt 1: 0 chặn, 13 cần sửa, 11 nhỏ; lượt 2: 0 chặn, 8 cần sửa, 10 nhỏ. Các mục cần sửa của cả hai lượt đã sửa (golden chính xác dựng từ use case thật, `warp` không răng cưa và có test vị trí, test kiến trúc bắt thêm nhiều kiểu vi phạm, lỗi ảnh thành `AssetError`, `Finding.file`, `CheckFailed` làm build thất bại, bộ mã hóa dọn tệp dở, ...). **Hết hai vòng nên không có lượt ba**: các sửa của lượt 2 chỉ được tôi kiểm lại bằng cách chạy test và thử phá cố ý, chưa có lượt độc lập thứ ba. Một số mục nhỏ chưa làm (ví dụ ví dụ doctest của lớp trừu tượng còn hình thức, stderr của ffmpeg chưa tháo khi ghi khung, `NicheProfile.to_theme` được ghi là ngoại lệ có lý do).
- **Chưa kiểm:** chạy trên Windows (VK-34) và kết quả của workflow CI (Python 3.12, `pip install pillow`): tôi chưa xem kết quả CI; `pyproject.toml` ghi `requires-python >= 3.12` theo CI, chưa thử trên phiên bản thấp hơn.
- **Việc kế tiếp:** EPIC-009Z (xem cùng owner, quyết đi tiếp).
