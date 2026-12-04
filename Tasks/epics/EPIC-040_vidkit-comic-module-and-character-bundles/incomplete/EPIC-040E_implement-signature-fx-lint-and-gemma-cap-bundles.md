# EPIC-040E — Nối `FileCharacterBundleSource` (`assets/`), `intent`/`qa` (`LINT-COMIC-SPLIT-ATTENTION`)/`project` và tạo `2` Gói Nhân vật `gemma/`, `cap/` (`VK-160`, `VK-161`)

**Status:** 🟡 In progress *(mở lại `2026-12-04`: chưa nối khóa JSON `vidkit.comic` vào `intent/`, `standard_layer_registry`, `project/impl/layer_factories.py`, `docs/fx/KEYS.md` và `docs/schema/*.json`)*
**Task type:** Execution
**Reasoning demand:** High — Tích hợp xuyên suốt `vidkit.comic` vào `intent`, `assets`, `qa` và gốc ghép nối `project`, đồng thời khởi tạo `2` gói dữ liệu nhân vật đầu tiên khớp `AMN15_Character_Canon_v1.json`
**Readiness:** Ready — Đã hoàn tất [EPIC-040D](../completed/EPIC-040D_implement-actor-manpu-and-speech-bubbles.md) (`VK-158`, `VK-159` mức `B`)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register), [SRC-551](../../../../Docs/README.md#7-source-register))
**Risk:** 🟡 — Quên đăng ký khóa mới vào danh mục khóa `VK-98`/`docs/fx/KEYS.md`/`docs/schema/*.json` hoặc quên cập nhật `USAGE.md` sẽ làm gãy kiểm tra tích hợp
**Size:** M — Cài đặt `FileCharacterBundleSource`, luật `LINT-COMIC-SPLIT-ATTENTION`, nối `project`/`intent`, cập nhật `USAGE.md` và tạo `characters/gemma/`, `characters/cap/`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040D](../completed/EPIC-040D_implement-actor-manpu-and-speech-bubbles.md)

---

## 1. Context and problem

### 1.1 Context
Nhiệm vụ cuối của nhóm cài đặt Đợt 1: nối `vidkit.comic` (các lớp `panels/`, `layers/`, `speech/`, `fx/` đã cài ở `040C..D`) vào bộ đọc đĩa `FileCharacterBundleSource` (`assets/`), tầng ý định `intent`, bộ kiểm `qa` (`LINT-COMIC-SPLIT-ATTENTION` bảo vệ *Quy tắc Tách nhịp Nghe – Nhìn* & khoảng lặng `CH-6`) và gốc ghép nối `project`, đồng thời tạo `2` thư mục `Character Bundle` đầu tiên cho `Gemma` và `Cap` (với preset ánh xạ tới `ColorShiftLayer`, `DeadpanHoldLayer`, `SpeedLinesLayer`).

