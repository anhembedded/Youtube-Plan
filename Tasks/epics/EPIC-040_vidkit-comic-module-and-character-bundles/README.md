# EPIC-040 — Mô-đun `vidkit.comic` thuần Python (chia theo cơ chế thị giác) & Gói Nhân vật độc lập (`Character Bundles`)

- **Status:** 🟡 In progress (`6/7` Done — `EPIC-040E` mở lại `2026-12-04` để nối nốt khóa JSON `vidkit.comic` vào `intent/` & `project/`)
- **Origin:** Owner, chat `2026-12-03`: *"Rủi ro 4, tạo rieng 1 module hỗ trợ cho animate 'truyện' luôn. chia nhiều sub module cho các nhân vật, bạn thấy sao? tui cho phép có module chuyên môn như thế"* ([SRC-549](../../../Docs/README.md#7-source-register)) $\rightarrow$ *"ok, tao epic đi ní"* ([SRC-550](../../../Docs/README.md#7-source-register), phê duyệt kiến trúc `PA-1` tại [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md))
- **North star:** [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) · [CVLS `v0.2`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) · [Character Consistency Bible `v1.1`](../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/Character-Consistency-Bible.md) (`AMN15_Character_Canon_v1.json`) · [SAD.md](../../../tools/vidkit/docs/SAD.md) · [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md)
- **Phases:** Charter: skipped — [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) đã chốt phạm vi và ranh giới `2` đợt · Discover: skipped — ngữ pháp thị giác đã tổng hợp ở [CVLS `v0.2`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) và số đo môi trường đã xác nhận (`Pillow 13.0.0`, `OpenCV 5.1.0`, `FFmpeg 9.0.2`) · De-risk: kiểm chứng trực tiếp qua **Đợt 1** gắn vào [Spike `S-2` (`15s` `Gemma × Cap`)](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) của [EPIC-038](../EPIC-038_derisk-english-learning-system/README.md) trước khi mở Đợt 2
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) · [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) · [D-076](../../../Docs/README.md#4-decision-log) · [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) · [D-200](../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md)
- **Dependencies:** [EPIC-036](../EPIC-036_vidkit-compositing-and-motion/README.md) (`Done`, đã có `ComposedMotion` `VK-141` & `GroupLayer` `VK-142`); phối hợp song song với [EPIC-038D](../EPIC-038_derisk-english-learning-system/completed/EPIC-038D_cvls-spike-assets-and-voice.md) để bàn giao cho [EPIC-038E](../EPIC-038_derisk-english-learning-system/completed/EPIC-038E_program-cvls-spike-and-evaluate.md)

---

## 1. Decisions already made
1. **Tách biệt Cơ chế Mã nguồn và Gói Dữ liệu Nhân vật (`PA-1` + Phương án A `Master-Frame-First`, [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)):**
   - Trong `tools/vidkit/vidkit/comic/`: chỉ viết một mô-đun thuần Python không I/O (`contracts/`, `models/`, `impl/`), bên trong `impl/` chia nhóm theo **cơ chế thị giác Master-Frame-First** (`panels`, `layers`, `speech`, `fx`), tách lớp chuyển động `2.5D` từ `MasterFrame` đồng nhất thay vì ghép `poses/` rời, hoàn toàn không chứa hằng số hay tên nhân vật riêng của kênh (`D-076`), dùng lại được cho cả `AMN-15` lẫn `AMN-13 VI` (*Hồ Sơ Bằng Tranh*).
   - Dưới hồ sơ ngách (`Docs/Niches/<niche>/Channel/characters/<id>/`): mỗi nhân vật có **1 thư mục dữ liệu & preset độc lập** (`Character Bundle`: `profile.json`, `signature_fx.json`, `voice.json`, `ref_plates/` làm ảnh tham chiếu sinh `MasterFrame`); đọc qua cổng `CharacterBundleSource` (`comic`) / `FileCharacterBundleSource` (`assets/`).
2. **Thuần Python (`Pillow` + đường tăng tốc `OpenCV` tùy chọn theo `D-116`):** Không phụ thuộc `Node.js` / `Remotion` và không thêm bất kỳ thư viện bên thứ ba mới nào vào `pyproject.toml`.
3. **Kiểm lỗi *Split-Attention* bằng máy (`D-196`, `D-207`, `CH-6`):** Bổ sung quy tắc kiểm tĩnh ở `qa` (`LINT-COMIC-SPLIT-ATTENTION`) phát hiện khi hiệu ứng chấn động hoặc chữ tượng thanh `SFX` nổ chồng lên khoảng thời gian phát câu thoại mục tiêu (`A38`, `R-44`) hoặc vi phạm nhịp lặng *deadpan*.
4. **Triển khai 2 đợt có cổng chặn:** Đợt 1 (`EPIC-040A..F`) chỉ xây tập tối thiểu phục vụ `Spike S-2` (`Gemma × Cap` `15s` trên `4` Master Frames); Đợt 2 (`EPIC-040G`: `4` gói nhân vật còn lại & preset mở rộng) giữ `Draft` cho tới khi owner xem bản dựng `S-2` và duyệt số giờ `KPI-7`.

## 2. Goals — measurable
| Metric | Today (`2026-12-03`) | When the epic is done |
| :--- | :-: | :-: |
| Mô-đun `vidkit.comic` thuần Python qua đủ `4` tầng kiểm thử (`unit, module, integration, regression`) | Chưa có (`0` lớp) | Đủ `contracts / models / impl` (`panels, layers, speech, fx`), `4/4` tầng test xanh, `0` lỗi kiến trúc `VK-43..50` |
| Tách lớp & chuyển động `2.5D` trực tiếp từ `MasterFrame` (`S-2` `beat1..beat4`) giữ liền mạch ánh sáng/nét mực | Ảnh tĩnh ghép rời lệch phối cảnh | Tách ô đa giác, bong bóng thoại bật theo nhịp, tiền cảnh `2.5D` + bù nền mờ và neo `manpu` theo tọa độ `U` hoạt động mượt |
| Kiểm tự động *Quy tắc Tách nhịp Nghe – Nhìn* (`LINT-COMIC-SPLIT-ATTENTION`) | Kiểm bằng mắt | Tự động bắt lỗi khi `sfx_burst / impact` đè lên khoảng `target_phrase` của thoại hoặc thiếu khoảng lặng *deadpan* |
| Chi phí vẽ khung `1080p` của cảnh truyện tranh `4` nhịp trên CPU/OpenCV cục bộ | `222 ms/khung` nếu qua Remotion (`D-175`) | Ví dụ `< 50 ms/khung` trung bình trên Python cục bộ (đo thật ở `EPIC-040F`) |
| Số Gói Nhân vật (`Character Bundles`) chuẩn hóa theo `AMN15_Character_Canon_v1.json` | `0/6` | Đợt 1: `2/6` (`gemma/`, `cap/`) phục vụ `S-2`; Đợt 2 (sau khi duyệt `S-2`): `6/6` |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-040A](completed/EPIC-040A_design-comic-module-and-character-bundles.md) | Thiết kế chi tiết mô-đun `vidkit.comic` (`modules/comic.md`, `VK-156..161`), giản đồ `Character Bundle`, danh sách `DATA_ALLOWLIST` & điền đủ DoR cho `C..E` (`Design` · Reasoning: `High`) | `D-207` | 🔴 | 🟢 Done (`2026-12-03`) |
| [EPIC-040B](completed/EPIC-040B_review-comic-module-design.md) | Rà soát độc lập thiết kế `modules/comic.md`, `VK-156..161`, cạnh `SAD §4`, `DATA_ALLOWLIST` và hợp đồng `C..E` theo `D-070` (`Review` · Reasoning: `Medium`) | `EPIC-040A` | 🔴 | 🟢 Done (`2026-12-03`) |
| [EPIC-040C](completed/EPIC-040C_implement-panels-and-ground-line-scaler.md) | Cài đặt `impl/panels/` (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`) & `impl/layers/` tách lớp `MasterFrame` + bù nền `2.5D` (`VK-156`, `VK-157`) (`Execution` · Reasoning: `High`) | `EPIC-040A`, `EPIC-040B` & owner duyệt `DATA_ALLOWLIST` | 🔴 | 🟢 Done (`2026-12-03`) |
| [EPIC-040D](completed/EPIC-040D_implement-actor-manpu-and-speech-bubbles.md) | Cài đặt `impl/speech/` (bong bóng pop-in từ `MasterFrame`/vector + `ComicSfxText`) & `impl/fx/` cơ bản + `Manpu` theo đầu `U` (`VK-158`, `VK-159`) (`Execution` · Reasoning: `High`) | `EPIC-040C` | 🔴 | 🟢 Done (`2026-12-03`) |
| [EPIC-040E](incomplete/EPIC-040E_implement-signature-fx-lint-and-gemma-cap-bundles.md) | Cài đặt hiệu ứng chữ ký mở rộng, `FileCharacterBundleSource` ở `assets/`, nối `intent`/`qa` (`LINT-COMIC-SPLIT-ATTENTION`)/`project`/`USAGE.md`, và tạo `2` gói `gemma/`, `cap/` (`VK-160`, `VK-161`) (`Execution` · Reasoning: `High`) | `EPIC-040D` | 🟡 | 🟡 In progress *(reopened `2026-12-04`: thiếu nối khóa JSON `intent/` & `project/`)* |
| [EPIC-040F](completed/EPIC-040F_independent-review-wave1-and-handoff-s2.md) | Rà soát độc lập mã nguồn nhóm `3` task `C..E` (`D-070`), đo tốc độ ms/khung (`45.57 ms/khung` ở `1080p`) và mở khóa `EPIC-038E` dựng `Spike S-2` (`Review` · Reasoning: `High`) | `EPIC-040C..E` | 🟡 | 🟢 Done (`2026-12-03`) |
| [EPIC-040G](completed/EPIC-040G_wave2-remaining-character-bundles-and-extended-cvls.md) | **Đợt 2 (sau cổng `S-2`):** hoàn thiện `4` gói nhân vật còn lại (`rio, leo, archer, libby`) và bộ hiệu ứng chữ ký mở rộng (`Execution` · Reasoning: `Medium`) | `EPIC-040F`, `EPIC-038E` & owner duyệt `S-2` | 🟡 | 🟢 Done (`2026-12-03`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Thiết kế & Rà độc lập (`A`, `B`) | Có `tools/vidkit/docs/modules/comic.md`, cập nhật `SAD.md`/`SPEC.md` (`VK-156..161`), giản đồ `Character Bundle` rõ ràng, qua rà độc lập `0` lỗi chặn và `C..E` đạt đủ DoR | Tài liệu thiết kế, biên bản rà của `EPIC-040B`, `run_tests.py` xanh |
| 2. Đợt 1 — Lát cắt tối thiểu cho `Spike S-2` (`C`, `D`, `E`, `F`) | Mô-đun `vidkit.comic` chạy hoàn chỉnh các cơ chế của `S-2`, có `characters/gemma/` & `cap/`, qua `4` tầng test + rà độc lập `D-070`, bàn giao cho `EPIC-038E` xuất video `15–20s` | Kết quả `python tools/vidkit/run_tests.py`, số đo ms/khung và biên bản rà ở `EPIC-040F` |
| 3. Đợt 2 — Mở rộng đủ `6` nhân vật (`G` — có điều kiện) | Chỉ chạy sau khi owner nghiệm thu `Spike S-2`; đủ `6/6` `Character Bundles` khớp `AMN15_Character_Canon_v1.json` và các preset mở rộng có test | Phê duyệt `S-2` của owner + `6` thư mục `characters/<id>/` qua kiểm tra giản đồ |

## 5. Out of scope
- Skeletal animation, bone rigging, biến dạng lưới khớp toàn thân (bị cấm theo [Creative Vision §7](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md) và [CVLS §1](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md)).
- Đưa hằng số riêng của kênh `AMN-15` vào trong mã Python của `tools/vidkit/` (`D-076`) hoặc thêm thư viện bên thứ ba mới vào `pyproject.toml` khi chưa có quyết định riêng.
- Mở sản xuất hàng loạt `AMN-15` trước khi hoàn tất nghiệm thu ở [EPIC-038](../EPIC-038_derisk-english-learning-system/README.md).

## Notes (newest first)
- **2026-12-03** — Hoàn tất `EPIC-040A` (thiết kế `modules/comic.md` `v0.1` theo Phương án A *Master-Frame-First & Layer Decomposition*, đăng ký `VK-156..161`, điền DoR `C..E`, chuyển `EPIC-040B` sang `Ready`); đồng thời hoàn tất nâng cấp `S-2` (`4` Master Frames `1080p` + `2` track thoại `CH-6`).
- **2026-12-03** — Khởi tạo `EPIC-040` theo phê duyệt *"ok, tao epic đi ní"* của owner ([D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), [SRC-550](../../../Docs/README.md#7-source-register)); mở sẵn `EPIC-040A` ở trạng thái `Ready`.
