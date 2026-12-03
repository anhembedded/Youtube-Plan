# EPIC-040E — Cài đặt `impl/fx/` Đợt 1, nối dây `intent`/`qa` (`LINT-COMIC-SPLIT-ATTENTION`)/`project` và tạo `2` Gói Nhân vật `gemma/`, `cap/` (`VK-160`, `VK-161`)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Tích hợp xuyên suốt `vidkit.comic` vào `intent`, `niche`/`assets`, `qa` và gốc ghép nối `project`, đồng thời khởi tạo `2` gói dữ liệu nhân vật đầu tiên khớp `AMN15_Character_Canon_v1.json`
**Readiness:** Draft — chờ hoàn tất [EPIC-040D](EPIC-040D_implement-actor-manpu-and-speech-bubbles.md)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🟡 — Quên đăng ký khóa mới vào danh mục khóa `VK-98` hoặc quên cập nhật `USAGE.md` sẽ làm gãy kiểm tra tích hợp
**Size:** M — Cài đặt `impl/fx/`, bộ đọc `Character Bundle`, luật `LINT-COMIC-SPLIT-ATTENTION`, nối `project`/`intent`, cập nhật `USAGE.md` và tạo `characters/gemma/`, `characters/cap/`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040D](EPIC-040D_implement-actor-manpu-and-speech-bubbles.md)

---

## 1. Context and problem

### 1.1 Context
Nhiệm vụ cuối của nhóm cài đặt Đợt 1: hoàn thiện các hiệu ứng chữ ký cần cho `Spike S-2` (`speed_lines`, `color_shift`, `pink_glitch`, `deadpan_freeze`), nối `vidkit.comic` vào tầng ý định `intent`, bộ kiểm `qa` (`LINT-COMIC-SPLIT-ATTENTION` bảo vệ *Quy tắc Tách nhịp Nghe – Nhìn*) và gốc ghép nối `project`, đồng thời tạo `2` thư mục `Character Bundle` đầu tiên cho `Gemma` và `Cap`.

### 1.2 Core problems (PRB-3, PRB-4)
Xem [EPIC-040A §1.2](EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-3`, `PRB-4`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` | Đặc tả `impl/fx/`, nối dây `intent`/`qa`/`project` và giản đồ `Character Bundle` | Authoritative | Sau `EPIC-040B` |
| [AMN15_Character_Canon_v1.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/AMN15_Character_Canon_v1.json) | Mục `gemma` và `cap` (`164 cm / 7.25H`, `182 cm / 7.75H`) | Authoritative | `v1.1` |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-160`, `VK-161` | Authoritative | Sau `EPIC-040D` |

### 1.4 Scope
- **In-scope:** Cài đặt `impl/fx/`, bộ nạp `FileCharacterBundleSource` ở `assets/`, quy tắc `LINT-COMIC-SPLIT-ATTENTION` trong `qa`, mở rộng từ khóa trong `intent` & `VK-98`, nối dây tại `project`, cập nhật `test_dependencies.py` & `test_ai_first_capabilities.py`, cập nhật `tools/vidkit/docs/USAGE.md` (giữ nguyên dung lượng `use-vidkit/SKILL.md` dưới trần `15 KB`), tạo `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/gemma/` và `cap/`, viết test tích hợp `2s` và nâng `EPIC-040F` lên `Ready`.
- **Out-of-scope:** `4` gói nhân vật còn lại (`rio, leo, archer, libby` — thuộc `EPIC-040G` sau cổng `S-2`).
- **Invariants to preserve:** Chỉ `project` làm gốc ghép nối nhập bộ cài đặt cụ thể (`D-069`); `LINT-COMIC-SPLIT-ATTENTION` kèm `pointer` và `fix` rõ ràng (`VK-42`, `D-196`); không lưu hằng số của `Gemma` hay `Cap` trong `tools/vidkit/`.

## 2. Evaluation criteria (CR-1..CR-3)
Xem [EPIC-040A §2](EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3).

## 3. Acceptance criteria
- [ ] 1. `impl/fx/`, từ khóa `intent` truyện tranh, bộ đọc `Character Bundle` và luật `LINT-COMIC-SPLIT-ATTENTION` hoạt động đầu-cuối qua `video-make` / `video-scene` trên cảnh thử `2` giây (`VK-160`, `VK-161`, `A38`, `R-44`, `D-207`).
- [ ] 2. Hai gói `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/gemma/` và `cap/` khớp chính xác thông số trong `AMN15_Character_Canon_v1.json` (`BP-20`), không cần sửa mã Python khi đổi thông số gói (`D-076`).
- [ ] 3. Nâng `VK-160`, `VK-161` lên `B` trong `SPEC.md`, cập nhật `USAGE.md`, cả `4` tầng `python tools/vidkit/run_tests.py` và `check_docs.py --diff --skip-tests` đều xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Điền cụ thể đường dẫn/khóa từ `modules/comic.md` ở cuối `EPIC-040A` trước khi chuyển sang `Ready`.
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
| 1 | `python tools/vidkit/run_tests.py` | Cả `4` tầng kiểm thử (`unit, module, integration, regression`, gồm `test_dependencies.py` và `test_ai_first_capabilities.py`) xanh | Not done | Not done |
| 2 | Kiểm tra đọc gói `gemma` và `cap` trong bài test mô-đun | Khớp `164 cm / 7.25H` và `182 cm / 7.75H` từ `AMN15_Character_Canon_v1.json` | Not done | Not done |
| 3 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi trên các tệp thay đổi | Not done | Not done |

- **Independent review:** Thực hiện ngay tại [EPIC-040F](EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`).
