# Handover Ngách `AMN-13` — *Where They Stood: Vietnam War*

- **Ngày cập nhật:** 2026-12-16 (18:05 ICT)
- **Branch chính trên `origin/main`:** `main` (vừa qua các mốc `e3877963` merge `wip/amn13-ep06` $\rightarrow$ `043a5ab6` `D-233` $\rightarrow$ `775ee04a` bộ ảnh bìa `EP-06` v2 $\rightarrow$ `edd6bde1` `D-234` & `EPIC-051`)
- **Worktrees cục bộ hiện có (giữ nguyên, không tự xóa):**
  - `C:\Users\hoang\Documents\Youtube-Plan` $\rightarrow$ `main`
  - `C:\Users\hoang\Documents\Youtube-Plan-amn13-ep06` $\rightarrow$ `wip/amn13-ep06` (đã gộp 100% vào `main` tại `e3877963`; đang giữ 2 tệp `.mkv` & `.srt` thành phẩm của `EP-06` trong `produce/VP-041_en/build/` & `VP-042_en/build/` ngoài Git theo `D-056`)
  - `C:\Users\hoang\Documents\Youtube-Plan-amn13` $\rightarrow$ `wip/amn13-ep03` *(luồng riêng cho `EP-03`, giữ nguyên không đụng tới)*

---

## 1. Tổng kết Mốc `EP-06` — *The Tanks and Armored Vehicles of the Vietnam War*

- **Trạng thái hiện tại:** Owner đã báo **đã xuất bản (`pub`)** ngày `2026-12-16` ([`TRACKING.md`](Videos/tanks-and-armored-vehicles-of-vietnam-war/TRACKING.md) · [`Results.md`](Videos/tanks-and-armored-vehicles-of-vietnam-war/Results.md)). **Còn chờ chốt sổ sau đăng:** nhập URL công khai (`YouTube Long`, `YouTube Shorts`, `Facebook Reels`), giờ đăng (ICT), ảnh kiểm `Content ID` và tổng số phút thao tác (`KPI-7`) vào `Results.md`, `Publish-Pack.md` và đặt lịch đọc ngày `+7` (`2026-12-23`).
- **Bản dựng thành phẩm khóa SHA (`D-056`, nằm ở worktree `Youtube-Plan-amn13-ep06`):**
  - **Short 9:16 (`VP-041_en`):** `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` (`58.80 s`, `10.33 MiB`, `sha256_12: 06cb26b68e16`, `-14.2 LUFS / -1.1 dBTP`, `24` cues `*_CC_youtube.srt`), dùng [`Publish-Pack.md` v1.1](Videos/tanks-and-armored-vehicles-of-vietnam-war/short/en/publish/Publish-Pack.md) (*Title A: What Was the M50 Ontos Used for in Vietnam?*) và [`cover_9x16.jpg`](Videos/tanks-and-armored-vehicles-of-vietnam-war/short/en/publish/cover_9x16.jpg) (`1080×1920`, `VA-12` 6 nòng thật, dự phòng [`cover_9x16_alt_built.jpg`](Videos/tanks-and-armored-vehicles-of-vietnam-war/photo-set/cover_9x16_alt_built.jpg) trên `VA-10`).
  - **Long 16:9 (`VP-042_en`):** `produce/VP-042_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` (`468.50 s` / `7:48`, `109.77 MiB`, `sha256_12: 08b76728eb8c`, `-14.5 LUFS / -1.0 dBTP`, `185` cues `.srt`), [`Publish-Pack.md`](Videos/tanks-and-armored-vehicles-of-vietnam-war/long/en/publish/Publish-Pack.md) và `3` thumbnail `1920×1080` mới ([`photo-set/`](Videos/tanks-and-armored-vehicles-of-vietnam-war/photo-set)).
- **Bài học mỹ thuật & QC rút từ `EP-06` đã được lưu thành chuẩn:**
  - [`BP-08`](Channel/Best-Practice-Visuals/README.md): tách tuyệt đối lớp chữ tĩnh (`Editorial Overlay dz=0.0`) khỏi ảnh/clip chuyển động, chống ngâm 1 ảnh gốc `VA-nn` quá `7 s` ở Short (`CR-15/16`, `MO-12`, `IM-15`), chống double-crop `MO-13` làm mất toàn cảnh, bắt buộc dùng bản đồ `BP-06` (`Natural Earth #0E151E / #D2A354` mở 3 nhịp), đa dạng chuyển động (`zoom-in <= 45%`) & chuyển cảnh, sàn nhạc nền `8–15 dB` dưới giọng.

---

## 2. Chuẩn Hệ thống Mới Vừa Nâng Cấp Trên `main` (Áp dụng cho Tập Kế Tiếp)

