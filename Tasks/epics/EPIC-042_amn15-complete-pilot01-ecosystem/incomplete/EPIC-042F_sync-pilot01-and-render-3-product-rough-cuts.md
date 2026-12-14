# EPIC-042F — Đồng bộ `Pilot 01` (`04/05/06/episode-learning.json/timeline.json`) & dựng `3` bản nháp `Pilot 01`

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** High — Đồng bộ kịch bản, storyboard, `episode-learning.json` và `timeline.json` theo audio thực tế và dựng đủ `3` sản phẩm `Pilot 01`
**Readiness:** Ready — Owner đã duyệt art direction và cho phép tiếp tục Pilot 01 (`.agents/HANDOVER.md`, `2026-12-05`); đủ `7` cổng DoR
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md) §6 Bước 7–8, [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md), `.agents/HANDOVER.md`)
**Risk:** 🔴 — Cần giữ đồng bộ chặt giữa audio TTS hiện có, plates `TPL-01..08`/`PL-01`, `timeline.json`, và quy tắc `AU-1..AU-5`, `SplitAttentionRule`
**Size:** L — Đồng bộ `04 v1.3`, `05 v2.2`, `06 v2.3`, `episode-learning.json`, `timeline.json` và dựng `3` sản phẩm thật
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042D](../completed/EPIC-042D_implement-pro014-comic-panel-grammar-in-vidkit.md), [EPIC-042E](EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md)

---

## 1. Context and problem

### 1.1 Context
Owner đã duyệt art direction của `EPIC-042E` với các tinh chỉnh đã áp dụng và cho phép tiếp tục triển khai Pilot 01 hoàn chỉnh bằng asset và audio hiện có (`.agents/HANDOVER.md`, `2026-12-05`). `EPIC-042F` đồng bộ toàn bộ hồ sơ sản xuất của `pilot01-weekend-plans` (`04`, `05`, `06`, `episode-learning.json`, `timeline.json`) và dựng đủ `3` sản phẩm thật.

