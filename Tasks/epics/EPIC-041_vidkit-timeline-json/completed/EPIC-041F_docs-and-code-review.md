# EPIC-041F — Tài liệu `USAGE`, `TUTORIAL`, kỹ năng `use-vidkit`, `write-storyboard`, `write-script`, mẫu `05b_VOICE_PRODUCTION` (mỗi câu một tệp, khoảng nghỉ) và rà soát độc lập mã

**Status:** ✅ Done (2026-12-04)
**Task type:** Review
**Reasoning demand:** Medium — chi tiết sau thiết kế ở EPIC-041A
**Readiness:** Ready — B, C, D, E xong
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🟡 — xác định ở EPIC-041A
**Size:** M — ước lượng lại ở EPIC-041A
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041B..E

---

## 1. Context and problem

### 1.1 Context
Một bước của [PRO-013](../../../proposal/PRO-013.md) §4. Hợp đồng chi tiết viết ở EPIC-041A.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRO-013 §1 | Xem PRO-013 §1 | D-212, CR-5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-013](../../../proposal/PRO-013.md) | §2, §4 | Authoritative | Accepted 2026-12-04 |
| [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) | v0.3 §4, §8, §9 | Authoritative | 2026-12-04 |

### 1.4 Scope
- **In-scope:** cập nhật `USAGE`, `TUTORIAL`, kỹ năng `use-vidkit`, `write-storyboard`, `write-script`, mẫu `05b_VOICE_PRODUCTION`; một vòng rà soát độc lập mã B, C, D, E và sửa phát hiện.
- **Out-of-scope:** gỡ `scenes.json` (EPIC-041G); video thật khác.
- **Invariants to preserve:** đường `scenes.json` chạy như cũ; mọi `VK-nn` mức B có test.

## 2. Evaluation criteria
Dùng D-212, CR-5 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. Tài liệu `USAGE`, `TUTORIAL`, kỹ năng `use-vidkit`, `write-storyboard`, `write-script`, mẫu `05b_VOICE_PRODUCTION` (mỗi câu một tệp, khoảng nghỉ) và rà soát độc lập mã (D-212, CR-5). Chi tiết: §4.2.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của PRO-013; tài liệu theo D-212; rà soát độc lập theo `vidkit-code-rules.md` §7.
- **Rationale:** PRO-013 §4.
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | tài liệu và kỹ năng | Ghi một tệp mỗi câu, khoảng nghỉ bằng giây, đường `timeline.json` | Năm tệp sửa |
| 2 | tác tử rà soát mới | Đọc SPEC, SAD, quy tắc mã, thiết kế; báo chặn / cần sửa / nhỏ | 2 chặn, 7 cần sửa, 4 nhỏ |
| 3 | mã và test | Sửa phát hiện, thêm test hồi quy | Toàn bộ test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** thiết kế EPIC-041A chưa duyệt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/write-script`, `write-storyboard`, `05b_VOICE_PRODUCTION.template.md`, `TUTORIAL.md` | một tệp mỗi câu (D-212), §5c |
| `tools/vidkit/vidkit/project/impl/` | `sound_ids.py` mới; sửa theo rà soát |
| `tools/vidkit/tests/` | 8 test mới, 4 mục `KNOWN_DEFECTS` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py --full` | exit 0 | log chạy | Xanh (xem Notes) |
| 1 | `python3 .github/scripts/check_docs.py` | OK | log chạy | OK |

- **Independent review:** một tác tử mới (2026-12-04), độc lập ngữ cảnh, không độc lập họ mô hình (quy tắc mã §7.2); chưa chạy test tích hợp và không dựng video.

## Notes (written when done)
Phát hiện và xử lý (`B` chặn, `N` cần sửa, `M` nhỏ):
- **B1** guard đỏ vì thiếu `KNOWN_DEFECTS`: đã thêm 4 mục. **B2** `sound` dạng đường dẫn hỏng `video-sound` và bỏ qua `LINT-SFX-*`: thêm `sound_ids.py` (`logical_id`, `names_cue`), dùng ở `scene_sound_report` và `project_audio_planner`; test hồi quy.
- **N3** thiếu test đặt âm thanh: 3 test (ranh giới cảnh, nền qua hai cảnh, hai mức một tiếng). **N4** phụ đề cũ còn lại: không có chú thích thì xóa tệp cũ và báo lỗi có cách sửa. **N5** manifest thiếu âm thanh: thêm `sound` và sổ tài sản (M13). **N7** dấu `.hash` còn sau mix hỏng: xóa trước khi mix, test hồi quy. **N8** không có track giọng: lỗi rõ. **M10** `ffprobe` âm thanh: `utf-8`, hết giờ 120 s. **M12** `inputs.timeline` rỗng: coi như không có.
- **Để lại, ghi ở `timeline.md` §9:** N6 (`loop` của nền chưa có tác dụng; nền chạy thêm `fade_out`), N9 (`TimelineVideoBuilder` nhận `ProjectSceneBuilder` cụ thể; cổng `SceneGraphBuilder` chưa khai `subtitle_setup`), M11 (chỉ `.mp3`).
- **Không kiểm:** người rà không chạy test tích hợp; tôi chạy toàn bộ bộ test sau khi sửa. Người rà cũng không so giản đồ JSON với bảng khóa (hai chiều).
