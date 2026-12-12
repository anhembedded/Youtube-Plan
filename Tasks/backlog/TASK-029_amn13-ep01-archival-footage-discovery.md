# TASK-029 — AMN-13 / EP-01: Tìm kiếm & Tích hợp Footage Lịch sử tại Tầng 2 (`D-216`)

**Status:** 🟡 In progress (2026-12-12)
**Task type:** Research + Pre-production Revalidation
**Reasoning demand:** High — tìm, kiểm chứng hình ảnh & bản quyền đa kho lưu trữ trước khi tái cấu trúc Tầng 6.
**Readiness:** Ready — Owner ban hành quyết định `D-216` (`SRC-591`), tạm ngừng polish FX `EP-01`.
**Priority:** P1
**Board:** Đã khóa luật riêng `AMN-13` (`D-216`), cắt trích `13` clip `PD-USGov` / `CC BY 3.0` (`footage.html`); Owner chốt chỉ dùng nguồn phim đã sạch bản quyền; đã nâng cấp `06 v3.0`, làm mới `54/54` khung & dựng thử Vidkit `VP-038` (`Opening · Armor/Heavy · Sky`), chờ Owner duyệt để chạy `QG-7` & dựng trọn `54` shot.
**Source:** Owner (`OWNER DECISION — AMN-13 Archival Footage Discovery`, `2026-12-12`, `SRC-591`).
**Risk:** 🟡 — clip độ phân giải SD (`468×360`–`720×480`) phải giữ `"fit": "contain"`; tư liệu `LoC RVN`, `TTU` và phía Việt Nam thuộc diện cần xin phép bản quyền (`Tier C`).
**Size:** M — cập nhật Tầng 0C/Channel `AMN-13`, mở lại `02`/`MANIFEST`, trích kiểm `13` clip và đánh giá lại `06` (`54` shot).
**Depends on:** [D-216](../../Docs/Decisions/D-216_amn13-mandatory-archival-footage-discovery.md), [TASK-028](TASK-028_amn13-ep01-hybrid-motion-pilot.md), [02_EVIDENCE_RULES.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md).

## 1. Context and problem

### 1.1 Context

Review 54 khung `EP-01` phát hiện `assets/clips/` có `0` clip (toàn bộ `46` tài sản hình đều là ảnh tĩnh `VA-01..50`). Owner tạm ngừng đánh bóng FX trên `VP-037`, yêu cầu khóa quy định **Archival Footage Discovery** riêng cho `AMN-13` và mở lại Tầng 2 của `EP-01`.

### 1.2 Core problems

| ID | Vấn đề | Cơ chế | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| PRB-1 | Quá phụ thuộc ảnh tĩnh & hiệu ứng FX | `WORKFLOW_02` không bắt buộc tìm phim độc lập | Mất sức sống điện ảnh ở *Armor*, *Sky*, *Opening* |
| PRB-2 | Thiếu nhánh quyền cho phim Việt/RVN | YouTube/TTU/VFI có bản quyền khác NARA | Rủi ro bản quyền nếu lấy video chưa kiểm nguồn |

### 1.3 Required inputs

