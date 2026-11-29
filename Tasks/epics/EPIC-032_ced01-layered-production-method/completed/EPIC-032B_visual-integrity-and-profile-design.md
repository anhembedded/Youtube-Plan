# EPIC-032B — Thiết kế phân loại minh họa và ràng buộc profile nhất quán

**Status:** ✅ Done (2026-11-29)
**Task type:** Design
**Reasoning demand:** High — cần tổng hợp các ràng buộc, craft và bằng chứng chưa khóa.
**Readiness:** Ready — thiết kế/audit đã kiểm và review độc lập; không đồng nghĩa quyền áp dụng T8 hoặc production readiness.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** A

## At a glance

Thiết kế cụ thể đã hoàn tất và review độc lập; T8/profile/fps chưa áp dụng, chờ Q-040 theo PRO-012 §5.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phân loại hình ảnh và điều kiện nghiệm thu có thể mâu thuẫn với tranh minh họa được tạo mới. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Input đã dùng: audit A §2/3/5/6 (SRC-524); workflow02 RULE-02-VISUAL-CLASSES; workflow06 RULE-06-VISUAL-INTEGRITY; workflow04 procedure3.8/template04 Visual Anchor; template07 dòng59/94; workflow08 QG8-CRIT-1/template08 dòng25/69; niche RED-03/04; storyboard_html.py regex T[1-7]. Baseline/version được ghi trong SRC-524.

### 1.4 Scope
- **In-scope:** Thiết kế T8 và disclosure; giữ cấm T7, không bịa sự kiện/tâm lý; ánh xạ Layer 0/2/3/6–8, dossier/template/validator. Kế thừa CED-MOTION-001, L0–L4 và phạm vi D-181; giải quyết đề xuất M0–M4 bằng mapping hoặc không thêm bộ tên mới. Trình thay đổi quy định và xung đột 24/30 fps bằng phương án cụ thể.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; chưa coi T8 được duyệt; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Có đặc tả phân loại, disclosure, case hợp lệ/không hợp lệ và danh sách nơi cần đồng bộ; chưa enforce khi Owner chưa duyệt (EPIC-032 AC2; C5, R-33).
- [x] 2. Có profile binding tách format; xử lý kế thừa D-175/D-181, L0–L4 và fps mà không sửa lịch sử quyết định hay áp CED-01 cho EN (EPIC-032 AC2, EPIC-032 AC4; C5).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thiết kế T8/profile/fps ở output; OPT-A duyệt gói cụ thể hoặc OPT-B giữ quy định cũ trong §8 của bản thiết kế. Chưa enforce lựa chọn chờ Owner.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream A | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Dừng khi thay đổi acceptance hoặc red line chưa có quyết định Owner. Không tự ban hành T8 trong lúc thiết kế.

## 5. Output
[Thiết kế T8/profile/fps](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md); nguồn chính thức chỉ cập nhật sau Q-040 được quyết định.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và upstream bằng nguồn/artifact được khóa trước Ready | Đủ bằng chứng, không suy diễn | [Output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md), SRC-524, 2026-11-29 | Pass |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | [Output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md), SRC-524, 2026-11-29 | Pass |

- **Independent review:** Completed — [review record](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Audit-and-Design-Review.md), 2026-11-29 trong ngữ cảnh riêng; audit đã bổ sung các template/Layer-4 bị thiếu theo finding P2; corrected A và thiết kế B đều Pass, không còn finding. Kết quả chỉ về audit/design.

## Notes

- 2026-11-29: Đạt hai tiêu chí theo [output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md); kiểm riêng docs/link/ID và review độc lập. Không generation/render mới, không sửa code/quy định đang áp dụng.
- Owner chọn Q-040 trước khi áp dụng T8/scoped fps; chưa phải style Locked hoặc pilot đã đạt.
