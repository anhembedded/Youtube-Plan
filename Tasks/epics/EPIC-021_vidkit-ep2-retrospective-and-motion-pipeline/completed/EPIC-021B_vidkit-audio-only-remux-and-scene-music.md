# EPIC-021B — Cài đặt chế độ `--audio-only` remux nhanh và nhạc nền nối cảnh trong `vidkit`

**Status:** ✅ Done (2026-11-24)
**Task type:** Execution
**Reasoning demand:** Medium — Cài đặt trên nền thiết kế và hợp đồng đã được `EPIC-021A` (`D-154`) khóa sẵn, tuân thủ chặt DI và viết đủ 4 tầng kiểm định.
**Readiness:** Ready — Đủ 7 cổng `DoR-1..DoR-7` sau khi `EPIC-021A` khóa `VK-85`, `VK-86` và `D-154`.
**Source:** Hậu kiểm Tập 2 (`VP-016_en`, `663 s` render lại khi chỉ đổi nhạc/dB và lỗi reset ở `6:29`), 2026-11-24.
**Risk:** 🟡 — Lỗi đồng bộ hoặc sai định dạng container/stream khi remux `ffmpeg -c:v copy` sẽ gây lệch tiếng–hình hoặc mất stream AAC.
**Size:** M — Sửa `project` và `media` kèm unit/module/integration tests (`VK-85`, `VK-86`).
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-021A](../completed/EPIC-021A_design-vidkit-ep2-upgrades.md), [D-154](../../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md).

---

## 1. Context and problem

### 1.1 Context
Khi phối nhạc Tập 2, mỗi lần đổi bài BGM hoặc chỉnh `below_db` từ `6` lên `3`, `vidkit video-make` phải dựng lại toàn bộ 12.803 khung hình (~`11 phút`). Ngoài ra, `ProjectAudioPlanner._one_music` reset bài nhạc về `0:00` mỗi lần scene mới khai báo `"music"`, buộc người dựng phải gán thủ công số giây `"until": 398.5` trên `SC-1`.

