# EPIC-042E — Xây code `TPL-01..08`, `BK-01..06` (`PNG/PDF`), `PL-01` & `Mode B Starter Pack` (`Gemma + Cap`)

**Status:** ✅ Done (2026-12-05)
**Task type:** Execution
**Reasoning demand:** High — Triển khai đồng bộ component video (`16:9`), booklet (`Portrait PNG/PDF/HTML`), `PL-01` (`Mode B`) từ cùng `episode-learning.json` trong `vidkit`, và xác nhận `Mode B Starter Pack` (`Gemma + Cap`)
**Readiness:** Ready — `EPIC-042B` và `EPIC-042C` đã xong (`2026-12-05`); đủ `7` cổng DoR
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md), [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md); *"ok tiếp"*)
**Risk:** 🔴 — Cần bảo đảm code tuân thủ `vidkit-code-rules.md` (kiến trúc sạch, không hard-code kích thước/hằng số kênh, `<= 400` dòng/file, `<= 40` dòng/hàm) và đồng nhất pixel giữa `PNG` và `PDF`
**Size:** L — Code `15` template tái sử dụng trong `vidkit` + xuất `PNG/PDF/HTML` + kiểm chứng `Mode B Starter Pack`
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042B](../completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md), [EPIC-042C](../completed/EPIC-042C_static-screen-prototypes-and-owner-visual-signoff.md)

---

## 1. Context and problem

### 1.1 Context
`EPIC-042B` đã khóa hợp đồng dữ liệu `episode-learning.schema.json`, và `EPIC-042C` đã hoàn tất Owner Visual Sign-off cho đủ `15/15` static prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`, commit `fe32b66d`). Nay thực thi Bước `5` của [PRO-015 v2.0](../../../proposal/PRO-015.md) cùng [PRO-016](../../../proposal/PRO-016.md) và [PRO-017](../../../proposal/PRO-017.md): chuyển các bản mẫu tĩnh đã duyệt thành bộ builder tái sử dụng trong `tools/vidkit/` đọc trực tiếp `episode-learning.json` và xác nhận gói `Mode B Starter Pack` cho `Pilot 01`.

### 1.2 Core problems (`PRB-1..PRB-2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nếu mỗi tập ghép HTML/CSS thủ công, dữ liệu `learning_items[]` và lời thoại sẽ lệch giữa Video, Booklet và Passive Listening | Thiếu bộ builder dùng chung một nguồn `episode-learning.json` trong `vidkit` | `C1`, `AX-1..AX-7`, `D-214` |
| PRB-2 | Xuất PDF bằng print-CSS riêng dễ lệch ngắt trang so với ảnh `PNG` dọc trên điện thoại | Hai pipeline render khác nhau tạo sai lệch bố cục `PNG` vs `PDF` | `R-44`, `PRO-016` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [episode-learning.schema.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json) | Toàn bộ schema `amn15-episode-learning/1` | Authoritative | `EPIC-042B` (`9ae6a62f`) |
| [episode-learning-contract.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning-contract.md) | §1–§2 (`3` sản phẩm & `6` `note_variant`) | Authoritative | `EPIC-042B` (`9ae6a62f`) |
| [Shared-Presentation-Design-System.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md) | §1–§9 (`v0.4`, tokens, `Approach A/B/C`) | Authoritative | `v0.4` (`2026-12-05`) |
| [presentation-assets/manifest.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/presentation-assets/manifest.json) | `27` extracted RGBA assets (`Pilot 01`) | Authoritative | `b7c226c6` |
| [vidkit-code-rules.md](../../../../.agents/rules/vidkit-code-rules.md) | §1–§10 (Clean Architecture, `VK-nn`, tests, review) | Authoritative | `D-069`, `D-072`, `D-076` |
| [tools/vidkit/docs/SPEC.md](../../../../tools/vidkit/docs/SPEC.md) & [SAD.md](../../../../tools/vidkit/docs/SAD.md) | `VK-170..171` & bảng phụ thuộc `niche` / `project` | Authoritative | `2026-12-05` |

### 1.4 Scope
- **In-scope:**
  - Cập nhật `SPEC.md` (`VK-172`, `VK-173`, `VK-174`) và `SAD.md` trong `tools/vidkit/docs/`.
  - Xây module `amn15` presentation & booklet builders trong `tools/vidkit/vidkit/niche/` (`contracts/`, `models/`, `impl/`) + `ChromeHtmlRenderer` adapter & CLI `video-presentation` trong `tools/vidkit/vidkit/project/impl/`.
  - Viết unit + module tests (`tests/unit/niche/`, `tests/module/niche/`) dùng `FakeHtmlRenderer` offline + test hợp đồng.
  - Kiểm chứng `Mode B Starter Pack` (`env-01_corner-cafe-morning_a/b.jpg`, `Gemma` `4` RGBA sprites, `Cap` `3` RGBA sprites, `27` presentation assets) và render mẫu kiểm tra trực quan (`TPL-02/03/05/06/08`, `PL-01`, `BK-01..06` + `booklet.pdf` + `index.html`).
