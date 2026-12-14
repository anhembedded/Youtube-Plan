# 08 — Kiểm Định Cuối (Final Quality Control — Bản dài 16:9 `EN`)

<!-- SCHEMA: FINAL_QC_V2 -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`1920×1080`, `30 fps`, English)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes · *Where They Stood*
- **Dự án dựng Vidkit:** `produce/VP-039_en/` (`build-manifest.json` built `2026-12-14T13:12:20Z`, `--workers 5 --scene-cache on` / `h264_nvenc`)
- **Tệp dựng chính:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.mkv` *(gitignored theo `D-028`)*
- **Tệp phụ đề rời:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.srt`
- **Ngày lập:** 2026-12-14
- **Cổng chất lượng:** `QG-8` / 🔴 `HG-3`
- **Trạng thái:** 🟢 Master Built (`0482d6b711cd`, `0` FLAG · đã áp dụng [`D-217`](../../../../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md) bỏ container & biên đạo nhịp) · 🟡 **Chờ Owner kiểm trực tiếp trên điện thoại (§4) & duyệt `🔴 HG-3`**

> **Cập nhật 2026-12-14 (v7 — Final PC Build · Anti-Container & Visual Choreography [`D-217`]):** Bản rebuild `--quality final --workers 5 --scene-cache on` (`h264_nvenc`, `705.67 s`) đã hoàn tất sạch với **`0` FLAG** (`539.77 s` / `09:00`, `16,193` frames, **`188.78 MiB` / `197,949,198 B`**, `sha256_12: 0482d6b711cd`, **`-14.7 LUFS`**, **`-1.6 dBTP`**, `LRA 6.9 LU`, `0` C2PA, `137` SRT cues `7dda2779e4d8`, `build-manifest.json` đồng bộ) sau khi triển khai đầy đủ nâng cấp `D-217` trên nền **Dark Cinematic** (`24` phân cảnh nền phim lưu trữ `75%` + `14` cảnh footage toàn khung + `2` cửa sổ PiP):
> 1. **Gỡ bỏ toàn bộ *Container Addiction* trên `S06`, `S12`, `S45`, `S53`:** `S06` (*Wood and Alloy*) chuyển sang `1` canvas thống nhất với `M14` & `M16A1` cỡ lớn trực tiếp trên nền phim `NARA ARC 31818`; `S12` (*SKS*) tách lại cutout sạch `VA-51` bằng `birefnet-general` bỏ hoàn toàn hộp chữ nhật & badge; `S45` (*UH-1 vs AH-1G*) bỏ `2` thẻ card sản phẩm thay bằng bố cục mở `4:3` cân xứng (`VF-08b` `rect: [0.075, 0.200, 0.450, 0.700]` khớp `AH-1G`); `S53` (*Selected Sources*) gỡ hộp ngoài, tách `2` cột chữ to (`19–21 px`) thoáng trên nền rotor `127-R-4819` (giúp xóa nốt điểm dừng tĩnh `521.8 s` ở `VI-2`).
> 2. **Biên đạo thời gian cho `S09` (`21 / 30`):** Chia thành `Observe` (`54.46 s`, ảnh người lính) $\rightarrow$ `Investigate` (`55.30 s`, `PL-371` bối cảnh *1967 Congressional Inquiry*) $\rightarrow$ `Discover` (`59.20–59.46 s`, bật số liệu `21 / 30` + gạch vàng `FX-24` khớp lời đọc `T14`). Giữ trọn `95/95` thoại `Chuck Miller`, khoảng nghỉ `3.0 s` cuối chapter, `S01` trọn súng, `S14` không cắt chữ và `S54` (`0%` zoom End Screen).

---

## 1. Thông số Kỹ thuật, Dữ liệu Đo & Kiểm tra Tệp (`D-185`)

