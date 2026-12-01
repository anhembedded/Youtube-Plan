# EPIC-034K — Mã và hướng dẫn C đến J đạt rà độc lập

**Status:** ✅ Done (2026-12-01)
**Task type:** Review
**Reasoning demand:** Medium — rà mã bảy tính năng và các hướng dẫn, ngữ cảnh mới, chỉ đọc.
**Readiness:** Ready — C đến J xong (2026-12-01).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — lỗi mã hay hướng dẫn sai lọt vào quy trình làm video.
**Size:** M — nhiều tệp mã, có thể nhiều vòng.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034C](../completed/EPIC-034C_environment-doctor.md) đến [EPIC-034J](../completed/EPIC-034J_guides-and-workflows.md); thiết kế [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md) (D-191 do A viết)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập của `vidkit` (D-070). Đã có hai lần rà sớm (D ngày 2026-12-01 và C đến H cùng ngày, theo yêu cầu của owner, không thay K): mọi lỗi lớn đã sửa, 17 lỗi nhỏ chưa sửa nằm ở [README của epic §4a](../README.md); K đọc lại các mục đó và cả hai phần sửa. Bài học TASK-021 (2026-11-30): chạy trọn mức regression và so với lần chạy gốc, không chỉ đọc kết quả đã lọc.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi lọt qua khi người viết tự kiểm | Người viết không thấy lỗi của chính mình | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | toàn bộ | Authoritative | bản sau EPIC-034B |
| Commit của C đến J | diff | Authoritative | khi C đến J xong |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** rà mã, test, USAGE, các hướng dẫn; chạy trọn bốn mức test và so với lần chạy gốc; ghi biên bản trong tệp này.
- **Out-of-scope:** sửa (người viết sửa, rồi rà lại phần sửa).
- **Invariants to preserve:** người rà không sửa tệp nào ngoài biên bản; không tự chứng nhận..

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 lỗi chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản rà theo nhóm chặn, lớn, nhỏ; vòng cuối không còn lỗi chặn hay lỗi lớn (CR-1).
- [x] 2. Bốn mức test chạy trọn, kết quả so với lần chạy gốc, ghi trong biên bản.
- [x] 3. Người rà thử mỗi tính năng trên một dự án thật theo đúng câu trong hướng dẫn `use-vidkit`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà độc lập theo D-070 trong ngữ cảnh mới, chỉ đọc; mỗi vòng một biên bản trong tệp này.
- **Rationale:** người viết không tự chứng nhận việc của mình.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tệp ở §1.3 | Đọc, chạy lệnh kiểm, ghi phát hiện | Biên bản vòng 1 |
| 2 | Phần đã sửa | Rà lại | Biên bản vòng sau |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** người rà là người đã viết phần được rà.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Tệp này (biên bản) | Thêm biên bản từng vòng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc biên bản | Tiêu chí 1 đạt | Biên bản vòng 1 (0 chặn, 1 lớn) và vòng 2 (0 chặn, 0 lớn, 2 nhỏ) bên dưới | Pass |
| 2 | Đọc biên bản | Tiêu chí 2 đạt | Bảng so với `d54fbaa~1` ở vòng 1; vòng 2 chạy lại unit (356) và module (827) | Pass: hai mức chưa sạch vì lỗi `DL-3` có sẵn ở bản gốc, không do C đến J |
| 3 | Đọc biên bản | Tiêu chí 3 đạt | Nhật ký chạy từng tính năng trên `VP-021_en`, `VP-022_en` ở vòng 1 | Pass |

- **Independent review:** Đây là task rà.

## Biên bản vòng 1 (2026-12-01)
**Người rà:** một phiên mới, ngữ cảnh sạch, chỉ đọc (không phải người viết I hay J; người viết I và J không tự rà, stop condition của task). Giới hạn: độc lập về ngữ cảnh, không về mô hình (code rules §7.2). Biên bản gốc do phiên rà trả về dạng chữ vì công cụ ghi tệp của phiên đó bị từ chối; dưới đây là bản chép lại đầy đủ phần phát hiện.