### 1.2 Core problems (PRB-3, PRB-4)
Xem [EPIC-040A §1.2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-3`, `PRB-4`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §2.2 (`CharacterBundleSource`), §4.3 (`SplitAttentionRule`), §5 (giản đồ `Character Bundle`) & §7 (`test_ai_first_capabilities.py`) | Authoritative | Sau `EPIC-040D` |
| [AMN15_Character_Canon_v1.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/AMN15_Character_Canon_v1.json) | Mục `gemma` và `cap` (`164 cm / 7.25H`, `182 cm / 7.75H`) | Authoritative | `v1.1` |
| [Voice-Acting-and-Sound-Direction.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Voice-Acting-and-Sound-Direction.md) | `CH-6` quy tắc khoảng lặng *deadpan* | Authoritative | `2026-12-03` |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-160`, `VK-161` | Authoritative | Sau `EPIC-040D` |

### 1.4 Scope
- **In-scope:** Cài đặt bộ nạp `FileCharacterBundleSource` ở `assets/`, quy tắc `LINT-COMIC-SPLIT-ATTENTION` trong `qa`, mở rộng từ khóa trong `intent` & `VK-98` (đồng bộ `standard_layer_registry`, `docs/fx/KEYS.md` và `docs/schema/*.json` cho `test_ai_first_capabilities.py`), nối dây tại `project`, cập nhật `test_dependencies.py` & `test_ai_first_capabilities.py`, cập nhật `tools/vidkit/docs/USAGE.md` (giữ nguyên dung lượng `use-vidkit/SKILL.md` dưới trần `15 KB`), tạo `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/gemma/` và `cap/` (`profile.json`, `voice.json`, `signature_fx.json`, `ref_plates/`), viết test tích hợp `2s` và nâng `EPIC-040F` lên `Ready`.
- **Out-of-scope:** `4` gói nhân vật còn lại (`rio, leo, archer, libby` — thuộc `EPIC-040G` sau cổng `S-2`).
- **Invariants to preserve:** Chỉ `project` làm gốc ghép nối nhập bộ cài đặt cụ thể (`D-069`); `LINT-COMIC-SPLIT-ATTENTION` kèm `pointer` và `fix` rõ ràng (`VK-42`, `D-196`); không lưu hằng số của `Gemma` hay `Cap` trong `tools/vidkit/`.

## 2. Evaluation criteria (CR-1..CR-3)
Xem [EPIC-040A §2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3).

## 3. Acceptance criteria
- [x] 1. `FileCharacterBundleSource`, `CharacterBundleSource` và `SplitAttentionRule` (`LINT-COMIC-SPLIT-ATTENTION`) hoạt động đầu-cuối trên cảnh thử `2` giây (`VK-160`, `VK-161`, `A38`, `R-44`, `D-207`).
- [x] 2. Hai gói `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/gemma/` và `cap/` khớp chính xác thông số trong `AMN15_Character_Canon_v1.json` (`BP-20`), không cần sửa mã Python khi đổi thông số gói (`D-076`).
- [x] 3. Nâng `VK-160`, `VK-161` lên `B` trong `SPEC.md`, cập nhật `USAGE.md`, các bài test `comic`, tích hợp và kiến trúc (`test_classes`, `test_dependencies`, `test_traceability`, `test_ai_first_capabilities`) đều xanh.
- [ ] 4. Nối đầy đủ khóa JSON của `vidkit.comic` vào `intent/`, `standard_layer_registry`, `project/impl/layer_factories.py`, `docs/fx/KEYS.md` và `docs/schema/*.json` (kèm `Docs/Niches/AMN-15_English-Learning-System/pack.json`) để `./vidkit video-new` / `video-make` dựng được cảnh comic qua `scenes.json`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Cài đặt `FileCharacterBundleSource` ở `assets/impl/file_character_bundle_source.py`, mở rộng `intent` + `project/models/scene_keys.py` (`KeySpec.unit`), cài `SplitAttentionRule` ở `qa/impl/split_attention_rule.py`, đăng ký trong `project/impl/layer_factories.py`, cập nhật `test_dependencies.py` (`assets -> comic`, `intent -> comic`, `qa -> comic`) + `test_ai_first_capabilities.py`, cập nhật `USAGE.md`, và tạo `Channel/characters/gemma/` & `cap/` (`profile.json`, `voice.json`, `signature_fx.json`, `ref_plates/`).
- **Rationale:** Đảm bảo tính nhất quán toàn bộ chuỗi mô-đun.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/`, `tests/module/`, `tests/integration/` | Viết bài kiểm trước cho `VK-160`, `VK-161` và `LINT-COMIC-SPLIT-ATTENTION` | Bài kiểm chạy và báo đỏ đúng chỗ |
| 2 | `vidkit/comic/impl/fx/`, `assets`, `intent`, `qa`, `project`, `tests/` | Cài đặt hiệu ứng, `FileCharacterBundleSource` ở `assets`, luật lint, nối dây `project` và cập nhật `test_dependencies.py` + `test_ai_first_capabilities.py` | Cảnh thử `2s` dựng thành công, kiểm kiến trúc xanh |
| 3 | `Channel/characters/gemma/`, `cap/`, `SPEC.md`, `USAGE.md` | Khởi tạo `2` gói nhân vật, nâng `VK-160..161` lên `B` và mở `Ready` cho `EPIC-040F` | Đủ `4` tầng test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Khi cập nhật tệp hướng dẫn trong `.agents/`, kiểm tra kích thước tệp giữ dưới trần `15 KB` (`EPIC-015D`).
- **Stop conditions:** Chưa hoàn tất `EPIC-040D` → giữ `Draft`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/impl/fx/` + nối dây `intent`, `niche`, `qa`, `project` | Hoàn tất tích hợp Đợt 1 của `vidkit.comic` |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/gemma/` & `cap/` | Hai gói dữ liệu/preset nhân vật đầu tiên |
| `tools/vidkit/docs/SPEC.md`, `USAGE.md` | Nâng `VK-160`, `VK-161` lên `B` và ghi hướng dẫn sử dụng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --module comic` & kiểm tích hợp + kiến trúc | `unit/comic`, `module/comic`, `test_vk160_comic_scene_integration`, `test_classes`, `test_dependencies`, `test_traceability`, `test_ai_first_capabilities` xanh | `2026-12-03`: `unit/comic: 11 tests, OK`, `module/comic: 3 tests, OK`, `integration + architecture: Ran 16 tests in 65.717s - OK` | Pass |
| 2 | Kiểm tra đọc gói `gemma` và `cap` trong `test_vk160_comic_scene_integration` | Khớp `164 cm / 7.25H` và `182 cm / 7.75H` từ `AMN15_Character_Canon_v1.json` | `2026-12-03`: Đọc thật `Channel/characters/gemma/` và `cap/` đạt | Pass |
| 3 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi mới trên các tệp thay đổi | `2026-12-03`: `SPEC.md` nâng `VK-160..161` lên `B`, `USAGE.md` cập nhật, `check_docs` `0` lỗi mới | Pass |
| 4 | `python tools/vidkit/run_tests.py` & `./vidkit video-check` trên `AMN-15` | `intent/`, `standard_layer_registry`, `layer_factories.py`, `KEYS.md`, `docs/schema/*.json` & `AMN-15/pack.json` dựng được cảnh comic qua `scenes.json` | Pending (`reopened 2026-12-04`) | Not done |

- **Independent review:** Thực hiện ngay tại [EPIC-040F](../completed/EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`, `Readiness: Ready`).

## Notes (written when done)
- **2026-12-03:** Đã cài đặt `CharacterBundleSource` (`comic/contracts/`), `FileCharacterBundleSource` (`assets/impl/`), `SplitAttentionRule` (`qa/impl/`, `LINT-COMIC-SPLIT-ATTENTION`), tạo `2` gói `Channel/characters/gemma/` và `cap/`, cập nhật `test_dependencies.py`, `test_ai_first_capabilities.py`, `USAGE.md`, `SPEC.md` (`VK-160..161` mức `B`).
- **2026-12-04:** Mở lại (`🟡 In progress`) vì kiểm tra mã nguồn cho thấy phần nối khóa JSON `vidkit.comic` vào `intent/`, `project/impl/layer_factories.py`, `KEYS.md` và `docs/schema/*.json` chưa được cài đặt (`0` file trong `intent/` hay `project/` import lớp `vidkit.comic`).

## Resume
- **Last verified result (`2026-12-04`):** Đã có sẵn `FileCharacterBundleSource`, `SplitAttentionRule`, `2` gói `gemma/` & `cap/`, và `vidkit.comic` chạy trực tiếp qua API Python; nhưng chưa có cầu nối JSON (`intent/`, `layer_factories.py`, `KEYS.md`, `docs/schema/`) nên `AMN-15` chưa dựng được qua `scenes.json` / `video-make`.
- **Unchecked criteria:** AC 4 — nối khóa JSON `vidkit.comic` vào `intent/`, `standard_layer_registry`, `project/impl/layer_factories.py`, `docs/fx/KEYS.md`, `docs/schema/*.json` và tạo `Docs/Niches/AMN-15_English-Learning-System/pack.json`.
- **Blocker:** Không có — sẵn sàng thực hiện qua `develop-vidkit`.
- **Next action:** Mở khóa JSON `vidkit.comic` trong `vidkit/intent/` & `project/impl/layer_factories.py`, cập nhật `KEYS.md`/`docs/schema/`, chạy `python tools/vidkit/run_tests.py`, rồi chuyển `pilot01-weekend-plans` sang `produce/VP-nnn_en/project.json` + `scenes.json`.
