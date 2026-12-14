# 08 — Kiểm Định Cuối (Final Quality Control — Bản dài 16:9 `EN`)

<!-- SCHEMA: FINAL_QC_V2 -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`1920×1080`, `30 fps`, English)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes · *Where They Stood*
- **Dự án dựng Vidkit:** `produce/VP-039_en/` (`vidkit video-make --quality final --workers 5 --scene-cache on --accept` / `h264_nvenc`, rebuilt `2026-12-14` sau nâng cấp `05_SCRIPT` `v1.5` theo `D-218`)
- **Tệp dựng chính:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.mkv` *(gitignored theo `D-028`)*
- **Tệp phụ đề rời:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.srt`
- **Ngày lập:** 2026-12-14
- **Cổng chất lượng:** `QG-8` / 🔴 `HG-3`
- **Trạng thái:** 🟢 Master Built (`c0bd091b9938`, `0` FLAG · `v1.5` `95/95` TTS đo thật `428.56 s`, sửa `T15` tự nhiên + cấm `[firmly]` + `S11` toàn cảnh `PL-372`) · 🟡 **Chờ Owner kiểm trực tiếp trên điện thoại (§4) & duyệt `🔴 HG-3`**

> **Cập nhật 2026-12-14 (v10 — Final PC Rebuild · Sửa `T15` + Cấm `[firmly]` + `S11` Toàn Cảnh `PL-372`):** Bản `vidkit video-make --quality final --workers 5 --scene-cache on --accept` (`h264_nvenc`, `972.27 s`) và `vidkit video-review` đã hoàn tất sạch với **`0` FLAG** (`525.97 s` / `08:46`, `15,779` frames, **`185.19 MiB` / `194,189,506 B`**, `sha256_12: c0bd091b9938`, **`-14.7 LUFS`**, **`-1.3 dBTP`** (`video-sound` `-14.6 LUFS` / `-2.0 dBTP`), `LRA 6.2 LU`, `0` C2PA, `131` SRT cues `506499caf419`, `vidkit video-check`: **`complete`**):
> 1. **Sửa thoại `T15` & cấm vĩnh viễn `[firmly]` (`BANNED_TAGS`):** Thay câu `[firmly] That's one group, remember, not the whole army.` sang `[conversational] Still, that was just one sample, not the whole army.` (`T15_narrator_b03_05.mp3` = `3.76 s`, `Chuck Miller · Eleven v4`, `95/95` = `428.56 s` thô, `8.19 MiB`), đưa `"firmly"` vào danh sách cấm trên toàn repo (`strip_voice_tags.py`, template `05b`, `WORKFLOW_05`, `03_STYLE_GUIDE.md`) và căn lại `timeline.json` (`525.96 s` / `08:45.96`, `min gap = 0.34 s`).
> 2. **Sửa khung toàn cảnh `S11` (`PL-372` từ `VA-04`):** Tạo bản khung ngang `1920×1080` `PL-372_s11-va04-16x9.jpg` đặt nguyên khung ảnh dọc `VA-04` trên nền làm tối mờ (`GaussianBlur`) để hiện trọn mũ, gương mặt, toàn bộ súng SKS kèm lê gập, đôi dép và cửa hầm, hết lỗi crop chặt đỉnh đầu.
> 3. **Nghiệm thu trực tiếp bản `c0bd091b9938` (`video-check`: `complete`):** Đã nghe kiểm trực tiếp `mkv_b03_t15.mp3` trích từ `.mkv` mới (giọng trò chuyện tự nhiên, không còn gắt) và mở kiểm `sheet_07.png` / `sheet_08.png` (`44/44` contact sheets mới) xác nhận `S11` trọn khung, sạch viền quét trắng. Giữ nguyên cutout M79/SKS sạch (`S14`, `S15a/b`), `[chuckles]` `T51` và gỡ container `D-217`.

---

## 1. Thông số Kỹ thuật, Dữ liệu Đo & Kiểm tra Tệp (`D-185`)

