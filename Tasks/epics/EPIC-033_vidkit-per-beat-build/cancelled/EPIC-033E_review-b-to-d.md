# EPIC-033E — Rà độc lập `D-070` cho EPIC-033B, C, D

**Hủy (2026-11-29):** cổng [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 không đạt: tiết kiệm ước lượng khi sửa một beat là 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 % ([số đo](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md) §3). Giữ tệp làm hồ sơ; làm tiếp cần một thiết kế mới.

**Status:** ❌ Cancelled (2026-11-29; cổng D-188 §3.6 không đạt)
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Blocked — đã hủy.
**Source:** Quy tắc mã vidkit §7 và [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): một lần rà cho mỗi nhóm tối đa ba task.
**Risk:** 🟡 — người rà cùng loại model với người viết: độc lập về ngữ cảnh, không độc lập về model.
**Size:** S
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** B, C, D

---

## 1. Context and problem

### 1.1 Context
Thay đổi của B, C, D phải được một phiên khác (ngữ cảnh mới, không đọc lý luận của người viết) rà trước khi đóng epic.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết không tự kiểm được việc của mình | Hiến pháp §1, mũ QA | B, C, D |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Các task B, C, D | §3, §4, §6 | Authoritative | commit cuối của D |
| `git diff <commit trước B>..<commit cuối D> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | `2026-11-29` |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | `v1` |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | `v1` |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của B, C, D trước khi tự kiểm xong.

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
| 2 | B | Tách `VP-022_en` (bản chép ở thư mục tạm) bằng `--layout folders`; so `SceneFileSpec`; chạy `--previews` | Bằng nhau; có `preview.png` mỗi cảnh |
| 3 | C | Phá thử: cho `read` bỏ qua kiểm số khung; test phải đỏ; hoàn lại | Đỏ rồi xanh |
| 4 | D | Đổi một ảnh của `SC-2` trong bản chép (một byte): chỉ khóa `SC-2` và hai vùng chuyển cảnh kề đổi | Đúng |
| 5 | D | Đọc D-188 §3.3 và tìm thêm thứ gì làm đổi hình của beat mà khóa không có (lớp tự đọc tệp, biến môi trường, giờ máy) | Không có, hay ghi phát hiện chặn |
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
- Chưa rà lần nào. Bản trước ngày 2026-11-29 của tệp này mang một biên bản `PASS` chép nhầm từ `EPIC-028D` khi sinh tệp; biên bản đó không phải của task này và đã bị xóa.