- **Out-of-scope:** Đồng bộ `04/05/06/timeline.json` thật của `Pilot 01` và dựng `3` rough cut hoàn chỉnh (thuộc `EPIC-042F`); review `QG-7`/`QG-BK`/`QG-PL` (thuộc `EPIC-042G`).
- **Invariants to preserve:**
  - Không thêm package bên thứ ba mới (`vidkit-code-rules.md §5.7`).
  - Không hard-code `1080`/`1920`/`50 MiB` trong code ngoài ngoại lệ (`test_no_hard_assumptions.py`); kích thước khung hình lấy từ `PresentationViewport` profile.
  - Mỗi file `<= 400` dòng, mỗi hàm `<= 40` dòng, mọi lớp hành vi có `abc.ABC` trong `contracts/` và implementation trong `impl/`.
  - Không chứa mã nội bộ (`AMN-15`, `CK-nn`, `MF-nn`, `PRO-nnn`) trong text hiển thị công khai.
  - `TPL-06` không hard-code `5` mục; `TPL-03`/`TPL-08` không có nút giả/debug border; `PL-01` không giảm alpha sprite nhân vật (`0` skeletal animation).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tái sử dụng một nguồn dữ liệu `episode-learning.json` | Validate schema + render đủ `TPL-01..08`, `PL-01`, `BK-01..06` từ `1` JSON duy nhất | PRB-1, `D-214` |
| CR-2 | Đồng nhất `PNG` và `PDF` Booklet | `booklet.pdf` gộp trực tiếp từ `6` ảnh `BK-01..06` PNG đã render (`0` sai lệch bố cục) + `index.html` responsive | PRB-2, `PRO-016` |
| CR-3 | Tuân thủ `vidkit` architecture & tests | `run_tests.py --module niche` + architecture + traceability xanh `100%` | `D-069`, `D-072` |