| Hạng mục | Tiêu chuẩn | Đo thực tế trên `.mkv` cuối | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Container & Stream Video** | Matroska (`.mkv`), `H.264 High`, `yuv420p`, `1920×1080`, `30 fps` CFR | `matroska,webm`; `h264 High` (`h264_nvenc`), `yuv420p`, `1920×1080`, `30 fps` CFR, `0` FLAG (`video-make` `972.27 s`, `video-check`: `complete`, `video-review` `exit 0`) | 🟢 PASS |
| **Kích thước & Chính sách Git (`D-028`)** | Tệp master `.mkv` đặt ngoài Git (`build/` gitignored); tài sản commit `< 50 MiB` | `194,189,506 B` (`185.19 MiB`), `sha256_12: c0bd091b9938`, không commit vào git | 🟢 PASS |
| **Thời lượng** | Khớp cấu trúc `08:46` (`525.96 s`) | `525.97 s` (`15,779` frames, `--workers 5 --scene-cache on --accept`) | 🟢 PASS |
| **Audio Mix & Độ lớn** | `-14 ± 1.0 LUFS`, True Peak `<= -1.0 dBTP`, `AAC-LC 48 kHz stereo` | Integrated **`-14.7 LUFS`**, True Peak **`-1.3 dBTP`** (`video-sound` `-14.6 LUFS / -2.0 dBTP`), `LRA 6.2 LU`, silence `none` toàn bộ các cảnh | 🟢 PASS |
| **Lời nói đầu & Khoảng lặng** | Lời mở `<= 0.5 s`; không lặng `>= 0.8 s` bất thường giữa thoại | `AU-5: 0.00 s` (`T01` mở `0.40 s`); `AU-4: none` | 🟢 PASS |
| **Khung đen & Nhấp nháy** | Không black frames `>= 0.1 s`; sàng lọc luma không quá 3 nhịp đảo/giây | `VI-1: none`; `VI-3: frames=15779 swings=57 windows=none` | 🟢 PASS |
| **Kiểm chuyển động (`VI-2`, `MO-10`)** | Xác minh các đoạn tĩnh nhỏ không phải khung chết | `VI-2: none`; `MO-0: 15779 frames`; `MO-8: 55 cuts, min 0.5, median 8.1`; `MO-9: 0.53, 4.65`; `MO-10: 375 s, 11 s` (`S40` pháo 11s) | 🟢 REVIEWED |
| **Phụ đề `.srt` đóng gói (`D-185`)** | 1 track `subrip eng default=1 forced=0`, không burn-in đè hình; `<= 20 cps`, `<= 2` dòng | `DL-1..3 PASS`: `subrip eng default=1 forced=0`, **`131/131` cues** khớp tệp rời `sha256_12: 506499caf419`, `over=none (<= 20 cps)`, `lines>2=none`, `short=none`, `overlap=none`, `TX-4: 521.6 vs 526.0 s` | 🟢 PASS |
| **Siêu dữ liệu C2PA (`CH-9`)** | `0` chữ ký `c2pa` / `jumbf` rò rỉ trong tệp đầu ra | Quét nhị phân trực tiếp trên `.mkv`: `c2pa_count = 0` | 🟢 PASS |
| **Môi trường Dựng (`video-doctor`)** | Ghi nhận trung thực trạng thái toolchain | `ENV-1..11` đều `PASS`, riêng `ENV-3 FLAG Pillow raqm: missing` trên Windows (`11 checks: 1 to fix` — chỉ ảnh hưởng dấu tiếng Việt trong golden tests; bản `EN` này không bị lệch dấu, cần xử lý trước bản `VI`) | 🟡 NOTED |

---

## 2. Kiểm tra Nội dung, Hình ảnh & Âm thanh (Sau Render Cuối)

