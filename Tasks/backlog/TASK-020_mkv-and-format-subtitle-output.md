# TASK-020 — Vidkit xuất MKV và phụ đề theo format

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — container, mux, kiểm audio và subtitle liên quan nhiều lệnh.
**Readiness:** Blocked — đã sửa theo rà lần 2; chờ rà lại (D-070).
**Priority:** P1
**Source:** Owner yêu cầu rule MKV/subtitle, D-185, 2026-11-29.
**Risk:** 🟡 — export sai container, thiếu track hoặc chồng phụ đề.
**Size:** M
**Gate:** De-risk
**Depends on:** [D-185](../../Docs/Decisions/D-185_mkv-master-and-format-specific-subtitles.md)

## At a glance
Rule đã được Owner yêu cầu; công cụ chưa được xác nhận triển khai. Task này chuẩn bị và khóa contract để thực thi, không được coi đã Done vì tài liệu đã đổi.

## 1. Context and problem

| ID | Problem | Failure mode | Trace |
| :--- | :--- | :--- | :--- |
| PRB-1 | Output/mux và cách hiển thị subtitle chưa theo policy mới | Đổi extension nhưng vẫn container cũ hoặc Long vẫn burn-in | O2, AC3 |
| PRB-2 | Kiểm subtitle bị nhầm với kiểm giọng | SRT đúng nhưng voice đọc sai vẫn qua QC | C5, R-8 |

## 2. Evaluation criteria

| ID | Criterion | Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Output thực đúng policy | Probe/player xác nhận MKV, track và display Long/Short | PRB-1 |
| CR-2 | Bằng chứng QC đúng phạm vi | Actual audio-to-script tách text/timing/player tests | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Audit encoder/output naming/mux, video-build/make/scene/frame/review/check/manifest và audio-only; khóa spec cho MKV và track UTF-8 theo D-185 (O2, AC3).
- [ ] 2. Khóa tests: Long clean frames + switchable sub; Short burn-in + default-off track; language/forced; no-speech N/A; audio-only không mất track; preview/sample output đúng profile (C5, AC3).
- [ ] 3. Chuẩn bị contract Execution đủ file/symbol/commands và ghi limitation QC khi chưa có approved ASR/listening evidence (O3, R-8).

## 4. Approach
Giữ codecs/quality đã duyệt, đổi container/mux/display theo nguồn chuẩn WORKFLOW08. Không thêm provider ASR hoặc paid plan; khảo sát khả năng đã có trước. Không thay lịch sử video đã nghiệm thu. Không viết implementation trước khi contract được khóa.

## 5. Output
Thiết kế và contract thực thi cho tools/vidkit; cập nhật SPEC/CONTRACTS/USAGE/tests cùng implementation trong lượt task phù hợp, bảo toàn thay đổi đang dở của phiên khác.

## 6. Verification
| AC | Check | Expected | Evidence | Result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu source và danh sách output/mux affected | Không bỏ lệnh hay manifest | 2026-11-29: [D-186](../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md) §1, §3 | Chưa đạt ở rà lần 2; đã sửa, chờ rà lại |
| 2 | Test design mapping với WORKFLOW08 policy | Đủ ca display/container/QC | 2026-11-29: [TASK-021](TASK-021_vidkit-mkv-subtitle-implementation.md) §4.2 bảng ca kiểm | Chưa đạt ở rà lần 2; đã sửa, chờ rà lại |
| 3 | Kiểm DoR contract | Chỉ Ready khi không còn lựa chọn mở | 2026-11-29: [TASK-021](TASK-021_vidkit-mkv-subtitle-implementation.md) giữ Draft; giới hạn QC giọng ở D-186 §3 (VO-1) | Chưa đạt ở rà lần 2; đã sửa, chờ rà lại |

- **Independent review:** Pending fresh reviewer context.

## Rà độc lập lần 1 (2026-11-29, ngữ cảnh rà mới, chỉ đọc): không đạt

| Nhóm | Phát hiện | Đã sửa ở |
| :--- | :--- | :--- |
| Chặn (3) | Giá trị mới cần owner duyệt; chữ ký còn bỏ ngỏ; phạm vi thiếu tệp | D-187; TASK-021 §1.4, §4.2 |
| Lớn (7) | Độ dài MKV từ khoảng 47 fps; `probe.py` bị sót; ca `--audio-only`; ca biên cue; thiếu ca kiểm; lệnh kiểm không chạy được; thiếu dòng kiểm và quy tắc tên SRT | D-186 §1, §3; TASK-021 §4.2, §6 |
| Nhỏ (8) | Chữ `.mp4` còn lại, số dự án sai, thẻ màu, lệnh kiểm dự án, khung cuối, clip cảnh | D-186; TASK-021 |

Người rà chưa kiểm: trình phát thật, ffmpeg trên CI, mã hóa phần cứng, trọn bộ test.

## Rà độc lập lần 2 (2026-11-29, ngữ cảnh rà mới, chỉ đọc): không đạt

Không còn lỗi chặn, không thấy vi phạm D-185. Người rà: tiêu chí 1 và 2 đạt phần đã liệt kê nhưng thiếu nơi ghép checker, mục 7e và ca `video-check`; tiêu chí 3 chưa đạt.

| Nhóm | Phát hiện | Đã sửa ở |
| :--- | :--- | :--- |
| Lớn (3) | `video-check` không nhận chính sách; mục 7e bị sót; chữ ký còn bỏ ngỏ | TASK-021 bước 4, 10, 12, 13, 15, 16, 19 |
| Nhỏ (9) | Lệnh kiểm không chạy được; thiếu tệp ở §1.3; cờ remux; manifest; `--audio-only` xóa manifest; thứ tự ghi; chữ help; `probe.py` không có ffprobe | TASK-021 §1.3, §3, §4.2, §6; D-186 |

## Resume
Kết quả đã kiểm: rà lần 2 không đạt; [D-186](../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md) và [TASK-021](TASK-021_vidkit-mkv-subtitle-implementation.md) đã sửa, bản sửa chưa được rà. Còn thiếu: ba tiêu chí. Vướng: rà lại (D-070). Việc kế tiếp: rà lại phần sửa của lần 2; đạt thì đóng TASK-020, đặt D-186 Accepted, mở TASK-021. Chưa có mã MKV nào được cài đặt.
