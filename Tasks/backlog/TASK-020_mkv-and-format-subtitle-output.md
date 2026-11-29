# TASK-020 — Vidkit xuất MKV và phụ đề theo format

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** High — container, mux, kiểm audio và subtitle liên quan nhiều lệnh.
**Readiness:** Draft — cần khóa contract và tác động implementation trước execution.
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
| 1 | Đối chiếu source và danh sách output/mux affected | Không bỏ lệnh hay manifest | Not done | Not done |
| 2 | Test design mapping với WORKFLOW08 policy | Đủ ca display/container/QC | Not done | Not done |
| 3 | Kiểm DoR contract | Chỉ Ready khi không còn lựa chọn mở | Not done | Not done |

- **Independent review:** Pending fresh reviewer context.

**Next:** Audit source và khóa contract; chưa có implementation MKV được nghiệm thu.
