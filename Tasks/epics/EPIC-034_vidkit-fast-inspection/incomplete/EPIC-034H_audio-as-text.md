# EPIC-034H — Âm thanh thành bảng chữ theo cảnh: độ to, khoảng lặng, cue, giọng so nhạc

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — dùng lại bộ trộn và bộ đo, thêm đo theo đoạn.
**Readiness:** Blocked — chờ owner trả lời Q-045 (`SceneSound`, `SoundOptions`); hợp đồng đủ DoR.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — số đo theo cảnh lệch tệp trộn thật.
**Size:** M — một lệnh, một khóa JSON.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); Q-045; thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.5

---

## 1. Context and problem

### 1.1 Context
Hàng `AU-` của `video-review` đo âm thanh cả video và cần video đã dựng; `video-pacing` chỉ đo nhịp giọng. Người không nghe được cần bảng chữ theo cảnh để kiểm trước khi dựng.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không nghe được thì không kiểm được âm thanh trước khi dựng | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.5, §3.8, §3.9, §3.10 | Authoritative | 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `compose_video`, `StandardBuildCommand._deliver` (dòng 250 đến 262: `SoundMixer.mix`) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | `MediaMeter`, `FfmpegMeter.levels`, `silence` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/models/review.py` | `ReviewProfile.silence_seconds`, `silence_noise_db` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/niche_pack.py` | `bed_below_db` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `MediaMeter.levels_between` và cài ở `FfmpegMeter` (và giả trong `tests/fakes/`); `project/impl/video_sound_cli.py`; `SceneSound`, `SoundOptions`; đăng ký lệnh; khóa `sound`; `SOUND-UNDER`, `SOUND-SILENCE`; test; tài liệu.
- **Out-of-scope:** nghe thay người, nhận diện giọng (`VO-1` vẫn là việc của người, D-186).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khớp với tệp trộn thật | Độ to cả video lệch số đo `AU-` dưới 1 LU | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-sound` in khóa `sound` theo cảnh như D-191 §3.5, kèm `SOUND-UNDER` và `SOUND-SILENCE` theo ngưỡng của gói và hồ sơ rà (CR-1).
- [ ] 2. Trên một dự án thật, độ lệch với `AU-` của `video-review` ghi trong Notes.
- [ ] 3. SPEC `VK-110` mốc `B`; USAGE §2 và hướng dẫn `use-vidkit` có lệnh, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.5: `video-sound` trộn ba lần (đủ, giọng, nhạc) vào `build/sound/`, đo từng cảnh, khóa `sound`, ngưỡng lấy từ gói và hồ sơ rà.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.5; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `qa/contracts/review.py`, `media/impl/ffmpeg_meter.py`, `tests/fakes/` | `levels_between(path, start, end) -> Levels` | Đo một đoạn |
| 2 | `project/impl/video_sound_cli.py` | Dựng cảnh không vẽ, lọc cue theo loại, trộn ba lần, đo từng cảnh, chia khoảng lặng, ghi khóa `sound` và phát hiện; chế độ chữ in bảng | Bảng theo cảnh |
| 3 | `cli.py`, `options.py` | Đăng ký `video-sound` | Lệnh chạy |
| 4 | Test | Tổng khớp `AU-` của `video-review` trong 1 LU trên cùng dự án; cảnh không giọng hay không nhạc không có `SOUND-UNDER`; không đụng video hay manifest | Ca của D-191 §3.10 |
| 5 | `tools/vidkit/docs/SPEC.md` hàng `VK-110`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 6 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 7 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Cue không cho biết loại (giọng, nhạc, tiếng động) mà không đổi `SoundCue` (dừng, báo Planner). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python -m vidkit video-sound <dự án mẫu> --json` | Khóa `sound` có mỗi cảnh | Not done | Not done |
| 2 | `cd tools/vidkit && python run_tests.py`; so `video-review` trên một dự án thật | Bốn mức đạt; lệch < 1 LU | Not done | Not done |
| 3 | `grep -n "video-sound" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
