# EPIC-041E — Bản dài EN Pilot 01 dựng lại từ `timeline.json`, so với `pilot01_long_4phase_v1.mkv`, đo CR-1..CR-3

**Status:** ✅ Done (2026-12-04)
**Task type:** Execution
**Reasoning demand:** Medium — chi tiết sau thiết kế ở EPIC-041A
**Readiness:** Ready — EPIC-041C xong; `timeline.json` nháp hợp lệ
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🔴 — xác định ở EPIC-041A
**Size:** M — ước lượng lại ở EPIC-041A
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041B, EPIC-041C, EPIC-041D

---

## 1. Context and problem

### 1.1 Context
Một bước của [PRO-013](../../../proposal/PRO-013.md) §4. Hợp đồng chi tiết viết ở EPIC-041A.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRO-013 §1 | Xem PRO-013 §1 | CR-1..CR-3, D-213, EPIC-038 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-013](../../../proposal/PRO-013.md) | §2, §4 | Authoritative | Accepted 2026-12-04 |
| [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) | v0.3, §4, §9 ngưỡng so | Authoritative | 2026-12-04 |
| [timeline.json nháp](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.json) | 20 clip hình, 31 câu thoại, 10 overlay, 4 SFX, 8 nền; hợp lệ với giản đồ; giải thử `162.9 s` | Authoritative (owner sửa tay được trước khi dựng) | nháp 2026-12-04 |

### 1.4 Scope
- **In-scope:** dự án `VP-026_en` (`project.json`, sổ tài sản) của bản dài EN Pilot 01; dựng bằng `video-make`; đo độ dài, LUFS, đỉnh âm; sửa `vidkit` chỉ khi đường dựng bằng timeline thiếu một việc Pilot 01 cần.
- **Out-of-scope:** sửa nội dung kịch bản, hình, giọng; đăng; gỡ đường `scenes.json` (EPIC-041G); sửa bộ chuẩn hóa độ to (`loudnorm` một lượt).
- **Invariants to preserve:** các tệp hình, giọng, âm của Pilot 01 không đổi; chỉ `timeline.json` được chỉnh (khối `loudness`).

## 2. Evaluation criteria
Dùng CR-1..CR-3, D-213, EPIC-038 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. Bản dài EN Pilot 01 dựng lại từ `timeline.json`, từ nháp `long/en/timeline.json`; ngưỡng ở `timeline.md` §9 (cùng thứ tự câu và hình, `LUFS` trong `±0,5 LU` của `-14`, độ dài ghi lại kèm lý do chênh, không so cứng); đo CR-1..CR-3 (CR-1..CR-3, D-212, D-213, EPIC-038). Chi tiết: bước 1-5 ở §4.2.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của PRO-013: một dự án `VP-026_en` có `inputs.timeline` và `inputs.register`, dựng bằng `video-make`.
- **Rationale:** PRO-013 §4.
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `produce/VP-026_en/project.json`, `asset-register.md` | Khai dự án, 19 hàng sổ tài sản (16 hình, 31 tệp giọng một hàng, 2 nhạc) | `video-timeline` giải `162,928 s`, `0` vấn đề |
| 2 | `timeline_assets.py`, `timeline_scene_data.py`, `project_audio_planner.py` | Cho `sound` là đường dẫn `.mp3` tính từ tệp timeline | Bản nháp dùng đường dẫn, không dùng mã `SFX-nn` |
| 3 | `scene_file_reader.py` | `sound_levels` `[offset]` một giá trị là hợp lệ (regression) | Bộ dựng không lỗi chỉ số |
| 4 | `long/en/timeline.json` | Khối `loudness` | Xem §6 |
| 5 | `video-make --quality final` | Dựng, rà, ghi số đo | §6 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** thiết kế EPIC-041A chưa duyệt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `long/en/produce/VP-026_en/` | `project.json`, `asset-register.md` (mới) |
| `long/en/timeline.json` | khối `loudness`; bỏ chữ "NHÁP" |
| `tools/vidkit/vidkit/project/impl/` | đường dẫn `sound`, `sound_levels` một giá trị |
| `Docs/Niches/AMN-15_English-Learning-System/Videos/README.md` | chỉ mục `VP-026` (mới) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Thứ tự câu và hình: `python3 -m vidkit video-timeline long/en/produce/VP-026_en` | Cùng thứ tự với `05_SCRIPT` và `06_VISUAL_STORYBOARD` | `timeline.json`: 31 câu, 20 clip hình MF-01..MF-11 | Cùng thứ tự với nháp; bản cũ `pilot01_long_4phase_v1.mkv` không có trong repo nên không so từng khung |
| 1 | Độ dài: `ffprobe build/pilot01-weekend-plans.mkv` | Ghi độ dài mới và lý do chênh, không so cứng | `video-make --quality final`, `video-review` | `162,93 s` (bản cũ `152,0 s`, `TRACKING.md`): `+10,9 s` vì khoảng nghỉ nay do `timeline.json` quyết (D-212), gồm `7,0 s` chờ giữa `T16` và `T17` |
| 1 | LUFS tích hợp trong `±0,5 LU` của `-14` | `-14,5 .. -13,5` | `ffmpeg ebur128` trên `.mkv` final | `-14,2 LUFS` (LRA `6,3 LU`), đạt; đích `-14/-1,0` ra `-15,0`, `-14,2/-2,0` ra `-15,4`, `-12,8/-1,5` ra `-14,2` (`loudnorm` một lượt đến thấp hơn đích) |
| 1 | Đỉnh âm thật `AU-2` (ngoài ngưỡng §9) | `<= -1,0 dBTP` | `video-review` | `-0,3 dBTP`, FLAG: tệp trộn `-1,1 dBFS`, `.mkv` AAC cao hơn; bản cũ `-1,7 dBFS`; ghi lại, chưa sửa |

