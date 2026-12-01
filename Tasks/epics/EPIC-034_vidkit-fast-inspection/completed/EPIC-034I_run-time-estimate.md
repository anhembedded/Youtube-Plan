# EPIC-034I — Lệnh dựng báo trước thời gian chạy

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** Medium — ước lượng từ lịch sử và lần vẽ thử, đo sai số trên dự án thật.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034H (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — ước lượng lệch nhiều làm chọn sai mức chất lượng.
**Size:** M — sổ thời gian, ước lượng, đo.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034H](../completed/EPIC-034H_audio-as-text.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.7

---

## 1. Context and problem

### 1.1 Context
`video-build` không cho biết trước sẽ chạy bao lâu ở `preview`, `sample` hay `final`; chỉ in thời gian từng pha sau khi chạy.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết trước lệnh dựng chạy bao lâu | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.7, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `StandardBuildCommand.run`, `_deliver`, dòng `phase ...` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | bước dựng | Reference | `25e4c695` |
| `tools/vidkit/vidkit/render/contracts/stopwatch.py` | `Stopwatch` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `project/contracts/` (`RunEstimator`, `RunHistory`), `project/impl/` (ước lượng, sổ `build/run-times.jsonl`); `RunEstimate`; `--estimate-only` ở `video-build` và `video-make`; khóa `estimate`; test; tài liệu. `tools/vidkit/docs/modules/project.md`. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4.
- **Out-of-scope:** làm dựng nhanh hơn.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chính xác để chọn mức chất lượng | `history` sai số dưới 30% trên hai dự án, hai mức chất lượng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `video-build` và `video-make` in ước lượng và ghi khóa `estimate`; `--estimate-only` không ghi tệp nào (CR-1).
- [x] 2. Bảng ước lượng và thời gian thật (hai dự án, hai mức) trong Notes; `history` dưới 30%.
- [x] 3. SPEC `VK-112` mốc `B`; USAGE §2 và hướng dẫn `use-vidkit` có cờ, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.7: sổ `<project.output>/run-times.jsonl` với `encoder` thật và tên pha như dòng `phase ...`; `history` nhân tỉ lệ khung và tiến trình; `sample` vẽ trong bộ nhớ 3 khung không có lớp chuyển động, `motion render`, `audio mix`, mã hóa là `null` khi chưa có lịch sử; `--estimate-only` không dựng chuyển động, không ghi tệp nào.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.7; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/contracts/`, `project/impl/`, `project/models/`, `DATA_ALLOWLIST` | `RunHistory` (đọc, thêm dòng ở `project.output`), `RunEstimator` (`history`, `sample`), `RunEstimate` | Hai cách ước lượng |
| 2 | `video_build_cli.py`, `video_make_cli.py` | Chọn bộ mã hóa thật trước; in ước lượng trước pha vẽ; ghi khóa `estimate`; ghi sổ khi dựng xong; `--estimate-only` thoát 0 không ghi gì | Ước lượng hiện ra |
| 3 | Test | Lịch sử giả cho đúng phép nhân; `--estimate-only` (kể cả dự án có `motions`) không ghi tệp nào; `encoder` ghi bộ mã hóa thật; khung JSON | Ca của D-191 §3.10 |
| 4 | Dự án thật | Hai dự án, mỗi dự án hai mức chất lượng: ước lượng và thời gian thật | Bảng sai số trong Notes |
| 5 | `tools/vidkit/docs/SPEC.md` hàng `VK-112`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 6 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 7 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Sai số `history` vượt 30% trên một trong hai dự án (báo Planner xem lại cách ước lượng, kèm số đo). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python examples/sample-video/prepare.py` (tạo ảnh và clip của dự án mẫu, Git bỏ qua), rồi `cd tools/vidkit && python -m vidkit video-build examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --estimate-only --json` | Khóa `estimate`; không tệp mới trong `build/` | `tests/integration/test_video_build_estimate.py` (2026-12-01): `--estimate-only` thoát 0, danh sách tệp không đổi, khóa `estimate` có `seconds`, `method`, `parts` | Pass |
| 2 | `cd tools/vidkit && python run_tests.py`; dựng hai dự án thật | Bốn mức đạt; bảng sai số | Bảng trong Notes; unit 356 đạt; module 824: 1 lỗi có sẵn (`DL-3`); integration 88: 3 lỗi có sẵn (`DL-3`); regression 46 đạt | Pass cho `history` (4 phép đo dưới 30%); bốn mức chưa sạch vì `DL-3` có sẵn |
| 3 | `grep -n "estimate-only" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | USAGE §2 hàng `video-build` và `.agents/skills/use-vidkit/SKILL.md` bước 5 có `--estimate-only` | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.7: `RunEstimate` (thêm vào `DATA_ALLOWLIST`, Q-045), `RunHistory`/`JsonlRunHistory`, `RunEstimator`/`StandardRunEstimator` (`history`, `sample`), `choose_codec` tách khỏi `make_encoder` để ước lượng dùng bộ mã hóa thật, `--estimate-only` ở `video-build` và `video-make` (video-make chỉ kiểm đầu vào rồi ước lượng, bỏ bước phụ đề vì nó ghi tệp), khóa `estimate`, sổ `<output>/run-times.jsonl` ghi sau mỗi lần dựng. Sai số đo là ước lượng so với `video-build total` thật.
- **Bảng sai số** (máy này, 2026-12-01, `libx264`, lần 1 chưa có lịch sử nên là `sample`, lần 2 là `history`; ước lượng trừ thật chia thật):

| Dự án | Mức | `sample`: ước / thật | `history`: ước / thật |
| :--- | :--- | :--- | :--- |
| `VP-021_en` (5336 khung) | `preview` | 288 s / 140,3 s (+105%) | 140 s / 128,6 s (+8,9%) |
| `VP-021_en` | `sample` | 1931 s / 1253 s (+54%) | 1252 s / 1278 s (-2,0%) |
| `VP-011_en` | `preview` | 165 s / 19,6 s (+743%) | 18 s / 18,7 s (-3,9%) |
| `VP-011_en` | `sample` | 542 s / 119,6 s (+353%) | 118 s / 120,5 s (-2,1%) |

  `history` đạt đích dưới 30% trên cả hai dự án, hai mức (đích là của thiết kế, không phải số đo; `VP-021_en` và `VP-011_en` đều ở cùng một máy, mỗi ô một lần đo: không có độ lặp). `sample` đo được lệch rất lớn về phía thừa (+54% đến +743%), đúng như D-191 §3.7 chỉ cho ghi sai số của nó. Nguyên nhân nghi ngờ, chưa kiểm: mỗi khung mẫu vẽ lạnh (nạp và co ảnh lần đầu), trong khi khi dựng thật ảnh được giữ trong bộ nhớ; có thể sửa bằng cách vẽ khung khởi động trước khi đo (việc của Planner).
- **Ngoài kế hoạch:** (1) vẽ khung mẫu ở tiến trình cha khi OpenCV đã nạp làm `ParallelSceneRenderer` treo (fork sau khi cha dùng luồng OpenCV), nên bộ ước lượng ép OpenCV một luồng trước khi vẽ mẫu. (2) Khớp lịch sử thêm cỡ khung `size` ngoài `quality` và `encoder` của D-191 §3.7, vì `--draft-scale` đổi cỡ. (3) Ba test cũ đổi ở chỗ nối dây (thêm `FakeRunEstimator`, thêm `codec=None` vào một lambda `make_encoder`), kết quả không đổi; `FakeRunEstimator` ở `tests/fakes/doubles.py`.
- **Cập nhật 2026-12-01 (sau rà K): nguyên nhân tìm ra và đã sửa.** Hàng `DL-3` FLAG sai vì `FfmpegSubtitleExtractor` đọc lại phụ đề không có `-copyts`: AAC khởi động làm mốc container là -0,021 s và ffmpeg 6.1.1 dời mọi cue +21 ms. Sửa kèm test hồi quy; bốn mức chạy lại: unit 356, module 828, integration 88, regression 47, đều đạt (`OPENCV_FOR_THREADS_NUM=1`). Đoạn dưới là trạng thái trước khi sửa.
- **Test có sẵn đang lỗi, không do task này (đã hết):** 4 test lỗi vì hàng `DL-3` (`first difference at cue 1`) FLAG làm `video-build`/`video-make` thoát 1 (`test_json_output.test_video_make_json_has_rows_sheets_video_and_manifest`, `test_mkv_delivery` hai test, `test_sample_project` một test); cũng FLAG trên bản chưa sửa (kiểm bằng stash). Cần Planner xem. Máy này thiếu OpenCV lúc đầu nên mức `preview` và `final` lỗi; đã cài `opencv-python-headless`. Với OpenCV, `tests/module/render/test_parallel` treo khi chạy cùng cả bộ vì tiến trình test đã dùng luồng OpenCV rồi fork; chạy bộ với `OPENCV_FOR_THREADS_NUM=1` thì qua.
- Chưa kiểm: dự án có `motions` ở máy thật (máy này thiếu Node.js; `VP-022_en` chỉ ước lượng `sample` ra 425 s, không dựng); mức `final`; máy có bộ mã hóa phần cứng (`encoder` ghi `libx264`).
- Rà độc lập: chờ EPIC-034K.
