# EPIC-020E — Đóng gói dự án `produce/VP-017_vi`, lắp âm thanh `SFX/BGM` từ `VP-011_en`, dựng video Spike `.mp4` (3 phương án chuyển động `OPT-A/B/C`) và ghi số đo giờ làm

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-24: *"Làm ở video tiếng Anh nào thì dùng đúng properti của video đó… đề xuất plan cho tui, cái này chỉ là spike video."* (Dịch: kế thừa nguyên cấu trúc dự án `VP-011_en` — `1080×1920`, `30 fps`, 6 cảnh `SC-1`..`SC-6`, bộ `SFX/BGM` có sẵn — để lắp bộ đồ họa 2D comic tiếng Việt vào `produce/VP-017_vi`, dựng video spike và ghi nhận kết quả đo lường).
**Risk:** 🟢 — nếu commit nhầm tệp `build-manifest.json` của bản thử khi chưa điền `Publish-Pack.md`, script `check_docs.py` sẽ báo lỗi (như đã lưu ý trong `VP-011_en/README.md`)
**Size:** M — cấu hình `project.json`, `scenes.json` cho `VP-017_vi`, chạy `video-check`, `video-make` và ghi báo cáo nghiệm thu spike vào `short/vi/08_FINAL_QC.md`
**Epic:** [EPIC-020](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-020A](../completed/EPIC-020A_vietnamese-script-and-voice-adaptation.md), [EPIC-020B](EPIC-020B_comic-style-bible-and-reference-mapping.md), [EPIC-020C](../completed/EPIC-020C_evidence-card-and-polaroid-compositing.md), [EPIC-020D](../completed/EPIC-020D_map-and-date-stamp-three-proposals.md)

---

## 1. Context and problem

### 1.1 Context
Dự án tiếng Anh [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/README.md) đã có sẵn `project.json` (`1080×1920`, `30 fps`), `scenes.json` (6 cảnh `SC-1`..`SC-6` kèm khai báo `sound_levels` và `sfx` cho từng cảnh) và thư mục `sound/` (25 tệp `SFX` + nhạc nền `BGM-18_archive-to-wistful-lanterns-fade08.mp3`). Lưu ý quan trọng: thư mục `produce/VP-005_vi` có sẵn trong video này là bản nháp cũ của **video dài** (2.380 dòng `scenes.json`), không phải bản Short; vì vậy bản Spike Short tiếng Việt sẽ sử dụng mã dự án mới **`produce/VP-017_vi`**.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các mốc chuyển hình trong `VP-011_en/scenes.json` đang neo theo từ khóa tiếng Anh (`{"say": "The National"}`, `{"say": "Historian"}`, `{"say": "Hanyok wrote"}`, `{"say": "The next day"}`, `{"say": "The Vietnamese"}`) | Khi chuyển sang phụ đề tiếng Việt `subtitles_vi.srt`, các mốc `{"say": "..."}` phải đổi sang từ khóa tiếng Việt tương ứng hoặc mốc giây chính xác, nếu không `vidkit` sẽ không tìm thấy từ khóa | `video-check` |
| PRB-2 | Tranh vẽ 2D comic nếu đứng yên quá lâu (> 7,5 giây) sẽ vi phạm ngưỡng `lint.still_seconds` của `CH-8` và tạo cảm giác slide tĩnh | Cần thiết lập chuyển động camera (`micro-push`/`pan-and-tilt-reveal` `dz`, `dx`, `dy`) và nhịp chuyển giữa các khung nền / khung ghim thẻ Polaroid | `CH-8`, `AX-8` |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | `python -m vidkit video-check` và `video-make` trên `produce/VP-017_vi` hoàn tất không lỗi | Mọi mốc `span` khớp với `subtitles_vi.srt`; không có khung nào vượt ngưỡng đứng hình `7.5s` (`CH-8`) | PRB-1, PRB-2 |
| CR-2 | Báo cáo đo lường Spike đầy đủ để Owner ra quyết định cho kênh tiếng Việt | Ghi rõ tổng thời gian thực hiện (phút/giờ cho từng bước A..E), chi phí (`0 USD`), đánh giá độ đồng bộ 2D comic và khuyến nghị trong `short/vi/08_FINAL_QC.md` | `PB-14`, `C3` |