### 1.2 Core problems (`PRB-1..PRB-2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `04/05/06` và `VP-026_en/timeline.json` mới phản ánh cấu trúc `4` phase cũ (`~150s`), chưa tích hợp đủ `8` phần `TPL-01..08` | Các template `TPL-01..08`, `PL-01`, `BK-01..06` mới hoàn thiện ở `EPIC-042E` | `D-214`, `CH-7`, `C1` |
| PRB-2 | Preview `PL-01` trước đây chỉ dài `10.42s`–`41.5s`, chưa đủ tập Passive Listening `2–3` phút với diễn xuất speaker/listener chuẩn | Chưa có `episode-learning.json` chính thức cấp dữ liệu cho cả `3` sản phẩm | `PRO-017`, `CH-8` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [episode-learning.schema.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json) | Toàn bộ schema `amn15-episode-learning/1` | Authoritative | `EPIC-042B` |
| [04_STORY_ARCHITECTURE.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/04_STORY_ARCHITECTURE.md) | Sequence Map & Beat Sheet `B01–B09` | Authoritative | `v1.2` |
| [05_SCRIPT.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/05_SCRIPT.md) | Thoại tiếng Anh & mã `T01a..T25`, `R01..R05` | Authoritative | `v2.1` |
| [06_VISUAL_STORYBOARD.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | `MF-01..MF-11` & `LINT-COMIC-SPLIT-ATTENTION` | Authoritative | `v2.2` |
| [timeline.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.json) | `VP-026_en` timeline hiện hành | Authoritative | `EPIC-041E` |
| [expression-preview-input.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/expression-preview-input.json) | `5` learning items, `your_turn`, `booklet_pages`, `closure` | Reference | `EPIC-042E` |

### 1.4 Scope
- **In-scope:**
  - Cập nhật `04_STORY_ARCHITECTURE.md` (`v1.3`), `05_SCRIPT.md` (`v2.2`), `06_VISUAL_STORYBOARD.md` (`v2.3`).
  - Tạo `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/episode-learning.json` chính thức (đủ `8` phần + `PL-01` `2–3` phút).
  - Xuất plates `TPL-01..08`, `PL-01` & gói Booklet (`PNG + PDF + index.html`) qua `video_presentation_cli`.
  - Cập nhật `long/en/timeline.json` + `asset-register-long-en.md` và dựng **Main Animated Video (`8` phần)** + **Passive Listening Companion (`~2–3` phút)** + **Companion Booklet**.
- **Out-of-scope:** Không gen ảnh/giọng mới; không thêm framework mới; kiểm điện thoại và YouTube Studio là Human Gate ở `EPIC-042G` (không tự duyệt thay Owner).
- **Invariants to preserve:**
  - Không chứa mã nội bộ (`AMN-15`, `CK-nn`, `MF-nn`, `PRO-nnn`) trong chuỗi công khai của `episode-learning.json` hoặc màn hình video/booklet.
  - Không gen ảnh/âm thanh mới; chỉ dùng asset & audio hiện có trong `pilot01-weekend-plans/assets/` và `Channel/`.
  - Giữ toàn bộ file dưới `50 MiB` (`D-028`) và làm việc trên worktree `C:/Users/hoang/.codex/worktrees/amn15/Youtube-Plan` nhánh `codex/amn15-pilot01` (`D-173`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đồng bộ một nguồn sự thật | `04 v1.3`, `05 v2.2`, `06 v2.3`, `episode-learning.json`, `timeline.json` khớp `100%` audio & cụm từ | PRB-1, `D-214` |
| CR-2 | Đủ `3` sản phẩm thật chạy được | Main Video (`8` phần, `.mkv`/`.mp4`), Passive Listening (`120–180s`, `.mkv`/`.mp4`), Booklet (`6` PNG + `PDF` + `index.html`), đạt `AU-1..AU-5` | PRB-2, `C1` |

## 3. Acceptance criteria
- [x] 1. `04_STORY_ARCHITECTURE.md` (`v1.3`), `05_SCRIPT.md` (`v2.2`), `06_VISUAL_STORYBOARD.md` (`v2.3`), `episode-learning.json` và `timeline.json` đồng bộ `100%` với audio thực tế (`D-211`, `D-214`, `C1`).
- [x] 2. Render được **Main Animated Video** (`Pilot 01` đủ `8` phần tích hợp `PRO-014` + `TPL-01..08`), đạt `0` lỗi `SplitAttentionRule`, `BT.709` (`TE-4 PASS`), `AU-1: -14.3 LUFS PASS`, `AU-2: -1.3 dBTP PASS`, `0` khoảng lặng ngoài ý muốn (`50/50` cảnh).
- [x] 3. Xuất được **Companion Booklet** (`6` PNG `1200×1700` full-bleed + `booklet.pdf` lossless + `index.html`) và **Passive Listening Companion** (`PL-01`, `124.02 s`, `BT.709`, `-14.6 LUFS / -2.5 dBTP`, `Intro + Pass 1 + Pass 2 + Outro` đủ diễn xuất speaker/listener; `D-214`, `CH-2`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Dùng `episode-learning.json` làm nguồn duy nhất, xuất toàn bộ plates `TPL-01..08`, `PL-01` và Booklet (`PNG/PDF/HTML`) qua `vidkit.project.impl.video_presentation_cli`, sau đó nối các plates `TPL-01..08` vào `long/en/timeline.json` (`VP-026_en`) để dựng Main Video qua `vidkit video-make`, và dựng `PL-01` `~2–3` phút qua `ffmpeg` chuẩn `-14 LUFS` / `-1.5 dBTP`.
- **Rationale:** Tái sử dụng 100% bộ template đã kiểm chứng ở `EPIC-042E` và pipeline audio/subtitle của `VP-026_en`.
- **Decision / authority reference:** [D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), `.agents/HANDOVER.md`.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `pilot01-weekend-plans/episode-learning.json` | Tạo file chính thức từ `expression-preview-input.json`, mở rộng `passive_listening.lines[]` đủ `~2–3` phút theo audio thật + diễn xuất speaker/listener | `JsonEpisodeLearningLoader` pass, `0` mã nội bộ |
| 2 | `04` (`v1.3`), `05` (`v2.2`), `06` (`v2.3`) | Đồng bộ tài liệu sản xuất theo kiến trúc `8` phần và `episode-learning.json` | Phiên bản tài liệu khớp nhau |
| 3 | `video_presentation_cli` | Render plates `TPL-01..08`, `PL-01` và Booklet (`6` PNG + `PDF` + `index.html`) | Đủ plates + Booklet kiểm `read_file` sạch |
| 4 | `long/en/timeline.json` & `VP-026_en` | Tích hợp `TPL-01..08` vào `VP-026_en/timeline.json`, cập nhật `asset-register.md`, chạy `video-check` & `video-make` | Main Video `8` phần hoàn chỉnh |
| 5 | `PL-01` & Kiểm tra thực tế | Dựng Passive Listening `~2–3` phút chuẩn `LUFS`, kiểm `ffprobe`/`video-check`/contact sheet `read_file`, trình Human Gate | Đủ `3` sản phẩm thật sẵn sàng `EPIC-042G` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu một file âm thanh hoặc ảnh vượt `50 MiB` (`D-028`), giữ file dựng trung gian ở thư mục không commit hoặc nén/chọn bitrate hợp lý dưới `50 MiB`.
- **Stop conditions:** Thiếu file audio/ảnh tham chiếu trong `timeline.json` hoặc lỗi `AU-1..AU-5` / `SplitAttention` không tự sửa được trong phạm vi → dừng, ghi `Resume`, báo Owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `pilot01-weekend-plans/episode-learning.json` | Nguồn dữ liệu chính thức cho `3` sản phẩm |
| `pilot01-weekend-plans/long/{04,05,06}` & `long/en/timeline.json` | Đồng bộ `8` phần & dựng `VP-026_en` |
| `pilot01-weekend-plans/booklet/dist/` & `build/pilot01_passive_listening.mkv` | Booklet hoàn chỉnh + Passive Listening `~2–3` phút |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `JsonEpisodeLearningLoader.load()` & `python -m vidkit video-check VP-026_en` | `0` lỗi schema, `0` lỗi missing asset | `episode-learning.json` pass (`57` video frames, `6` booklet pages); `asset-register.md` (`VA-01..VA-35`) & `timeline.json` synced (`2026-12-05`) | Pass |
| 2 | `python -m vidkit video-make --encoder cpu VP-026_en` + `probe.py` + `video-sound` | Main Video `8` phần dựng thành công, `0` lỗi `SplitAttention`, đạt `AU-1..AU-5` | `pilot01-weekend-plans.mkv` (`sha256: fca566125e24`, `218.80 s`, `6564 frames`, `48.5 MiB`, `BT.709`, `AU-1: -14.3 LUFS`, `AU-2: -1.3 dBTP`, `AU-4/5 PASS`, `50/50` cảnh sạch) (`2026-12-06`) | Pass |
| 3 | Kiểm `booklet/dist/` (`6` PNG + `PDF` + `index.html`) & `probe.py` `pilot01_passive_listening.mkv` | Booklet `6` trang lossless + Passive Listening `120–180s` | `booklet/dist/` đủ `6` PNG full-bleed + `booklet.pdf` + `index.html`; `pilot01_passive_listening.mkv` (`sha256: 3c6c096396bf`, `124.02 s`, `15.4 MiB`, `BT.709`, `-14.6 LUFS`, `-2.5 dBTP`, `2026-12-06`) | Pass |

- **Independent review:** Completed (`Round 1` `166750be` -> Fix -> `Round 2` `5fee2380` `PASS`, `0` lỗi chặn/vừa/nhẹ trên `100%` contact sheets & Booklet; chi tiết ghi ở `EPIC-042G` và `08_FINAL_QC.md`).

## Resume

- **2026-12-13 · Pilot 01 v2.35.** Đã thay bộ hình mở đầu theo feedback ở 00:07–00:23, thay Gemma outro bằng bộ pose cùng tỷ lệ, rút End Screen xuống 7 s và dựng lại MP4 1080p30. [Nguồn và QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/art-style-v235/README.md). Tiếp theo Owner xem mở đầu cùng outro trên điện thoại ở 1× trước khi chốt QG-6.


- **2026-12-13 · Pilot 01 v2.34.** Đã xuất và tự kiểm bản duyệt 1080p30, 13:00,5. Ghép lại từ VP-032, Opening D, hook v2.20, Notebook và outro; ba insert ENV lấy nguồn 720p30. [Luồng dựng và bằng chứng](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/native-v234/README.md). Bước tiếp theo là Owner xem hình và nghe trên điện thoại 1× để chốt QG-6. Ghi nhận mọi yêu cầu chỉnh theo timecode trên v2.34.


- **2026-12-13.** Tiền kiểm bản dựng 1080p30. VP-032 đọc được timeline gốc với các lớp hình và lint final trả 0 lỗi. VP-039 dùng một clip story đã ghép ở 854×480/10 fps. Tiếp theo là đưa các chỉnh sửa từ v2.25 đến v2.31 vào timeline nguồn, xuất master chung 1080p30, rồi ghép Notebook v2.33 và soi lại hai lượt truyện. Video-doctor còn báo thiếu RAQM trên Windows; làm rõ phụ thuộc font khi render đích. QG-6 còn mở.

- **2026-12-13 · Notebook v2.33.** Đã tạo, rà và ghép 10 artwork theo hồ sơ nhân vật. [Bản duyệt 13:00,5 và QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v233/README.md) có đủ giọng và cue, đã giải mã, soi chapter và kiểm khớp hình tiếng. Còn bản nguồn chất lượng đích và Owner kiểm điện thoại ở 1× để đóng QG-6. Tiếp theo là dựng lại story master ở chất lượng đích trước khi nghiệm thu.


- **2026-12-13 · Bản duyệt full v2.32.** Đã ráp Notebook có voice và cue với 7 chapter. [QC kỹ thuật bản ráp](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v232/README.md) đã ghi. Còn 10 artwork, render ở chất lượng đích và kiểm thiết bị thật; QG-6 mở.

- **2026-12-13 · Kiểm đầu vào trước build cuối.** Đã đối chiếu 20/20 take và 0/10 artwork NB-01A đến NB-05B. Bản full v2.31 và Notebook v2.32 giải mã hình tiếng thành công. Bản ráp cuối chờ [10 ảnh](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v232/ARTWORK.md).

- **2026-12-12 · Notebook v2.32.** Đã render [bản có animation cả năm Note](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v232/README.md) và chuẩn bị pickup. 20 take đã gen qua MCP, kiểm lời và đồng bộ highlight. Còn 10 artwork và ghép chapter full sau khi chốt hình. QG-6 mở.

- **2026-12-12 · v2.31 nhịp gương → cổ tay.** [Đối chiếu và bản full](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/mirror-v231/README.md) đã dựng cho cả hai lượt. Tiếp theo xem 1× và chốt QG-6 sau khi kiểm chất lượng cuối.

- **2026-12-12 · v2.30 camera toàn tập.** [Bản full và so sánh](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/camera-v230/README.md) đã dựng. Tiếp theo xem ở 1× trên điện thoại, khóa mức camera ở độ phân giải cuối và trình QG-6.

- **2026-12-12 · v2.29 cue cười S04.** Đã đưa tiếng cười T25 của Jessica vào đúng pose cười và giữ FP01 ở phần mãn nguyện. [Bản full và A/B](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/s04-v228/README.md#v229--tiếng-cười-của-gemma) để Owner kiểm tiếng cười và QG-6.

- **2026-12-12 · v2.28 thử S04.** [Trước/sau và hai lượt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/s04-v228/README.md) đã render, thêm VA-842 và VA-843 từ đúng khung sofa. Dữ liệu PCM trùng giữa ba bản so sánh. Đã ghép hai lượt vào [bản full 11:49](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/pilot01-v228-two-viewings.mp4). Còn QG-6 ở bản xuất cuối và kiểm điện thoại.

- **2026-12-12 · v2.27 rà lại.** Đã dựng [bản hai lượt 11:49](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/pilot01-v227-two-viewings.mp4) và [bằng chứng từng sửa](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/review-v227/REVIEW.md). Master chung thêm đoạn vào café và chợ. Comic có 75 cue native, Replay dùng master sạch. Giọng giữ nguyên take. Còn Owner xem 1×, kiểm điện thoại ở chất lượng cuối và duyệt QG-6.

- **2026-12-12 · v2.26 rà nguồn.** [Bản duyệt toàn tập](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/pilot01-v226-two-viewings.mp4) dùng master đã khôi phục hai đoạn bước chân. Hook v2.20 và ENV06-B hiện ở cả hai lượt; 74 cue Kalam Bold chỉ ở lượt đầu. Story Replay bắt đầu bằng take Jessica VA-839. Còn Owner duyệt ở 1× và dựng bản độ phân giải cuối. QG-6 còn mở.

- **2026-12-12 · Story Replay v2.25.** [Bản ráp toàn tập](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/pilot01-v225-two-viewings.mp4) có 74 cue bubble ở lượt đầu và replay sạch ở 06:43. Giữ outro Owner đã thu; đã ráp thêm Jessica VA-839 vào thẻ mở 9,5 s và cập nhật chapter. Còn duyệt nhịp và khả năng đọc bubble ở chất lượng cuối, kiểm retention sau khi có dữ liệu. QG-6 còn mở.

- **2026-12-12 · Hai lượt xem truyện (`Kalam Bold`).** Đã đồng bộ speech bubble `VA-829..831` sang font chuẩn ngách `Kalam-Bold.ttf` (`pack.json` role `display`, `Shared-Presentation-Design-System.md §2.4`), sửa `ExtractedBubbleOverlayLayer` (`1.0x` text fit + pop-in giữ tỉ lệ chữ, `max_font_ratio: 0.038`, `hold_highlight: true`, `pop_seconds: 0.0` cho câu nối) và dựng lại mẫu café 12 s ở 1080p30 ([pilot01-cafe-comic.mp4](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/pilot01-cafe-comic.mp4), [So bubble bật/tắt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/bubble-on-off.jpg), [Soi cận auto-fit](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/comic-story-replay/bubble-auto-fit-review.jpg)). Chưa làm: Owner duyệt MP4 mới, thu lời dẫn Jessica cho replay, và triển khai timeline hai lượt toàn tập kèm chapter timestamps; `QG-6` còn mở.

- **2026-12-12 · Outro có đủ thoại.** Đã nhập sáu take Owner, canh pose và phụ đề theo audio và ráp [outro 1080p30](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/signature-outro/pilot01-gemma-cap-outro-with-voice.mp4) vào [bản xem liền mạch](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/directors-cut-v224/pilot01-v224-continuous-outro-voice.mp4) tại 08:05,4. Vidkit timeline 30 clip, 0 issue; End Screen 12 s. Còn Owner duyệt hình và nhịp thoại ở 1×. QG-6 còn mở.

- **Nét vẽ Gemma · VP-033.** Đã dựng [outro theo lineup Owner chốt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/signature-outro/pilot01-gemma-cap-outro-lineup.mp4) với sáu pose mới. Chờ Owner duyệt hình và cung cấp sáu take OUT để đồng bộ thoại. QG-6 còn mở.

- **Gemma’s Goodbye (VP-033).** Đã dựng và kiểm khung xuất [clip riêng 1080p30](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/signature-outro/pilot01-gemma-cap-outro.mp4). Gemma và Cap đứng hai bên với lớp alpha và pose riêng, mặt Gemma theo hai sheet Owner cung cấp. Còn Owner duyệt diễn xuất và sáu take OUT. Khi có take, đồng bộ pose theo giọng rồi ghép vào bản toàn tập. QG-6 còn mở.

- **2026-12-10 · VP-032 v2.24.** Đã đồng bộ thiết kế, thoại dự kiến và audio. Candidate timeline đã render; [clip xem liền với Opening D](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/directors-cut-v224/pilot01-v224-continuous-preview.mp4) 500,44 s, 480p10, có âm thanh và phụ đề. Timeline 326 clip, 0 issue, lint sạch. Bước tiếp theo: gen matched poses Gemma và thu OUT-01–05, xử lý hook/call, reveal hàng checklist và shot nhận poster; nghiệm thu 1× bản đúng kích cỡ với score hoàn chỉnh.

- **2026-12-10 · Chuẩn bị tích hợp v2.23.** Đã đồng bộ tên chín ảnh hook theo mã VA, giữ nguyên nội dung file, nguồn gốc và trạng thái candidate. Vidkit `video-check` trên VP-030 báo complete. Timeline VP-030 từ S04 tới End báo 309 clip, 0 issue tự động; dùng cùng Opening D đã duyệt khi ghép bản tập. Khoảng từ hết T16 tới đầu T17 hiện 6,830 s và từ hết T18 tới đầu R01 là 4,421 s; cần nâng lên đúng 7,0 s và ít nhất 4,6 s khi tích hợp. UI theo A Current. Đã có bộ hình ứng viên S04 Beat 02–04 (VA-755–759), chờ kiểm nhịp và match ở kích cỡ dựng. Đã nhập 9 take Owner cấp: hai câu S04, ORI-01–05, T18-v223 và Leo/Archel. ORI-06 có take ứng viên Archel; ORI-01–05 là Jessica. Đã có 3 Foley montage và Kitchen To Sofa cho MUS-03; đủ dựng thử S04. Hai câu H01/H02 chỉ cần nếu dùng hook mới. Foley và score các cảnh còn lại đối chiếu theo 06b. Bảo vệ khoảng nghỉ khi bind take thật. Video-doctor còn ENV-3 ở Windows. Bước tiếp theo là bổ sung nguồn, ghép thử từ cuối truyện đến End trên timeline ứng viên, xác nhận VQ-25 rồi mới ghép toàn tập. [Storyboard và clip duyệt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#v223--ui-refinement--brand-preservation--tpl-0108)

- **Candidate 044F sau handoff.** Asset register và timeline kỹ thuật đã kiểm. Có bản VP-027 toàn tập với Opening D, TR-10 theo ánh mắt Gemma, TR-20/TR-24 và Recall có API mới. Giữ timeline mốc. Còn Owner xem/nghe, take Leo và duyệt cách tích hợp các đoạn v2.15 còn lại. [Video, A/B và QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic044f/QC.md)

- **TR-10 trong quán.** Đã gen POV tách và reverse Gemma, dựng E theo ánh mắt và giữ phản ứng khi Cap đáp ngoài khung. Reel R3 đã thay đoạn này, giải mã hình/tiếng đã kiểm. Còn Owner xem nhịp và tích hợp candidate sau handoff. [Clip E](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/environment-v2.15/ENV05-E-v215-coffee-eyeline-and-reaction.mp4) · [Reel R3](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/environment-v2.15/pilot01-v215-environment-review-reel-r3.mp4)

- **v2.15 ENV-TR-07–10.** Đã dựng các clip đi qua đường/vào chợ, ra vỉa hè/cất máy, Polaroid vào Notebook và gập sổ về café. Đã ghép reel theo chương cùng ENV-TR-04–06. Còn xem nghe reel ở tốc độ thật, take Leo và tích hợp vào timeline sau handoff 044E. Không ghi đè Opening D hay v2.14. [Reel v2.15](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/environment-v2.15/pilot01-v215-environment-review-reel.mp4)

- **v2.15 ENV-TR-06.** Đã dựng A/B có tiếng cho café → gallery, gen nguồn phố, bước chân và arrival sạch biển/khóa. Nhịp B giữ grid 2,70 s, cho thời gian định vị trước “Here we are!” và giữ biển/khóa tới lúc họ khựng lại. ENV-TR-04 D và ENV-TR-05 C đã có clip review riêng. Tiếp theo làm ENV-TR-07B, giữ reveal xa 3 s của 07A và mở hành trình sang chợ sau khi Gemma đồng ý. Take Leo, nghe/xem liền trên điện thoại và tích hợp timeline full còn mở. [Nguồn và clip](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#86-v215--environment-transition-implementation-status)

- **v2.15 Environment Transition.** Dùng clip slow-holds v2.14 làm mốc. Đã xuất và kiểm decode A/B có tiếng cho ENV-TR-04, 720p30. B thử cầu 4,00 s và tách âm mưa khỏi phố sáng. Còn plate kính sáng sạch, take Leo, nguồn trung gian qua cửa/đi phố/vào chợ/ra chợ và kiểm liên tục trên điện thoại. Tiếp theo chuẩn bị nguồn theo thứ tự trong storyboard rồi dựng các chuyển còn lại với API đã bàn giao ở 044E. [Clip A/B và kết quả rà nguồn](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#86-v215--environment-transition-implementation-status)

- **Candidate v2.14.** Đã dựng [bản toàn tập và reel A/B](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#85-candidate-v214--dynamic-editing-và-sound-qc) với timeline riêng. Opening D và take thoại giữ làm mốc. Còn Leo, nguồn motif/Foley và kiểm xem nghe liền trên điện thoại trước Human Gate. Tiếp theo duyệt các điểm A/B, lấy take còn thiếu và cập nhật mix trước khi khóa master.

- **Bản nối S04–S05 (2026-12-09).** Đã render [bản đêm sang sáng và gọn thoại café](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/pilot01-s04-s05-night-to-morning.mp4). Timeline Final Pacing qua lint, đã ráp S04, S06 và khung tới gallery. Còn take Leo `FP-LEO01`, tích hợp S07b–S09, kiểm cả tập trên điện thoại và Human Gate. Tiếp theo nhận take Leo, khóa nhịp tại mặt tiền rồi nối phần truyện còn lại.

- **Pacing & Breathing Room:** Đã dựng [animatic toàn tập và mốc QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/pilot01-pacing-animatic.mp4) bằng take hiện có. Chờ Owner xem/nghe trên điện thoại, bàn đọc và take thoại revision. QG-6 còn mở.

- **Owner review v2.10:** Đã chốt hướng sáng tạo và dựng [S04–S09 và animatic toàn tập bằng take hiện có](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.10/pilot01-directorial-rehearsal.mp4). Chờ lấy pose và giọng mới theo manifest, bàn đọc bằng giọng, rồi cập nhật episode-learning và kiểm lại timing trên bản ráp có diễn xuất mới. QG-6 vẫn mở.

- **Storyboard v2.10:** Đã ghi panel, cue và source còn thiếu cho S04–S09. [Owner review và render thử S06](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.9/s06-layout-test.mp4). Tiếp tục từ bàn đọc revision, take và artwork thiếu; full animatic v2.10 và QG-6 còn mở.

- **Review storyboard v2.6:** Đã dựng [MP4 animatic toàn tập và hồ sơ kiểm](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.6/ANIMATIC-QC.md). Còn kiểm nghe/xem trên điện thoại, artwork diễn xuất và Foley theo cut; QG-6 chưa đóng. Bước tiếp theo là duyệt nhịp animatic và bổ sung pose theo storyboard.

- **2026-12-07 — Owner Correction:** Đã sửa CH-7/CH-8 và đạo diễn lại 21 cut S04–S09. Bước kế tiếp ở phạm vi dựng hoặc review là kiểm [storyboard mới](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09) trên animatic có tiếng và đánh giá artwork theo từng cut. Chưa xác nhận bản ráp mới.
- **Last verified result (2026-12-06):** Ba sản phẩm v2 và Round 2 PASS kỹ thuật vẫn làm mốc. Owner bổ sung chuỗi Gemma chuẩn bị trước ping. Đã lưu [brief mở rộng, 10 hình tham chiếu và kế hoạch](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#51-opening-directors-cut--s00s03) theo từng shot. Đã đối chiếu master frame, take thoại và key Vidkit trong repo.
- **Unchecked criteria:** Khi ráp tiếp phần truyện, kiểm lại timing, độ rõ thoại và phụ đề trên thiết bị thật cho bản mới.
- **Gate:** Owner đã duyệt hướng motion trên bản B của opening. [Bằng chứng và phạm vi duyệt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md#owner-duyệt-hướng-chuyển-động).
- **Next action:** Dùng opening có viền đã chốt làm mốc. Áp dụng [CH-7 · Quy tắc đạo diễn cảnh truyện](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện) khi dựng và review phần truyện còn lại theo cổng hiện hành của EPIC-042.

- **Final Pacing (2026-12-08).** Bản Long 07:31.57 dùng 60 lượt thoại mới S04–S09 và take mới cho Recall/Your Turn. Tiếp theo nghe xem liền trên điện thoại theo VQ-13…16 và bổ sung artwork ở §6.2b. Cổng QG-6 còn mở. [MP4 và mốc kiểm](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#83-bản-ráp-và-bằng-chứng)