| Hạng mục | Tiêu chuẩn | Đo thực tế trên `.mkv` cuối | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Container & Stream Video** | Matroska (`.mkv`), `H.264 High`, `yuv420p`, `1920×1080`, `30 fps` CFR | `matroska,webm`; `h264 High` (`h264_nvenc`), `yuv420p`, `1920×1080`, `r=30/1 avg=30/1`, `default=1 forced=0`, `2.93 Mbit/s` (`2933852` bps) | 🟢 PASS |
| **Kích thước & Chính sách Git (`D-028`)** | Tệp master `.mkv` đặt ngoài Git (`build/` gitignored); tài sản commit `< 50 MiB` | `197,949,198 B` (`188.78 MiB`), `sha256_12: 0482d6b711cd`, không commit vào git | 🟢 PASS |
| **Thời lượng** | Khớp cấu trúc `09:00` (`539.78 s`) | `539.766 s` (`16,193` frames, `--workers 5 --scene-cache on`) | 🟢 PASS |
| **Audio Mix & Độ lớn** | `-14 ± 1.0 LUFS`, True Peak `<= -1.0 dBTP`, `AAC-LC 48 kHz stereo` | Integrated **`-14.7 LUFS`**, True Peak **`-1.6 dBTP`** (`video-sound` peak `-2.0`), `LRA 6.9 LU`, `63/63` cảnh margin `>= 10.3 dB`, silence `none` | 🟢 PASS |
| **Lời nói đầu & Khoảng lặng** | Lời mở `<= 0.5 s`; không lặng `>= 0.8 s` bất thường giữa thoại | `AU-5: 0.00 s` (`T01` mở `0.40 s`); `AU-4: none` | 🟢 PASS |
| **Khung đen & Nhấp nháy** | Không black frames `>= 0.1 s`; sàng lọc luma không quá 3 nhịp đảo/giây | `VI-1: none`; `VI-3: frames=16193 swings=57 windows=none` | 🟢 PASS |
| **Kiểm chuyển động (`VI-2`, `MO-10`)** | Xác minh các đoạn tĩnh nhỏ không phải khung chết | `MO-0: 16193 frames`; `MO-8: 54 cuts, min 0.5 s, median 9.0 s`; `MO-9: med 0.50, p95 4.63`; `VI-2: 130.4+1.6` (`521.8 s` hết tĩnh sau gỡ hộp `S53`); `MO-10: 384 s, 13 s` (`S40` pháo 13s); `S54` giữ tĩnh `0%` UI trên nền video | 🟢 REVIEWED |
| **Phụ đề `.srt` đóng gói (`D-185`)** | 1 track `subrip eng default=1 forced=0`, không burn-in đè hình; `<= 20 cps`, `<= 2` dòng | `DL-1..3 PASS`: `subrip eng default=1 forced=0`, **`137/137` cues** khớp tệp rời `sha256_12: 7dda2779e4d8`, `over=none (<= 20 cps)`, `lines>2=none`, `short=none`, `overlap=none`, `TX-4: 535.5 vs 539.8 s` | 🟢 PASS |
| **Siêu dữ liệu C2PA (`CH-9`)** | `0` chữ ký `c2pa` / `jumbf` rò rỉ trong tệp đầu ra | Quét nhị phân trực tiếp trên `.mkv`: `c2pa_count = 0` | 🟢 PASS |
| **Môi trường Dựng (`video-doctor`)** | Ghi nhận trung thực trạng thái toolchain | `ENV-1..11` đều `PASS`, riêng `ENV-3 FLAG Pillow raqm: missing` trên Windows (`11 checks: 1 to fix` — chỉ ảnh hưởng dấu tiếng Việt trong golden tests; bản `EN` này không bị lệch dấu, cần xử lý trước bản `VI`) | 🟡 NOTED |

---

## 2. Kiểm tra Nội dung, Hình ảnh & Âm thanh (Sau Render Cuối)

1. **Đối chiếu Voice & Audio Mix với Kịch bản (`VO-1`, [`05_SCRIPT.md`](05_SCRIPT.md) `v1.3`):**
   - Toàn bộ **`95/95` câu thoại `Chuck Miller` (`Eleven v4`, `T01..T95`, `442.96 s` thô)** đã ghép đủ trên timeline `539.78 s` (`09:00`) đúng mốc beat `B01..B23` (kể cả outro `T95` ở cuối video gợi ý các chủ đề tiếp theo trong series `D-215`).
   - Toàn bộ `4` lớp âm thanh chạy khớp `06b v2.1`: nhạc nền `BGM-10/11/23/24/25/26` giữ dưới thoại `-14..-20 dB`, không đoạn nào bị `SOUND-UNDER` (`video-sound` trên `VP-039_en` đạt `-14.7 LUFS`, mọi cảnh `>= 10.3 dB` margin tại `SC-S29`), `SFX-25` room tone lót liên tục, `SFX-52` mở không gian hàng không, và `SFX` điểm nhấn đúng điểm cắt.
