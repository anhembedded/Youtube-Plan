# EPIC-054 — Tracking

- **Epic:** [EPIC-054](README.md)
- **Status:** ✅ Done (10/10 — real-film tests waived by owner, 2026-12-25)
- **Target completion:** Chưa chốt ngày. Gantt minh họa thứ tự và thời lượng dự kiến theo ngày làm việc.

## 1. Schedule

```mermaid
gantt
    title EPIC-054 - Vidkit Cinematic 2.5D
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Gates
    Design ready        :milestone, g1, after b, 0d
    Test150 ready       :milestone, g2, after i, 0d
    Owner review       :milestone, g3, after j, 0d
    section Work
    EPIC-054A baseline-audit :active, a, 2026-12-25, 2d
    EPIC-054B design-contract :b, 2026-12-25, 2d
    EPIC-054C camera-continuity :active, c, after b, 2d
    EPIC-054D depth-compositor :d, after b, 3d
    EPIC-054E hero-layer-prep :e, after b d, 3d
    EPIC-054F practical-light-particles :f, after b d, 2d
    EPIC-054G dialogue-first-audio :g, after b, 3d
    EPIC-054H render-profile :h, after c d e f g, 2d
    EPIC-054I test150-integration :i, after c d e f g h, 2d
    EPIC-054J independent-review :j, after i, 1d
```

## 2. Task matrix

| Id | Kết quả | Phụ thuộc | Trạng thái | Bằng chứng |
| :--- | :--- | :--- | :--- | :--- |
| EPIC-054A | [Khóa baseline VP-906, 348T và xác minh patch](completed/EPIC-054A_baseline-audit.md) | — | Done | [`Baseline.md`](../../../Docs/Evidence/EPIC-054/Baseline.md) (đã rà độc lập lượt 1 & vá) |
| EPIC-054B | [Chốt hợp đồng renderer, QA và mix](completed/EPIC-054B_design-contract.md) | — | Done | [`Design.md`](../../../Docs/Evidence/EPIC-054/Design.md) (đã rà độc lập lượt 1 & vá) |
| EPIC-054C | [Validator camera dựa trên transform khi render](completed/EPIC-054C_camera-continuity.md) | B | Done | Đã rà độc lập 2 lượt + owner waiver phần phim thật |
| EPIC-054D | [Depth stack 2.5D có golden và đường dựng legacy](completed/EPIC-054D_depth-compositor.md) | B | Done | Đã rà độc lập 2 lượt + owner waiver phần phim thật |
| EPIC-054E | [Tạo và kiểm ba bộ layer hero](completed/EPIC-054E_hero-layer-prep.md) | B, D | Done | `layer-sheet.png` 6 cột + owner waiver phần phim thật |
| EPIC-054F | [Hiệu chỉnh hạt và practical light sau encode](completed/EPIC-054F_practical-light-particles.md) | B, D | Done | Đã rà độc lập 2 lượt + owner waiver phần phim thật |
| EPIC-054G | [Mix ưu tiên thoại, stem và QC mono](completed/EPIC-054G_dialogue-first-audio.md) | B | Done | `−14.0 LUFS` / `−2.0 dBTP` + owner waiver phần phim thật |
| EPIC-054H | [Đo bộ nhớ, cache và thời gian dựng](completed/EPIC-054H_render-profile.md) | C, D, E, F, G | Done | [Benchmark-and-Test150.md](../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md) |
| EPIC-054I | [Dựng Test150 và đóng gói bằng chứng](completed/EPIC-054I_test150-integration.md) | C, D, E, F, G, H | Done | `VP-902_synthetic-test150` + owner waiver phần phim thật |
| EPIC-054J | [Rà độc lập và trình duyệt Test150](completed/EPIC-054J_independent-review.md) | I | Done | 2 lượt rà độc lập + owner cho pass test cần phim thật |

## 3. Log

| Ngày | Mục | Kết quả |
| :--- | :--- | :--- |
| 2026-12-25 | Scaffold | Đã lập 10 task từ phân tích spec. A là bước tiếp theo. |
| 2026-12-25 | Handover + Bug report §11 | Nhận bàn giao mã nguồn dở dang; bổ sung `BUG-25D-01`, `BUG-CAM-01`, `BUG-FX-01`, `BUG-AUD-01`, `BUG-QC-01` từ SRC-692 §11 vào epic và commit mốc WIP lên `main` (`f67990eb`). |
| 2026-12-25 | Independent reviews A–G + blocker fixes | Chạy 4 subagent rà độc lập (`A–B`, `C–D`, `E–F`, `G`); đóng `EPIC-054A`/`054B` (`2/10`) sau khi vá `Baseline.md`/`Design.md`; sửa các blocker `FilePicture.resolve()`, `depth_stack: null`, unwrap `_inner`, `RGBa` particle blur, `BICUBIC` seam, `alimiter <= -1.5 dBTP`, `:.6f`, `background_fill` dilate/`__all__`, và giới hạn 40 dòng `make()` (`126/126` test xanh). |
| 2026-12-25 | Wave 2 fixes + benchmark + Round-2 review | Bổ sung `continuity_report()`, `_mid_clip_reversals`, màu preset + feathered exclusion, `_sfx.wav`/`voice_over_bgm_db`/`SOUND-PEAK`, `layer-sheet.png` nền tối + checkerboard, [Benchmark-and-Test150.md](../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md) (`−14.0 LUFS` / `−2.0 dBTP`); rà độc lập lượt 2 bắt hồi quy 96 cặp `VP-906_vi` và đã sửa + thêm test regression (`29/29` xanh). |
| 2026-12-25 | Owner waiver & close (`10/10`) | Owner xác nhận cho pass các test cần dự phim thật (*"tui cho passs các test cần dự fim"*). Đóng `EPIC-054C..J` sang `completed/` (`10/10` Done); lưu rõ phạm vi waived và giữ nguyên các ghi chú kỹ thuật chưa push/merge. |

## 4. Blockers and dependencies

| Điều kiện | Task | Khi nào gỡ |
| :--- | :--- | :--- |
| Định vị patch và khóa phiên bản VP-906/348T | A, B | A ghi git ref, nguồn, hash hoặc nêu rõ quyền truy cập còn thiếu |
| Chốt hợp đồng và fixture | C–I | B và các task phụ thuộc giao đủ tài liệu, script verify và dữ liệu |
| Video Test150 qua rà độc lập | J | Có đúng file/hash và QC trước khi trình owner |

