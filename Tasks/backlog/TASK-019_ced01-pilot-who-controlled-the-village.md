# TASK-019 — Kiểm định Pilot `CED-01` (`Cinematic Editorial 2D`) trên tập *Who Controlled the Village?*

| Trường | Giá trị |
| :--- | :--- |
| **ID** | `TASK-019` |
| **Priority** | `P1` |
| **Status** | 🟡 In progress (`5/5` mẫu §14 + `2` motion test + moving preview `68.0 s` đạt `video-review`; chờ Owner duyệt khóa `CED-01 v1.0`) |
| **Niche / Track** | `AMN-13 VI` (*Hồ Sơ Bằng Tranh*) & Khung dự án `CED-01` |
| **Căn cứ** | [CED-01](../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) · [D-181](../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) · [D-175](../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) · [`who-controlled-the-village/long/en/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md) |

---

## 1. Mục tiêu
Xác thực đặc tả đề xuất [`CED-01` v1.0](../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) (`16:9`, `1920×1080 @ 24 fps`) bằng bộ mẫu thực tế trước khi khóa thành chuẩn chính thức cho mọi định dạng minh họa trên toàn dự án ([D-181](../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)), sử dụng kịch bản chuẩn sản xuất mới nhất của Tập 3 [`who-controlled-the-village/long/en/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md) (`Pass F+`).

---

## 2. Đầu vào chặn mở (Blocker / Prerequisite)
- [x] **Owner bàn giao pipeline visual Tầng 5 $\rightarrow$ Tầng 6:** Đã khóa theo `D-181`, `D-182`, `D-183`, `D-184` (`CED-01` playbook + `vidkit` `pan-and-tilt-reveal` dual cameras + `include` `scenes/*.json` + `source-tag` `panel: false`).
- [x] **Chốt bản dịch/chuyển thể VI (`D-127`) hoặc phạm vi ngữ liệu thử nghiệm:** Đã chuyển thể đoạn rủi ro cao `B05–B06` (`68.0 s`) tại [`long/vi/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/05_SCRIPT.md).

---

## 3. Tiêu chí nghiệm thu Pilot (`CED-01 §14`)
1. **5 mẫu khung hình / tổ hợp tiêu chuẩn (`1920×1080`):**
   - [x] `1 × S01` Establishing shot *(bối cảnh ấp chiến lược Long An `SC-1`, `CED01_gate_12s_sample.mp4`)*
   - [x] `1 × S03` Human close-up *(`SC-2`: `KF_villager_cu_v001.jpg` từ Owner `1024×576` -> `VA-03_ai-villager-cu.png` `2048×1152`, nhãn `T8` `"Minh họa tái hiện"`, `pilot_frame_18s.png` & `sheet_02.png` đạt)*
   - [x] `1 × Clean plate + OBJ cutout composite` *(`BG_gate_clean_v002.png` + `FG_berm_stakes_v002.png` RGBA `[0, 255]` trong `SC-1`)*
   - [x] `1 × Instrument / Editorial Data graphic` *(`SC-4`: `EP03_gfx02` + `info-card` `77 → 27`, `FRUS IV/352`)*
   - [x] `1 × S05/S06` Evidence / Map screen *(`SC-3`: `map-journey` HistoricalMap Long An `D-108/D-147`; `SC-5`: `VA-35` Pentagon Papers `T1-ARCHIVE`)*
2. **Kiểm định chuyển động (`24 fps` trên `vidkit`):**
   - [x] **Tuân thủ chính sách `CED-MOTION-001` (Skeletal-Free Production Policy):** `0` skeletal/rigging; chỉ dùng `pan-and-tilt-reveal` dual cameras (`L1`/`L2`), `map-journey`, `info-card`, `source-tag`.
   - [x] Xuất **2 đoạn motion test** (`CED01_gate_12s_sample.mp4` `12 s` & `CED01_pilot_MT2_map_8s.mp4` `8 s`) + moving preview `68.0 s` (`CED01_pilot_B05_B06_68s_preview.mp4`, `video-review`: `AU-1 -14.7 LUFS`, `AU-2 -1.9 dBTP`, `VI-1/3` PASS, `MO-0/10` PASS, `0` `FLAG`).
   - [x] Kiểm tra trực quan & tự động: phát hiện và sửa camera `SC-2` (`VA-30` `1410×1122`), xác nhận `sheet_01..06.png` & `pilot_frame_18s.png` sạch biên. *(Lưu ý còn tồn tại: trần `1376×768` của `image-generator` cần nguồn `>= 1920×1080` native trước `HG-2`.)*
3. **Đầu ra khóa chuẩn:**
   - [ ] Giữ trạng thái `CED-01` ở `Proposed` cho đến khi Owner duyệt khóa chuẩn. S03 đã có và EPIC-032J đã hoàn tất. Xem [kết quả kiểm lại](../epics/EPIC-032_ced01-layered-production-method/completed/EPIC-032J_review-production-readiness.md#7-kiểm-lại-sau-khi-bổ-sung-s03-2026-11-29).

## Resume

- **Last verified:** Commit `7ff1b0a4` trên `wip/amn13` chứa pilot `CED01_pilot_optionC_68s_qc02.mkv` (SHA-256 `890e2a773282`). Có 5/5 mẫu và hai motion test từ vòng EPIC-032J. Bản QC02 đã Việt hóa SC-4, dời thẻ SC-5, giữ nhãn qua điểm cắt và đồng bộ cảnh cận phương án C. Kiểm 77 khung trên 7 contact sheet. VI-1/2/3 đạt. MO-10 cần kiểm nhịp giây 44–50 khi có giọng.
- **Unchecked criteria:** Ảnh gốc tối thiểu 1920×1080 cho cảnh cổng gác và cảnh cận theo điều kiện trước HG-2 của EPIC-032J. Giọng dẫn, độ rõ trên điện thoại và HG-2 thuộc phần bàn giao sản xuất.
- **Blocker:** Ảnh gốc hiện có lần lượt 1376×768 theo ghi nhận sản xuất và 1024×576 theo đo tệp. CED-01 v1.0 đang Proposed, chờ Owner quyết định khóa.
- **Next action:** Khi có ảnh gốc đạt kích thước, thay hai master và kiểm lại lớp tách, khung hình và chuyển động. Bổ sung giọng vào vòng kiểm nhịp khi Owner bàn giao.