**Kết luận:** PASS có điều kiện. 0 chặn, 1 lớn, 12 nhỏ. Không có gì làm hỏng đầu ra hay hạ cổng owner (D-119, D-186). Bốn mức test không khác lần chạy gốc.

| Mức | Test (nay / gốc `d54fbaa~1`) | Lỗi nay | Lỗi gốc | Có ở gốc? |
| :--- | :--- | :--- | :--- | :--- |
| unit | 356 / 352 | 0 | 0 | |
| module | 824 / 796 | 2 | 2 | cả hai: `test_json_output` hai test (`DL-3 FLAG`) |
| integration | 88 / 78 | 3 | 3 | cả ba: `test_mkv_delivery` hai test, `test_sample_project` một test |
| regression | 46 / 46 | 0 | 0 | không đổi (không đụng thư mục regression, `core`, `fx`, `scene`, `render`, `audio`) |

Chạy từng mức riêng với `OPENCV_FOR_THREADS_NUM=1`, Linux, Python 3.13, ffmpeg 6.1.1, OpenCV 5.1. `check_docs.py` không chạy xong (12 phút, bị dừng): không có kết quả guard từ phiên rà.

| ID | Mức | Phát hiện | Xử lý vòng 1 |
| :--- | :--- | :--- | :--- |
| F-01 | Lớn | Thiếu ca test bắt buộc D-191 §3.10 "`--estimate-only` không ghi tệp, kể cả dự án có `motions`" (chạy tay trên `VP-022_en` đúng); hàng SPEC `VK-110` ghi "khớp `AU-` trong 1 LU" mà test chỉ đo lại cùng tệp | Sửa: `test_estimate_only_wiring` (dự án có lớp chuyển động: `prepare` không gọi, không tệp mới, khung mẫu ngoài lớp chuyển động); SPEC `VK-110` ghi đúng điều được kiểm |
| F-02 | Nhỏ | `cv2.setNumThreads(1)` là trạng thái chung của tiến trình, hợp đồng `RunEstimator` không nói | Ghi nhận; chưa sửa (đổi hợp đồng) |
| F-03 | Nhỏ | `run-times.jsonl` có UTF-8 hỏng làm lệnh dựng đổ traceback | Sửa: đọc `errors="replace"`; test trong `test_estimate_only_wiring` |
| F-04 | Nhỏ | Ghi sổ lỗi `OSError` làm lần dựng xong thoát 1 | Sửa: cảnh báo, giữ mã thoát; test ở `test_delivery_commands` |
| F-05 | Nhỏ | `video-sound` ngoài Git in traceback ở chế độ chữ (`video_frame_cli.py` có sẵn cùng kiểu) | Ghi nhận |
| F-06 | Nhỏ | `video-doctor` ngoài Git không in hàng nào (đúng C-3 của §4a) | Ghi nhận; cần owner/Planner (D-191 chọn lệnh riêng để kiểm máy trước mọi dự án) |
| F-07 | Nhỏ | Ba test mức module chạy `ffmpeg` thật (6 lần thăm bộ mã hóa phần cứng) vì chỉ vá `make_encoder` | Sửa: vá `choose_codec` ở ba tệp test |
| F-08 | Nhỏ | Hợp đồng `levels_between` không nói đoạn im trả -70 LUFS | Ghi nhận |
| F-09 | Nhỏ | Ước lượng không báo thiếu Remotion; `history` có thể ước `motion render` gần 0 sau lần dựng nóng bộ đệm | Ghi nhận |
| F-10 | Nhỏ | Sai số `history` đo trên dựng lại không đổi, chưa đo sau khi sửa cảnh | Ghi nhận (Notes của I đã nói đo lại cùng dự án) |
| F-11 | Nhỏ | Ba câu hướng dẫn sai: (1) "mỗi phát hiện có `pointer`" (`LINT-GLYPH` của `motions` không có); (2) `review-video` bước 3 thiếu thư mục chạy; (3) hàng `08_FINAL_QC` đòi `video-doctor` không `FLAG` trong khi `ENV-3/7/8` luôn `FLAG` | Sửa (1), (2). (3) chờ owner quyết C-1 |
| F-12 | Nhỏ | `video-sound` tốn thời gian theo cảnh x độ dài (72 s trên `VP-021_en` khi máy bận) | Ghi nhận; không có đích thời gian |
| F-13 | Nhỏ | Ước lượng của `video-make` có lẽ thiếu bước rà (`quality checks`, `contact sheets` không được ghi sổ) | Ghi nhận; chưa đo |

