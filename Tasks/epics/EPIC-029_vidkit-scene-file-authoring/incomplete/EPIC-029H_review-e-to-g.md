# EPIC-029H — Rà độc lập `D-070` cho EPIC-029E, F, G

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Blocked — chờ [EPIC-029E](EPIC-029E_schema-and-describe.md), [EPIC-029F](EPIC-029F_scene-include-files.md), [EPIC-029G](EPIC-029G_scenes-split-command.md).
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
| `git diff <commit trước E>..<commit cuối G> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của E, F, G trước khi tự kiểm xong.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ danh sách | Mỗi mục ở §4.2 có kết luận và bằng chứng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Biên bản có kết luận PASS/FAIL và phát hiện xếp loại chặn, cần sửa, nhỏ. (CR-1)
- [ ] 2. Không còn phát hiện chặn (nếu có: trả task gốc, sửa xong rà lại một lần). (CR-1)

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
| 1 | Đọc Notes | Có bảng và phát hiện | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py` sau các sửa | unit, module, integration OK | Not done | Not done |

- **Independent review:** Task này là lần rà.

## Notes (written when done)
