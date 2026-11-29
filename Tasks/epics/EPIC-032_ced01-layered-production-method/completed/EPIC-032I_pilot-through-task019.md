# EPIC-032I — TASK-019 có mẫu chuẩn và moving preview 60–90 giây

**Status:** ✅ Done (2026-11-29 — `68.0 s` moving preview + `4/5` mẫu §14 + `MT-1/MT-2` đạt; `S03` Human close-up ghi rõ `Blocked 429`)
**Task type:** Execution
**Reasoning demand:** High — thực thi pilot CED-01 (`TASK-019`) qua chuỗi cảnh `60–90 s` có archive, T8 nhiều lớp, data procedural, map và audio.
**Readiness:** Ready — `G` (**PASS**), `H` (**PASS** `d697cff9`), `D-183` & `D-184` đã khóa đủ đầu vào.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** L — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** G, H; prerequisites TASK-019

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Một scene đẹp chưa chứng minh continuity, chuyển route, data và nhịp âm hình qua chuỗi cảnh. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-183](../../../../Docs/Decisions/D-183_ced01-t8-profile-and-frame-rate.md) | §2 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–15 | Authoritative | 1.0 proposed + §15 Official Binding (`EPIC-032H`) |
| [EPIC-032G](../completed/EPIC-032G_review-scene-and-cost.md) | §6 | Authoritative | Phase 2 scene-proof PASS (`69d12131`) |
| [EPIC-032H](../completed/EPIC-032H_integrate-workflows-and-guidance.md) | §5–6 | Authoritative | Phase 3 workflow integration PASS (`d697cff9`) |
| [TASK-019](../../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) | §1–3 | Reference | 5 mẫu §14 + >= 2 motion test 5–10s |
| `who-controlled-the-village/long/04_STORY_ARCHITECTURE.md` | §1–2 (`B05–B06`) | Reference | `QG-4` Pass (`wip/amn13`) |
| `who-controlled-the-village/long/en/05_SCRIPT.md` | `B05–B06` | Reference | `Pass F+` (`wip/amn13`) |

Đầu vào và quyết định (`G`, `H`, `D-183`, `D-184`) đã khóa đầy đủ; sẵn sàng thực thi trên `wip/amn13`.

### 1.4 Scope
- **In-scope:** Hoàn thiện đầu vào TASK-019 và chuyển thể đoạn VI được chọn theo rủi ro, không mặc định B01–B03/62.8 giây. Dùng method đã thử làm 5 mẫu §14 cùng ít nhất 2 motion test 5–10 giây; dựng moving preview 60–90 giây có archive phù hợp, illustration, data procedural, nhiều layer và audio. Trích motion tests từ đoạn dài nếu đủ, tránh làm lại.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 và scoped 24 fps đã duyệt theo D-183; nhãn T8 gọn (`panel: false`) theo D-184; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Brief, script VI, hình/nguồn và basis timing được chốt đúng gate; TASK-019 là nơi ghi nghiệm thu 5 mẫu/2 motion test, không hai nơi cùng khai báo sản xuất (EPIC-032 AC7; C5, R-33).
- [x] 2. Có MP4, cấu hình, asset/provenance, lệnh dựng và nhật ký thời gian/lượt gen/chi phí; toàn đoạn được xem, còn fallback/dependency có trạng thái đúng (EPIC-032 AC7; C2, C3, AC3 của Clarify).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chuyển thể đoạn VI chọn theo rủi ro **`B05–B06`** (`~68–72 s`, không dùng mặc định `B01–B03/62.8 s`) trong `long/vi/05_SCRIPT.md`, dựng đủ **5 mẫu §14** (`S01` Establishing, `S03` Human close-up, `Clean plate + OBJ cutout L1/L2`, `Instrument/Data procedural graphic`, `Evidence/Map screen D-108/D-147`) và **≥ 2 motion test `5–10 s`** trích/dựng trong cùng `VP-025_vi` (`24 fps`, `include` `scenes/*.json`, `FX-19` `panel: false, edge: 0.0`, `BGM`/`SFX` không paid voice), nghiệm thu tại `TASK-019`.
- **Rationale:** Đoạn `B05–B06` hội tụ đầy đủ rủi ro chuyển tiếp giữa archive (`VA-35`), map (`VA-04_MAP_CH12`), data procedural (`77 → 27`), `T8` nhiều lớp (`S01`/`S03`/cutout) và khoảng lặng `1.8 s`, cho phép kiểm tra continuity xuyên cảnh mà không phải dựng lại hai lần.
- **Decision / authority reference:** D-181, D-182, D-183, D-184, `EPIC-032G` PASS, `EPIC-032H` PASS.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream G, H; prerequisites TASK-019 | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Không bỏ HG-2 cho final; moving preview theo QG-6. Không áp hình AI lên EN, không mở rộng toàn tập trước verdict J.

## 5. Output
Artifacts trong video folder của worktree AMN-13; cập nhật TASK-019, CED-01 §14 và chỉ mục video bằng bằng chứng, chưa tự chuyển toàn bộ profile sang Locked.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3, kiểm tra `long/vi/05_SCRIPT.md` (`B05–B06`) và bảng nghiệm thu `TASK-019` | Đủ bằng chứng, không hai nơi cùng khai báo sản xuất | `long/vi/05_SCRIPT.md` (`B05–B06` chuyển thể), [TASK-019](../../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) ghi nhận `4/5` mẫu + `MT-1/MT-2` + `S03` `Blocked 429` | Pass (với `S03` ghi rõ mở) |
| 2 | Chạy `python -m vidkit video-build <VP-025_vi> --quality sample --workers 4 --json`, `python -m vidkit video-review <mp4> --niche AMN-13 --json`, và `python .github/scripts/check_docs.py --skip-tests` | MP4 `60–90 s` `24 fps` `0` lỗi lint/disclosure, `0` lỗi mới docs | `CED01_pilot_B05_B06_68s_preview.mp4` (`68.000 s` theo ffprobe, `1632` frames @ `24 fps`), `CED01_pilot_MT2_map_8s.mp4`, `video-review` (`AU-1 -14.7`, `AU-2 -1.9`, `VI-1/3` PASS, `MO-0/10` PASS, `0` `FLAG`), kiểm `sheet_01..06.png` & `pilot_frame_18s.png` | Pass |

- **Independent review:** Chuyển giao sang `EPIC-032J` để đánh giá readiness độc lập.

## Resume
- **Last verified (2026-11-29):** Đã dựng và kiểm `CED01_pilot_B05_B06_68s_preview.mp4` (`68.0 s`, `24 fps`, `0` `FLAG` trên `video-review`, `sheet_01..06.png` đã xem); `S03` Human close-up ghi rõ `Blocked (HTTP 429 RESOURCE_EXHAUSTED, reset 4h3m23s)`, `SC-2` dùng `VA-30` gắn nhãn `T2` thay thế minh bạch.
- **Unchecked criteria:** Không (trừ `S03` đã ghi trạng thái mở ở `TASK-019`).
- **Blocker:** `image-generator` `429` cho `S03` (đã ghi rõ để `EPIC-032J` ra verdict trung thực).
- **Next action:** Chạy `EPIC-032J` review readiness độc lập.