Trong 17 lỗi nhỏ của README §4a: 10 vẫn còn (D-2, D-4, C-1, C-2, C-3, E-2, F-1, F-2, F-3, H-2), 7 chưa kiểm lại (D-1, D-3, E-1, F-4, G-1, H-1, X-1), không cái nào đã được sửa. F-1 (`LINT-SUBJECT`, `LINT-SAFE-AREA` mức `error` chặn dựng) và C-1 cần owner quyết.

Thử từng tính năng trên dự án thật (phiên rà): `video-doctor` (11 hàng, `ENV-8 FLAG`); `video-check` `VP-022_en` (`CHECK-MOTION-DEPS` đúng); `video-frame --sheet`, `--info --no-image` (4,5 s), `--compare` (diff 0 khi giống, 1,39 khi đổi `y`); `--lint-only` với gói thử có `safe_area` và `contrast` (62 phát hiện `LINT-SAFE-AREA` đúng); `video-sound` `VP-021_en` (-14,4 LUFS bằng `ebur128` của bản dựng thật); `--estimate-only` trên `VP-021_en` và `VP-022_en` không tạo tệp; `video-make --estimate-only` bỏ phụ đề, rà, manifest.

Chưa kiểm (theo phiên rà): `check_docs.py`; mọi thứ cần Node/Remotion; dựng đủ `VP-021_en` rồi `video-review` để so `AU-1` mới; `--join` qua chuyển cảnh; `SOUND-UNDER`/`SOUND-SILENCE` bắt được trên dự án thật; `LINT-SAFE-AREA`, `LINT-CONTRAST` với số đo của owner; macOS, Windows, bộ mã hóa phần cứng; thời gian bước rà của `video-make`; đọc từng dòng mã E, F, G (trước `d54fbaa`) và phần lớn test C đến H.

**Việc tiếp theo:** vòng 2 rà phần đã sửa (F-01, F-03, F-04, F-07, F-11 mục 1 và 2). Đóng K khi vòng 2 không còn chặn hay lớn.


## Biên bản vòng 2 (2026-12-01)
**Người rà:** một phiên mới khác, chỉ đọc, chỉ rà phần sửa của vòng 1 (commit `ab47963e`) và những gì nó có thể làm hỏng; cùng giới hạn độc lập về ngữ cảnh, không về mô hình.

**Kết luận:** PASS. 0 chặn, 0 lớn, 2 nhỏ mới. Unit 356 đạt; module 827 test, 2 lỗi `DL-3` có sẵn ở bản gốc, không lỗi nào khác. Không chạy: `check_docs.py`, mức integration và regression.