### 1.2 Core problems (`PRB-1`, `PRB-2`)
Xem phân tích chi tiết `PRB-1` và `PRB-2` tại [EPIC-021A](../completed/EPIC-021A_design-vidkit-ep2-upgrades.md#12-core-problems-prb-1prb-4).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md` | `#2 Quyết định thiết kế` (`VK-85`, `VK-86`) | Authoritative | Khóa 2026-11-24 |
| `tools/vidkit/docs/SPEC.md` | `VK-85`, `VK-86` (`#L144-L145`) | Authoritative | `v0.5` |
| `tools/vidkit/docs/modules/project.md` | `AudioPlanner`, `MediaRemuxer` (`#L69-L70`) | Authoritative | `v0.2` |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | `add_make_arguments`, `run_video_make` (`#L40-L150`) | Reference | Hiện hành sau `EPIC-016` |
| `tools/vidkit/vidkit/project/impl/project_audio_planner.py` | `ProjectAudioPlanner._scene_music`, `_one_music` (`#L103-L130`) | Reference | Hiện hành |

### 1.4 Scope
- **In-scope:** Thêm cổng `MediaRemuxer` (`media/contracts/`) + `FfmpegRemuxer` (`media/impl/`), thêm `--audio-only` vào `MakeOptions` + `video_make_cli.py` (kiểm tra tồn tại `.mp4` sẵn có & khớp độ dài trong 1 khung, trộn audio mới rồi remux `-c:v copy` và ghi manifest); mở rộng `SceneMusicSpec` & `ProjectAudioPlanner` hỗ trợ `"until": {"scene": "SC-n", "at": ...}` và `"continue": true`; viết test đơn vị/mô-đun/tích hợp + cập nhật `USAGE.md`.
- **Out-of-scope:** Không thay đổi `fx/`, `core/` hoặc quy chuẩn kênh.
- **Invariants to preserve:** Tuân thủ `.agents/rules/vidkit-code-rules.md` (≤ 400 dòng/tệp, ≤ 40 dòng/hàm, DI qua hàm khởi tạo, mọi lớp có hành vi kế thừa `abc.ABC` trong `contracts/`, lỗi là lớp con `VidkitError`); tệp không bật `--audio-only` hay `until` theo cảnh cho kết quả y hệt trước đây.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tốc độ phối lại audio khi giữ nguyên video (`--audio-only`) | Đo thời gian thật trên `VP-016_en`: `< 30 s` (giảm > 90% so với `663 s`) với `AU-1`..`AU-5` PASS | PRB-1 |
| CR-2 | Nhạc nối cảnh không reset & 4 tầng test xanh | `python3 tools/vidkit/run_tests.py` PASS; test chứng minh nối cảnh không reset đầu track và remux khớp độ dài | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Lệnh `vidkit video-make <proj> --audio-only` mix lại audio và remux với luồng video sẵn có trong `< 30 s` trên `VP-016_en`, kiểm soát chặt điều kiện thiếu tệp video gốc hoặc lệch thời lượng bằng `VidkitError` (PRB-1, CR-1, O2).
- [ ] 2. `ProjectAudioPlanner` hỗ trợ `"until": {"scene": "SC-n", "at": ...}` / nhạc liên tục qua ranh giới cảnh mà không reset về `0:00` (PRB-2, CR-2, D-100).
- [ ] 3. Toàn bộ test unit, module, integration (`run_tests.py`), kiểm tra thiết kế cùng tài liệu (`modules/project.md`, `USAGE.md`) xanh (CR-2, D-069, D-075).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Cài đặt `MediaRemuxer` (`media/contracts/remuxer.py`) + `FfmpegRemuxer` (`media/impl/ffmpeg_remuxer.py`) chạy `ffmpeg -i video_in -i audio_in -c:v copy -c:a aac -map 0:v:0 -map 1:a:0 -shortest`; nối vào `StandardMakeCommand` khi `options.audio_only=True`; mở rộng `SceneFileReader` + `ProjectAudioPlanner._one_music` phân giải `until` theo `spans[target_scene].start + resolver.at(...)` và bỏ qua khởi tạo cue trùng khi `continue=True`.
- **Rationale:** Giữ đúng chiều phụ thuộc (`media` cài cổng, `project` nối dây), tốc độ remux chỉ vài giây thay vì render lại 12.803 khung hình.
- **Decision / authority reference:** [D-154](../../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md) (`VK-85`, `VK-86`) và [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/media/contracts/remuxer.py` & `media/impl/ffmpeg_remuxer.py` | Tạo cổng `MediaRemuxer` và bộ cài `FfmpegRemuxer` (≤ 400 dòng, ≤ 40 dòng/hàm, doctest) | Remux giữ nguyên video stream & thay audio mới |
| 2 | `tools/vidkit/vidkit/project/models/options.py` & `project/impl/video_make_cli.py`, `command_wiring.py` | Thêm `audio_only: bool = False`, luồng `--audio-only` mix audio mới + remux + cập nhật manifest | Chạy `--audio-only` trên `.mp4` sẵn có dưới 30s |
| 3 | `tools/vidkit/vidkit/project/models/scene_model.py`, `scene_file_reader.py`, `project_audio_planner.py` | Hỗ trợ `until` dạng `{"scene": "SC-n", "at": ...}` và `continue: true` | Không còn reset đầu track khi chuyển cảnh |
| 4 | `tools/vidkit/tests/` (`unit`, `module`, `integration`) & `tools/vidkit/docs/USAGE.md` | Thêm test định danh `VK-85`, `VK-86` + chạy kiểm thử trên `VP-016_en` | Toàn bộ test & tài liệu xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `ffmpeg` báo lệch 1–2 frame ở audio AAC sau remux, kiểm tra dung sai 1 khung của `ProbeFactsChecker` và căn `-shortest` an toàn; nếu thiếu `.mp4` cũ, ném `VidkitError` hướng dẫn chạy không có `--audio-only`.
- **Stop conditions:** Dừng ngay nếu: (1) remux làm hỏng stream H.264 hoặc mất `AU-1..AU-5`; (2) `test_dependencies.py` báo vi phạm chiều nhập mô-đun; (3) file vượt ngưỡng 400 dòng mà chưa tách lớp gọn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/` (`contracts/remuxer.py`, `impl/ffmpeg_remuxer.py`) & `project/` | Mã nguồn cho `VK-85`, `VK-86` |
| `tools/vidkit/tests/` & `tools/vidkit/docs/USAGE.md` | Test 4 tầng và tài liệu lệnh `--audio-only` / `until` theo cảnh |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `.\vidkit.cmd video-make Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/produce/VP-016_en --audio-only` | Hoàn tất `< 30 s`, giữ nguyên luồng H.264 cũ, `AU-1`..`AU-5` PASS | Not done | Not done |
| 2 | `python -m unittest tools/vidkit/tests/module/project/test_project_audio_planner.py` | Nhạc qua ranh giới cảnh không reset, báo lỗi rõ nếu cảnh đích sai | Not done | Not done |
| 3 | `python tools/vidkit/run_tests.py` và `python .github/scripts/check_docs.py --skip-tests` | Kiểm định `vidkit` (ngoài sai lệch subpixel FreeType sẵn có đã ghi ở `fx/README.md`) và tài liệu 0 lỗi | Not done | Not done |

- **Independent review:** Chuyển cho [EPIC-021F](EPIC-021F_independent-vidkit-and-ep2-pilot-review.md) sau khi hoàn tất.

## Notes (written when done)
Chưa thực hiện — điền kết quả kiểm chứng khi đóng task.
