# EPIC-034F — Lint bố cục bắt chữ đè hình chính, chữ ngoài vùng an toàn, tương phản thấp và phông thiếu ký tự

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — bốn luật, ngưỡng có nguồn, ít bắt nhầm, đổi hợp đồng `Layer.protected_regions`.
**Readiness:** Blocked — cần `LayerOrigin` và `Finding.pointer` của EPIC-034E (Q-045); hợp đồng đủ DoR.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — bắt nhầm nhiều khiến người dùng tắt luật.
**Size:** M — bốn luật, một khóa cảnh mới.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034E](EPIC-034E_frame-inspect-data.md); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.3

---

## 1. Context and problem

### 1.1 Context
`LINT-OVERLAP` chỉ bắt chữ đè chữ, chữ đè dải phụ đề, nhãn bản đồ và kính lúp. Khung `VP-021_en` giây 20 (2026-11-30) có nhãn bản đồ bị vòng tròn đè và một nhãn có vẻ in bằng phông khác; không luật nào bắt.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi bố cục lọt qua nếu người nhìn lướt | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.3, §3.8, §3.9, §3.10 | Authoritative | 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py`, `tools/vidkit/vidkit/qa/impl/rule_linter.py` | `TextOverlapRule`, `RuleLinter` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `lint_rules(pack, ctx)` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/scene/contracts/layer.py`, `tools/vidkit/vidkit/render/impl/timed_layer.py`, `tools/vidkit/vidkit/fx/impl/image_layer.py` | `Layer.protected_regions`, `ImageLayer.draw` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/core/contracts/camera.py`, `tools/vidkit/vidkit/core/contracts/fonts.py` | `Camera.transform_at`, `FontSource.load_role` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/scene_keys.py`, `tools/vidkit/vidkit/project/models/niche_pack.py` | `TOP_KEYS`; khối `lint` | Reference | `25e4c695` |
| `Docs/Decisions/D-076_vidkit-no-hard-assumptions.md` | §2 | Authoritative | `25e4c695` |

### 1.4 Scope
- **In-scope:** bốn luật trong `qa/impl/` (mỗi luật một tệp); `protected_regions(t, size)` ở hợp đồng `Layer`, `TimedLayer`, `ImageLayer` và lớp ảnh dùng camera; khóa `subjects` ở `scene_keys` và giản đồ (`video-describe --write-docs`); `lint.safe_area`, `lint.contrast` ở gói; `lint_rules`; USAGE §6; test; tài liệu.
- **Out-of-scope:** sửa nội dung video đang bị bắt; đặt số `safe_area` hay `contrast` cho gói ngách nào (việc của owner).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bắt đúng | Mỗi luật ca dương và ca âm; trên ba dự án thật, số phát hiện nhầm không hơn số phát hiện đúng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Bốn luật báo phát hiện có `scene`, `second`, `pointer` và `fix`; luật không khai thì không chạy (CR-1).
- [ ] 2. `video-build --lint-only` trên ba dự án thật; bảng đúng và nhầm trong Notes.
- [ ] 3. SPEC `VK-108` mốc `B`; USAGE §6 bảng mã và hướng dẫn `use-vidkit` có các mã, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.3: `LINT-SUBJECT` (bật khi có `subjects`), `LINT-SAFE-AREA` và `LINT-CONTRAST` (bật khi gói khai, không mặc định), `LINT-GLYPH` (luôn bật, `warning`, so bitmap với U+10FFFD).
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.3; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene/contracts/layer.py`, `timed_layer.py` | `protected_regions(t, size)` | Hợp đồng đổi, mọi lớp còn đạt test hợp đồng |
| 2 | `image_layer.py` và lớp ảnh dùng camera | Trả vùng `subjects` của ảnh đổi sang điểm ảnh khung | Vùng đúng vị trí trên khung |
| 3 | `qa/impl/subject_overlap_rule.py`, `safe_area_rule.py`, `contrast_rule.py`, `glyph_rule.py` | Bốn luật theo D-191 §3.3, phát hiện có `pointer` và `fix` | Mỗi luật một mã |
| 4 | `scene_keys.py`, `niche_pack.py`, `video_build_cli.py` | Khóa `subjects`; `lint.safe_area`, `lint.contrast`; đăng ký luật | `video-describe --write-docs` sinh lại giản đồ |
| 5 | Test | Mỗi luật ca dương và ca âm; luật không khai thì không chạy; `LINT-GLYPH` với chữ có dấu trên phông thiếu dấu | Ca của D-191 §3.10 |
| 6 | Dự án thật | `video-build --lint-only` trên ba dự án (một dọc, một ngang, một có `motions`), xếp từng phát hiện đúng hay nhầm | Bảng trong Notes |
| 7 | `tools/vidkit/docs/SPEC.md` hàng `VK-108`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 8 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 9 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Một luật cần ngưỡng không có nguồn mà phải bật mặc định; số phát hiện nhầm của một luật trên ba dự án lớn hơn số phát hiện đúng (dừng, báo Planner xem lại cách đo). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, có ca dương và ca âm của từng luật | Not done | Not done |
| 2 | `cd tools/vidkit && python -m vidkit video-build <dự án> --lint-only --json` trên ba dự án | Bảng đúng và nhầm trong Notes | Not done | Not done |
| 3 | `grep -n "LINT-SUBJECT\|LINT-GLYPH" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