2. **Đối chiếu Phụ đề `.srt` với Kịch bản (`DL-5`):**
   - Trong vòng rà soát bản render đầu, phát hiện phụ đề kế thừa dạng đọc âm TTS (*"A-K-forty-seven"*, *"P-P-Sh-forty-one"*, *"nineteen sixty-two"*). Đã chuẩn hóa toàn bộ `95` câu trong `timeline.json` sang chính tả hiển thị chuẩn (`AK-47`, `M14`, `AR-15`, `SKS`, `PPSh-41`, `K-50M`, `21 of 30`, `1962`, `1968`, `1972`, `1975`, `B-52`, `SAM-2`) mà giữ nguyên 100% file audio gốc. Tệp `weapons-of-the-vietnam-war-explained.srt` cuối cùng (`137` cue) khớp lời nói từng câu của `05_SCRIPT.md`.
3. **Soi Contact Sheet các phân cảnh sửa (`sheet_03, 05, 06, 08, 09, 37, 38, 43, 44`) & `12` khung kiểm chi tiết (`build/frames/sheet_01.png`):**
   - Đã mở kiểm trực tiếp toàn bộ contact sheets vùng vừa dựng lại (`S06`, `S09`, `S12`, `S45`, `S53`) + bộ `12` spot frames (`24, 32, 55, 57, 62, 94, 118, 255, 439, 496, 519, 532 s`) trên bản `0482d6b711cd` (sau khi bản `fa144418668b` trước đó đã soi đủ `45/45` sheets và các cảnh giữ nguyên dùng chung segment từ `--scene-cache on`):
   - `S06` (*Wood & Alloy*, `28–35 s`), `S09` (*21 / 30* biên đạo 3 bước `55 -> 57 -> 60 s`), `S12` (*SKS* sạch nòng không hộp, `89–100 s`), `S45` (*UH-1 4:3 PiP vs AH-1G*, `435–445 s`) và `S53` (*Selected Sources* chữ `19–21 px` bỏ hộp, `515–524 s`) hiển thị sắc nét, không cắt chữ, không đụng dòng nguồn.
   - Toàn bộ `14` phân cảnh footage toàn khung (`VF-02..13`) + `2` PiP (`S17`, `S45`) dựng `fit: "contain"` nguyên khung, nhãn nguồn sạch chữ, không gắn `"Illustrative AI texture"` đè khung hình.
4. **Kiểm tra An toàn Chính sách & Quyền (`[BAN-06]`, `D-113`, `D-216`):**
   - Đã loại bỏ hoàn toàn `VA-01`, không có thao tác lắp/tháo/sử dụng vũ khí, không tái dựng thương tích/bạo lực, `100%` tư liệu `VA-*` và `13` clip `VF-02..13` đúng giấy phép `PD-USGov` / `CC0` / `CC BY` / `CC BY-SA` kèm chuỗi credit đầy đủ trên video, thẻ nguồn cuối (`S53`) và mô tả.

---

## 3. Gói Xuất bản (`publish/`)

- **Mô tả & Bình luận ghim:** [`Publish-Pack.md`](publish/Publish-Pack.md) (`v1.6`) — sạch 100% mã nội bộ, có `CHAPTERS` khớp `timeline.json` mới (`0:00` đến `8:10`, tổng `09:00`), đồng bộ số đo `0482d6b711cd` & cơ cấu hình ảnh thực tế (`57.3%` Track 0 có phim lưu trữ chuyển động / `59.0%` gồm PiP `S17`), ghi rõ `Episode-Research-Notes.md` (chờ Owner dán URL công khai thật) và khai báo AI *Yes* cho YouTube Studio.
- **Bộ Thumbnail `16:9` (`publish/photo-set/` — `3` bản minh họa `1024×576` do Owner cung cấp, `0` C2PA, thay thế bộ Pillow cũ):**
  - Chính (tạm chọn): [`thumbnail_1.jpg`](publish/photo-set/thumbnail_1.jpg) / [`thumbnail_16x9.jpg`](publish/photo-set/thumbnail_16x9.jpg) (*Candidate A — VIETNAM WAR ARSENAL*, `470 KB`).
  - Thử nghiệm B: [`thumbnail_2.jpg`](publish/photo-set/thumbnail_2.jpg) (*Candidate B — RIFLES TO B-52s*, `457 KB`).
  - Thử nghiệm C: [`thumbnail_3.jpg`](publish/photo-set/thumbnail_3.jpg) (*Candidate C — WEAPONS OF VIETNAM*, `488 KB`).