| Sửa | Kết luận | Bằng chứng của người rà |
| :--- | :--- | :--- |
| F-01 | Đã sửa | Làm hỏng có chủ đích ba cách trên bản sao: gọi `prepare`, ghi một tệp, bỏ thoát sớm của `--estimate-only`: test mới thất bại cả ba. Hàng SPEC `VK-110` nay khớp `test_video_sound_cli.py` (tự nhất quán) |
| F-03 | Đã sửa | Mã cũ làm test mới lỗi `UnicodeDecodeError`; mã mới bỏ qua dòng hỏng; dòng hỏng không thể thành mục hợp lệ nhưng sai khớp bộ lọc |
| F-04 | Đã sửa | Mã cũ làm test mới thất bại `1 != 0`; cảnh báo không che lỗi dựng vì mã thoát tính trước |
| F-07 | Đã sửa một phần | `test_delivery_commands` 0 lệnh con (36 trước), `test_motion_wiring` 0 (12 trước), `test_estimate_only_wiring` 0, `test_draft_scale` còn 6 (R2-1) |
| F-11 mục 1, 2 | Đã sửa | Câu mới khớp `glyph_rule.py` và `__main__.py` |

| ID | Mức | Phát hiện | Xử lý |
| :--- | :--- | :--- | :--- |
| R2-1 | Nhỏ | `test_draft_scale` còn gọi `ffmpeg` thật. Người rà nêu test `video_make`, nhưng dò lại bằng cách bắt `subprocess.run` thì lệnh gọi nằm ở test `test_build_and_scene_commands_write_draft_outputs_at_scaled_size`: `video-scene` gọi `make_encoder` của `encoder_choice` (không phải của `video_build_cli`) | Sửa: vá thêm `vidkit.project.impl.encoder_choice.choose_codec`; số lệnh con của tệp còn 0 |
| R2-2 | Nhỏ | `validate-production/SKILL.md` và `use-vidkit/SKILL.md` đòi "fix every `FLAG`" của `video-doctor`, khi `ENV-3/7/8` luôn `FLAG` nếu thiếu: cổng không thể thỏa. Cùng gốc với F-11 mục 3 | Chờ owner quyết C-1 |

Không có mục "Ghi nhận" nào bị người rà vòng 2 nâng thành chặn hay lớn.

## Notes (2026-12-01)
- K đóng với hai vòng; vòng cuối không còn lỗi chặn hay lớn (tiêu chí 1).
- **Owner đã quyết (2026-12-01, [D-193](../../../../Docs/Decisions/D-193_vidkit-doctor-node-info.md)):** hạ `ENV-7`, `ENV-8` xuống `INFO` (đóng C-1, F-11 mục 3, R2-2); giữ nguyên các mục còn lại (F-1 mức `error`, F-06, `sample`). Danh sách ngay dưới là bản trước quyết định.
- **Cập nhật 2026-12-01:** bốn test `DL-3` hết lỗi: `FfmpegSubtitleExtractor` thiếu `-copyts` (AAC khởi động đẩy mốc container xuống -0,021 s, cue lệch +21 ms); đã sửa kèm test hồi quy; bốn mức sạch (unit 356, module 828, integration 88, regression 47). Hai test `test_video_review_json_...` và `test_video_make_json_...` cũng đạt. Các dòng "`DL-3` có sẵn" ở trên là trạng thái lúc rà.
- **Còn treo, cần owner hay Planner (không chặn K):** C-1 (`ENV-3`, `ENV-7`, `ENV-8` luôn `FLAG` khi thiếu; kéo theo F-11 mục 3 và R2-2), F-1 (`LINT-SUBJECT`, `LINT-SAFE-AREA` mức `error` chặn dựng), F-06 (`video-doctor` ngoài Git), bốn test `DL-3` có sẵn ở bản gốc (nguyên nhân chưa tìm), `sample` của ước lượng lệch +54% đến +743% (Notes của I).
- **Chưa làm, ghi nhận:** F-02, F-05, F-08, F-09, F-10, F-12, F-13; 17 lỗi nhỏ của README §4a (10 còn, 7 chưa kiểm lại).
- `check_docs.py` chưa chạy trọn trên cả hai vòng: chỉ bản `--diff` cho phần tài liệu; phần test của nó phụ thuộc vào cùng bốn test `DL-3` có sẵn.
