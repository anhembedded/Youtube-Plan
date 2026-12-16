# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Track EN`)
- **Series:** `EP-06` / `10` — [Series 10 Video Thử nghiệm (`D-215`)](../../topic-pool/Topic-Pool.md) · Trụ cột: **01 · Military Encyclopedia** · Thời lượng thử tham khảo: `8–12 phút` *(ước lượng Tầng 1 `~10–14 phút`, không phải quota cứng theo `D-163`)*
- **Ngày khởi tạo:** 2026-12-12
- **Trạng thái tổng thể:** 🟢 Build Final & Publish Pack Xong · 🟡 **Chờ Owner kiểm điện thoại & duyệt 🔴 HG-3** (`2026-12-16`) — Đã hoàn tất dựng `--quality final` `1080p` kèm `Publish-Pack.md`, `Episode-Research-Notes.md` và trọn bộ ảnh đại diện (`3` thumbnail `16:9` + `cover_9x16.jpg`) cho cả **Bản dài 16:9** (`VP-042_en`, `468.50 s`, `sha256_12: 08b76728eb8c`, `109.77 MiB`, `-14.5 LUFS / -1.0 dBTP`, `40/40` contact sheet) và **Bản ngắn 9:16** (`VP-041_en`, `58.80 s`, `sha256_12: 06cb26b68e16`, `10.33 MiB`, `-14.2 LUFS / -1.1 dBTP`, `5/5` contact sheet), chờ Owner kiểm tra thiết bị thật ở 🔴 **`HG-3`** trước khi tải Private.

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`Topic-Pool.md`](../../topic-pool/Topic-Pool.md) | Owner / Biên tập | 🟢 PASS | 2026-12-12 | Tập #06 trong series 10 video (D-215) ([D-215](../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)) |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên tập (`set-editorial-direction`) | 🟡 CONDITIONAL PASS | 2026-12-15 | `v1.1` (*Machines with Character*, `Entertainment-first`, `DUAL-SPLIT`); `3` điều kiện Tầng 2 (nguồn VN/`USMC`, `D-216` footage/ảnh, `Story Opportunity Ledger` §6.1 + `2–3` outline cạnh tranh) |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu (`build-evidence-ledger`) | 🟢 PASS | 2026-12-15 | `v1.1` đã tái kiểm toàn bộ §8.2 (`SRC-632`): chuẩn hóa `F-02..F-21` & đơn vị đo, bỏ `"The Thing"`, tách `16 PD + 7 CC` ảnh, nâng `VF-03..06, 08..11` lên `.mpeg` `720×480`, `Outline B` cải tiến & §8 Handoff |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4/.mkv)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài EN (`long/en` — Chủ lực)** | 🟢 `PASS` (`HG-1 LOCKED` `v1.1`, `2026-12-15`) | 🟢 `PASS` (`v1.1`: `10:05`, `1,019` từ) | 🟢 `PASS` (`931` từ / `70` câu · **`384.08 s`** thật) | 🟢 `PASS` (`VP-042_en`: `468.50 s`, `35` shot, `v1.4` toàn cảnh) | 🟢 `PASS` (`0` lỗi mở) | 🟢 Đã duyệt dựng | 🟢 `70/70` TTS & `08b76728eb8c` (`--quality final`) xong | 🟡 Chờ Owner kiểm `🔴 HG-3` |
| **Bản ngắn EN (`short/en` — Phễu `D-088`)** | 🟢 `PASS` (`HG-1 LOCKED` `v1.1`, `2026-12-15`) | 🟢 `PASS` (`v1.1`: `1:00`, `114` từ) | 🟢 `PASS` (`112` từ / `12` câu · **`47.28 s`** thật) | 🟢 `PASS` (`VP-041_en`: `58.80 s`, `11` shot, `v1.4` `Option A`) | 🟢 `PASS` (`0` lỗi mở) | 🟢 Đã duyệt dựng | 🟢 `12/12` TTS & `06cb26b68e16` (`--quality final`) xong | 🟡 Đã duyệt `Publish-Pack v1.1` (`2026-12-16`); chờ Owner kiểm Private trên ĐT & bật `Public` (`HG-3`) |