1. **[`D-233`](../../Decisions/D-233_audience-first-packaging-system-standard.md) — Audience-First Packaging toàn hệ thống:**
   - Lý do khán giả bấm xem đi trước mô tả chủ đề nội bộ (không lấy mặc định tên tập/slug làm tiêu đề công khai).
   - Khai báo tách riêng bề mặt (`Search`, `Browse / Suggested`, `Shorts / Reels Feed`), nhu cầu + câu hỏi tự nhiên, mốc trả `Payoff`, tách dữ liệu thật với `EDITORIAL HYPOTHESIS / UNMEASURED`, Benefit-First Description, Pinned Comment tự nhiên, và đọc số liệu hậu phát hành theo từng bề mặt (không gộp đổi tiêu đề tuần tự thành A/B ngẫu nhiên).
   - Theo **Migration Policy**, **không** sửa đè các tập cũ đã khóa hay đã đăng; áp dụng thẳng cho các tập mở mới từ `EP-02` / `EP-04` / `EP-05` / `EP-07+`.
2. **[`D-234`](../../Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md) — Chuẩn Prompt AI cho Thumbnail / Cover & mở [`EPIC-051`](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md):**
   - Thumbnail/Cover tiếp tục do Owner gen AI từ **Prompt chuẩn có đính kèm ảnh tham chiếu `VA-*`**, khóa cấu tạo khí tài (ví dụ đủ `6` nòng Ontos), khóa nguyên chữ biển bảo tàng/số hiệu, chuẩn `1920×1080` (`>= 1280×720`) & `1080×1920` (Shorts sạch `15%` trên & `26%` đáy), kèm hậu kiểm 5 điểm trước khi lưu `photo-set/`.
   - [`EPIC-051`](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md) (`5` task `A..E`): `EPIC-051A` (thiết kế lint `BP-08` trong `vidkit` + `--draft-fps 1` + lưới `safezone`) và `EPIC-051D` (`prepublish.py` `PP-18` + tìm `.mkv` xuyên worktree + tinh gọn cập nhật hậu `HG-2` + quy trình đóng tập 1 bước) đang ở trạng thái **`Ready`**.

---

## 3. Trạng thái Toàn Ngách & Việc Cần Làm Khi Lên PC

| Hạng mục | Trạng thái hiện tại | Hành động kế tiếp trên PC |
| :--- | :--- | :--- |
| **Chốt sổ `EP-06`** | Owner báo đã `pub` (`2026-12-16`) | Dán link công khai (Long, Short, Reels), giờ đăng & phút thao tác (`KPI-7`) vào chat để trợ lý cập nhật `Results.md`, `TRACKING.md`, `Publish-Pack.md`, đặt lịch đọc ngày `+7` (`2026-12-23`) và hỏi dọn/giữ worktree `Youtube-Plan-amn13-ep06`. |
| **[`EPIC-051`](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md)** | `🔵 Planned` (`051A`, `051D` **`Ready`**) | Chạy `EPIC-051A` (thiết kế `BP-08` lint & `1 fps` trong `vidkit`) và `EPIC-051D` (`prepublish.py` `PP-18` & quy trình đóng tập 1 bước) trước khi làm video kế tiếp để giảm công rà soát tay. |
| **`EP-02` / `EP-04` / `EP-05` (`AMN-13`)** | `⚪ QG-0 PASS` ([`Topic-Pool.md`](topic-pool/Topic-Pool.md)) | Chọn tập kế tiếp trong Series 10 video (`D-215`) và chạy từ Tầng 1 theo chuẩn `D-233` + `D-234`. |
| **`EP-01` & `EP-03`** | Xem [`weapons-of-the-vietnam-war-explained`](Videos/weapons-of-the-vietnam-war-explained/TRACKING.md) & `wip/amn13-ep03` | Giữ nguyên hiện trạng, không đụng worktree `wip/amn13-ep03` nếu không được phân công. |

---

## 4. Lệnh Khởi Động Nhanh Trên PC & Cảnh Báo Workspace (Git)

```powershell
cd C:\Users\hoang\Documents\Youtube-Plan
git checkout main
git pull origin main
```

- **Cảnh báo Git:** Trong working tree gốc có thể có file chưa theo dõi / đang sửa thuộc ngách **`AMN-16`** (`ali-baba-forty-thieves-2026/long/vi/voice/...`) từ phiên làm việc song song khác. **Tuyệt đối không** dùng `git add -A`; luôn `git add` đích danh file trong `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/`, `Tasks/epics/EPIC-051.../`, `tools/vidkit/` và `Docs/Status.md`.
- **Không commit thư mục `build/`** (`.mkv`, `.srt`) hay `.env`.
