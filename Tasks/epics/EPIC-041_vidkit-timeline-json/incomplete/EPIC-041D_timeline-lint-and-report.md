# EPIC-041D — Luật `TL-01..TL-14` và bảng timeline đã tính ra trong mô-đun `timeline`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — luật hình học rõ trong thiết kế, mỗi luật một test
**Readiness:** Ready — thiết kế v0.3 §4.3 khóa mọi luật và gợi ý sửa; phụ thuộc kiểu và bộ giải của EPIC-041B
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🟡 — bỏ sót luật thì lỗi của tệp lộ ra muộn, ở bước vẽ
**Size:** S — hai lớp, khoảng 14 test unit
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041B

---

## 1. Context and problem

### 1.1 Context
Owner sửa tay `timeline.json`; lỗi phải báo trước khi vẽ, kèm chỗ và cách sửa ([timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) §4.3). Bảng đã tính ra cho owner và AI thấy giây thật của mọi clip mà không dựng hình (§4.4 bước 8). Lệnh `video-timeline` nối bảng này vào `project` ở EPIC-041C.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi của tệp sửa tay (chồng thoại, khoảng đen, overlay vắt điểm cắt) không có báo lỗi | Video sai mà không ai biết đến khi xem | CR-2, CR-4 |
| PRB-2 | Không xem được giây đã tính ra của các clip tham chiếu | Phải dựng mới biết clip nằm đâu | CR-1 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/timeline.md` | §2.2 `EditChecker`, §2.3 `EditTable`, §4.1, §4.3 bảng `TL-01..TL-14`, §4.4 bước 8, §6, §7 | Authoritative | v0.3, 2026-12-04 |
| `tools/vidkit/docs/SPEC.md` | dòng VK-165, VK-169 | Authoritative | 2026-12-04 |
| `.agents/rules/vidkit-code-rules.md` | §1, §1b, §1c, §2, §3, §5, §10.4 | Authoritative | hiện hành |
| `tools/vidkit/vidkit/timeline/` | `models/`, `contracts/edit_checker.py`, `impl/graph_edit_resolver.py` (sau EPIC-041B) | Authoritative | commit đóng EPIC-041B |
| `tools/vidkit/vidkit/scene/impl/sequential_scene.py` | `_check_joins` dòng 56-63 (điều kiện của `TL-13`) | Reference | `main` 2026-12-04 |

### 1.4 Scope
- **In-scope:** `vidkit/timeline/impl/geometry_edit_checker.py` (cài `EditChecker`, luật `TL-01..TL-04`, `TL-06..TL-08`, `TL-10..TL-14`; `TL-05`, `TL-09` đã có ở bộ giải và được gom vào cùng danh sách lỗi), `vidkit/timeline/impl/edit_table.py` (`EditTable`: chữ và JSON từ `PlacedClip`, độ dài tệp nguồn, lỗi `TL-nn`); xuất trong `vidkit/timeline/__init__.py`; test `tests/unit/timeline/`; VK-165 đổi `S` → `B`; phần bảng của VK-169 có test, VK-169 giữ `S` đến khi lệnh ở EPIC-041C xong.
- **Out-of-scope:** lệnh `video-timeline` và mọi tệp dưới `vidkit/project/` (EPIC-041C); luật bật tắt theo ngách; lint của `qa`.
- **Invariants to preserve:** như EPIC-041B §1.4 (mô-đun thuần, chỉ nhập `core`, `abc.ABC` + `impl/`, ≤ 400 dòng tệp, ≤ 40 dòng hàm, docstring có ví dụ, `__all__`, không `print`); mỗi `EditIssue` có `code`, `message`, `pointer` JSON, `fix`; checker trả về danh sách, không ném lỗi; thứ tự lỗi ổn định (theo `pointer`); không luật nào đọc hằng số kênh (khoảng mức nhạc, đường cong từ `EditDefaults`).

## 2. Evaluation criteria
Dùng CR-1, CR-2, CR-4 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [ ] 1. `GeometryEditChecker` báo đủ `TL-01..TL-14` đúng bảng §4.3, mỗi lỗi có `pointer` và `fix`; mỗi luật một test unit `test_vk165_tl<nn>_*` có trường hợp đạt và trường hợp lỗi (VK-165, CR-2).
- [ ] 2. Nháp Pilot 01 (`long/en/timeline.json`) với độ dài tệp thật cho `0` lỗi; ví dụ trong `docs/schema/examples/` cho `0` lỗi (CR-4).
- [ ] 3. `EditTable` in mỗi clip với track, `start`, `end`, độ dài tệp nguồn, dạng chữ và JSON cùng nội dung; test `test_vk169_table_lists_every_clip_with_seconds`, `test_vk169_json_output_matches_text` (VK-169, CR-1).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** `timeline.md` v0.3 §4.3 (luật chặn dựng, không bật tắt theo ngách) và §4.4 bước 8 (bảng).
- **Rationale:** luật là đúng sai của tệp, không phải gu kênh; một chỗ kiểm cho mọi ngách (CR-4).
- **Decision / authority reference:** D-213; `timeline.md` v0.3 §10.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/timeline/test_edit_checker.py` | Viết 14 cặp test (đạt, lỗi) dựng `EditTimeline` nhỏ trong mã | Test đỏ |
| 2 | `vidkit/timeline/impl/geometry_edit_checker.py` | Cài từng luật, một hàm cho một luật | tiêu chí 1 |
| 3 | `tests/module/timeline/test_pilot01_draft.py` | Đọc nháp Pilot 01 và ví dụ, độ dài tệp từ bảng ghi trong test (đo ngày 2026-12-04, không gọi ffprobe) | tiêu chí 2 |
| 4 | `vidkit/timeline/impl/edit_table.py` + test | Bảng chữ và JSON | tiêu chí 3 |
| 5 | `docs/SPEC.md`, `docs/modules/timeline.md` §6–§7 | VK-165 → `B`; tên test thật | Truy vết xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nháp Pilot 01 lộ lỗi thật của tệp: sửa nháp (đó là dữ liệu, không phải luật) và ghi vào Notes. Một luật cần dữ liệu `project` (ví dụ cỡ ảnh): nhận qua tham số `check` đã khai, không nhập `project`.
- **Stop conditions:** một luật không thể viết mà không đổi kiểu của EPIC-041B hoặc giản đồ; cần nới một luật để nháp đạt: dừng, `Blocked`, trả về thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/timeline/impl/geometry_edit_checker.py`, `edit_table.py`, `__init__.py` | Mã |
| `tools/vidkit/tests/unit/timeline/`, `tests/module/timeline/` | Test |
| `tools/vidkit/docs/SPEC.md`, `docs/modules/timeline.md` | Mức `B`, tên test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python3 -m unittest discover -s tests/unit/timeline -t . -k vk165` | 28 test OK | Not done | Not done |
| 2 | `cd tools/vidkit && python3 -m unittest discover -s tests/module/timeline -t . -k pilot01` | OK, `0` lỗi | Not done | Not done |
| 3 | `cd tools/vidkit && python3 -m unittest discover -s tests/unit/timeline -t . -k vk169` | OK | Not done | Not done |

- **Independent review:** gộp vào rà mã EPIC-041F.

## Notes (written when done)
—
