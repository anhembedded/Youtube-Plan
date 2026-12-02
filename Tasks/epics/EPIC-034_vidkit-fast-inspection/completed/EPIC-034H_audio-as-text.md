# EPIC-034H — Âm thanh thành bảng chữ theo cảnh: độ to, khoảng lặng, cue, giọng so nhạc

**Status:** ✅ Done (2026-12-01)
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
| 1 | `cd tools/vidkit && python -m vidkit video-sound ../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en --json` | Khóa `sound` có mỗi cảnh; cue phân loại đúng (nhạc và tiếng động chung thư mục) | `python -m vidkit video-sound .../VP-021_en --json` (2026-12-01): khóa `sound` có đủ 15 cảnh `SC-1` đến `SC-15`, mỗi cảnh có `lufs`, `peak_dbfs`, `voice_mean_db`, `music_mean_db`, `voice_over_music_db`, `silences`, `cues`; cue phân loại đúng (`BGM-22`, `BGM-19` là music, `SFX-12`, `SFX-25`, `SFX-28` là sfx, `voice_en.wav` là voice) dù nhạc và tiếng động chung thư mục; không phát hiện nào. Test `tests/module/project/test_video_sound.py` (12 ca), `tests/integration/test_video_sound_cli.py` | Pass |
| 2 | `cd tools/vidkit && python run_tests.py`; so `video-review` trên một dự án thật | Bốn mức đạt; lệch < 1 LU | `run_tests.py` (nạp raqm): unit 352, module 820, integration 83, regression 46 đạt. `lufs` cả video của `video-sound` trên `VP-021_en` -14,4 LUFS; `video-review` trên `who-controlled-the-village.mp4` (bản dựng ngày 2026-11-27) `AU-1` -14,6 LUFS: lệch 0,2 LU, dưới 1 LU | Pass |
| 3 | `grep -n "video-sound" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | `grep video-sound` USAGE.md (hai chỗ) và `use-vidkit/SKILL.md`: có dòng; `VK-110` mốc `B`; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.5: `MediaMeter.levels_between` và `mean_between` (hợp đồng, `FfmpegMeter`, `FakeMeter`; doctest của `MediaMeter` sửa); `video-sound` (`video_sound_cli.py`, `scene_sound_report.py`); `SceneSound` và `SoundOptions` (thêm vào `DATA_ALLOWLIST`, Q-045); `SoundCommand` ở hợp đồng lệnh; ba lần trộn vào `<output>/sound/`; khóa `sound` qua `Reporter.record_data` của D; `SOUND-UNDER`, `SOUND-SILENCE` mức `warning`, thoát 0. Không đụng video, manifest hay bản rà.
- Số đo trên `VP-021_en` (15 cảnh, 2026-12-01; lệnh 33,7 giây gồm cả ba lần trộn và dựng cảnh): hiệu giọng trừ nhạc `voice_over_music_db` từ -2,0 (SC-15) đến 7,8 dB (SC-9); mục `music` xin 4 dB (`below_db: 4`), nên lệch lớn nhất so với mức xin là 6,0 dB (SC-15). Từ đó biên mặc định `under_margin_db` = 6 dB (USAGE §5 ghi nguồn). Cận dưới `bed_below_db` của gói AMN-13 là -10 dB (không phải 26 như mặc định của lớp `NichePack`), nên `SOUND-UNDER` không bắt cảnh nào của dự án này (ngưỡng -16 dB).
- Lệch nhỏ, ghi để rà K đọc:
  - Khoảng lặng của `SOUND-SILENCE` đo trên tệp trộn đủ (điều người nghe nghe), không trên tệp giọng: nhạc nền che khoảng lặng của giọng, như hàng `AU-4`. Cảnh có giọng là cảnh có `voice_mean_db` cao hơn `silence_noise_db` của hồ sơ rà.
  - Một cue không có `seconds` (giọng, nhạc nền chạy hết video, tiếng động không khai độ dài) được coi là phát đến hết video, nên nó xuất hiện trong `cues` của mọi cảnh sau điểm bắt đầu của nó; tiếng động ngắn thật chỉ hiện đúng cảnh nếu có `seconds` hay `until`.
  - `levels_between` trên đoạn im trả về -70 LUFS (sàn của ebur128), không phải `None` như `levels` của cả tệp khi không đo được; `mean_between` trả `None` khi im.
  - Dự án mẫu `VP-901_en` cho một `SOUND-SILENCE` ở SC-3 từ 20,4 s đến 23,4 s vì tệp giọng mẫu ngắn hơn video: đúng với dữ liệu, không phải lỗi của lệnh.
  - `lufs` khác `AU-1` 0,2 LU vì bản dựng `.mp4` ngày 2026-11-27 được trộn từ tệp cảnh cũ hơn; không có bản dựng mới hơn để so cùng đầu vào.
- Chưa kiểm: một dự án có `sounds` bằng `music_dir` và nhiều mục `music` chồng nhau (chỉ có test với tệp giả cho phân loại); cảnh im thật trên dự án thật (chỉ có test với số giả và đoạn im nhân tạo).
- Chạy test cần `PYTHONUTF8=1` và nạp raqm; tầng test vẫn tạo `build-manifest.json` trong `VP-022_en`, đã xoá. Thư mục `build/sound/` của `VP-021_en` (ba tệp wav lớn, Git bỏ qua) đã xoá sau khi đo.
- Rà độc lập sớm C đến H (2026-12-01, phiên mới chỉ đọc; không thay EPIC-034K): H đạt kèm 1 lỗi lớn và vài lỗi nhỏ. Đã sửa: cue không có `seconds` bị coi là phát đến hết video, nên trên `VP-001_en` tiếng động của SC-1 hiện ở SC-2 đến SC-8 (SC-8 liệt kê khoảng 25 cue): nay cue kết thúc khi tệp của nó hết (độ dài hỏi ffprobe qua `ToolRunner`), cue lặp hay không đo được thì đến hết video; trên `VP-001_en` còn 3 đến 6 cue mỗi cảnh. USAGE ghi: so `AU-1` với bản dựng cũ hơn (không cùng đầu vào), và cận dưới `bed_below_db` -10 dB của hai gói thật khiến `SOUND-UNDER` gần như không bắt. Chưa sửa (ghi nhận): `SOUND-SILENCE` cho 5 cảnh báo ở đuôi cảnh của `VP-001_en` (khoảng 0,9 giây, có thể là nhịp bình thường). Ghi chú cũ "cue không có `seconds` chạy đến hết video" ở trên đã được thay bằng cách sửa này.
- Rà độc lập: chờ EPIC-034K.
