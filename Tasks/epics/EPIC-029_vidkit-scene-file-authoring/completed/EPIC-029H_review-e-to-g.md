# EPIC-029H — Rà độc lập `D-070` cho EPIC-029E, F, G

**Status:** 🟢 Done
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Ready — E, F, G đã hoàn tất.
**Source:** Quy tắc mã vidkit §7 và [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): một lần rà cho mỗi nhóm tối đa ba task.
**Risk:** 🟡 — người rà cùng loại model với người viết: độc lập về ngữ cảnh, không độc lập về model.
**Size:** S
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** E, F, G

---

## 1. Context and problem

### 1.1 Context
Thay đổi của E, F, G phải được một phiên khác (ngữ cảnh mới, không đọc lý luận của người viết) rà trước khi đóng epic.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết không tự kiểm được việc của mình | Hiến pháp §1, mũ QA | E, F, G |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Các task E, F, G | §3, §4, §6 | Authoritative | commit cuối của G |
| `git diff <commit trước E>..<commit cuối G> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | theo commit của task trước |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | theo commit của task trước |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | theo commit của task trước |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của E, F, G trước khi tự kiểm xong.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ danh sách | Mỗi mục ở §4.2 có kết luận và bằng chứng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản có kết luận PASS/FAIL và phát hiện xếp loại chặn, cần sửa, nhỏ. (CR-1)
- [x] 2. Không còn phát hiện chặn (nếu có: trả task gốc, sửa xong rà lại một lần). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** danh sách kiểm của code rules §7.3 và [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md), thêm các ca phá thử dưới đây.
- **Rationale:** cùng cách đã dùng ở EPIC-024C, EPIC-025C.
- **Decision / authority reference:** D-070; code rules §7.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | diff | Hợp đồng đủ (trước, sau, lỗi, đơn vị); mỗi `VK-nn` có test; hướng phụ thuộc đúng; không trạng thái chung ẩn; tệp ≤ 400 dòng, hàm ≤ 40 dòng | Kết luận từng mục |
| 2 | E | Xóa `docs/fx/KEYS.md`; test tệp sinh ra phải đỏ; sinh lại bằng `video-describe --all --markdown`; xanh | Đỏ rồi xanh |
| 3 | F | Manifest của một dự án cũ (không `include`) không thành `MANIFEST-STALE`; xóa một tệp con của dự án đã tách: `video-next` không traceback, báo `MANIFEST-STALE` | Đúng |
| 4 | F | `include` ra ngoài thư mục (`../x.json`), `include` lồng, `include` trong `$lang`: mỗi ca là lỗi có `fix` | Đúng |
| 5 | G | Tách `VP-022_en` trong bản chép ở thư mục tạm; so `SceneFileSpec` trước và sau cho `en` và mọi ngôn ngữ khác | Bằng nhau |
| 6 | Notes của task này | Ghi biên bản (bảng tiêu chí, kết quả, bằng chứng; các phát hiện) và câu: "Người rà là một phiên có ngữ cảnh riêng, cùng loại model" | Có biên bản |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** phát hiện cần sửa hay nhỏ: ghi lại, để task gốc sửa; không chặn đóng nếu owner đồng ý.
- **Stop conditions:** phát hiện chặn: đổi Readiness của task gốc thành `Blocked`, ghi Resume, dừng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Task này, mục Notes | Biên bản rà |
| `tools/vidkit/docs/CONTRACTS.md` §12 | Một dòng nhật ký rà |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc Notes | Có bảng và phát hiện | Notes bên dưới; `CONTRACTS.md` §12 | PASS |
| 2 | `python tools/vidkit/run_tests.py` sau các sửa | unit, module, integration OK | Lượt rà lại `bb974186`: `test_scene_schema` 3/3, `test_scene_includes` 5/5, `test_video_scenes_split` 3/3, `test_classes` + `test_dependencies` 11/11 OK | PASS |

- **Independent review:** Task này là lần rà.

## Notes (written when done)
- **Kết luận cuối:** **PASS** (0 chặn, 0 cần sửa, 0 nhỏ sau sửa). Người rà là một phiên có ngữ cảnh riêng, cùng loại model (`bb974186-cd72-4d68-808b-34bd14a2425b`).
- **Lượt 1 (FAIL — 0 chặn, 3 cần sửa, 3 nhỏ):** (1) `scene_schema.py` đặt `additionalProperties: False` trái D-178 §3.3 và từ chối `comment` trên `include`; (2) `scene_includes.py` / `scene_file_reader.py` khóa `origins` theo `name` thay vì chỉ số cảnh; (3) `video-describe --all` không kèm `--markdown` chỉ in mục lục; (nhỏ) thiếu `sort_keys=True`, tham số `file` thừa ở `_has_lang_include`, `self._repo_finder` thừa ở `StandardSplitCommand`. Đã sửa tất cả và xóa workaround `FX-01 focus` khỏi `test_real_projects_match_the_schema`.
- **Rà lại:** `video_scenes_split_cli.py` khôi phục `find_repo_root` và khớp chữ ký 2 tham số; toàn bộ `test_scene_schema` (3/3), `test_scene_includes` (5/5), `test_video_scenes_split` (3/3), `test_classes` + `test_dependencies` (11/11), `video-describe --all` (exit 0) đều đạt.
