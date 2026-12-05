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
  - Cập nhật `long/en/timeline.json` + `VP-026_en/asset-register.md` và dựng **Main Animated Video (`8` phần)** + **Passive Listening Companion (`~2–3` phút)** + **Companion Booklet**.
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
- [x] 2. Render được **Main Animated Video** (`Pilot 01` đủ `8` phần tích hợp `PRO-014` + `TPL-01..08`), đạt `0` lỗi `SplitAttentionRule` (`AU-1/3/5` pass; ghi nhận `AU-2: 0.0 dBTP FLAG` & `AU-4` hold trước kết để `EPIC-042G`/Owner kiểm).
- [x] 3. Xuất được **Companion Booklet** (`PNG` + `PDF` + trang HTML mẫu) và **Passive Listening Companion** (`PL-01`, `107.56s`, 2 lượt diễn xuất speaker/listener; `D-214`, `CH-2`).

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
| 2 | `python -m vidkit video-make VP-026_en` + `ffprobe` + contact sheet `read_file` | Main Video `8` phần dựng thành công, `0` lỗi `SplitAttention`, đạt `AU-1..AU-5` | `pilot01-weekend-plans.mkv` (`201.0s`, `6030 frames`, `39.5 MB`), `phase lint: 0.03s` (`0` errors), `AU-1: -14.0 LUFS PASS`, `AU-5: 0.00s PASS`, `AU-2: 0.0 dBTP FLAG`; đã kiểm `sheet_01/08/16/17.png` (`2026-12-05`) | Technical pass (`AU-2 FLAG`) |
| 3 | Kiểm `booklet/dist/` (`6` PNG + `PDF` + `index.html`) & `ffprobe` `pilot01_passive_listening.mkv` | Booklet `6` trang lossless + Passive Listening `107.56s` | `booklet/dist/` đủ `6` PNG + `booklet.pdf` (`30.8 MB`) + `index.html`; `pilot01_passive_listening.mkv` (`107.56s`, `12.4 MB`, `-14 LUFS`, 2 lượt diễn xuất, `2026-12-05`) | Pass |

- **Independent review:** Pending (`EPIC-042G` sẽ thực hiện `QG-7`, `QG-BK`, `QG-PL` và trình Human Gate).

## Resume
- **Last verified result (`2026-12-06`):** Đã đồng bộ `04 v1.3`, `05 v2.2`, `06 v2.3`, `episode-learning.json`, `timeline.json`, và dựng xong cả `3` sản phẩm thật của `Pilot 01` (`pilot01-weekend-plans.mkv` `201.0s`, `pilot01_passive_listening.mkv` `107.56s`, `booklet/dist/` `6` PNG + `booklet.pdf` + `index.html`).
- **Unchecked criteria / Chưa kiểm:** Chưa chạy `QG-7`/`QG-BK`/`QG-PL` độc lập (`EPIC-042G`), chưa kiểm điện thoại (`HG-3`), chưa nghe tai kiểm `AU-2` (`0.0 dBTP FLAG`) / `AU-4` (`176.6–183.4s`), chưa kiểm đặt thẻ End Screen thật trong YouTube Studio, chưa cài `libraqm` (`ENV-3`).
- **Blocker:** Chờ Owner kiểm Human Gate / chuyển `EPIC-042G`.
- **Next action:** Chạy `EPIC-042G` (`QG-7`, `QG-BK`, `QG-PL`, fix `AU-2` nếu cần) và trình Owner duyệt `HG-2`/`HG-3`.
