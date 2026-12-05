# EPIC-042E — Xây code `TPL-01..08`, `BK-01..06` (`PNG/PDF`), `PL-01` & `Mode B Starter Pack` (`Gemma + Cap`)

**Status:** 🟡 In progress (`2026-12-05`: Owner accepted art direction; presentation refinements implemented, 6-item spike and 3 audio previews ready; Human Gate for timeline/audio/phone and Studio placement pending)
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
- [ ] 1. Bộ template Video (`TPL-01..08`) và Passive Listening (`PL-01`) nhận dữ liệu từ `episode-learning.json`, dùng đúng **Complete Artwork + extracted RGBA assets** (không fallback hộp chữ nhật ở production mode; `PL-01` sửa compositing/scale/occlusion chuẩn), và fail rõ khi thiếu asset (`D-214`, `AX-1..AX-7`).
- [ ] 2. Bộ template Booklet (`BK-01..06`) đóng gói trực tiếp các trang tranh minh họa đã duyệt (*Complete Artwork First*, chỉ overlay chữ khi cần), xuất `6` PNG dọc + `1` `PDF` nhúng PNG không mất chi tiết đúng kích thước vật lý + `index.html` (`D-214`, `C1`).
- [x] 3. Hoàn tất **Mode B Starter Pack** cho `Pilot 01`: `2` nền sạch nhân vật (*The Corner Café*) + bộ sprite RGBA rời của `Gemma` (`4`) và `Cap` (`3`) (`768×1024 RGBA`, alpha `(0, 255)`, `0` skeletal animation; `C1`, `D-214`).
- [ ] 4. Hoàn tất **Production Integration Spike** (`6` hạng mục: `1` màn `TPL-02` thật, `1` clip `TPL-05` có TTS thật, `1` `TPL-06` đủ `5` cụm thật, `1` clip `PL-01` `15–20s` đã sửa compositing, `1` gói Booklet dùng tranh đã duyệt, và `1` báo cáo asset-resolution & render-validation) trình Owner duyệt.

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
| 1 | `python tools/vidkit/run_tests.py --module niche` & render mẫu `TPL-01..08`, `PL-01` qua CLI kiểm `read_file` | `0` lỗi test; ảnh PNG `TPL-01..08`, `PL-01` render sạch từ `episode-learning.json` | `unit/niche: 8`, `module/niche: 6` đạt; CLI production xuất `46` khung (`2026-12-05`), ảnh sửa và 3 video thật đã rà độc lập | Technical pass; Owner production acceptance pending |
| 2 | Chạy CLI xuất `BK-01..06` PNG + `booklet.pdf` + `index.html` và kiểm tra tồn tại/số trang PDF | `6` PNG + `1` PDF `6` trang + `1` `index.html` không chứa mã nội bộ | Chrome CLI xuất `6` PNG `1200x1700` + PDF (`30831001` bytes) + `index.html`; Poppler render đủ `6` trang, RGB nhúng khớp `6/6`; rà độc lập đạt (`2026-12-05`) | Technical pass; Owner production acceptance pending |
| 3 | Chạy script kiểm tra kênh alpha & kích thước cho `characters/{gemma,cap}/sprites/*.png` và `environments/env-01*.jpg` | `7/7` sprite `768x1024 RGBA` alpha `(0, 255)` + `2` nền café sạch | `Mode B sprites OK: 7, envs OK: 2` (`768x1024 RGBA`, alpha `(0, 255)`, `2026-12-05`) | Pass |
| 4 | Chạy `6`-item Production Integration Spike (`TPL-02`, `TPL-05` + TTS, `TPL-06` 5 cụm, `PL-01` 15–20s, Booklet tranh thật, báo cáo asset-resolution) & trình Owner duyệt | Đủ `6` sản phẩm spike đạt Visual Acceptance của Owner | [Gói spike](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md) (`2026-12-05`): đủ artifact, 3 video có audio gốc, booklet/PDF mở được, asset report; Owner art direction accepted | Technical handoff ready; Human Gate pending |