---

## 4. Kiểm tra Trực tiếp trên Điện thoại (Phần của Owner — Để Trống)

- [ ] Nghe toàn bộ bản rebuild `09:00` ở âm lượng loa điện thoại (không tai nghe): giọng kể `Chuck Miller` (sau khi thay `T15`/`T19` `[slight firmly]`) rõ ràng, khoảng nghỉ `3 s` chuyển chapter dễ chịu, không đoạn nào bị nhạc/SFX lấn (`BGM-23..26` & `SFX-52`).
- [ ] Bật / tắt track phụ đề `.srt` trên trình phát (VLC / YouTube Unlisted): phụ đề bật tắt sạch, không sai chính tả, không trễ nhịp so với lời đọc (`DL-4`).
- [ ] Soi chuyển cảnh giữa footage lịch sử (`B-52`, `UH-1`, `M113`, `CH-47`, `155mm`), bảng `4` khẩu súng (`S14`), mở đầu `PPSh-41` trọn khung (`S01`) và End Screen tĩnh (`S54`) trên màn hình nhỏ `<= 6.5"`.
- [ ] Soi 3 thumbnail trong `photo-set/` ở cỡ lưới điện thoại nhỏ (chọn bản chính tải lên).

---

## 5. Rà soát Cổng `QG-8` & Phê duyệt Xuất bản (`🔴 HG-3`)

- [x] `[QG8-CRIT-1]` — Tệp `.mkv` & `.srt` `09:00` (`539.77 s`, `0482d6b711cd`) đạt chuẩn `Profile B: Long 16:9` (`D-185`, `1920×1080`, `30 fps`, khớp `build-manifest.json`).
- [x] `[QG8-CRIT-2]` — Âm thanh `.mkv` đạt `-14.7 LUFS` / `-1.6 dBTP`, `AU-4: none`, `16,193` frames `0` FLAG (`video-sound` `63/63` cảnh margin `>= 10.3 dB`, `VI-2` hết tĩnh tại `S53`).
- [x] `[QG8-CRIT-3]` — Phụ đề `.srt` `137/137` cue (`7dda2779e4d8`) khớp `05_SCRIPT.md v1.3`, `over=none`, `lines>2=none`.
- [x] `[QG8-CRIT-4]` — Đã mở kiểm **toàn bộ sheets cảnh sửa** (`sheet_03, 05, 06, 08, 09, 37, 38, 43, 44`) + `12` khung kiểm (`build/frames/sheet_01.png`) trên `0482d6b711cd` (bỏ hộp `S06/S12/S45/S53`, biên đạo 3 bước `S09`, giữ `S01/S14/S54` chuẩn).
- [x] `[QG8-CRIT-5]` — `0` C2PA tag, công bố AI đầy đủ trên End Screen và `Publish-Pack.md` (`đã` gỡ nhãn `Illustrative AI texture` đè khung hình).
- [x] `[QG8-CRIT-6]` — Gói `Publish-Pack.md` (`v1.6`) + `3` thumbnail `photo-set/` hoàn chỉnh, sạch mã nội bộ.
- [x] `[QG8-CRIT-7]` — Bản `.mkv` giữ ở `produce/VP-039_en/build/` (gitignored theo `D-028`), không commit file `> 50 MiB`.
- [ ] `[QG8-CRIT-8]` — **Owner (`Nathan Tran`)** xác nhận kiểm trực tiếp trên điện thoại (§4), kiểm tra bản YouTube Studio unlisted/draft và ký phê duyệt **`🔴 HG-3`**.

```yaml
OWNER_HG3_BLOCK:
  gate: HG-3 / QG-8
  episode: weapons-of-the-vietnam-war-explained (AMN-13 EP-01 long/en)
  status: PENDING_OWNER_REVIEW
  approved_by: null
  date: null
  selected_thumbnail: Concept A (thumbnail_1.jpg) - pending owner confirmation
  phone_check_verified: false
  notes: "Rebuilt 539.77s MKV (--workers 5 --scene-cache on, h264_nvenc: sha256_12 0482d6b711cd, 188.78 MiB, -14.7 LUFS, -1.6 dBTP, 0 FLAG) applying D-217 anti-container layouts on S06/S12/S45/S53 & 3-step Observe->Investigate->Discover choreography on S09. Ready for Owner phone check & HG-3 approval."
```