## 3. Acceptance criteria
- [x] 1. Bộ template Video (`TPL-01..08`) và Passive Listening (`PL-01`) nhận dữ liệu từ `episode-learning.json` và xuất được khung/clip trong `vidkit` (`D-214`, `AX-1..AX-7`, `CH-2`).
- [x] 2. Bộ template Booklet (`BK-01..06`) nhận cùng `episode-learning.json` và xuất được bộ `PNG` dọc + `1` tệp `PDF` gộp + trang đọc web tĩnh (`index.html`, `D-214`, `C1`).
- [x] 3. Hoàn tất **Mode B Starter Pack** cho `Pilot 01`: `1–2` nền sạch nhân vật (*The Corner Café* / nội thất) + bộ sprite RGBA biểu cảm/tư thế rời của `Gemma` và `Cap` (sạch alpha, đúng `ZUP-01`, `0` skeletal animation; `C1`, `D-214`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Đặt lõi sinh HTML/CSS/SVG thuần trong `vidkit.niche` (`EpisodeLearningContract`, `PresentationHtmlBuilder`, `BookletHtmlBuilder` phía sau `abc.ABC` contracts + `HtmlRenderer` port), đặt `ChromeHtmlRenderer` (headless Chrome) + `PillowPdfMerger` + CLI `video-presentation` tại composition root `vidkit.project`.
- **Rationale:** Tận dụng đúng bộ HTML/CSS/SVG + 4 Google Fonts + Complete Artwork First đã được Owner duyệt ở `EPIC-042C`; tách `HtmlRenderer` giúp toàn bộ unit/module tests chạy offline trong vài mili-giây bằng `FakeHtmlRenderer`; gộp PDF trực tiếp từ `6` PNG bảo đảm đồng nhất pixel `100%` giữa PNG và PDF mà không cần thư viện ngoài.
- **Decision / authority reference:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [vidkit-code-rules.md](../../../../.agents/rules/vidkit-code-rules.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/SPEC.md` & `SAD.md` | Bổ sung `VK-172` (loader/validator `episode-learning.json`), `VK-173` (`TPL-01..08` + `PL-01`), `VK-174` (`BK-01..06` PNG/PDF/HTML) | Đặc tả `VK-172..174` sẵn sàng cho code & traceability |
| 2 | `vidkit/niche/{contracts,models,impl}/` | Tạo models (`PresentationViewport`, `EpisodeLearningData`, `RenderedSlide`), contracts (`EpisodeLearningLoader`, `PresentationBuilder`, `BookletBuilder`, `HtmlRenderer`), và implementations sạch `<= 400` dòng/file, `<= 40` dòng/hàm | Bộ builder thuần sinh HTML/CSS/SVG + JSON timeline entries cho `TPL-01..08`, `PL-01`, `BK-01..06` |
| 3 | `vidkit/project/impl/` (`chrome_html_renderer.py`, `video_presentation_cli.py`) | Cài đặt `ChromeHtmlRenderer`, `PillowPdfMerger`, `index.html` writer và CLI `video-presentation` | Chạy được CLI từ `episode-learning.json` ra `TPL-01..08`, `PL-01`, `BK-01..06`, `booklet.pdf`, `index.html` |
| 4 | `tools/vidkit/tests/{unit,module}/niche/` & `fakes/` | Viết `FakeHtmlRenderer` + unit/module tests cho `VK-172`, `VK-173`, `VK-174` | `run_tests.py --module niche` + architecture tests xanh |
| 5 | `Mode B Starter Pack` & Visual Sample + Independent Review | Kiểm chứng alpha/kích thước sprite `Gemma`/`Cap` + `env-01` + render mẫu thật bằng Chrome kiểm `read_file` + chạy Independent Reviewer subagent | Đủ điều kiện đóng `EPIC-042E` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `chrome.exe` không có ở đường dẫn mặc định, cho phép truyền `--chrome-path` hoặc fallback tìm Edge/Chromium qua `EnvironmentProbe` trong `vidkit.project`.
- **Stop conditions:** Vi phạm `test_no_hard_assumptions.py` hoặc `test_dependencies.py` không giải quyết được trong `niche`/`project`, hoặc cần thêm package Python bên thứ ba → dừng ngay và báo Owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/SPEC.md`, `SAD.md` | Thêm `VK-172..174` |
| `tools/vidkit/vidkit/niche/` & `vidkit/project/` | Bộ `TPL-01..08`, `PL-01`, `BK-01..06` builders, `ChromeHtmlRenderer`, CLI |
| `tools/vidkit/tests/` | Unit & module tests cho `VK-172..174` |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/` | Xác nhận `Mode B Starter Pack` (`Gemma + Cap` RGBA sprites + `env-01_corner-cafe-morning_a/b.jpg`) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --module niche` & render mẫu `TPL-01..08`, `PL-01` qua CLI kiểm `read_file` | `0` lỗi test; ảnh PNG `TPL-01..08`, `PL-01` render sạch từ `episode-learning.json` | `unit/niche: 4 tests, OK`, `module/niche: 6 tests, OK` + Chrome CLI render `20` khung (`2026-12-05`) | Pass |
| 2 | Chạy CLI xuất `BK-01..06` PNG + `booklet.pdf` + `index.html` và kiểm tra tồn tại/số trang PDF | `6` PNG + `1` PDF `6` trang + `1` `index.html` không chứa mã nội bộ | Chrome CLI xuất `6` PNG `1200x1700` + `booklet.pdf` (`339631` bytes) + `index.html`, kiểm `read_file` sạch (`2026-12-05`) | Pass |
| 3 | Chạy script kiểm tra kênh alpha & kích thước cho `characters/{gemma,cap}/sprites/*.png` và `environments/env-01*.jpg` | `7/7` sprite `768x1024 RGBA` alpha `(0, 255)` + `2` nền café sạch | `Mode B sprites OK: 7, envs OK: 2` (`768x1024 RGBA`, alpha `(0, 255)`, `2026-12-05`) | Pass |

- **Independent review:** Completed ([TRACKING.md §3](../TRACKING.md#3-log), `PASS` — `0` Blocking, `2/2` Needs Fixing đã xử lý: thêm `tests/unit/niche/__init__.py` và bổ sung `passive_listening` vào `_find_internal_ids`, `2026-12-05`).

## Notes
- **2026-12-05:** Hoàn tất `VK-172..174` trong `vidkit.niche` + `vidkit.project` (`ChromeHtmlRenderer`, `PillowPdfBookletWriter`, CLI `video-presentation`), `unit/niche` (`4/4`) + `module/niche` (`6/6`) + `architecture` tests xanh, xác nhận `Mode B Starter Pack` (`7` RGBA sprites + `2` clean cafe backgrounds), đóng `EPIC-042E` và mở khóa `EPIC-042F`.