- **Final checks:** Unit `517/517`, integration `124/124` đạt; module `938/940` (gồm project `371/371`, niche `6/6`, architecture `26/26`), regression `45/60`. Hai lỗi media fingerprint và cùng `15` lỗi golden đã tái hiện trên `main` nguyên trạng `1ec159c0`; không sửa ngoài phạm vi hoặc cập nhật golden. CLI thật xuất `46` khung + `6` trang. Chi tiết máy đọc: [verification.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/verification.json). Documentation guard đạt `1472` Markdown, không đổi Mermaid.

- **Independent review:** Completed (`2026-12-05`, agent ngữ cảnh riêng, cùng họ model): `PASS` phạm vi engineering preview handoff sau sửa canonical media/text, missing-asset guard, cover binding và PDF page tree. Đã xem ba sheet `3 fps`, mobile sheet và đủ sáu trang PDF; không thay Human Gate/ear/phone/Studio hay nghiệm thu tập đầy đủ. Smoke-test cũ giữ trong [TRACKING.md §3](../TRACKING.md#3-log).

## Notes
- **2026-12-05 (Smoke-test milestone):** Hoàn tất `VK-172..174` trong `vidkit.niche` + `vidkit.project` (`ChromeHtmlRenderer`, `PillowPdfBookletWriter`, CLI `video-presentation`), `unit/niche` (`4/4`) + `module/niche` (`6/6`) + `architecture` tests xanh, xác nhận `Mode B Starter Pack`.
- **2026-12-05 (Owner Review — Reopen):** Owner ghi nhận smoke-test kỹ thuật nhưng **từ chối nghiệm thu template sản xuất** do Visual Regression (`TPL-02/05/06/08` rơi về `.torn-card` chữ nhật), lỗi compositing `PL-01` (`cafe_table_foreground.png` phóng đại), Booklet cần đóng gói trực tiếp tranh đã duyệt + kiểm chứng nén/kích thước PDF, thiếu `Production Asset Guard`, và yêu cầu **Production Integration Spike (6 hạng mục)** trước `EPIC-042F`.

- **2026-12-05 (Owner Review mới & preview):** Owner: *“Art direction accepted. Minor-to-moderate presentation refinements required. Proceed with Pilot integration.”* Đã tăng chữ `TPL-02/06`, bố cục hai dòng, gộp nhãn/lời đáp `TPL-05`, dùng bìa `BK-01` và lời chào ở `TPL-08`, giữ CTA trong `49%` bên trái; `PL-01` giữ scale, sửa mép alpha, chia câu từ audio thật, highlight và speaker. Không gen ảnh/giọng hoặc thêm framework. [Gói review](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md) có đủ sáu hạng mục spike và ba clip: `15.001 s`, `18.378 s`, `41.583 s`. Dữ liệu thử chính thức-schema hợp lệ; master tập đầy đủ chưa đồng bộ (thuộc `F`).
- **2026-12-05 (Lỗi tích hợp đã sửa):** Loader nhầm mã file `MF-*` với chữ công khai; ảnh note/sprite thiếu bị bỏ qua; bìa End Screen chưa được resolve/guard; PDF page-tree lệch một object khiến Poppler không mở được. Đã có test hồi quy, negative tests và PDF render đủ sáu trang; RGB nhúng khớp `6/6` PNG. Rà độc lập ngữ cảnh riêng: `PASS` phạm vi engineering preview handoff, chưa thay nghiệm thu của Owner.

## Resume
- **Handover 2026-12-05:** Owner yêu cầu push và bàn giao. Đã tăng chữ TPL-06/08, giảm dim PL; TPL-05 kiểm Chrome geometry, giảm font tối thiểu 36px hoặc báo lỗi; chặn text quá dài. `unit/niche 10`, `module/niche 6`, integration Chrome và architecture dependency/hard-assumption đã chạy. Rà độc lập: các lỗi geometry cụ thể đã xử lý, nhưng test chưa kiểm độc lập geometry screenshot; chưa coi hoàn tất.
- **Preview mới:** `integration-next/your-turn.mp4` có Question 3.07s → Hold 7s → Answer; `acting.mp4` lặp không báo, không dùng bản final. `acting-single-exchange.mp4` 10.42s tránh lỗi lặp; chưa phải Passive Listening đủ 2–3 phút. 46 plate và booklet trong `pilot-plates/` chưa tích hợp timeline. CTA TPL-06 dưới nhỏ ở phone preview.
- **Tiếp:** Owner đã cho phép làm Pilot hoàn chỉnh, không cần xin lại art direction. Hoàn thiện fit screenshot/acting, DoR F, đồng bộ 04/05/06 + episode-learning/timeline, dựng 3 sản phẩm, review độc lập rồi trình Human Gate. `video-doctor` ENV-3 thiếu raqm; VP-026 manifest báo AU-2 cũ; Studio placement chưa kiểm.
- **Tiếp tục theo Owner 2026-12-05:** Đã đưa kích thước chữ TPL-06 (60/36 px), CTA TPL-08 (36 px), dim PL 0.96 vào builder; `unit/niche 9`, `module/niche 6` đạt. Chưa hoàn tất lỗi TPL-05 text dài tràn dọc, kiểm Question/Hold, acting/timeline và review độc lập các thay đổi mới. Chưa dựng Pilot đầy đủ.
- **Owner review — khung giấy:** Đã sửa TPL-05 tại vidkit: giấy co theo chữ, giới hạn bề ngang và chừa đệm; đã render câu ngắn, câu Pilot 2 dòng, câu dài tại `owner-review/epic042e/paper-fit-review/comparison.jpg`. Chưa tích hợp vào bản Pilot hoàn chỉnh; cần kiểm chiều cao nếu nội dung vượt nhiều dòng.
- **Owner review 2026-12-05:** “Proceed with Pilot 01 production, subject to targeted refinements.” Không cần xin lại duyệt art direction. Đã dựng thử 6 khung ở `owner-review/epic042e/pilot-refinement/`: TPL-05 chữ 62px (từ 48px), TPL-06 phrase 60px/meaning 36px, TPL-08 CTA 36px; PL thử Cap speaking/listening, giảm dim 0.84 → 0.96. Đây là ảnh thử, chưa tích hợp vào video.
- **Next production action:** Đồng bộ 04/05/06/episode-learning/timeline theo review rồi dựng ba sản phẩm Pilot 01 đầy đủ, kiểm TPL-05 timing, character eye-line, phone readability và Studio placement; F hiện Draft nên hoàn thiện DoR theo phạm vi owner vừa cho phép. `video-doctor` báo ENV-3 thiếu raqm; xử lý trước build. Không báo preview là Pilot đầy đủ.
- **Owner correction:** Gemma đổi biểu cảm trong Passive Listening theo ảnh owner gửi. Preview `passive-listening-dialogue-expressions.mp4` điều chỉnh theo lời thoại: ngạc nhiên → hụt hẫng → suy nghĩ → dịu lại; tách câu đáp tại khoảng nghỉ đo được 1.844–2.239 s. Cần owner xem/nghe trước khi thay bản spike đã khóa.
- **Last verified result (`2026-12-05`):** Artwork direction được Owner duyệt; tinh chỉnh đã có trong [ba preview có tiếng](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md); schema fixture/loader/strict assets đạt, PDF `6` trang mở bằng Poppler và giữ RGB lossless. Rà độc lập `PASS` phạm vi engineering preview; hash và audio metrics nằm trong gói review.
- **Unchecked criteria:** `AC 1/2` còn nghiệm thu sản xuất của Owner; `AC 4` có đủ sáu artifact nhưng chưa có chấp thuận timeline/audio trên video mới. Tập Pilot đầy đủ và đồng bộ chữ nhúng booklet/master thuộc `EPIC-042F`, chưa thực thi ở phiên E.
- **Blocker:** Không chờ duyệt lại art direction: Owner đã cho phép tiếp tục Pilot. Kỹ thuật còn mở: giấy có thể tràn chiều dọc với text rất dài, cần kiểm Question/Hold; acting và đồng bộ toàn tập chưa hoàn tất. Nghe/điện thoại/Studio là Human Gate cho bản hoàn chỉnh.
- **Next action:** Hoàn tất xử lý text dài và kiểm Question/Hold; sau đó hoàn thiện DoR F, đồng bộ master `04/05/06/episode-learning/timeline`, dựng đủ ba sản phẩm và trình Human Gate theo chỉ đạo Owner. Worktree: `C:/Users/hoang/.codex/worktrees/amn15/Youtube-Plan`, branch `codex/amn15-pilot01`; không merge `main` khi video chưa hoàn tất.