*(Chưa khởi tạo nhánh `vi/` — theo `Channel/` Track EN.)*

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc (khi có thay đổi nội dung trọng yếu):** Mọi thay đổi trọng yếu (*Central Question*, `Narrative Engine`, mệnh đề cốt lõi, `Format Fit`, phạm vi hoặc lời hứa `Packaging`) phải quay lui về cổng tương ứng theo `REVALIDATION_SCOPE`.
2. **Kỷ luật bảo vệ thời gian Owner (`D-053`):** Owner chỉ duyệt `HG-2` sau khi `QG-7` phản biện độc lập 5 vai chấm `PASS`.

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| — | — | — | — | Không có | — | — |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-12-12 | Chung | Khởi tạo thư mục tập `EP-06` qua `init_video.py` theo `D-215` | 0 | Trợ lý | Khung thư mục V3 (`long/en`, `short/en`) |
| 2026-12-15 | Chung | Tầng 1 (`set-editorial-direction`): khảo sát sơ bộ `SRC-562`/`578`, API Commons/Archive.org, benchmark YouTube và soạn `01_EDITORIAL_DIRECTION.md v1.0` | 0 | Trợ lý | `01_EDITORIAL_DIRECTION.md` (`🟡 CONDITIONAL PASS QG-1`), `DECISIONS.md` (`VD-02`), `TRACKING.md` |
| 2026-12-15 | Chung | Tầng 1 (`v1.1`): tích hợp định hướng *Machines with Character* & *Entertainment Contract* của Owner, đồng bộ `D-215..D-218` | 0 | Trợ lý | `01_EDITORIAL_DIRECTION.md v1.1` (`🟡 CONDITIONAL PASS QG-1`), `DECISIONS.md` (`VD-03`), `TRACKING.md` |
| 2026-12-15 | Chung | Tầng 2 (`build-evidence-ledger`): tải & đọc toàn văn `SRC-620..629` (`USMC`/`CIA`/báo chí & bảo tàng VN), tải kiểm `23` ảnh `VA-01..23`, cắt kiểm mắt `11` clip `VF-01..11` (`D-216`), phân hạng `F/I/H/U` + `Story Opportunity Ledger` + `3` outline | 0 | Trợ lý | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) (`🟢 QG-2 PASS`), [`sources/README.md`](sources/README.md), [`assets/MANIFEST.md`](assets/MANIFEST.md), `DECISIONS.md` (`VD-04`), `TRACKING.md` |
| 2026-12-15 | Chung | Tầng 2 (`v1.1` Revalidation theo `SRC-632`): đồng bộ `02 v1.1` + cập nhật `rules/01..03`, đối soát lại `F-02..21` trên file gốc, loại giả mác `ITN`, nâng `VF-03..11` lên `.mpeg` `720×480` master | 0 | Trợ lý & Owner | `02_SOURCE_DOSSIER.md v1.1` (`🟢 QG-2 PASS`), `rules/01..03`, `MANIFEST.md` (`720×480`), `DECISIONS.md` (`VD-05`), `TRACKING.md` |
| 2026-12-15 | Long & Short (`en`) | Tầng 3 (`design-director-blueprint` / `QG-3`): tích hợp chỉ thị Owner (`không mua Tier C`, duyệt `Outline B` & `M50 Ontos`, đối chiếu `EP-01`), soạn đủ 6 module `long/03 v1.0` & `short/03 v1.0` chờ `🔴 HG-1` | 0 | Trợ lý | [`long/03_DIRECTOR_BLUEPRINT.md`](long/03_DIRECTOR_BLUEPRINT.md) (`🟡 Chờ Owner duyệt HG-1`), [`short/03_DIRECTOR_BLUEPRINT.md`](short/03_DIRECTOR_BLUEPRINT.md), `DECISIONS.md` (`VD-06`), `TRACKING.md` |
| 2026-12-15 | Long & Short (`en`) | Tầng 3 (`v1.1` Revalidation theo `SRC-633`): tích hợp `03 Long & Short v1.1` (Ontos sớm Chặng 1, nhánh VN Chặng 2–3, Packaging sạch), kiểm `ffprobe` `SAR`/`DAR` `VF-01..11` & đồng bộ `rules/03_STYLE_GUIDE.md` | 0 | Trợ lý & Owner | `long/03 v1.1` & `short/03 v1.1` (`[QG3-CRIT-1..7] PASS`, chờ `🔴 HG-1`), `MANIFEST.md` (`DAR 4:3`), `rules/03_STYLE_GUIDE.md`, `DECISIONS.md` (`VD-07`) |
| 2026-12-15 | Long & Short (`en`) | Khóa `🔴 HG-1` (`SRC-634`) & hoàn tất Tầng 4 (`architect-story`): lập Sequence Map + Beat Sheet 8 cột cho bản dài (`SEQ-01..07`, `22` beat `10:24`) & bản ngắn (`PHASE-1..4`, `5` beat `1:03`) | 0 | Owner & Trợ lý | `long/03 v1.1` & `short/03 v1.1` (`🟢 PASS`), [`long/04`](long/04_STORY_ARCHITECTURE.md) (`🟢 QG-4 PASS`), [`short/04`](short/04_STORY_ARCHITECTURE.md) (`🟢 QG-4 PASS`), `DECISIONS.md` (`VD-08`), `TRACKING.md` |
| 2026-12-15 | Long & Short (`en`) | Tầng 4 (`v1.1` Revalidation theo `SRC-635`): tinh gọn trần thoại (`10:05` / `1,019` từ Long; `1:00` / `114` từ Short), bổ sung `§2b` hài đương đại, kiểm lại `VF-02` (`B08`) & biến thể `B17`, đồng bộ `rules/03_STYLE_GUIDE.md` | 0 | Owner & Trợ lý | `long/04 v1.1` & `short/04 v1.1` (`🟢 QG-4 PASS`), `rules/03_STYLE_GUIDE.md`, `DECISIONS.md` (`VD-09`), `TRACKING.md` |
| 2026-12-15 | Long & Short (`en`) | Tầng 5 (`write-script`): viết 3 lượt (`Pass A/B/C`), đánh giá `Cold/Expressive Read` 8 chiều (`D-218`), sàng lọc `check_narration.py`, `strip_voice_tags.py` & đối khớp `AA-22` `1:1` cho bản dài (`931` từ, `T01..T70`) & bản ngắn (`112` từ, `T01..T12`) | 0 | Trợ lý | [`long/en/05`](long/en/05_SCRIPT.md), [`long/en/05b`](long/en/05b_VOICE_PRODUCTION.md), [`short/en/05`](short/en/05_SCRIPT.md), [`short/en/05b`](short/en/05b_VOICE_PRODUCTION.md) (`🟢 QG-5 PASS`), `DECISIONS.md` (`VD-10`), `TRACKING.md` |
| 2026-12-15 | Long & Short (`en`) | Gen TTS `Chuck Miller · eleven_v4` (`82/82` tệp: `47.28 s` Short + `384.08 s` Long, `0` lỗi, `max_zcr <= 0.4559`) & hoàn tất Tầng 6 (`write-storyboard` / `QG-6`): dựng `VP-041_en` (`58.80 s`, `11/11` preview) & `VP-042_en` (`468.50 s`, `35/35` preview + `77.75 s` *moving preview* `preview_77s_b11_b13.mp4`), kiểm `vidkit`, `check_stock`, `craft_signals`, `storyboard_html` | 0 | Owner & Trợ lý | [`short/en/06`](short/en/06_VISUAL_STORYBOARD.md), [`short/en/06b`](short/en/06b_AUDIO_DESIGN.md), [`long/en/06`](long/en/06_VISUAL_STORYBOARD.md), [`long/en/06b`](long/en/06b_AUDIO_DESIGN.md), [`produce/VP-041_en/`](produce/VP-041_en/), [`produce/VP-042_en/`](produce/VP-042_en/) (`🟢 QG-6 PASS`), `DECISIONS.md` (`VD-11`) |
| 2026-12-15 | Long & Short (`en`) | Tầng 7 (`review-preproduction` / `QG-7`): phản biện độc lập 5 vai Vòng 1, xử lý trọn vẹn `Short ERR-01..05` & `Long ERR-01..06`, dựng lại preview + `preview_77s_b11_b13.mp4` (`8.81 MiB`), tái kiểm độc lập Vòng 2 đạt `0` lỗi mở (`0` sửa audio/TTS) | 0 | Hội đồng độc lập & Trợ lý | [`short/en/07_REVIEW_REPORT.md`](short/en/07_REVIEW_REPORT.md) & [`long/en/07_REVIEW_REPORT.md`](long/en/07_REVIEW_REPORT.md) (`🟢 QG-7 PASS`), [`short/en/06_VISUAL_STORYBOARD_review.html`](short/en/06_VISUAL_STORYBOARD_review.html), [`long/en/06_VISUAL_STORYBOARD_review.html`](long/en/06_VISUAL_STORYBOARD_review.html), `DECISIONS.md` (`VD-12`), `TRACKING.md` (`🟡 Chờ HG-2`) |
| 2026-12-16 | Long & Short (`en`) | Hoàn tất gói tái dựng `v1.2 -> v1.3` (`VD-13`, `VD-14`): đồng bộ `#0E1217` (`0` *side-blur*), giữ nguyên đoạn mở đầu bản cũ + screen Title `S04b`, nâng `4` bản đồ lên phương pháp **Natural Earth `#0E151E`/`#D2A354` mở 3 stage** của `EP-03`, tách `100%` chữ khỏi camera move (`PL-420..442`, `PL-407..410`), bổ sung video thật (`VF-09`, `VF-11` twin, `VF-01`, `VF-05`, video-bed `VF-07/05/06/03`), đa dạng chuyển động `PAN/TILT/ZOOM_OUT` + `wipe/soft-open/cut` và nâng `BGM +6 dB` (`DL-1..3 PASS`, `0` sửa TTS) | 0 | Owner & Trợ lý | [`produce/VP-042_en/`](produce/VP-042_en/asset-register.md), [`produce/VP-041_en/`](produce/VP-041_en/asset-register.md), [`long/en/06`](long/en/06_VISUAL_STORYBOARD.md), [`short/en/06`](short/en/06_VISUAL_STORYBOARD.md), `DECISIONS.md` (`VD-13`, `VD-14`) |
| 2026-12-16 | Long & Short (`en`) | Nâng cấp `v1.4` (`VD-15`): thay `S07–S09` Short (`VA-24, VA-25`), áp dụng quy chuẩn chống crop `MO-13` trên `11` ảnh toàn cảnh Long & `S02/S10` Short, xuất `--quality final` `VP-041_en` (`06cb26b68e16`, `58.80 s`, `5/5` sheets) & `VP-042_en` (`08b76728eb8c`, `468.50 s`, `40/40` sheets, `-14.5 LUFS / -1.0 dBTP`), tạo `3` thumbnail `16:9` + `cover_9x16.jpg` & hoàn tất [`long/en/08`](long/en/08_FINAL_QC.md), [`short/en/08`](short/en/08_FINAL_QC.md), `Publish-Pack.md`, `Episode-Research-Notes.md` chờ 🔴 `HG-3` | 0 | Owner & Trợ lý | [`long/en/08_FINAL_QC.md`](long/en/08_FINAL_QC.md), [`short/en/08_FINAL_QC.md`](short/en/08_FINAL_QC.md), [`long/en/publish/Publish-Pack.md`](long/en/publish/Publish-Pack.md), [`short/en/publish/Publish-Pack.md`](short/en/publish/Publish-Pack.md), [`Results.md`](Results.md), `DECISIONS.md` (`VD-15`) |
