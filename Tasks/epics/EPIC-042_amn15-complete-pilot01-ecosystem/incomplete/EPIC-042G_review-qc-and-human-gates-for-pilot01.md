# EPIC-042G — Review độc lập (`QG-7`, `QG-BK`, `QG-PL`), `08_FINAL_QC` & trình Owner `HG-2`/`HG-3`

**Status:** 🟡 In progress
**Task type:** Review
**Reasoning demand:** High — Kiểm định độc lập cả kỹ thuật lẫn `9` tiêu chí trải nghiệm toàn tập trên cả `3` sản phẩm trước khi trình Owner ký duyệt
**Readiness:** Ready — `EPIC-042F` đã dựng đủ `3` sản phẩm v2; hoàn tất Round 1 -> Fix -> Round 2 Independent Per-Second Review (`PASS`)
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md) §6 Bước 9–10 & §7; *"cho review đọc lập từng giây đi rùi mới đưa tui"*)
**Risk:** 🔴 — Không được tự xác nhận `PASS` hoặc bỏ qua bất kỳ Human Gate nào (`HG-2`, `HG-3`)
**Size:** M — Chạy review độc lập từng giây (`Round 1` + `Round 2`), hoàn tất `08_FINAL_QC.md` và trình Owner thực hiện `HG-2`/`HG-3`
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042F](EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md)

---

## 1. Context and problem
### 1.1 Context
Thực hiện Bước `9` và `10` của [PRO-015 v2.0](../../../proposal/PRO-015.md): chạy phản biện độc lập từng giây (`Round 1 -> Fix -> Round 2`) trên cả `3` sản phẩm v2 (`Main Animated Video`, `Passive Listening Companion`, `Companion Booklet`), hoàn thiện `long/en/08_FINAL_QC.md` + `Results.md` và trình Owner thực hiện `HG-2` / `HG-3`.

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `produce/VP-026_en/build/pilot01-weekend-plans.mkv` | Main Animated Video v2 (`fca566125e24`) | Authoritative | `EPIC-042F` (`2026-12-06`) |
| `produce/VP-026_en/build/pilot01_passive_listening.mkv` | Passive Listening Companion v2 (`3c6c096396bf`) | Authoritative | `EPIC-042F` (`2026-12-06`) |
| `booklet/dist/index.html` | Companion Booklet v2 (`6` PNG + `PDF` + `HTML`) | Authoritative | `EPIC-042F` (`2026-12-06`) |
| [08_FINAL_QC.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/08_FINAL_QC.md) | Bảng kiểm cuối `QG-8` / `HG-3` | Authoritative | `v2.0` (`2026-12-06`) |

### 1.4 Scope
- **In-scope:** Chạy `probe.py`, `vidkit video-sound`, `2` vòng Independent Per-Second Review (`166750be`, `5fee2380`), khắc phục các lỗi kỹ thuật/hiển thị tìm thấy trong phạm vi (không gen AI artwork/voice mới), cập nhật `08_FINAL_QC.md` (giữ trống mục điện thoại cho Owner) và `Results.md`.
- **Out-of-scope:** Tự duyệt thay Owner (`HG-2`, `HG-3`), gen artwork mới (`BK-02` Panel 3 giữ nguyên bản Complete Artwork và ghi chú cho Owner), đăng video công khai.
- **Invariants to preserve:**
  - Không tự ký hoặc đánh dấu thay Owner ở mục kiểm điện thoại (`RULE-08-MOBILE-SCREEN`) hay `HG-2`/`HG-3`.
  - Không gen AI artwork hoặc TTS audio mới; giữ mọi file dưới `50 MiB` (`D-028`) trên worktree `codex/amn15-pilot01` (`D-173`).

## 2. Evaluation criteria
- `CR-1`: `100%` contact sheet (`19` sheet + `3` storyboard Main, `11` sheet PL-01) & `6` trang + `index.html` Booklet được subagent độc lập soi sạch (`0` lỗi chặn/vừa/nhẹ).
- `CR-2`: `AU-1` (`-14.0 ± 1.0 LUFS`), `AU-2` (`<= -1.0 dBTP`), `TE-4` (`BT.709`), `TE-5` (`48 kHz`), `TE-8` (`<= 50 MiB`), `0` khoảng lặng ngoài ý muốn.