1. **Đối chiếu Voice & Audio Mix với Kịch bản (`VO-1`, [`05_SCRIPT.md`](05_SCRIPT.md) `v1.5`):**
   - Toàn bộ **`95/95` câu thoại `Chuck Miller` (`Eleven v4`, `T01..T95`, `428.56 s` thô gồm `T15` sửa sang `[conversational]` + `T51` `[chuckles]` `3.76 s` đã audition)** đã ghép đủ trên timeline `525.96 s` (`08:46`) đúng mốc beat `B01..B23` (kể cả outro `T95` tại `S54`).
   - Toàn bộ `4` lớp âm thanh chạy khớp `06b v2.2`: nhạc nền `BGM-10/11/23/24/25/26` giữ dưới thoại, không đoạn nào bị `SOUND-UNDER` (`video-sound` đạt `-14.6 LUFS / -2.0 dBTP`, silence `none`), `SFX-25` room tone lót liên tục, `SFX-52` mở không gian hàng không, và `SFX` điểm nhấn đúng điểm cắt; đã nghe trực tiếp `mkv_b03_t15.mp3` trích từ `.mkv` cuối xác nhận câu `T15` mới tự nhiên.
2. **Đối chiếu Phụ đề `.srt` với Kịch bản (`DL-5`):**
   - Toàn bộ `95` câu trong `timeline.json` giữ chính tả hiển thị chuẩn (`AK-47`, `M14`, `AR-15`, `SKS`, `PPSh-41`, `K-50M`, `21 of 30`, `1962`, `1968`, `1972`, `1975`, `B-52`, `SAM-2`). Tệp `weapons-of-the-vietnam-war-explained.srt` cuối cùng (`131` cue) khớp `100%` lời nói của `05_SCRIPT.md v1.5`.
3. **Soi Contact Sheet (`sheet_07.png`, `sheet_08.png` trên `c0bd091b9938`; cộng `sheet_01/11/21/44` vòng `v9`):**
   - Đã mở kiểm trực tiếp `sheet_07.png` & `sheet_08.png` xác nhận `S11` dùng `PL-372` hiển thị trọn khung `VA-04` (lính NLF, SKS + lê gập, cửa hầm), sạch viền quét trắng. Trước đó đã kiểm `sheet_01`, `sheet_11` (`S14/S15a/b`), `sheet_21` (`K-50M`) và `sheet_44` (`S54` `0%` zoom) trên `44/44` contact sheets.
   - Toàn bộ `14` phân cảnh footage toàn khung (`VF-02..13`) + `2` PiP (`S17`, `S45`) dựng `fit: "contain"` nguyên khung, nhãn nguồn sạch chữ, không gắn `"Illustrative AI texture"` đè khung hình.
4. **Kiểm tra An toàn Chính sách & Quyền (`[BAN-06]`, `D-113`, `D-216`):**
   - Đã loại bỏ hoàn toàn `VA-01`, không có thao tác lắp/tháo/sử dụng vũ khí, không tái dựng thương tích/bạo lực, `100%` tư liệu `VA-*` và `13` clip `VF-02..13` đúng giấy phép `PD-USGov` / `CC0` / `CC BY` / `CC BY-SA` kèm chuỗi credit đầy đủ trên video, thẻ nguồn cuối (`S53`) và mô tả.

---

## 3. Gói Xuất bản (`publish/`)

- **Mô tả & Bình luận ghim:** [`Publish-Pack.md`](publish/Publish-Pack.md) (`v1.9`) — sạch 100% mã nội bộ, có `CHAPTERS` khớp `timeline.json` mới (`0:00` đến `7:57`, tổng `08:46`), đồng bộ số đo `c0bd091b9938`, ghi rõ `Episode-Research-Notes.md` (chờ Owner dán URL công khai thật) và khai báo AI *Yes* cho YouTube Studio.
- **Bộ Thumbnail `16:9` (`publish/photo-set/` — `3` bản minh họa `1024×576` do Owner cung cấp, `0` C2PA, thay thế bộ Pillow cũ):**
  - Chính (tạm chọn): [`thumbnail_1.jpg`](publish/photo-set/thumbnail_1.jpg) / [`thumbnail_16x9.jpg`](publish/photo-set/thumbnail_16x9.jpg) (*Candidate A — VIETNAM WAR ARSENAL*, `470 KB`).
  - Thử nghiệm B: [`thumbnail_2.jpg`](publish/photo-set/thumbnail_2.jpg) (*Candidate B — RIFLES TO B-52s*, `457 KB`).
  - Thử nghiệm C: [`thumbnail_3.jpg`](publish/photo-set/thumbnail_3.jpg) (*Candidate C — WEAPONS OF VIETNAM*, `488 KB`).

