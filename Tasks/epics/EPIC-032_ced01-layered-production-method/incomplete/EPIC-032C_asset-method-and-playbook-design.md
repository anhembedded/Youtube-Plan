# EPIC-032C — Phương pháp làm asset và playbook có thao tác, QA và fallback

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — cần tổng hợp các ràng buộc, craft và bằng chứng chưa khóa.
**Readiness:** Ready — Q-040 đã duyệt (D-183); thực hiện thiết kế trong phạm vi epic; PRO-012 OPT-B đã duyệt (D-182); đang rà output và đầu vào trước review độc lập.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🟡 — kết luận thiếu bằng chứng có thể làm sai phạm vi downstream.
**Size:** L — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** A, B

## At a glance

Đang hoàn thiện bản thiết kế; đầu ra ở Research, chưa qua review độc lập và chưa xác nhận khả năng sản xuất thực tế.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Phạm vi OPT-B và T8 đã được duyệt; chi tiết dựng chưa khóa không được coi là khả năng đã kiểm.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người sản xuất chưa có chuỗi thao tác giữ các thành phần thành cùng một bức tranh. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Danh sách input cụ thể, version và symbol nguồn được bổ sung từ upstream trước khi chuyển Ready; đầu ra dự kiến ở §5 chưa được tính là đầu vào có sẵn.

### 1.4 Scope
- **In-scope:** Viết phương pháp master-frame-first mặc định và nhánh reuse-first; phát triển reference vừa đủ kịch bản, shot direction, motion intent, decomposition theo nhu cầu, extract/inpaint/outpaint/regenerate, alpha, clean plate, overscan, ghép lại. Phân biệt route tạo asset với motion level. Quy định consistency, reuse global/niche/episode và recipe linh hoạt; chỉ soạn recipe cần cho pilot.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 đã được duyệt theo D-183; chưa coi workflow/validator đã đồng bộ; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Phương pháp có đầu vào/đầu ra, lựa chọn thao tác, tiêu chuẩn ghép và điều kiện sửa/đổi route ở từng bước; phân biệt chi tiết có nguồn với lựa chọn mỹ thuật (EPIC-032 AC3; O2, C5).
- [ ] 2. Có bản đồ tám trách nhiệm tài liệu trong đề xuất vào các file hiện có hoặc phần thật sự cần mới; soạn playbook đủ thực hiện F và I, chưa tuyên bố đã kiểm định (EPIC-032 AC3; AC3 của Clarify, C3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chưa khóa triển khai; OPT-A audit/design, OPT-B phương pháp + pilot, OPT-C toàn tập được so trong PRO-012 §3. Task này thuộc OPT-B đã duyệt; giải pháp cụ thể vẫn phải khóa từ upstream.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream A, B | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Không gen hàng loạt asset, không bắt buộc turnaround/pose không dùng; hướng dẫn craft tách khỏi hard rule.

## 5. Output
Bản nháp phương pháp trong Research; đích chính thức dự kiến là guide asset và playbook cạnh framework CED-01, chốt sau A, không tạo bản sao style bible.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và upstream bằng nguồn/artifact được khóa trước Ready | Đủ bằng chứng, không suy diễn | Not done | Not done |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | Not done | Not done |

- **Independent review:** Pending fresh reviewer context; không được tác giả tự ký. Task Review phải có người kiểm độc lập tác giả sản phẩm.

## Resume
- **Last verified:** Đã viết bản nháp phương pháp và contract tại `Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-Production-and-Playbook.md` và `CED-01_Asset-and-Scene-Contract.md`; chưa review độc lập.
- **Unchecked:** Cả hai tiêu chí task, đối chiếu source và review độc lập; chưa đưa thành quy định chính thức.
- **Blocker:** Không; cần rà và khóa thiết kế trước khi chuyển sang execution.
- **Next action:** Rà hai bản nháp với D-183, D-181 và khả năng vidkit thực tế; review độc lập rồi cập nhật contract E/F.
