# EPIC-016J — Bản nháp dựng được ở khổ nhỏ khi người dùng yêu cầu

**Status:** 🟢 Done
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟢 — tùy chọn mới, mặc định không đổi; rủi ro là bản nháp bị nhầm với bản cuối
**Size:** S — một tùy chọn ở ba lệnh và chỗ tạo khổ khung
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (đo), [EPIC-016C](../completed/EPIC-016C_commands-with-one-wiring-place.md) (kiểu tùy chọn của lệnh)

---

## 1. Context and problem

### 1.1 Context
Khi chỉnh một lần cắt, người làm video dựng lại nhiều lần chỉ để xem nhịp và bố cục. `--quality sample` chỉ đổi cách mã hóa; mỗi khung vẫn được vẽ đủ 1080 × 1920, nên bản nháp tốn thời gian vẽ như bản cuối (121 đến 136 ms mỗi khung trên một tiến trình). Bố cục của vidkit đã co giãn theo khổ khung (D-076), nên vẽ ở khổ nhỏ hơn là cùng một hình, nhỏ hơn.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-13`; [D-076](../../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md); `USAGE.md`.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-13 | Xem thử một lần cắt cũng tốn như bản cuối | Mức chất lượng chỉ tới bộ mã hóa, không tới khổ vẽ | C3, O2 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-4 | Tốc độ được đo | Thời gian `video-build` của hai dự án mốc ở nửa khổ so với đủ khổ, đo bằng lệnh của EPIC-016A; e.g. giảm hơn một nửa | PRB-13 |
| CR-1 | Hình không đổi | Không có tùy chọn thì khung bằng hệt trước | PRB-13 |
| CR-2 | Dự án đã có vẫn chạy | Không dự án nào phải sửa; bản kê dựng và phép kiểm của guard không bị bản nháp làm sai | PRB-13 |

## 3. Acceptance criteria
- [x] 1. `video-build`, `video-make` và `video-scene` nhận một tùy chọn khổ nháp (tên chốt khi thiết kế, e.g. `--draft-scale 0.5`); khung được vẽ ở khổ đó với bố cục co theo (D-076); chiều rộng và chiều cao luôn chẵn. Không có tùy chọn thì mọi thứ như cũ. (CR-1, CR-4; C3)
- [x] 2. Thời gian dựng hai dự án mốc ở nửa khổ và đủ khổ được đo và ghi vào trang số đo. (CR-4; C3)
- [x] 3. Bản nháp không thể bị nhầm với bản cuối: tên tệp có hậu tố, bản kê dựng không được ghi (hoặc ghi rõ là nháp), và `video-next` không coi dự án là đã dựng xong. (CR-2; O2, AC3)
- [x] 4. Lint và hậu kiểm vẫn chạy đúng ở khổ nháp; chỗ nào phụ thuộc khổ được ghi rõ trong `USAGE.md`. (CR-2)
- [x] 5. Bốn tầng test và `check_docs.py` xanh; `USAGE.md` và `TUTORIAL.md` nói khi nào dùng bản nháp. (CR-1)

## 4. Approach
- **OPT-A (đề nghị):** co khổ `Composition` ở nơi nối dây; mọi lớp đã tính vị trí từ khổ khung và khổ tham chiếu của `Theme`.
- **OPT-B:** vẽ đủ khổ rồi để ffmpeg thu nhỏ. Không tiết kiệm thời gian vẽ: không chọn.

Mặc định giữ đủ khổ để owner không nhận một tệp khác thường khi không yêu cầu.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/` | Tùy chọn khổ nháp, tên tệp nháp, quy tắc với bản kê |
| `tools/vidkit/tests/` | Test mô-đun và một test tích hợp ngắn |
| `tools/vidkit/docs/USAGE.md`, `TUTORIAL.md`, trang số đo | Cách dùng và số đo |

## 6. Verification
Dựng dự án mẫu ở nửa khổ và đủ khổ, so thời gian; xem tờ ghép của bản nháp bằng mắt (bố cục như bản đủ khổ); kiểm `video-next` sau bản nháp; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
- Thêm `--draft-scale` (mặc định `1.0`, `0 < SCALE <= 1.0`, làm tròn chẵn, cấm dùng chung với `--quality final`) vào `video-build`, `video-make` và `video-scene`.
- Bản nháp ghi hậu tố `_draft` (`<tên>_draft.mp4`, `sheets_draft/`), không ghi `build-manifest.json` để `video-next` vẫn báo cần dựng bản cuối.
- Đo `video-build --workers 4` (`CvCubicSampler`, `h264_qsv`): `VP-901_en` (`540×960 → 270×480`) giảm từ `8.91 s` xuống `4.90 s` (render `6.52 → 3.05 s`); `VP-001_en` (`1080×1920 → 540×960`) giảm từ `120.72 s` xuống `30.69 s` (render `114.86 → 25.59 s`, nhanh gấp **4.5×**). `video-review` trên bản nháp `270×480` đạt toàn bộ `PASS`/`INFO`, 0 `FLAG`.
- Đã cập nhật `USAGE.md`, `TUTORIAL.md`, `2026-11_baseline.md`, rà soát QA độc lập (D-070) và chạy test.