---

## 4. Kiểm tra Trực tiếp trên Điện thoại (Phần của Owner — Để Trống)

- [ ] Nghe toàn bộ bản rebuild `08:46` (`v1.5`) ở âm lượng loa điện thoại (không tai nghe): giọng kể `Chuck Miller` (với lối kể *Natural Amused Storyteller* & `[chuckles]` tại `T51`) tự nhiên, nối mạch giữa các beat mượt mà, khoảng nghỉ dễ chịu, không đoạn nào bị nhạc/SFX lấn (`BGM-23..26` & `SFX-52`).
- [ ] Bật / tắt track phụ đề `.srt` trên trình phát (VLC / YouTube Unlisted): phụ đề bật tắt sạch, không sai chính tả, không trễ nhịp so với lời đọc (`DL-4`).
- [ ] Soi chuyển cảnh giữa footage lịch sử (`B-52`, `UH-1`, `M113`, `CH-47`, `155mm`), bảng `4` khẩu súng (`S14`), mở đầu `PPSh-41` trọn khung (`S01`) và End Screen tĩnh (`S54`) trên màn hình nhỏ `<= 6.5"`.
- [ ] Soi 3 thumbnail trong `photo-set/` ở cỡ lưới điện thoại nhỏ (chọn bản chính tải lên).

---

## 5. Rà soát Cổng `QG-8` & Phê duyệt Xuất bản (`🔴 HG-3`)

- [x] `[QG8-CRIT-1]` — Tệp `.mkv` & `.srt` `08:46` (`525.97 s`, `c0bd091b9938`) đạt chuẩn `Profile B: Long 16:9` (`D-185`, `1920×1080`, `30 fps`, `0` FLAG qua `video-review`, `video-check`: `complete`).
- [x] `[QG8-CRIT-2]` — Âm thanh `.mkv` đạt `-14.7 LUFS` / `-1.3 dBTP`, `AU-4: none`, `VI-2: none`, `15,779` frames `0` FLAG (`video-sound` `-14.6 LUFS / -2.0 dBTP`; đã nghe kiểm trích đoạn `T15` mix từ `.mkv`).
- [x] `[QG8-CRIT-3]` — Phụ đề `.srt` `131/131` cue (`506499caf419`) khớp `05_SCRIPT.md v1.5`, `over=none`, `lines>2=none`.
- [x] `[QG8-CRIT-4]` — Đã mở kiểm `sheet_07.png` & `sheet_08.png` (`S11` `PL-372`) trên `c0bd091b9938` (`44/44` contact sheets).
- [x] `[QG8-CRIT-5]` — `0` C2PA tag, công bố AI đầy đủ trên End Screen và `Publish-Pack.md` (`đã` gỡ nhãn `Illustrative AI texture` đè khung hình).
- [x] `[QG8-CRIT-6]` — Gói `Publish-Pack.md` (`v1.9`) + `3` thumbnail `photo-set/` hoàn chỉnh, sạch mã nội bộ.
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
  notes: "Rebuilt 525.97s MKV (vidkit video-make --quality final --workers 5 --scene-cache on --accept, h264_nvenc: sha256_12 c0bd091b9938, 185.19 MiB, -14.7 LUFS, -1.3 dBTP, 0 FLAG, manifest complete) synced to D-218 v1.5 + T15 conversational replacement (firmly banned) + S11 full-scene PL-372. Ready for Owner phone check & HG-3 approval."
```
