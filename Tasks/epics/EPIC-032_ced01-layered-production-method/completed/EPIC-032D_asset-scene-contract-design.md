# EPIC-032D — Contract từ shot và layer plan đến cấu hình dựng hiện có

**Status:** ✅ Done (2026-11-29)
**Task type:** Design
**Reasoning demand:** High — cần tổng hợp các ràng buộc, craft và bằng chứng chưa khóa.
**Readiness:** Ready — Q-040 đã duyệt (D-183); thực hiện thiết kế trong phạm vi epic; PRO-012 OPT-B đã duyệt (D-182); đang rà output và đầu vào trước review độc lập.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** Bàn giao pipeline Owner theo D-181 phải được A/D ghi bằng chứng trước E/F; B, C

## At a glance

Đang hoàn thiện bản thiết kế; đầu ra ở Research, chưa qua review độc lập và chưa xác nhận khả năng sản xuất thực tế.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Phạm vi OPT-B và T8 đã được duyệt; chi tiết dựng chưa khóa không được coi là khả năng đã kiểm.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ý đồ chuyển động chưa được ánh xạ thành dữ liệu thực thi có kiểm tra được. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-183](../../../../Docs/Decisions/D-183_ced01-t8-profile-and-frame-rate.md) | §2 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Input và quyết định Owner (`D-182`, `D-183`, `D-184`) đã được khóa đủ cho `E` và `F`; đầu ra ở §5 chờ review độc lập để đóng `D`.

### 1.4 Scope
- **In-scope:** Khóa asset manifest: role, provenance, claim/illustration class, status, file, alpha, pivot/canvas, z-order, mask, occlusion, overscan theo camera path, timing/voice basis. Ánh xạ storyboard trường 5/7/8 sang scenes.json/Remotion đang có. Chọn scene thử và cách đo; xác định gap tối thiểu cùng test, negative cases và fallback. Soạn contract E/F đủ đầu vào trước khi mở.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 đã được duyệt theo D-183; chưa coi workflow/validator đã đồng bộ; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Có mapping khả thi, không dựng thêm định dạng trung gian nếu schema sẵn đáp ứng; bảng storyboard vẫn 10 trường và parser không bị phá (EPIC-032 AC4; O2, C3).
- [x] 2. Có bản ghi evidence bàn giao pipeline từ Owner theo D-181 và các chi tiết đã khóa; có spec gap hoặc kết luận không cần code; hồ sơ scene thử, phạm vi generation, nguồn asset, timing và tiêu chuẩn so master đủ cho F; thay đổi fps đã có thẩm quyền trước khi dựng (EPIC-032 AC4, EPIC-032 AC5; C2, C5).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Khóa trên `vidkit` native (`FX-02` dual cameras + `transparent: true`, `include`, `FX-19` mở rộng `panel`/`edge`) kết hợp `D-182`/`D-183`/`D-184`, không viết thêm Remotion component trừ khi gặp gap mới.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream B, C | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Không đặt tên key mới rồi coi đã được engine hỗ trợ; `E/F` phải bám đúng symbol, test và ràng buộc `D-184` đã khóa ở `CED-01_Asset-and-Scene-Contract.md` §7.

## 5. Output
Thiết kế contract trong Research, sau duyệt trỏ về CED-01 §10 và các contract của tools/vidkit; cập nhật hợp đồng E/F trong epic.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và upstream bằng nguồn/artifact được khóa trước Ready | Đủ bằng chứng, không suy diễn | [CED-01_Asset-and-Scene-Contract.md](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md) v0.2 | Pass (reviewer `e7983410` Round 3) |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) + DoR `E/F` đã kiểm trên `main`; review `e7983410` Round 3 PASS (`0` finding) | Pass |

- **Independent review:** Completed — phiên độc lập (`e7983410-78d3-4ce6-ab8f-727e2af77d59`, cùng loại model) chấm **PASS** ở Round 3 (`0` Blocking, `0` Needs-fix, `0` Minor); hồ sơ ghi tại [TRACKING.md](../TRACKING.md) và [CED-01_Asset-and-Scene-Contract.md](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md).

## Resume
- **Last verified (2026-11-29):** Review độc lập `e7983410` Round 3 xác nhận **PASS** (`0` finding) cho `EPIC-032D` và DoR `E/F`.
- **Unchecked:** Không.
- **Blocker:** Không.
- **Next action:** Đã xong; đang thực thi `E` trên `main` rồi mở `F` trên `wip/amn13`.
