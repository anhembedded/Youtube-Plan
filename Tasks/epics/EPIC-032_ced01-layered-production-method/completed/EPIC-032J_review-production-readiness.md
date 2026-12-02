# EPIC-032J — Verdict readiness có bằng chứng và giới hạn rõ

**Status:** ✅ Done (2026-11-29 — `CONDITIONAL PASS`)
**Task type:** Review
**Reasoning demand:** High — tổng hợp bằng chứng `EPIC-032A..I` và phân tách mức readiness trung thực.
**Readiness:** Ready — `EPIC-032I` đã hoàn tất (`68.0 s` moving preview + `4/5` mẫu + `MT-1/MT-2`, `S03` ghi rõ `Blocked 429`).
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🟡 — kết luận thiếu bằng chứng có thể làm sai phạm vi downstream.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** I

## At a glance

Review đã hoàn tất với verdict CONDITIONAL PASS. Bản pilot cập nhật đã có S03. Xem §7 để đối chiếu bản dựng mới và các điều kiện còn mở.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Kết quả review ban đầu nằm ở §5–6. §7 ghi kết quả kiểm lại sau khi S03 được bổ sung.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Pilot đạt một phần có thể bị diễn giải thành toàn bộ hệ thống và phim dài đã được kiểm định. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-183](../../../../Docs/Decisions/D-183_ced01-t8-profile-and-frame-rate.md) | §2 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–15 | Reference | 1.0 proposed + §15 Official Binding |
| [EPIC-032I](../completed/EPIC-032I_pilot-through-task019.md) | §5–6 | Authoritative | `68.0 s` preview + `4/5` mẫu (`S03` `429`) |
| [TASK-019](../../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) | §1–3 | Reference | Pilot acceptance checklist (`wip/amn13` artifacts) |

Đầu vào từ `A..I` và `TASK-019` đã khóa đầy đủ để chạy review độc lập `EPIC-032J`.

### 1.4 Scope
- **In-scope:** Chạy review độc lập bằng 5 lens hiện hành, kiểm hồ sơ QG-6/QG-7 theo giai đoạn; đối chiếu từng AC của PRO-012 với artifacts, phương pháp và số đo. Phân biệt policy accepted, style calibration, scene validated, slice validated và full-film untested; trình Owner phần nào đủ khóa, phần nào giữ proposed và bước sau.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; chưa coi T8 được duyệt; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Có report đối chiếu EPIC-032 AC1 đến EPIC-032 AC8, lỗi còn lại và review thật; không tự chứng nhận độc lập hay đạt KPI/channel gate (EPIC-032 AC8; C5, O3).
- [x] 2. Có verdict tiếp tục/điều chỉnh/dừng và đề xuất phạm vi toàn tập sau pilot; không đánh dấu full-film readiness hay AC3 dự án hoàn thành chỉ từ 60–90 giây (EPIC-032 AC8; O2, AC3 của Clarify).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chạy review độc lập bằng 5 lens hiện hành trong ngữ cảnh mới (`research` subagent), đối chiếu `EPIC-032 AC1` đến `EPIC-032 AC8` (`PRO-012` §2) với artifacts thực tế trên `main` & `wip/amn13` (`CED01_pilot_B05_B06_68s_preview.mp4`, `sheet_01..06.png`, `pilot_frame_18s.png`, `TASK-019`), tách bạch 5 mức readiness (`policy accepted`, `style calibration`, `scene validated`, `slice validated`, `full-film untested`) và xuất verdict trung thực (bao gồm `S03` `429` và trần `1376×768`).
- **Rationale:** Đảm bảo không đánh tráo kết quả `68 s` thành full-film readiness hay `CED-01 v1.0` Locked khi `S03` chưa xong.
- **Decision / authority reference:** D-181, D-182, D-183, D-184, `EPIC-032I`.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream I | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Full-film và rollout là bước sau một dòng, chưa có task thực thi. Không tự ký HG-2/HG-3 hoặc cho phép publish.

## 5. Output

