# EPIC-032E — Khả năng tối thiểu cho scene thử được xác minh

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — thực thi contract sẽ được khóa từ thiết kế trước.
**Readiness:** Draft — PRO-012 OPT-B đã duyệt (D-182); chờ đầu vào upstream và khóa contract trước thực thi.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** Bàn giao pipeline Owner theo D-181 phải được A/D ghi bằng chứng trước E/F; D

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Một treatment có thể không thực thi hoặc không kiểm được đúng như thiết kế đã khóa. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Danh sách input cụ thể, version và symbol nguồn được bổ sung từ upstream trước khi chuyển Ready; đầu ra dự kiến ở §5 chưa được tính là đầu vào có sẵn.

### 1.4 Scope
- **In-scope:** Chỉ sửa gap được D chứng minh trong tools/vidkit hoặc kiểm khả năng có sẵn. Giữ Hybrid/VK-91, giải pháp một nguồn schema/registry. Nếu không có gap, ghi bằng chứng thay cho sửa code. Khóa đúng symbol, test và mẫu đối chiếu trong contract trước khi Ready.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 được duyệt theo D-183; chưa coi sản phẩm đã nghiệm thu; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Gap cản pilot được giải quyết hoặc capability hiện có được kiểm chứng; các ca dữ liệu sai bị từ chối đúng; test hồi quy cần thiết đạt, không ảnh hưởng output đã duyệt (EPIC-032 AC4; O2, C5).
- [ ] 2. Có bằng chứng render hoặc test phù hợp, thay đổi contract/tài liệu code đi cùng implementation; review code độc lập nếu có sửa (EPIC-032 AC4; AC3 của Clarify).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chưa khóa triển khai; OPT-A audit/design, OPT-B phương pháp + pilot, OPT-C toàn tập được so trong PRO-012 §3. Task này thuộc OPT-B đã duyệt; giải pháp cụ thể vẫn phải khóa từ upstream.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream D | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Chưa có bản ghi đủ điều kiện bàn giao pipeline từ Owner theo D-181 thì không mở E/F. Phải đọc develop-vidkit khi thực thi code; chưa có danh sách symbol và lệnh test thì không được Ready. Không đụng các thay đổi EPIC-030 đang dở.

## 5. Output
Chỉ các file code/spec/test được D chỉ định; bằng chứng ở Docs, không lưu sản phẩm production trong thư mục epic.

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
