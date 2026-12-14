# Handover Ngách `AMN-13` — *Where They Stood: Vietnam War*

- **Ngày cập nhật:** 2026-12-14 (19:40 ICT)
- **Branch làm việc:** `main` (đã commit & push thẳng lên `origin/main`, không tách nhánh phụ cho `EP-01`; các worktree khác như `wip/amn13-ep03` / `wip/amn15` giữ nguyên không đụng tới)
- **Tập hiện tại:** `EP-01` — *The Weapons of the Vietnam War Explained* ([`TRACKING.md`](Videos/weapons-of-the-vietnam-war-explained/TRACKING.md))
- **Trạng thái hiện hành:** **`🟢 Master Built trên PC (`fa144418668b`, `0` FLAG, `45/45` sheets sạch) · Đã khóa nền mỹ thuật Dark Cinematic ([`D-217`](../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md), `8.0/10` từ contact sheet) — Chờ Owner xem `.mkv` thật & chọn phương án chốt `EP-01` cho `🔴 HG-3`**

---

## 1. Những Gì Đã Hoàn Tất & Kiểm Chứng Trên `main` (Sẵn sàng cho PC build)

Theo duyệt của Owner (`"75% đi, duyệt"`), toàn bộ phần nền ảnh dạng slide/giấy da sáng và nền studio tĩnh đã được thay thế đồng bộ sang **nền phim tư liệu chuyển động 16:9 phủ lớp tối Obsidian Scrim 75%** (`(9, 12, 18)` ở độ mờ 75%) kết hợp typography/thẻ kính tối theo phong cách Strategic Hamlet (`VP-021_en` / `EP03_gfx06`):

1. **Tạo mới 12 loop nền video 16:9 (`1920×1080`, `30 fps`, không âm thanh `-an`, đã crop hết viền đen 4:3, phủ tối 75% + làm mờ nhẹ):**
   - `produce/VP-039_en/plates/PL-401_bg-vf10.mp4` (`29.0 s`, `7.68 MiB` — dùng nối liền mạch không nhảy khung qua suốt 3 cảnh sơ đồ `S25 -> S26 -> S27` của K-50M!) đến `PL-412_bg-vf05b.mp4` (`16.5 s`, `2.00–4.78 MiB/tệp`, mọi tệp `< 50 MiB` đúng `D-028`).
2. **Dựng lại đồng bộ toàn bộ overlay PNG nền trong suốt (`1920×1080`, RGBA `transparent: true`):**
   - Chuyển 22 plate slide/studio cũ từ `.jpg` $\rightarrow$ `.png` trong suốt & xóa 22 `.jpg` thừa trong `plates/` (`PL-302, 304, 307, 310, 312, 315, 316, 321, 323, 324, 327, 330, 339, 341, 348, 354, 357, 362, 366, 367, 369, 370`).
   - Nâng cấp toàn bộ Track-1 overlays chữ/mũi tên/thẻ (`PL-303, 308, 311, 313, 317, 325, 326, 328, 329, 331..338, 340, 342, 343, 351, 355, 358, 359, 363..365`) sang chữ trắng ngà `#F2EEE4` (`SourceSerif4`), nhãn vàng đồng `#D6A84E` / đỏ san hô `#E0523C` (`BeVietnamPro`) và thẻ kính tối `rgba(13,17,24,0.85)`; làm sạch cutout không nền `M14`, `M16A1`, `SKS`, `AK-47`, `M79`, `RPD`, `M72` (sạch vòng cò súng, không hộp trắng/hộp đen); giữ chính xác cửa sổ cắt trong suốt trên `PL-358` để video `ov-s45-vf08b` chạy khớp bên trong khung `UH-1` (`S45`), giữ nguyên khung tài liệu `DIA 67.a` (`PL-340`) khớp gạch chân `FX-24`, và giữ tĩnh `0%` zoom cho End Screen (`S54`).
3. **Cập nhật [`timeline.json`](Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/timeline.json) & [`asset-register.md`](Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/asset-register.md):**
   - Chuyển 24 phân cảnh Track 0 sang `FX-17` (`footage-clip`, `fit: "contain"`) + overlay Track 1; giữ nguyên **100% file thoại `T01..T95` (gồm `T15`/`T19` `[slight firmly]` mới), nhạc nền/SFX và tổng thời lượng `539.78 s` (`09:00`)**.
   - `.\vidkit.cmd video-build "...\VP-039_en" --lint-only` đạt **`0` lỗi, `0` cảnh báo**; đã xuất & soi đủ **24 khung hình mẫu (`video-frame --at ... --sheet`)** qua `sheet_01.png` trước khi đóng handover.
   - *(Lưu ý trung thực: tác vụ render `.mkv` trên máy cũ đã được dừng giữa chừng để Owner chuyển qua PC build nhanh; `build-manifest.json` cũ đã bị xóa khi bắt đầu build và sẽ được tạo mới tự động sau khi PC chạy xong lệnh bên dưới.)*

---

## 2. Lệnh Chạy Trên PC để Render `.mkv` & `.srt` Cuối (`build/` gitignored theo `D-028`)

Từ root repo trên PC:

```powershell
git checkout main
git pull origin main

$vp39 = "Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en"

# (Tùy chọn kiểm nhanh trước render nếu muốn)
.\vidkit.cmd video-build $vp39 --lint-only

# Chạy build bản cuối 1080p @ 30fps (tự tạo .mkv, .srt và build-manifest.json mới)
.\vidkit.cmd video-make $vp39 --quality final --workers 5 --scene-cache on
```

### Trạng thái build cuối đã hoàn tất trên PC (`2026-12-14T12:18:13Z`):
1. **Tệp đầu ra (nằm cục bộ ngoài Git tại `produce/VP-039_en/build/`):**
   - `weapons-of-the-vietnam-war-explained.mkv`: **`186.60 MiB`** (`195,664,416 B`), `sha256_12: fa144418668b`, `1920×1080 @ 30 fps`, `h264 High` (`h264_nvenc`), `539.766 s` (`16,193` frames), **`-14.7 LUFS`**, **`-1.6 dBTP`**, `LRA 6.9 LU`, `0` C2PA, **`0` FLAG** (`video-sound`: `63/63` cảnh margin `>= 10.3 dB`).
   - `weapons-of-the-vietnam-war-explained.srt`: `11,183 B`, `sha256_12: 7dda2779e4d8`, **`137/137` cues** (`subrip eng default=1 forced=0`).
2. **Kiểm định trực quan & hồ sơ đã đồng bộ:** Đã mở kiểm **100% (`45/45`) contact sheets** + **`12` spot frames** (`build/frames/sheet_01.png` tại `24, 32, 62, 94, 118, 218, 255, 266, 439, 496, 519, 532 s`); đã cập nhật [`08_FINAL_QC.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md), [`Publish-Pack.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Publish-Pack.md) (`v1.5`), [`Results.md`](Videos/weapons-of-the-vietnam-war-explained/Results.md), [`TRACKING.md`](Videos/weapons-of-the-vietnam-war-explained/TRACKING.md) và `build-manifest.json`.

### Lưu ý kỹ thuật khi chạy `vidkit` trên Windows:
1. **Đa luồng (`--workers 5`, `EPIC-045C`):** Đã chạy ổn định với `h264_nvenc` (`1244.87 s`) và `--scene-cache on`.
2. **Nếu lỗi `WinError 32` trong `build/footage/*.cut*` (do Windows Defender / Indexer khóa thư mục tạm khi extract):** Xóa thư mục `build\footage\*.cut*` rồi chạy lại `video-make ... --scene-cache on` (các cảnh/footage đã giải nén trước đó sẽ được dùng lại).
3. **Biến thể Tiếng Việt sau này (`vi/`):** Khi chạy sang tiếng Việt cần cài `raqm` (`libraqm` / `fribidi` / `harfbuzz`) cho Pillow trên Windows (`ENV-3`). Bản `EN` hiện tại không bị ảnh hưởng.

---

## 3. Trạng thái Toàn Ngách & Việc Cần Làm Tiếp Theo

| Hạng mục | Trạng thái hiện tại | Hành động kế tiếp |
| :--- | :--- | :--- |
| **`EP-01` (`long/en`)** | `🟢 Master Built (fa144418668b)` · `🟡 Đánh giá contact sheet 8.0/10` · `🔴 HG-3` mở | Đã khóa hệ **Dark Cinematic** + `4` nguyên tắc chống *Container Addiction* vào [`D-217`](../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md), `rules/03_STYLE_GUIDE.md` & `Channel/`. **Chờ Owner kiểm `.mkv` trên điện thoại (`HG-3`) và quyết:** **(A)** giữ nguyên `fa144418668b` để đăng nếu nhịp thật đã ổn và áp dụng `D-217` từ `EP-02+`, hoặc **(B)** gỡ nhanh hộp `S06/S12/S45`, nới cỡ chữ `S53` & chẻ reveal `S09` trên `VP-039_en` trước khi xuất bản. |
| **`EP-01` (`short/en` phễu `D-088`)** | `🟢 QG-5 PASS` (`12` câu, `1:08`) | Chờ Owner gen `12` file TTS (`short/en/05b_VOICE_PRODUCTION.md`), sau đó chạy Tầng 6–8 làm video ngắn kéo phễu sang bản dài. |
| **`EP-02` (*Major Battles*) & `EP-03`** | `🟡 Topic Pool (#02)` / `wip/amn13-ep03` | Giữ worktree `Youtube-Plan-amn13` riêng cho `EP-03` (`D-173`); `EP-01` vẫn làm trực tiếp trên `main`. |
| **[`EPIC-045`](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/README.md) — Hậu kiểm Rule & `vidkit`** | `🟡 In progress` (`3/4` Done) | Đã xong `045A`, `045C`, `045D`; còn [`045B`](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045B_amn13-promote-ep01-visual-patterns-to-best-practice.md) (`Blocked`, chờ `EP-01 HG-3` ký duyệt để lưu mẫu Strategic Hamlet 75% + nền video này vào `Best-Practice-Visuals/`). |

---

## 4. Ràng buộc Workspace (Git)
- Không dùng `git add -A` nếu thư mục gốc có tệp chưa track ngoài phạm vi `AMN-13`; luôn `git add` đích danh thư mục `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/` và `Docs/Status.md`.
- Không commit thư mục `build/` (`.mkv`, `.srt`) hay `.env`.
