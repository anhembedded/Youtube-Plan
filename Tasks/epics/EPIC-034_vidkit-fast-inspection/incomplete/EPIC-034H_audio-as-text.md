# EPIC-034H — Âm thanh thành bảng chữ theo cảnh: độ to, khoảng lặng, cue, giọng so nhạc

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — dùng lại bộ trộn và bộ đo, thêm đo theo đoạn.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034C (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — số đo theo cảnh lệch tệp trộn thật.
**Size:** M — một lệnh, một khóa JSON, hai phương thức đo.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034C](../completed/EPIC-034C_environment-doctor.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.5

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
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.5, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `compose_video`, `StandardBuildCommand._deliver` (dòng 250 đến 262: `SoundMixer.mix`) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | `MediaMeter`, `FfmpegMeter.levels`, `silence` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/models/review.py` | `ReviewProfile.silence_seconds`, `silence_noise_db` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/niche_pack.py` | `bed_below_db` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py` | `FfmpegSoundMixer` (dòng 38 đến 46: `loudnorm` khi có `loudness`) | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/video_project.py` | `voice`, `music`, `music_dir` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/project_audio_planner.py` | `plan_sounds`, `_bed` (`mean_db`) | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `MediaMeter.levels_between` và `mean_between` (hợp đồng, `FfmpegMeter`, giả trong `tests/fakes/`); `project/impl/video_sound_cli.py`; phân loại cue theo tệp cảnh (`voice`, `music`, tên `<m.id>_`, tên `<sfx.id>_`), không theo thư mục; `SceneSound`, `SoundOptions` và `DATA_ALLOWLIST`; đăng ký lệnh ở `cli.py`, `options.py`; khóa `sound` (qua `record_data`); `SOUND-UNDER`, `SOUND-SILENCE`; `tools/vidkit/docs/modules/qa.md`, `modules/project.md`; test; tài liệu. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4. Số đo trên `VP-021_en` chạy ở thư mục làm việc chính của repo: giọng và phụ đề của nó (`voice_en.wav`, `subtitles_en.srt`) không có trong worktree.
- **Out-of-scope:** nghe thay người, nhận diện giọng (`VO-1` vẫn là việc của người, D-186).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khớp với tệp trộn thật | Độ to cả video lệch số đo `AU-` dưới 1 LU | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-sound` in khóa `sound` theo cảnh như D-191 §3.5, kèm `SOUND-UNDER` và `SOUND-SILENCE` theo ngưỡng của gói và hồ sơ rà (CR-1).
- [ ] 2. Trên một dự án thật, độ lệch với `AU-` của `video-review` ghi trong Notes.
- [ ] 3. SPEC `VK-110` mốc `B`; USAGE §2, `modules/qa.md`, `modules/project.md` và hướng dẫn `use-vidkit` có lệnh, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.5: `video-sound` trộn ba lần vào `<output>/sound/` (tệp đủ có `built.loudness`, hai tệp phụ không chuẩn hóa); cue phân loại theo tệp cảnh (`voice`, `music` hay tên `<m.id>_`, tên `<sfx.id>_`), không theo thư mục; `voice_over_music_db` là hiệu hai `mean_db`; `SOUND-UNDER` cần giọng trên `silence_noise_db` và trừ biên `under_margin_db` đo từ `VP-021_en`; `SOUND-*` mức `warning`, thoát 0 trừ khi lỗi.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.5; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `qa/contracts/review.py`, `media/impl/ffmpeg_meter.py`, `tests/fakes/` | `levels_between(path, start, end) -> Levels`, `mean_between(path, start, end) -> float | None` | Đo một đoạn |
| 2 | `project/impl/video_sound_cli.py` | Dựng cảnh không vẽ; phân loại cue theo tệp cảnh; trộn ba lần; đo từng cảnh; chia khoảng lặng; ghi khóa `sound` và phát hiện; chế độ chữ in bảng | Bảng theo cảnh |
| 3 | `project/models/`, `cli.py`, `options.py`, `DATA_ALLOWLIST` | `SceneSound`, `SoundOptions`; đăng ký `video-sound` | Lệnh chạy |
| 4 | `VP-021_en` | Đo độ dao động `voice_over_music_db` giữa các cảnh; đặt mặc định `under_margin_db` và ghi nguồn số đo ở USAGE | Biên có nguồn |
| 5 | Test | Lệnh ffmpeg của hai tệp phụ không có `loudnorm`; phân loại cue khi `sounds` bằng `music_dir`; cảnh im không tính là có giọng; `lufs` cả video khớp `AU-` trong 1 LU; cảnh không giọng hay không nhạc không có `SOUND-UNDER`; doctest của `MediaMeter`; không đụng video hay manifest | Ca của D-191 §3.10 |
| 6 | `tools/vidkit/docs/SPEC.md` hàng `VK-110`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 7 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 8 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Một cue không khớp `voice`, `music`, mục `music` hay mục `sfx` nào của tệp cảnh (báo Planner). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python -m vidkit video-sound ../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en --json` | Khóa `sound` có mỗi cảnh; cue phân loại đúng (nhạc và tiếng động chung thư mục) | Not done | Not done |
| 2 | `cd tools/vidkit && python run_tests.py`; so `video-review` trên một dự án thật | Bốn mức đạt; lệch < 1 LU | Not done | Not done |
| 3 | `grep -n "video-sound" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
