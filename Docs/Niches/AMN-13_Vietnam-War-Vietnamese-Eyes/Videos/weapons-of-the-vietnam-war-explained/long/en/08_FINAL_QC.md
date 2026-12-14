# 08 — Kiểm Định Cuối (Final Quality Control — Bản dài 16:9 `EN`)

<!-- SCHEMA: FINAL_QC_V2 -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`1920×1080`, `30 fps`, English)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes · *Where They Stood*
- **Dự án dựng Vidkit:** `produce/VP-039_en/` (`build-manifest.json` built `2026-12-14T02:05Z`, `--workers 3` / `h264_qsv`)
- **Tệp dựng chính:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.mkv` *(gitignored theo `D-028`)*
- **Tệp phụ đề rời:** `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.srt`
- **Ngày lập:** 2026-12-14
- **Cổng chất lượng:** `QG-8` / 🔴 `HG-3`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-3)

> **Tóm tắt kiểm định kỹ thuật & nội dung:** Bản dựng master cuối (`526.0 s` / `08:46`, `sha256_12: e31f92257450`) đã vượt qua `vidkit video-check`, `video-build --lint-only`, `video-sound`, và `vidkit video-make --quality final --workers 3` (`2026-12-14`) với **`0` FLAG**. Toàn bộ **`44/44` tờ contact sheet (bước 1 giây suốt 526 s)** và `137/137` câu phụ đề SRT rời đã được xuất mới (cùng `timeline.json`/`plates/` đã soi bằng mắt trước đó); **nhưng mọi ô kiểm trực tiếp trên điện thoại của Owner (§4) và dấu khóa 🔴 `HG-3` (§5) được giữ TRỐNG `[ ]` để `Nathan Tran` tự nghiệm thu.**

---

## 1. Thông số Kỹ thuật, Dữ liệu Đo & Kiểm tra Tệp (`D-185`)

| Hạng mục | Tiêu chuẩn | Đo thực tế trên `.mkv` cuối | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Container & Stream Video** | Matroska (`.mkv`), `H.264 High`, `yuv420p`, `1920×1080`, `30 fps` CFR | `matroska,webm`; `h264 High` (`h264_qsv`), `yuv420p`, `1920×1080`, `r=30/1 avg=30/1`, `default=1 forced=0`, `1.71 Mbit/s` | 🟢 PASS |
| **Kích thước & Chính sách Git (`D-028`)** | Tệp master `.mkv` đặt ngoài Git (`build/` gitignored); tài sản commit `< 50 MiB` | `112,558,771 B` (`107.34 MiB`), `sha256_12: e31f92257450`, không commit vào git | 🟢 PASS |
| **Thời lượng** | Khớp cấu trúc `8:46` (`526.0 s`) | Video `526.00 s` / Audio `526.021 s` (`Δ = 0.021 s <= 0.1 s`) | 🟢 PASS |
| **Audio Mix & Độ lớn** | `-14 ± 1.0 LUFS`, True Peak `<= -1.0 dBTP`, `AAC-LC 48 kHz stereo` | Integrated **`-14.8 LUFS`**, True Peak **`-1.0 dBTP`**, `LRA 6.0 LU`, `aac LC 48000 Hz 2 ch`, silence `none` | 🟢 PASS |
| **Lời nói đầu & Khoảng lặng** | Lời mở `<= 0.5 s`; không lặng `>= 0.8 s` bất thường giữa thoại | `AU-5: 0.00 s` (`T01` mở `0.40 s`); `AU-4: none` | 🟢 PASS |
| **Khung đen & Nhấp nháy** | Không black frames `>= 0.1 s`; sàng lọc luma không quá 3 nhịp đảo/giây | `VI-1: none`; `VI-3: frames=15780 swings=59 windows=none` | 🟢 PASS |
| **Kiểm chuyển động (`VI-2`, `MO-10`)** | Xác minh các đoạn tĩnh nhỏ không phải khung chết | `MO-0: 15780 frames`; `MO-8: 58 cuts, min 0.5 s, median 9.0 s`; `VI-2`/`MO-10` chỉ là hold bảo tàng/bài đọc tĩnh chủ ý (`S06`, `S09`, `S12`, `S23`, `S24`, `S27`, `S28`, `S29`, `S40` Biên Hòa `13 s`) | 🟢 REVIEWED |
| **Phụ đề `.srt` đóng gói (`D-185`)** | 1 track `subrip eng default=1 forced=0`, không burn-in đè hình; `<= 20 cps`, `<= 2` dòng | `DL-1..3 PASS`: `subrip eng default=1 forced=0`, **`137/137` cues** khớp tệp rời `sha256_12: afb97d7c38f3`, `over=none (<= 20 cps)`, `lines>2=none`, `short=none`, `overlap=none`, `TX-4: 521.7 vs 526.0 s` | 🟢 PASS |
| **Siêu dữ liệu C2PA (`CH-9`)** | `0` chữ ký `c2pa` / `jumbf` rò rỉ trong tệp đầu ra | Quét nhị phân trực tiếp trên `.mkv`: `c2pa_count = 0` | 🟢 PASS |
| **Môi trường Dựng (`video-doctor`)** | Ghi nhận trung thực trạng thái toolchain | `ENV-1..11` đều `PASS`, riêng `ENV-3 FLAG Pillow raqm: missing` trên Windows (`11 checks: 1 to fix` — chỉ ảnh hưởng dấu tiếng Việt trong golden tests; bản `EN` này không bị lệch dấu, cần xử lý trước bản `VI`) | 🟡 NOTED |

---

## 2. Kiểm tra Nội dung, Hình ảnh & Âm thanh (Sau Render Cuối)

1. **Đối chiếu Voice & Audio Mix với Kịch bản (`VO-1`, [`05_SCRIPT.md`](05_SCRIPT.md) `v1.3`):**
   - Toàn bộ **`95/95` câu thoại `Chuck Miller` (`Eleven v4`, `T01..T95`, `442.96 s` thô)** đã ghép đủ trên timeline `526.0 s` đúng mốc beat `B01..B23` (kể cả outro `T95` ở `8:32–8:41.68` gợi ý các chủ đề tiếp theo trong series `D-215`).
   - Toàn bộ `4` lớp âm thanh chạy khớp `06b v2.1`: nhạc nền `BGM-10/11/23/24/25/26` giữ dưới thoại `-14..-20 dB`, không đoạn nào bị `SOUND-UNDER` (`video-sound` trước render đạt `-14.7 LUFS`, mọi cảnh `>= 10.2 dB` margin), `SFX-25` room tone lót liên tục, `SFX-52` mở không gian hàng không, và `SFX` điểm nhấn đúng điểm cắt.
2. **Đối chiếu Phụ đề `.srt` với Kịch bản (`DL-5`):**
   - Trong vòng rà soát bản render đầu, phát hiện phụ đề kế thừa dạng đọc âm TTS (*"A-K-forty-seven"*, *"P-P-Sh-forty-one"*, *"nineteen sixty-two"*). Đã chuẩn hóa toàn bộ `95` câu trong `timeline.json` sang chính tả hiển thị chuẩn (`AK-47`, `M14`, `AR-15`, `SKS`, `PPSh-41`, `K-50M`, `21 of 30`, `1962`, `1968`, `1972`, `1975`, `B-52`, `SAM-2`) mà giữ nguyên 100% file audio gốc. Tệp `weapons-of-the-vietnam-war-explained.srt` cuối cùng (`137` cue) khớp lời nói từng câu của `05_SCRIPT.md`.
3. **Soi Contact Sheet `44/44` (`sheet_01..sheet_44`, 526 khung 1 giây/lần):**
   - Đã mở kiểm trực tiếp toàn bộ `44` tờ sheet sau render:
   - Các lỗi phát hiện ở bản dựng nháp đầu đã được sửa dứt điểm trước lần render cuối (`S09` dời credit sang nền tối đáy trái; `S11` đổi anchor `top` giữ trọn mũ & mặt chiến sĩ ở hầm; gỡ zoom gây chạm mép trái chữ trên `S05/06/07/23..29/45/51`; đổi `S49` sang `dz: +0.04` bỏ viền xám & hạ credit xuống `y=0.955`; giữ `S53`/`S54` ở `y=0.955` gọn sạch).
   - Toàn bộ `13` đoạn footage `VF-02..13` dựng bằng `fit: "contain"` nguyên khung, nhãn nguồn và `Illustrative AI texture` tách rõ khỏi nhau không chồng chữ, và vùng End Screen `511–526 s` chừa khoảng trống sạch góc phải.
4. **Kiểm tra An toàn Chính sách & Quyền (`[BAN-06]`, `D-113`, `D-216`):**
   - Đã loại bỏ hoàn toàn `VA-01`, không có thao tác lắp/tháo/sử dụng vũ khí, không tái dựng thương tích/bạo lực, `100%` tư liệu `VA-*` và `13` clip `VF-02..13` đúng giấy phép `PD-USGov` / `CC0` / `CC BY` / `CC BY-SA` kèm chuỗi credit đầy đủ trên video, thẻ nguồn cuối (`S53`) và mô tả.

---

## 3. Gói Xuất bản (`publish/`)

- **Mô tả & Bình luận ghim:** [`Publish-Pack.md`](publish/Publish-Pack.md) — sạch 100% mã nội bộ, có `CHAPTERS` khớp chính xác từng phân đoạn (`0:00` đến `7:56`), ghi rõ `Episode-Research-Notes.md` (chờ Owner dán URL công khai thật) và khai báo AI *Yes* cho YouTube Studio.
- **Bộ Thumbnail `16:9` (`publish/photo-set/` — `3` bản minh họa `1024×576` do Owner cung cấp, `0` C2PA, thay thế bộ Pillow cũ):**
  - Chính (tạm chọn): [`thumbnail_1.jpg`](publish/photo-set/thumbnail_1.jpg) / [`thumbnail_16x9.jpg`](publish/photo-set/thumbnail_16x9.jpg) (*Candidate A — VIETNAM WAR ARSENAL*, `470 KB`).
  - Thử nghiệm B: [`thumbnail_2.jpg`](publish/photo-set/thumbnail_2.jpg) (*Candidate B — RIFLES TO B-52s*, `457 KB`).
  - Thử nghiệm C: [`thumbnail_3.jpg`](publish/photo-set/thumbnail_3.jpg) (*Candidate C — WEAPONS OF VIETNAM*, `488 KB`).

---

## 4. Kiểm tra Trực tiếp trên Điện thoại (Phần của Owner — Để Trống)

- [ ] Nghe toàn bộ `08:46` ở âm lượng loa điện thoại (không tai nghe): giọng kể `Chuck Miller` rõ ràng, không đoạn nào bị nhạc/SFX lấn (`BGM-23..26` & `SFX-52`).
- [ ] Bật / tắt track phụ đề `.srt` trên trình phát (VLC / YouTube Unlisted): phụ đề bật tắt sạch, không sai chính tả, không trễ nhịp so với lời đọc (`DL-4`).
- [ ] Soi chuyển cảnh giữa footage lịch sử (`B-52`, `UH-1`, `M113`, `CH-47`, `155mm`) và các khung tài liệu giấy (`M14/M16`, `K-50M`, `War in the Sky`) trên màn hình nhỏ `<= 6.5"`: chữ, nhãn nguồn và góc `Illustrative AI texture` đọc được trọn vẹn.
- [ ] Soi 3 thumbnail trong `photo-set/` ở cỡ lưới điện thoại nhỏ (chọn bản chính tải lên).

