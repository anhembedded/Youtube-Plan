# TASK-019 — Kiểm định Pilot `CED-01` (`Cinematic Editorial 2D`) trên tập *Who Controlled the Village?*

| Trường | Giá trị |
| :--- | :--- |
| **ID** | `TASK-019` |
| **Priority** | `P1` |
| **Status** | 🔵 Backlog *(chờ Owner cung cấp pipeline visual nối từ Tầng 5 `05_SCRIPT` sang Tầng 6)* |
| **Niche / Track** | `AMN-13 VI` (*Hồ Sơ Bằng Tranh*) & Khung dự án `CED-01` |
| **Căn cứ** | [CED-01](../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) · [D-181](../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) · [D-175](../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) · [`who-controlled-the-village/long/en/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md) |

---

## 1. Mục tiêu
Xác thực đặc tả đề xuất [`CED-01` v1.0](../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) (`16:9`, `1920×1080 @ 24 fps`) bằng bộ mẫu thực tế trước khi khóa thành chuẩn chính thức cho mọi định dạng minh họa trên toàn dự án ([D-181](../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)), sử dụng kịch bản chuẩn sản xuất mới nhất của Tập 3 [`who-controlled-the-village/long/en/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md) (`Pass F+`).

---

## 2. Đầu vào chặn mở (Blocker / Prerequisite)
- [ ] **Owner bàn giao pipeline visual Tầng 5 $\rightarrow$ Tầng 6:** Không tự thiết kế trước công cụ hoặc tạo bộ asset hàng loạt khi chưa nhận luồng tạo/chuẩn hóa hình ảnh từ `05_SCRIPT.md` của Owner ([SRC-521](../../Docs/README.md#7-source-register)).
- [ ] **Chốt bản dịch/chuyển thể VI (`D-127`) hoặc phạm vi ngữ liệu thử nghiệm:** Nếu dựng Pilot bằng tiếng Việt theo `Channel-vi/`, chuyển thể đoạn thử từ `long/en/05_SCRIPT.md` qua `adapt-video-vietnamese` (`long/vi/05_SCRIPT.md`); kiểm phông `Barlow Condensed`, `IBM Plex Sans`, `IBM Plex Mono` đủ dấu tiếng Việt.

---

## 3. Tiêu chí nghiệm thu Pilot (`CED-01 §14`)
1. **5 mẫu khung hình / tổ hợp tiêu chuẩn (`1920×1080`):**
   - [ ] `1 × S01` Establishing shot *(bối cảnh ấp chiến lược / địa hình Long An 1963)*
   - [ ] `1 × S03` Human close-up *(gương mặt nhân vật lịch sử / dân làng biểu cảm tiết chế, đúng tỉ lệ giải phẫu)*
   - [ ] `1 × Clean plate + OBJ cutout composite` *(nền sạch có overscan 15–30% + vật thể RGBA alpha thật, zero caro)*
   - [ ] `1 × Instrument / Editorial Data graphic` *(bảng chỉ số hoặc đồ họa thiết bị dùng `COMMAND`/`ARCHIVE` palette)*
   - [ ] `1 × S05/S06` Evidence / Map screen *(bản đồ dữ liệu thật [D-108](../../Docs/Decisions/D-108_amn13-maps-borders-and-zoom-in.md)/[D-147](../../Docs/Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md) + đối chiếu tư liệu gốc)*
2. **Kiểm định chuyển động (`24 fps` trên cầu nối `vidkit` + Remotion `VK-91`):**
   - [ ] **Tuân thủ chính sách `CED-MOTION-001` (Skeletal-Free Production Policy):** Tuyệt đối không dùng skeletal animation, bone rigging, IK, skin weighting hay mesh deformation; chỉ dùng `L1` parallax, `L2` cutout transform và `L3` hoán đổi tư thế vẽ trọn vẹn; `L4` sprite chỉ dành cho VFX môi trường (sóng, khói).
   - [ ] Xuất ít nhất **2 đoạn motion test dài `5–10 s`** chạy bằng dữ liệu asset thật (mức `L1`/`L2`, hoán đổi trạng thái `L3`/`L4` chỉ ở cảnh đinh nếu cần).
   - [ ] Kiểm tra trực quan & tự động: alpha sạch không viền trắng, độ nét gốc không upscale giả, khớp lớp đăng ký (`pivot_normalized`), bề mặt giấy/mực không nháy (`texture flicker`), dễ đọc trên màn hình điện thoại lẫn `1080p`, trung thực dữ kiện `02_SOURCE_DOSSIER.md` và độ liền mạch giữa các cảnh.
3. **Đầu ra khóa chuẩn:**
   - [ ] Cập nhật trạng thái `CED-01` từ `Proposed` sang `Locked` (`v1.0` hoặc phiên bản đã hiệu chỉnh bảng màu/nét mực) và tích hợp cấu hình theme/typography vào `tools/vidkit/` (`D-175`).
