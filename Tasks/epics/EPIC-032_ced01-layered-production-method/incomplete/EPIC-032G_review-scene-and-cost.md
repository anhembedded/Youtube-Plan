# EPIC-032G — Scene thử có review độc lập và verdict về cách làm

**Status:** 🔵 Backlog — đã review độc lập ba khung/config; còn review toàn chuyển động và âm thanh
**Task type:** Review
**Reasoning demand:** High — cần tổng hợp các ràng buộc, craft và bằng chứng chưa khóa.
**Readiness:** Draft — PRO-012 OPT-B đã duyệt (D-182); chờ đầu vào upstream và khóa contract trước thực thi.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🟡 — kết luận thiếu bằng chứng có thể làm sai phạm vi downstream.
**Size:** S — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** F

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ảnh từng lớp hoặc báo cáo tự kiểm không chứng minh hiệu quả của cảnh có chuyển động. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Danh sách input cụ thể, version và symbol nguồn được bổ sung từ upstream trước khi chuyển Ready; đầu ra dự kiến ở §5 chưa được tính là đầu vào có sẵn.

### 1.4 Scope
- **In-scope:** Reviewer đọc brief, master, composite, cấu hình và MP4 trong ngữ cảnh mới; xem toàn bộ chuyển động và audio, kiểm evidence/alpha/overscan/occlusion/texture; đối chiếu nhật ký thao tác/chi phí. Phân lỗi asset, design, execution; trả đúng nơi sửa.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 được duyệt theo D-183; chưa coi sản phẩm đã nghiệm thu; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Có verdict với bằng chứng timecode/frame và danh sách lỗi có mức độ; không tự chứng nhận review độc lập (EPIC-032 AC5, EPIC-032 AC8; C5).
- [ ] 2. Có kết luận phương pháp dùng tiếp được, cần sửa hay dừng; nếu chưa đạt thì I chưa mở và không flatten để lách (EPIC-032 AC5, EPIC-032 AC8; AC3 của Clarify, C3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chưa khóa triển khai; OPT-A audit/design, OPT-B phương pháp + pilot, OPT-C toàn tập được so trong PRO-012 §3. Task này thuộc OPT-B đã duyệt; giải pháp cụ thể vẫn phải khóa từ upstream.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream F | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Reviewer độc lập tác giả. Dừng mở rộng khi còn lỗi ảnh hưởng bằng chứng hoặc cảnh không ghép/motion đúng.

## 5. Output
Báo cáo review cạnh scene preview trong video folder; cập nhật task/tracking, không thêm human gate mới.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và upstream bằng nguồn/artifact được khóa trước Ready | Đủ bằng chứng, không suy diễn | Not done | Not done |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | Not done | Not done |

- **Independent review:** Pending fresh reviewer context; không được tác giả tự ký. Task Review phải có người kiểm độc lập tác giả sản phẩm.

## Resume
- **Last verified (2026-11-29):** Có VP-025_vi trong `wip/amn13`, commit sản phẩm `cd838257`, review record `57d39cea`. MP4 sample 12.0 giây, 1920×1080, 24 fps, 288 khung, có audio. Hai FX-02/camera riêng; foreground RGBA transparent. Build mất 57.24 giây; không sửa core hoặc tạo engine mới.
- **Evidence:** `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/preview/ced01-scene/` trên `wip/amn13`: MP4, master, clean plate, foreground, manifest, probe, frame 0/6/11.9 và README review độc lập. Cấu hình thực ở `produce/VP-025_vi/scenes.json`.
- **Unchecked criteria:** Không đổi dấu AC thành đạt chỉ từ sample. Chưa review liên tục motion/audio, chưa khóa hoàn toàn handoff/contract và master fidelity. Native 1672×941 có upscale ở output; chưa đạt final-resolution acceptance.
- **Blocker / defects:** Disclosure không hiện ở frame0, mờ ở 11.9s do fade; cần sửa/kiểm thời gian đọc rõ. Native resolution và full motion/audio review còn mở. Không gọi final QC Pass.
- **Next action:** D hoàn thiện contract từ cấu hình thực; F xử lý disclosure/native resolution và xem toàn clip; G review độc lập motion/audio rồi mới quyết định đóng các tiêu chí. Giữ sản phẩm ở wip/amn13, không merge bản dở về main.
