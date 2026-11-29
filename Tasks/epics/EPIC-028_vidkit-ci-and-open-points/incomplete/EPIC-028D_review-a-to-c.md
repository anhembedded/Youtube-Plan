# EPIC-028D — Rà độc lập `D-070` cho EPIC-028A, B, C

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Blocked — chờ [EPIC-028A](EPIC-028A_ci-green-links-and-optional-numpy.md), [B](EPIC-028B_grey-cutout-keeps-colour-profile.md), [C](EPIC-028C_contract-tests-motion-cache-and-matting.md).
**Source:** Quy tắc mã vidkit §7 và [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): một lần rà cho mỗi nhóm tối đa ba task.
**Risk:** 🟡 — người rà cùng loại model với người viết: độc lập về ngữ cảnh, không độc lập về model.
**Size:** S
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** A, B, C

---

## 1. Context and problem

### 1.1 Context
Thay đổi của A, B, C phải được một phiên khác (ngữ cảnh mới, không đọc lý luận của người viết) rà trước khi đóng epic.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết không tự kiểm được việc của mình | Hiến pháp §1, mũ QA | A, B, C |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Ba task A, B, C | §3, §4, §6 | Authoritative | commit cuối của C |
| `git diff <commit trước A>..<commit cuối C> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của A, B, C trước khi tự kiểm xong.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ danh sách | Mỗi mục ở §4.2 có kết luận và bằng chứng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Biên bản có kết luận PASS/FAIL và phát hiện xếp loại chặn, cần sửa, nhỏ. (CR-1)
- [ ] 2. Không còn phát hiện chặn (nếu có: trả task gốc, sửa xong rà lại một lần). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** danh sách kiểm của code rules §7.3, thêm các ca phá thử dưới đây.
- **Rationale:** cùng cách đã dùng ở EPIC-024C, EPIC-025C.
- **Decision / authority reference:** D-070; code rules §7.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | diff | Hợp đồng đủ (trước, sau, lỗi, đơn vị); mỗi `VK-nn` có test; hướng phụ thuộc đúng; không trạng thái chung ẩn; tệp ≤ 400 dòng, hàm ≤ 40 dòng | Kết luận từng mục |
| 2 | A | Chạy `python .github/scripts/check_docs.py`; chạy bốn tầng trong venv chỉ có Pillow; thêm tạm `import numpy` ở đầu một tệp bất kỳ trong `vidkit/` và xem test kiến trúc đỏ, rồi hoàn lại | Liên kết 0; test kiến trúc bắt được |
| 3 | A | So khung `EditorialTitle` có `numpy` trước và sau thay đổi: dựng `fx-demos` hay một test golden có tiêu đề này ở commit trước A và sau A, so byte | Giống hệt |
| 4 | B | Tách nền một ảnh xám thật có hồ sơ màu (tạo bằng Pillow); xem mode, hồ sơ, pixel đục | Đúng như task B |
| 5 | C | Phá thử: sửa tạm `ContentAddressedMotionCache.prune` để xóa cả thư mục được ghim; test hợp đồng phải đỏ; hoàn lại | Đỏ rồi xanh |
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