---

## 5. Rà soát Cổng `QG-8` & Phê duyệt Xuất bản (`🔴 HG-3`)

- [x] `[QG8-CRIT-1]` — Tệp `.mkv` & `.srt` đạt chuẩn `Profile B: Long 16:9` (`D-185`, `1920×1080`, `30 fps`, `sha256_12: e31f92257450`).
- [x] `[QG8-CRIT-2]` — Âm thanh đạt `-14.8 LUFS` / `-1.0 dBTP`, không lặng/lỗi decode trên `95/95` take.
- [x] `[QG8-CRIT-3]` — Đối chiếu kịch bản & phụ đề `137/137` cue khớp `05_SCRIPT.md v1.3`.
- [x] `[QG8-CRIT-4]` — Soi đủ `44/44` contact sheets `1 s` của bản render cuối; `0` lỗi cắt chữ, `0` viền xám, `0` chồng chữ.
- [x] `[QG8-CRIT-5]` — `0` C2PA tag, công bố AI đầy đủ trên End Screen, thẻ `Illustrative AI texture` và `Publish-Pack.md`.
- [x] `[QG8-CRIT-6]` — Gói `Publish-Pack.md` + `3` thumbnail `photo-set/` hoàn chỉnh, sạch mã nội bộ.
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
  notes: "Ready for Nathan Tran mobile playback check & YouTube Studio unlisted upload review."
```