## 3. Acceptance criteria
- [x] 1. Hoàn tất Review độc lập từng giây (`Round 1` `166750be` -> Fix -> `Round 2` `5fee2380`: **`PASS`**) cho cả `3` sản phẩm (`Main Video v2`, `PL-01 v2`, `Booklet v2`).
- [x] 2. `long/en/08_FINAL_QC.md` và `Results.md` ghi đủ số đo thực tế (`fca566125e24`, `3c6c096396bf`), để trống mục kiểm điện thoại (`RULE-08-MOBILE-SCREEN`).
- [ ] 3. Owner kiểm điện thoại thật, nghe tai và YouTube Studio End Screen, ký duyệt `HG-2` / `HG-3` trên sản phẩm thật (`C5`, `C7`, `A40`).

## 4. Approach
Chạy `probe.py` và `vidkit video-sound` trên cả `2` video, giao toàn bộ contact sheet từng giây + `Booklet` cho subagent `research` độc lập soi `100%` ở Round 1 (`166750be`), khắc phục toàn bộ lỗi kỹ thuật/hiển thị trong `vidkit` + `timeline.json` + `episode-learning.json`, rồi chạy lại Round 2 (`5fee2380`) xác nhận sạch lỗi trước khi trình Owner `HG-2`/`HG-3`.

## 5. Output
- `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/08_FINAL_QC.md` (`v2.0`)
- `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/Results.md` (mục kiểm bản dựng v2)

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `probe.py` + `video-sound` + subagent độc lập soi `100%` `39` tấm & `index.html` | `0` lỗi chặn/vừa/nhẹ ở Round 2 | **Round 1 (`166750be`):** `BLOCKED` (`11/9/3`). **Round 2 (`5fee2380`):** **`PASS`** (`0` lỗi trên `19` sheet + `3` storyboard Main, `11` sheet PL-01, `6` PNG + `index.html`) | Pass |
| 2 | Đọc `08_FINAL_QC.md` & `Results.md` + `check_docs.py` | Đủ số đo v2; mục điện thoại để trống `[ ]` | `fca566125e24`, `3c6c096396bf`, `AU-1/2/4/5 PASS`, `TE-4/5/8 PASS`; `RULE-08-MOBILE-SCREEN` giữ `[ ]` | Pass |
| 3 | Owner kiểm điện thoại, nghe loa ngoài & YouTube Studio End Screen | Owner ký `HG-2` / `HG-3` | Chờ Owner nghiệm thu | Pending Owner |

- **Independent review:** Completed (`Round 1` `166750be` `BLOCKED` -> Fix -> `Round 2` `5fee2380` **`PASS`**, `0` lỗi chặn/vừa/nhẹ; chi tiết tại [08_FINAL_QC.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/08_FINAL_QC.md) và [Results.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/Results.md)). Ghi chú artwork: `BK-02` Panel 3 đuôi thoại trỏ sang Gemma (Complete Artwork gốc, báo Owner biết); `BK-05` Rio đã được Owner duyệt giữ nguyên (`2026-12-05`).

## Resume

- **2026-12-13 · Pilot 01 v2.35.** Đã thay bộ hình mở đầu theo feedback ở 00:07–00:23, thay Gemma outro bằng bộ pose cùng tỷ lệ, rút End Screen xuống 7 s và dựng lại MP4 1080p30. [Nguồn và QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/art-style-v235/README.md). Tiếp theo Owner xem mở đầu cùng outro trên điện thoại ở 1× trước khi chốt QG-6.


- **2026-12-13 · Pilot 01 v2.34.** Đã xuất và tự kiểm bản duyệt 1080p30, 13:00,5. Ghép lại từ VP-032, Opening D, hook v2.20, Notebook và outro; ba insert ENV lấy nguồn 720p30. [Luồng dựng và bằng chứng](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/native-v234/README.md). Bước tiếp theo là Owner xem hình và nghe trên điện thoại 1× để chốt QG-6. Ghi nhận mọi yêu cầu chỉnh theo timecode trên v2.34.


- **2026-12-13.** Tiền kiểm bản dựng 1080p30. VP-032 đọc được timeline gốc với các lớp hình và lint final trả 0 lỗi. VP-039 dùng một clip story đã ghép ở 854×480/10 fps. Tiếp theo là đưa các chỉnh sửa từ v2.25 đến v2.31 vào timeline nguồn, xuất master chung 1080p30, rồi ghép Notebook v2.33 và soi lại hai lượt truyện. Video-doctor còn báo thiếu RAQM trên Windows; làm rõ phụ thuộc font khi render đích. QG-6 còn mở.