## 3. Acceptance criteria
- [ ] 1. Tạo dự án `produce/VP-017_vi/project.json`, `scenes.json` và `README.md` kế thừa cấu hình âm thanh của [`produce/VP-011_en/project.json`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/project.json) và áp dụng phương án chuyển động (`OPT-A`, `OPT-B` hoặc `OPT-C`) cùng phương án bản đồ (`EPIC-020D`) mà Owner chọn (trả lời `CR-1`, `PRB-1`, `PRB-2`).
- [ ] 2. Chạy `python -m vidkit video-check` và `python -m vidkit video-make` tạo bản dựng video `.mp4` `1080×1920`, kiểm tra xong và xóa `build-manifest.json` tạm nếu chưa điền `Publish-Pack.md` để `check_docs.py` luôn xanh (trả lời `CR-1`).
- [ ] 3. Ghi kết quả nghiệm thu kỹ thuật, đường dẫn xem video và bảng đo thời gian làm Spike (`PB-14`) vào [`short/vi/08_FINAL_QC.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/08_FINAL_QC.md) (trả lời `CR-2`, `PB-14`).

## 4. Approach

### 4.1. Ba phương án Nhịp dựng & Chuyển động Camera (`OPT-A`, `OPT-B`, `OPT-C`) trong `vidkit` để Owner chọn

| Phương án | Cách dựng trong `scenes.json` | Ưu / Nhược điểm |
| :--- | :--- | :--- |
| **OPT-A (Recommended) — Chuyển động Điện ảnh Điềm tĩnh + Bật Thẻ Bằng chứng theo Nhịp Giọng đọc (Khớp `VP-011_en` nhất)** | Mỗi cảnh mở đầu bằng tranh nền 2D comic sạch (`VA-101`..`VA-110`) với cú máy `micro-push` push-in chậm (`dz: 0.04..0.06`), sau đó đúng tới từ khóa trong lời đọc thì chuyển sang (hoặc hiện lên) khung đã ghim thẻ tài liệu Polaroid (`VA-111a`..`VA-116`) kết hợp tô sáng `document-highlight`. | **Ưu:** Giữ nguyên nhịp đạo diễn đã được kiểm chứng của `VP-011_en`, chuyển cảnh điềm tĩnh đúng chuẩn `AX-8`, mắt người xem nắm được bối cảnh phòng ốc trước khi tập trung đọc thẻ bằng chứng. **Nhược:** Cần map chính xác các mốc `{"say": "..."}` sang tiếng Việt. |
| **OPT-B — Xuất cả 3 File Video `.mp4` tương ứng 3 Proposal A, B, C của `EPIC-020D`** | Tạo 3 tệp cấu hình cảnh (`scenes_optA.json`, `scenes_optB.json`, `scenes_optC.json`) và chạy `video-make` xuất ra 3 tệp video `.mp4` hoàn chỉnh để Owner xem chuyển động thực tế của cả 3 phương án bản đồ trên điện thoại. | **Ưu:** Owner được xem cả 3 bản video có tiếng, có chuyển động bản đồ thật chứ không chỉ xem ảnh tĩnh trên HTML. **Nhược:** Thời gian render `video-make` nhân 3 (thêm khoảng 3–5 phút máy chạy). |
| **OPT-C — Nhịp Truyện Tranh Nhanh (Fast Comic Cut — đổi góc máy mỗi 3–4 giây)** | Chia mỗi khung tranh 2D comic thành 2 cú máy liên tiếp trong `scenes.json`: 3 giây đầu cận cảnh nhân vật/chi tiết (`pan-and-tilt-reveal` crop vào góc), 3 giây sau kéo ra toàn cảnh + thẻ bằng chứng. | **Ưu:** Nhịp hình nhanh, giữ chân tốt trên Shorts/Reels. **Nhược:** Có thể hơi dồn dập ở cảnh đọc chữ tài liệu dài (`SC-3`, `SC-5`). |

---

### 4.2. Bảng Ánh xạ Mốc Từ khóa `{"say": "..."}` từ Tiếng Anh (`VP-011_en`) sang Tiếng Việt (`VP-017_vi`)

> **Hướng dẫn cho AI thực thi:** Khi chuyển `VP-011_en/scenes.json` sang `VP-017_vi/scenes.json`, hãy thay các mốc `{"say": "..."}` theo đúng bảng dưới đây (khớp với kịch bản tiếng Việt ở `EPIC-020A`):

| Cảnh | Mốc gốc trong `VP-011_en/scenes.json` | Mốc tiếng Việt thay thế trong `VP-017_vi/scenes.json` | Khung hình 2D Comic tương ứng |
| :---: | :--- | :--- | :--- |
| **SC-1** | `[0, 4.4]` → `[4.4, "end"]` | `[0, {"say": "Chúng tôi"}]` → `[{"say": "Chúng tôi"}, "end"]` | `VA-111a` (thẻ mờ trên nền phòng radio `VA-101`) → `VA-111b` (nhấn `"TWO COMRADES" / "HAI ĐỒNG CHÍ"` trên nền `VA-102`) |
| **SC-2** | `[0, "end"]`, mốc `{"say": "listening"}` | `[0, {"say": "Một trạm"}]` → `[{"say": "Một trạm"}, "end"]` | Theo Proposal Owner chọn ở `EPIC-020D`:<br>- Nếu `OPT-A`: `VA-103` (tàu bắn đêm 4/8) → `VA-104` (bản đồ comic sóng radio tới Philippines)<br>- Nếu `OPT-B`/`OPT-C`: `VA-103` kết hợp `map-journey` (`dark` hoặc `paper`) |
| **SC-3** | `[0, {"say": "The National", "plus": -2.0}]` → `[{"say": "The National"}, {"say": "Historian"}]` → `[{"say": "Historian"}, "end"]` | `[0, {"say": "Nhưng bản", "plus": -2.0}]` → `[{"say": "Nhưng bản"}, {"say": "Sử gia"}]` → `[{"say": "Sử gia"}, "end"]` | `VA-113a` (thẻ `"TWO COMRADES"` trên nền `VA-105`) → `VA-73` (2s màn đen khoảng lặng) → `VA-113b` (thẻ `"TWO SHIPS"` trên nền `VA-106`) → `VA-113c` (thẻ 2 báo cáo riêng rẽ) |
| **SC-4** | `[0, {"say": "Hanyok wrote"}]` → `[{"say": "Hanyok wrote"}, {"say": "The next day"}]` → `[{"say": "The next day"}, "end"]` | `[0, {"say": "Hanyok"}]` → `[{"say": "Hanyok"}, {"say": "Ngày hôm sau"}]` → `[{"say": "Ngày hôm sau"}, "end"]` | `VA-107` (Phòng Bầu Dục / bàn bản đồ Washington) → cận thẻ tiêu đề NSA → `VA-108` (phi đội máy bay ngày 5/8 hoặc bản đồ `map-journey` theo Proposal A/B/C) |
| **SC-5** | `[0, {"say": "The Vietnamese"}]` → `[{"say": "The Vietnamese"}, "end"]`, thẻ nguồn ở `{"say": "He believed"}` | `[0, {"say": "Bản tiếng Việt"}]` → `[{"say": "Bản tiếng Việt"}, {"say": "Ông tin"}]` → `[{"say": "Ông tin"}, "end"]` | `VA-115a` (thẻ `"unknown"` & `"cannot be located"`) → `VA-115b` (thẻ `"conjecture"` + thấy rõ cảnh tàu phóng lôi P-4 ngày 2/8 ở nửa dưới `VA-109`) |
| **SC-6** | `[0, "end"]`, fade black ở `{"say": "diverged", "plus": 1.0}` | `[0, "end"]`, fade black ở `{"say": "từ lúc nào", "plus": 1.0}` | `VA-116` (thẻ đối chiếu kết trên nền 2 tập hồ sơ `VA-110`) → `VA-73` (fade to black) |

---

### 4.3. Cấu hình mẫu `produce/VP-017_vi/project.json` (cho AI thực thi copy dùng ngay)

> **Lưu ý tiết kiệm dung lượng:** Trỏ thẳng `"sounds"` và `"music"` sang thư mục `../VP-011_en/sound/...` để tái sử dụng 100% âm thanh của bản EN mà không phải nhân bản 25 tệp âm thanh trong git!

```json
{
  "schema": 1,
  "id": "VP-017",
  "name": "gulf-of-tonkin-1964",
  "niche": "AMN-13",
  "lang": "vi",
  "composition": {
    "width": 1080,
    "height": 1920,
    "fps": 30
  },
  "inputs": {
    "script": "Kit-script_short_vi.md",
    "voice": "voice/voice_vi.wav",
    "subtitles": "voice/subtitles_vi.srt",
    "images": "../../images",
    "sounds": "../VP-011_en/sound/sfx",
    "music_dir": "../VP-011_en/sound/bgm",
    "music": "../VP-011_en/sound/bgm/BGM-18_archive-to-wistful-lanterns-fade08.mp3"
  },
  "output": "build"
}
```

---

### 4.4. Quy trình từng bước cho AI thực thi (Step-by-Step Instructions)

1. **Bước 1:** Tạo `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi/project.json` (như Mục 4.3), `README.md` và `scenes.json` (copy phần `sound_levels` và `sfx` từ `VP-011_en/scenes.json`, thay danh sách `pictures` và `layers` theo Mục 4.2).
2. **Bước 2:** Chạy lệnh kiểm tra dự án:
   ```powershell
   $env:PYTHONPATH="tools/vidkit"
   python -m vidkit video-check Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi
   ```
   Sửa bất kỳ cảnh báo nào về từ khóa `say` hoặc thời lượng đứng hình cho đến khi `video-check` báo `complete`.
3. **Bước 3:** Chạy lệnh dựng video:
   ```powershell
   $env:PYTHONPATH="tools/vidkit"
   python -m vidkit video-make Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi
   ```
4. **Bước 4 (Quan trọng để không trượt `check_docs.py`):** Sau khi dựng xong tệp `.mp4` trong `produce/VP-017_vi/build/`, xóa tệp `produce/VP-017_vi/build-manifest.json` nếu đây là bản dựng thử chưa điền `Publish-Pack.md` (vì `check_docs.py` coi `build-manifest.json` là bản phát hành cuối và sẽ báo lỗi nếu `Publish-Pack.md` còn placeholder).
5. **Bước 5:** Điền biên bản nghiệm thu Spike vào [`short/vi/08_FINAL_QC.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/08_FINAL_QC.md):
   - Bảng thời gian thực hiện từng khâu (`EPIC-020A`..`EPIC-020E`) so với ngân sách 14 giờ/tuần (`C3`, `PB-14`).
   - Đánh giá chất lượng bộ đồ họa 2D comic + thẻ Polaroid tài liệu thật.
   - Chạy `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py` để đảm bảo 0 lỗi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-017_vi/` | `project.json`, `scenes.json`, `README.md` và bản dựng video `.mp4` trong `build/` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/08_FINAL_QC.md` | Báo cáo nghiệm thu Spike, bảng đo thời gian sản xuất (`PB-14`) và đề xuất quyết định cho kênh tiếng Việt |

## 6. Verification
- Tiêu chí 1, 2 & 3: Đã dựng xong `VP-017_vi/build/gulf-of-tonkin-1964.mp4` (`87,20 s`, `1080×1920`, `-14,2 LUFS` PASS) và ghi `08_FINAL_QC.md`.

## Resume
- **Last verified result:** `vidkit video-make` hoàn tất `2616` khung hình, `AU-1/2/5` và `MO-10` đều PASS, đã xuất 8 contact sheets và `08_FINAL_QC.md`.
- **Unchecked criteria:** Chờ Owner xem `.mp4` trên điện thoại và chốt `OPT-A/B/C` tại `06_VISUAL_STORYBOARD_review.html`.
- **Blocker:** Chờ Owner phản hồi.
- **Next action:** Nếu Owner chọn `OPT-B` hoặc `OPT-C` thì cập nhật `VP-017_vi/scenes.json` và render lại; nếu chốt `OPT-A` thì đóng `EPIC-020E`.
