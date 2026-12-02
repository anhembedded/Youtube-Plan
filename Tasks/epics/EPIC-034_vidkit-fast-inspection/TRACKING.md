# EPIC-034 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-12-02)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

Mọi task xong; epic đóng 2026-12-02.

```mermaid
gantt
    title EPIC-034 - Kiem video nhanh
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Thiet ke va ra thiet ke                 :done, s1, 2026-11-30, 1d
    Trien khai                              :s2, after s1, 4d
    Dua vao huong dan va ra                 :s3, after s2, 2d

    section Design
    EPIC-034A Thiet ke bay tinh nang        :done, a, 2026-11-30, 1d
    EPIC-034B Ra thiet ke                   :done, b, 2026-11-30, 1d

    section Work
    EPIC-034C Kiem moi truong               :done, c, 2026-12-01, 1d
    EPIC-034D Dai khung va to ghep          :done, d, 2026-12-01, 1d
    EPIC-034E Doc khung bang du lieu        :done, e, 2026-12-01, 1d
    EPIC-034F Lint bo cuc                   :done, f, 2026-12-01, 1d
    EPIC-034G So truoc va sau               :done, g, 2026-12-01, 1d
    EPIC-034H Am thanh thanh bang chu       :done, h, 2026-12-01, 1d
    EPIC-034I Uoc luong thoi gian dung      :done, i, 2026-12-01, 1d
    EPIC-034J Huong dan va quy trinh        :done, j, 2026-12-01, 1d
    EPIC-034K Ra doc lap C den J            :done, k, 2026-12-01, 1d
    Dong epic                               :done, milestone, m1, 2026-12-02, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-034A](completed/EPIC-034A_design-fast-inspection.md) | Thiết kế bảy tính năng | `main` / không PR | 🟡 | ✅ Done | 2026-11-30 |
| [EPIC-034B](completed/EPIC-034B_review-design.md) | Rà thiết kế | `main` / không PR | 🟡 | ✅ Done | 2026-11-30 |
| [EPIC-034E](completed/EPIC-034E_frame-inspect-data.md) | Đọc khung bằng dữ liệu | `main` / không PR | 🟡 | ✅ Done | 2026-12-01 |
| [EPIC-034F](completed/EPIC-034F_layout-lint.md) | Lint bố cục | `main` / không PR | 🟡 | ✅ Done | 2026-12-01 |
| [EPIC-034H](completed/EPIC-034H_audio-as-text.md) | Âm thanh thành bảng chữ | `main` / không PR | 🟡 | ✅ Done | 2026-12-01 |
| [EPIC-034I](completed/EPIC-034I_run-time-estimate.md) | Ước lượng thời gian dựng | `main` / không PR | 🟡 | ✅ Done | 2026-12-01 |
| [EPIC-034K](completed/EPIC-034K_review-c-to-j.md) | Rà độc lập C đến J | `main` / không PR | 🟡 | ✅ Done | 2026-12-01 |
| [EPIC-034D](completed/EPIC-034D_frame-ranges-and-sheets.md) | Dải khung, tờ ghép | `main` / không PR | 🟢 | ✅ Done | 2026-12-01 |
| [EPIC-034G](completed/EPIC-034G_compare-before-after.md) | So trước và sau | `main` / không PR | 🟢 | ✅ Done | 2026-12-01 |
| [EPIC-034C](completed/EPIC-034C_environment-doctor.md) | Kiểm môi trường | `main` / không PR | 🟢 | ✅ Done | 2026-12-01 |
| [EPIC-034J](completed/EPIC-034J_guides-and-workflows.md) | Hướng dẫn và quy trình | `main` / không PR | 🟢 | ✅ Done | 2026-12-01 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-30 | Scaffold | Owner duyệt phạm vi bảy tính năng (SRC-530); lập epic, 11 task; thiết kế để ở task A. |
| 2026-11-30 | EPIC-034A | Xong: D-191, sửa D-179 §4, `VK-106` đến `VK-112`, Q-045; D và J `Ready`, sáu task `Blocked` vì Q-045. |
| 2026-11-30 | Q-045 | Owner duyệt (SRC-532); C, E, F, G, H, I `Ready`. |
| 2026-11-30 | EPIC-034B | Rà vòng 1 FAIL (2 chặn, 9 lớn, 13 nhỏ); sửa ở D-191 bản 1.1 và hợp đồng; thứ tự làm theo hai chuỗi (D-191 §3.0). |
| 2026-11-30 | EPIC-034B | Rà vòng 2 FAIL (1 chặn, 4 lớn, 7 nhỏ); sửa ở D-191 bản 1.2; một chuỗi D → E → F → G → C → H → I; hết hai vòng rà, chờ owner quyết vòng 3. |
| 2026-11-30 | EPIC-034B | Owner cho chạy vòng 3: PASS, 11 lỗi nhỏ sửa ở D-191 bản 1.3; B xong. |
| 2026-12-01 | EPIC-034D | Xong: `video-frame` dải, cảnh, chỗ nối, `--scale`, `--sheet`; `record_data`; `VK-106` mốc `B`; tờ 20 khung `VP-021_en` 11,5 giây. |
| 2026-12-01 | EPIC-034E | Xong: `video-frame --info [--no-image]`, gốc của lớp, `origins`, `qa.ink_rects`; `VK-107` mốc `B`; hai giây trên `VP-021_en` 2,7 giây. |
| 2026-12-01 | EPIC-034F | Xong: bốn luật lint bố cục, `Finding.pointer`/`fix`, `subjects`; `VK-108` mốc `B`; ba dự án thật 0 phát hiện nhầm. |
| 2026-12-01 | EPIC-034G | Xong: `video-frame --compare`, `FrameDiff`, `frames[].diff`; `VK-109` mốc `B`; bốn giây trên `VP-021_en` 6,6 giây. |
| 2026-12-01 | EPIC-034C | Xong: `video-doctor`, `EnvironmentProbe`, `CHECK-MOTION-DEPS`; `VK-111` mốc `B`; trên máy này thấy thiếu `raqm`, Node.js, `node_modules`. |
| 2026-12-01 | EPIC-034H | Xong: `video-sound`, `MediaMeter.levels_between`/`mean_between`, `SOUND-UNDER`, `SOUND-SILENCE`; `VK-110` mốc `B`; `lufs` lệch `AU-1` 0,2 LU trên `VP-021_en`. |
| 2026-12-01 | EPIC-034I | Xong: `--estimate-only`, khóa `estimate`, `run-times.jsonl`; `VK-112` mốc `B`; `history` lệch -3,9% đến +8,9% trên `VP-021_en` và `VP-011_en`, hai mức; `sample` lệch +54% đến +743%. |
| 2026-12-01 | EPIC-034J | Xong: mười tệp hướng dẫn, quy trình và mẫu nêu `video-doctor`, `--sheet`, `--info`, `--compare`, `video-sound`, `--estimate-only` ở đúng bước; Mermaid không đổi. |
| 2026-12-01 | EPIC-034K | Xong: rà độc lập hai vòng; vòng 1 0 chặn, 1 lớn (thiếu test `--estimate-only` với `motions`), 12 nhỏ; vòng 2 PASS. Còn chờ owner: C-1, F-1, F-06. |
| 2026-12-01 | `DL-3` | Nguyên nhân: extractor phụ đề thiếu `-copyts`; sửa kèm test hồi quy; bốn mức test sạch (356 / 828 / 88 / 47). |
| 2026-12-01 | Rà sớm D | Phiên mới chỉ đọc (owner yêu cầu): PASS, 4 lỗi lớn đã sửa (`44b99bcb`), lỗi nhỏ ghi ở README §4a. |
| 2026-12-01 | Rà sớm C đến H | Phiên mới chỉ đọc (owner yêu cầu): không lỗi chặn; lỗi lớn của F, G, H đã sửa (`06cc25a0`); 17 lỗi nhỏ chưa sửa ở README §4a, K đọc lại. |
| 2026-12-02 | Đóng epic | Owner: *"đóng epic luôn đi"*. 11/11 task xong; còn lỗi nhỏ ghi ở README §4a (10 còn, 7 chưa kiểm lại) và F-02, F-05, F-08, F-09, F-10, F-12, F-13 của biên bản K; F-1, F-06 giữ nguyên theo owner (D-193). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| D-191 đạt rà (B) | C đến J | Owner cho vòng 3 | ✅ Resolved (vòng 3 PASS) |
| Owner trả lời Q-045 (bảy lớp dữ liệu vào danh sách ngoại lệ `VK-49`) | C, E, F, G, H, I | Owner | ✅ Resolved (SRC-532) |
| 17 lỗi nhỏ chưa sửa của rà sớm D, C đến H ([README §4a](README.md)) | K | K đọc lại; owner quyết C-1 (`ENV-3`, `ENV-7` mức `FLAG`) và F-1 (mức `error` của `LINT-SUBJECT`, `LINT-SAFE-AREA`) | 🟡 Open (không chặn) |
| EPIC-034J chưa làm | K | Làm J, sau đó K | ✅ Resolved (J xong 2026-12-01) |