- **Verdict độc lập (`87efa4a5`):** **`CONDITIONAL PASS`** — phương pháp sản xuất và lát cắt pilot `68.0 s` (`B05–B06`, `SC-1..SC-5`, `0` `FLAG` trên `video-review`) đã được kiểm chứng; **HOLD** khóa `CED-01 v1.0` và **HOLD** sản xuất toàn tập cho đến khi hoàn tất `S03` Human close-up (sau reset `429`) và đủ điều kiện `HG-2` (gồm nguồn native `>= 1920×1080`, Việt hóa `EP03_gfx02`, chỉnh nhẹ vị trí `FX-07` ở `SC-5`).
- **Tách bạch 5 mức readiness:**
  1. *Policy accepted:* `D-181..D-184` (`T8`, `24 fps` có phạm vi).
  2. *Style calibration:* `CED-01` giữ `Proposed` (`4/5` mẫu §14 đạt; `S03` `Open / Blocked 429`).
  3. *Scene validated:* `SC-1` `12.0 s` (`69d12131` PASS).
  4. *Slice validated:* `CED01_pilot_B05_B06_68s_preview.mp4` (`68.000 s @ 24 fps`, `11.77 MiB`, `MT-1` `12 s`, `MT-2` `8.125 s`, `SC-2` dùng `VA-30` `T2` thay thế minh bạch).
  5. *Full-film untested:* Chưa paid voice, chưa dựng ~8.5 phút, chưa `HG-2`/`HG-3`.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu `EPIC-032 AC1` đến `EPIC-032 AC8` bằng phiên review độc lập `87efa4a5` kiểm `TASK-019`, `long/vi/05_SCRIPT.md`, `VP-025_vi`, `sheet_01..06.png`, `pilot_frame_18s.png`, `ffprobe` | Đủ bằng chứng, không tự chứng nhận | Reviewer `87efa4a5`: `EPIC-032 AC1–AC6` **Met**, `EPIC-032 AC7` **Partial (`4/5` + `68s`, `S03` `429`)**, `EPIC-032 AC8` **CONDITIONAL PASS** | Pass |
| 2 | Chạy `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py --skip-tests` | Không lỗi mới do task, giữ `CED-01` ở `Proposed` và không tuyên bố full-film readiness | Verdict `CONDITIONAL PASS` (giữ `CED-01` `Proposed`, tách rõ 5 mức readiness, mở riêng bước kế tiếp cho Owner) | Pass |

- **Independent review:** Completed — phiên độc lập (`87efa4a5-dec4-4d01-93ba-f614a199072f`, cùng loại model) chấm **`CONDITIONAL PASS`**; nhật ký ghi tại [TRACKING.md](../TRACKING.md).

## 7. Kiểm lại sau khi bổ sung S03 (2026-11-29)

Đối chiếu [TASK-019](../../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) và commit `86abd177` trên `wip/amn13`. Commit này tích hợp cảnh cận T8 S03 vào SC-2 của pilot `VP-025_vi`. TASK-019 ghi nhận đủ 5/5 mẫu và hai motion test. Lỗi giới hạn lượt tạo ảnh 429 thuộc review ban đầu và đã được gỡ cho S03.

Kiểm lại tệp `CED01_pilot_B05_B06_68s_preview.mp4` trong `long/vi/preview/ced01-scene/` trên worktree AMN-13 (SHA-256 `276f8e7b6e776cf9e8600efedfd2bbcd4c0bb0b2e502504b80ad336b3663d992`). ffprobe xác nhận 68.000 s, 1920×1080, 24 fps, 1.632 khung và có luồng âm thanh. Đây là thời lượng tệp, khác số 91.33 s đã ghi trong bảng cũ của EPIC-032I.

`vidkit video-review --niche AMN-13 --no-sheets` chạy thành công, 0 FLAG, -14.7 LUFS và -1.9 dBTP. VI-2 ghi REVIEW cho hai khoảng giữ hình bắt đầu ở giây 62 và 66, cần xem trong ngữ cảnh. Lần kiểm lại này dùng phép đo tự động. Review độc lập ở §6 áp dụng cho bản pilot trước khi bổ sung S03.

**Verdict hiện tại: CONDITIONAL PASS ở mức pilot.** TASK-019 chờ Owner quyết định khóa CED-01 v1.0. Ảnh gốc S03 1024×576 được upscale lên 2048×1152 nên vẫn thiếu nguồn native theo điều kiện đã ghi ở §5. Trước HG-2, còn kiểm hai khoảng giữ hình, nguồn native, Việt hóa EP03_gfx02 và chỉnh vị trí FX-07 ở SC-5 theo verdict ban đầu. Full-film readiness vẫn chưa được kiểm.