- **Independent review:** gộp B, C, D, E ở EPIC-041F.

## Notes (written when done)
- **Kết quả:** `VP-026_en` dựng được từ `timeline.json`: `162,93 s`, 1920x1080 @ 30 fps, 75 clip, `-14,2 LUFS`, `sha256_12 53dc2a8e19fd`; thời gian dựng `final` `~8 phút`, `--quality preview` `~50 s`. Số VP kế tiếp trong repo là `VP-026` (cao nhất `VP-025`).
- **Chênh khỏi hợp đồng:** (1) bản nháp dùng đường dẫn tệp cho `sound` (take 1/2 khác nhau, `SFX-25` ở kho chung, `AUD-END` không phải `SFX`/`BGM`), nên đường dựng nhận đường dẫn `.mp3` tính từ tệp timeline (tệp tên `SFX-nn_...` không cần hàng sổ, nhạc cần); mã `SFX-nn` vẫn chạy. Kiểm `LINT-SFX-SYNC`/`LINT-SFX-CEILING` theo mã `SFX-nn` không áp dụng cho một âm khai bằng đường dẫn. (2) `sound_levels` dạng `[offset]` làm bộ đọc lỗi chỉ số: sửa, có `test_regression_sound_level_list_of_one_value`. (3) Thêm khối `loudness` vào `timeline.json`: ngách `AMN-15` chưa đặt `loudness` trong `pack.json` nên bản đầu ra `-23,9 LUFS` không chuẩn hóa.
- **Chưa đạt, ghi lại:** đỉnh âm thật `-0,3 dBTP` > `-1` (AU-2 FLAG); nguyên nhân gần là `loudnorm` một lượt và AAC, chưa chứng minh. Lệch ghép MP3 dưới một khung (`timeline.md` §9) chưa đo riêng: 31 tệp MP3 thật ghép vào giọng dài `162,9 s`; phụ đề trong hợp đồng khớp đồng hồ theo thiết kế, chưa nghe thử. Việc của owner: nghe `build/pilot01-weekend-plans.mkv` (đường dẫn máy dựng, không commit: `build/` bị bỏ qua).
- **Nguồn gốc sổ tài sản:** hình và âm do owner tạo (`image-generation.md`, `06b_AUDIO_DESIGN.md`); giấy phép ghi `In-house`; điều khoản gói ElevenLabs chưa kiểm: `TODO → Publish gate`.