| Input | Phạm vi | Role | Mốc |
| :--- | :--- | :--- | :--- |
| [`02_SOURCE_DOSSIER.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/02_SOURCE_DOSSIER.md) | Sổ bằng chứng `EP-01` (`F-01..F-15`, `VA-01..50`) | Authoritative | `v2.0` -> `v2.1` |
| [`06_VISUAL_STORYBOARD.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06_VISUAL_STORYBOARD.md) | `54` shot (`8:46`) cần đánh giá lại sau khi có footage | Reference | `v2.0` |
| [`02_EVIDENCE_RULES.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md) | Luật ngách `AMN-13` bổ sung `[RULE-02-FOOTAGE-DISCOVERY]` | Authoritative | `D-216` |

### 1.4 Scope

- **In-scope:** Cập nhật quy định riêng `AMN-13`; tìm kiếm phim lưu trữ đa kho (`NARA`, `DoD PIN`, `William Foulke`, `LoC`, `TTU`, `Viện Phim VN/DSF`); trích kiểm clip sạch `< 50 MiB` vào `assets/clips/`; ghi `MANIFEST.md`, `02_SOURCE_DOSSIER.md`, `TRACKING.md`.
- **Out-of-scope:** Sửa quy trình chung `Documentary-System/common/`, thay đổi file `AMN-15` / `EPIC-042`, tự động xin phép hay dùng tài sản `Tier C` khi chưa có quyết định Owner.
- **Invariants to preserve:** `fit: "contain"` cho clip `4:3`/SD, phi thao tác `[BAN-06]`, không skeletal animation, không tự gán quyền `PD` cho video YouTube, `< 50 MiB/tệp`.

## 2. Evaluation criteria

| ID | Tiêu chí | Chứng cứ | Vấn đề |
| :--- | :--- | :--- | :--- |
| CR-1 | Phủ được footage lịch sử sạch | `13` clip đã trích kiểm (`dec=0`) + `5` cuộn `CC0` | PRB-1 |
| CR-2 | Tách bạch quyền thương mại | Ghi đủ 7 trường, tách rõ `PD/CC BY` với `🔴 Tier C` | PRB-2 |

## 3. Acceptance criteria

- [x] 1. Ban hành [D-216](../../Docs/Decisions/D-216_amn13-mandatory-archival-footage-discovery.md), [`SRC-591`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Sources.md) và cập nhật riêng [`02_EVIDENCE_RULES.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md) + [`Editorial-and-Trust.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md) (`0` thay đổi `Documentary-System/common/`).
- [x] 2. Tìm kiếm, cắt trích, kiểm giải mã `0` lỗi và xem khung từng clip vào [`assets/clips/`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/clips/) (`13` tệp `VF-02..VF-13` + `5` cuộn `AO-01..AO-05` + `3` kho `Tier C`), ghi đủ `7` trường trong [`MANIFEST.md` §2](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md#2-kiểm-kê-tư-liệu-hình-ảnh-động-vf-02vf-13--kho-ứng-viên--rule-02-footage-discovery-d-216) và [`02_SOURCE_DOSSIER.md` §7.4](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/02_SOURCE_DOSSIER.md#74-bổ-sung-kết-quả-tìm-kiếm-footage-lịch-sử-d-216-2026-12-12--tác-động-lên-storyboard--kịch-bản).
- [x] 3. Owner duyệt danh sách footage đề xuất (*"ok vậy dùng phim có phép thui"* — chốt chỉ dùng `13` clip `PD-USGov` / `CC BY 3.0` đã sạch bản quyền tại `footage.html`, không lấy/không chờ xin phép kho `Tier C`).
- [ ] 4. Tích hợp footage được duyệt vào `06_VISUAL_STORYBOARD.md` (đã xong `06 v3.0`, `54/54` khung & dựng thử Vidkit `VP-038_footage-pilot` `135.5 s`), chờ Owner xem bản thử mới + chốt phụ đề/nhạc để dựng trọn bộ `54` shot (`8:46`), chạy `QG-7` và trình `HG-2`.

## 4. Approach

Tìm qua API công khai của Wikimedia Commons (`William Foulke`, `NARA 127-R-4819`, `ARC 31818`, `USAF 1968`, `U.S. Army 1967`) và Archive.org (`gov.dod.dimoc.*`, `gov.archives.arc.*`), kiểm lưới thumbnail, cắt trích đoạn sạch slate/phần cài mìn vào `assets/clips/` bằng `ffmpeg`, đồng thời rà soát tình trạng pháp lý của `Library of Congress` (~450+ phim VNCH), `Texas Tech` và `Viện Phim VN/DSF`.

## 5. Output

| File hoặc nơi | Thay đổi |
| :--- | :--- |
| [`D-216`](../../Docs/Decisions/D-216_amn13-mandatory-archival-footage-discovery.md), `rules/02`, `Editorial-and-Trust.md` | Khóa `[RULE-02-FOOTAGE-DISCOVERY]` và 4 lớp thị giác riêng `AMN-13` |
| [`assets/clips/`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/clips/), `MANIFEST.md`, `02_SOURCE_DOSSIER.md`, `TRACKING.md` | `13` clip sạch (`VF-02..13`), `5` ứng viên `AO-01..05`, `3` kho cần cấp phép |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `python .github/scripts/check_docs.py` | 0 lỗi | `check_docs.py` sạch trên toàn bộ `D-216`, `rules/`, `Channel/`, `02`, `MANIFEST`, `TRACKING`, `TASK-029` | Pass |
| 2 | `ffprobe` & `ffmpeg -v error -i <clip> -f null -` + đọc contact sheet | 13 clip `< 50 MiB`, `dec=0`, hết slate | `13` tệp `1.05–10.90 MiB`, `dec=0`, kiểm mắt `vf_local/vf_extra/vf12_clean_start/vf05b_mid` | Pass |
| 3 | Xác nhận của Owner trong chat | Có quyết định duyệt shortlist | Owner duyệt trang `footage.html` & chốt *"ok vậy dùng phim có phép thu"* (Phương án A) | Pass |
| 4 | `check_stock`, `craft_signals`, `storyboard_html --check-previews`, `vidkit video-build` (`VP-038`) | Pass `06 v3.0`, dựng thử `VP-038` sạch & chạy `QG-7` | `check_stock` `0` missing, `storyboard_html` `54/54`, `VP-038` `135.5s` `DL-1..3 PASS`, chờ dựng trọn `54` shot + `QG-7` | In progress |

- **Independent review:** Tầng 2 (`02_SOURCE_DOSSIER.md` + `MANIFEST.md` §2) được trình Owner kiểm trực tiếp; sau khi tích hợp lại Tầng 6, toàn bộ gói tiền kỳ đi qua phản biện độc lập 5 vai `QG-7` (`review-preproduction`) trước `HG-2`.

## Resume

- **Last verified result:** Owner đã chốt chỉ dùng phim đã sạch quyền (`VF-02..VF-13`); đã cập nhật `06_VISUAL_STORYBOARD.md` lên `v3.0` (`06b v2.1`), làm mới `54/54` khung xem trước (`storyboard_html.py` `0` lỗi thiếu file, `check_stock.py` `0` missing, `craft_signals.py` `11/12` `none`), và dựng xong pilot Vidkit `VP-038_footage-pilot` (`135.5 s`, `DL-1..3 PASS`, `3` clip `footage-opening.mp4` `4.00 MiB`, `footage-armor-heavy.mp4` `11.30 MiB`, `footage-sky.mp4` `16.86 MiB`, `-14.5`..`-14.7 LUFS`) gắn lên `acceptance.html#footage-integration`.
- **Unchecked criteria:** AC 4 phần dựng bản `54` shot đầy đủ (`8:46`) + chạy phản biện 5 vai `QG-7` (`review-preproduction`) + trình `HG-2` (và chờ Owner chốt phụ đề A/B + có tạo `BGM-23..26` hay dùng fallback).
- **Blocker:** Chờ Owner xem xong 3 clip `VP-038` tại `acceptance.html#footage-integration` + `06_VISUAL_STORYBOARD_review.html` và chốt phụ đề/nhạc trước khi chạy `QG-7` & dựng `54` shot.
- **Next action:** Sau khi Owner duyệt bản xem thử tích hợp footage và chốt lựa chọn phụ đề/nhạc, mở phản biện độc lập 5 vai `QG-7` (`review-preproduction`) trên gói `06 v3.0` + `06b v2.1`, sau đó dựng trọn bộ `54` shot (`8:46`) trình `HG-2`.
