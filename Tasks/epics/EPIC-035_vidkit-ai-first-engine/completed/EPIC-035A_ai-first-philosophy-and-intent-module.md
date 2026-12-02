# EPIC-035A — Triết lý AI-first chung cho mọi module của `vidkit` và thiết kế module `intent` dịch ý định thành lớp

**Status:** ✅ Done (2026-12-02)
**Task type:** Design
**Reasoning demand:** High — đặt nguyên tắc cho mọi module và một tầng mới trong kiến trúc; phải dùng lại thứ đã có (`niche`, danh mục khóa, `--info`).
**Readiness:** Ready — phạm vi owner duyệt (SRC-533, hướng AI-first 2026-12-02); đầu vào đủ; không phụ thuộc task nào.
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🔴 — triết lý chung sai hay mơ hồ thì mọi task sau xây lệch.
**Size:** L — một bản ghi quyết định, một mục quy tắc mã, sửa SAD, thiết kế một module.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035U](../completed/EPIC-035U_spike-intent-rewrite.md) (spike, xong)

---

## 1. Context and problem

### 1.1 Context
AI viết `scenes.json`; `VP-021_en` 5.790 dòng cho 533,6 s (đo 2026-12-02). Đường dựng: `scenes.json` → `scene_file_reader.py` → `layer_factories.py` (392 dòng) → lớp cấp thấp. Module `niche` có tình huống ở mức ý định (`SingleObjectRequest`, `ComparisonRequest`, `MapJourneyRequest`, `TimelineRequest`) nhưng chỉ `standard_clip_builder` dùng.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mỗi module tự quyết cách AI dùng nó; không có luật chung | Chưa có triết lý viết thành quy tắc kiểm được | Mọi khả năng của EPIC-035 |
| PRB-2 | AI phải viết tọa độ và khóa thô | Không có tầng dịch ý định trong đường dựng thật | Goal 'dòng mỗi phút' |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `ab47963e` trở đi, bản ở `main` |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` |
| [S-1](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/S1_intent-rewrite-sc3.md) | Phát hiện, cú pháp shot, ba tầng dữ liệu | Authoritative | 2026-12-02 |
| `Docs/Decisions/D-076_vidkit-no-hard-assumptions.md`, `D-077_vidkit-niche-packs.md`, `D-178_vidkit-scene-key-catalogue-schema-and-includes.md`, `D-179_vidkit-json-output-envelope.md`, `D-191_vidkit-fast-inspection.md` | toàn bộ | Authoritative | bản ở `main` |
| `tools/vidkit/vidkit/niche/`, `tools/vidkit/vidkit/project/impl/layer_factories.py`, `scene_file_reader.py`, `standard_clip_builder.py` | toàn bộ | Reference | bản ở `main` |
| `tools/vidkit/docs/fx/KEYS.md`, `tools/vidkit/docs/USAGE.md` §4 | khóa cảnh | Reference | bản ở `main` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en/scenes.json` | mẫu cảnh thật, đếm khóa lặp | Reference | bản ở `main` |

### 1.4 Scope
- **In-scope:** bản ghi triết lý của EPIC-035A (triết lý AI-first: năm nguyên tắc, mỗi nguyên tắc có cách kiểm bằng máy; module `intent`: vị trí trong kiến trúc, mũi tên nhập, hợp đồng, cách báo lại đã dịch gì, quan hệ với `niche` và danh mục khóa); mục mới `§10 AI-first` trong `.agents/rules/vidkit-code-rules.md` (cần owner duyệt vì là quy tắc); hàng mới ở SAD §1 và §4; câu hỏi `Q-nnn` cho mọi giá trị mới cần `DATA_ALLOWLIST` hay quy tắc cần owner.
- **Out-of-scope:** viết mã; thiết kế từng khả năng (B).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Dùng lại thứ đã có | Nêu rõ `niche`, danh mục khóa, `--info`, lint được dùng lại hay thay; không có hai đường dựng | PRB-1, PRB-2 |
| CR-2 | Kiểm được | Mỗi nguyên tắc có một test kiến trúc hay một luật lint kiểm nó | PRB-1 |
| CR-3 | Đơn giản hơn cho AI | Ví dụ: một cảnh thật của `VP-021_en` viết lại bằng ý định, số dòng trước và sau | PRB-2 |

## 3. Acceptance criteria
- [x] 1. bản ghi triết lý của EPIC-035A có năm nguyên tắc, mỗi cái kèm cách kiểm bằng máy (CR-2).
- [x] 2. Thiết kế `intent` so ít nhất hai phương án (module mới hay mở rộng `niche`) và chọn một, có sơ đồ mũi tên nhập (CR-1).
- [x] 3. Một cảnh thật của `VP-021_en` viết lại bằng ý định trong bản ghi triết lý của EPIC-035A, số dòng trước và sau (CR-3).
- [x] 4. Nháp mục `§10 AI-first` của quy tắc mã và hàng SAD; câu hỏi owner ghi ở `Docs/README.md` §5.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** khảo sát mã ở §1.3, đếm khóa lặp trong `VP-021_en`, so phương án theo CR-1 đến CR-3, viết bản ghi triết lý của EPIC-035A bằng mẫu `.agents/templates/decision.md`.
- **Rationale:** thiết kế trước khi chia việc, như EPIC-034A.
- **Decision / authority reference:** SRC-533; hướng AI-first owner duyệt 2026-12-02; D-076, D-077, D-178.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Mã ở §1.3 | Khảo sát, đếm | Bảng hiện trạng trong bản ghi triết lý của EPIC-035A §1 |
| 2 | bản ghi triết lý của EPIC-035A | Năm nguyên tắc, cách kiểm, phương án `intent` | Bản ghi |
| 3 | Quy tắc mã, SAD | Nháp §10, hàng mới | Chờ owner |
| 4 | `Docs/README.md` | Q-nnn, dòng bản ghi triết lý của EPIC-035A | Sổ cập nhật |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một nguyên tắc chưa có cách kiểm bằng máy thì ghi là đích, nêu task sẽ thêm cách kiểm.
- **Stop conditions:** phương án cần gói bên thứ ba; phương án buộc `core`, `fx`, `scene` biết kênh hay AI.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc bản ghi triết lý của EPIC-035A | Năm nguyên tắc, mỗi cái có cách kiểm | [D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) §2 (2026-12-02) | Pass |
| 2 | Đọc bản ghi triết lý của EPIC-035A §phương án | Hai phương án, một được chọn, có sơ đồ | [D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) §3.1–3.2 (3 phương án, chọn B `intent`, có sơ đồ Mermaid) | Pass |
| 3 | Đếm dòng trong ví dụ | Có số trước và sau | [D-196](../../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) §3.4 (`SC-3` `VP-021_en`: 487 → 75 dòng Mức 1 / 66 dòng Mức 2) | Pass |
| 4 | `python3 .github/scripts/check_docs.py` | OK | `vidkit-code-rules.md` §10 (Draft), `SAD.md` §1 & §4, `Docs/README.md` (`D-196`, `Q-046`); `check_docs.py` PASS (2026-12-02) | Pass |

- **Independent review:** Rà ở EPIC-035C.

## Notes
- **2026-12-02:** Hoàn thành `D-196`, nháp `vidkit-code-rules.md` §10, cập nhật `SAD.md` và mở `Q-046` chờ owner duyệt quy tắc mới. Chuyển tiếp `EPIC-035B`.