- **2026-12-13 · Notebook v2.33.** Đã tạo, rà và ghép 10 artwork theo hồ sơ nhân vật. [Bản duyệt 13:00,5 và QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v233/README.md) có đủ giọng và cue, đã giải mã, soi chapter và kiểm khớp hình tiếng. Còn bản nguồn chất lượng đích và Owner kiểm điện thoại ở 1× để đóng QG-6. Tiếp theo là dựng lại story master ở chất lượng đích trước khi nghiệm thu.


- **2026-12-13 · Bản duyệt full v2.32.** Đã ráp Notebook có voice và cue với 7 chapter. [QC kỹ thuật bản ráp](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/notebook-v232/README.md) đã ghi. Còn 10 artwork, render ở chất lượng đích và kiểm thiết bị thật; QG-6 mở.

- **2026-12-13 · QC cuối.** Còn chờ bản ráp sau khi bổ sung 10 artwork Notebook. Bản full v2.31 480p10 và chương Notebook v2.32 có giọng giải mã thành công. [Kiểm đầu vào](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/Results.md#kiểm-đầu-vào-trước-build-cuối--2026-12-13). QG-6 và duyệt thiết bị thật còn mở.

- **Pacing & Breathing Room:** Đã dựng [animatic toàn tập và mốc QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/pilot01-pacing-animatic.mp4) bằng take hiện có. Chờ Owner xem/nghe trên điện thoại, bàn đọc và take thoại revision. QG-6 còn mở.

- **Owner review v2.10:** Đã chốt hướng sáng tạo và dựng [S04–S09 và animatic toàn tập bằng take hiện có](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.10/pilot01-directorial-rehearsal.mp4). Chờ lấy pose và giọng mới theo manifest, bàn đọc bằng giọng, rồi cập nhật episode-learning và kiểm lại timing trên bản ráp có diễn xuất mới. QG-6 vẫn mở.

- **Storyboard v2.10:** Đã ghi panel, cue và source còn thiếu cho S04–S09. [Owner review và render thử S06](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.9/s06-layout-test.mp4). Tiếp tục từ bàn đọc revision, take và artwork thiếu; full animatic v2.10 và QG-6 còn mở.

- **Review storyboard v2.6:** Đã dựng [MP4 animatic toàn tập và hồ sơ kiểm](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/storyboard-v2.6/ANIMATIC-QC.md). Còn kiểm nghe/xem trên điện thoại, artwork diễn xuất và Foley theo cut; QG-6 chưa đóng. Bước tiếp theo là duyệt nhịp animatic và bổ sung pose theo storyboard.

- **2026-12-07 — Owner Correction:** Đã sửa CH-7/CH-8 và đạo diễn lại 21 cut S04–S09. Bước kế tiếp ở phạm vi dựng hoặc review là kiểm [storyboard mới](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09) trên animatic có tiếng và đánh giá artwork theo từng cut. Chưa xác nhận bản ráp mới.
- **Last verified result (2026-12-06):** Round 2 PASS (`5fee2380`) và số đo trong `08_FINAL_QC.md` / `Results.md` là bằng chứng kiểm kỹ thuật của v2. Owner chưa chấp nhận trải nghiệm xem v2. Đã sửa [storyboard](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) và thiết kế âm thanh theo Owner Correction.
- **Unchecked criteria:** Khi ráp tiếp phần truyện, kiểm lại timing, độ rõ thoại và phụ đề trên thiết bị thật cho bản mới.
- **Gate:** Owner đã duyệt hướng motion trên bản B của opening. [Bằng chứng và phạm vi duyệt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md#owner-duyệt-hướng-chuyển-động).
- **Next action:** Dùng opening có viền đã chốt làm mốc. Áp dụng [CH-7 · Quy tắc đạo diễn cảnh truyện](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện) khi dựng và review phần truyện còn lại theo cổng hiện hành của EPIC-042.

- **Final Pacing (2026-12-08).** Bản Long 07:31.57 dùng 60 lượt thoại mới S04–S09 và take mới cho Recall/Your Turn. Tiếp theo nghe xem liền trên điện thoại theo VQ-13…16 và bổ sung artwork ở §6.2b. Cổng QG-6 còn mở. [MP4 và mốc kiểm](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#83-bản-ráp-và-bằng-chứng)
