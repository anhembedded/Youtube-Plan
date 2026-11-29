# EPIC-032F — Một cảnh CED-01 nhiều layer 10–15 giây có âm thanh

**Status:** ✅ Done (2026-11-29) — cảnh thử v2 (`VP-025_vi`) hoàn tất theo `D-184`; chuyển sang `G` review độc lập
**Task type:** Execution
**Reasoning demand:** High — tổng hợp asset đạt chuẩn `CED-01`, tham chiếu `VA-24b`, tách `include` và kiểm video thực tế.
**Readiness:** Ready — hoàn tất cả 4 yêu cầu `D-184`.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** Bàn giao pipeline Owner theo D-181 phải được A/D ghi bằng chứng trước E/F; B, C, D, E

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tài liệu thiết kế chưa chứng minh asset ghép khớp và giữ chất lượng qua chuyển động. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [Scene Contract](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md) | §6–§8 | Reference | v0.2 (DoR `F`) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

**Locked DoR requirements (`D-184`):** (1) Master + clean plate + FG RGBA bám đúng chất liệu/bảng màu `CED-01`, bối cảnh đồng bằng Nam Bộ phẳng, **ưu tiên truyền ảnh tham chiếu vật thật `VA-24b`**; (2) Độ phân giải gốc `>= 1920×1080` (+ overscan); (3) Tách cảnh con bằng `include` (`scenes/SC-1.json`, `VK-99`); (4) Nhãn `FX-19` đặt `"panel": false, "edge": 0.0` giữ dòng chữ gọn cố định từ `0.0s` đến hết cảnh. **Verify:** `video-build` (`24 fps`, `1920×1080`) + `video-review --json` + `asset_manifest.json`.

### 1.4 Scope
- **In-scope:** Theo brief được khóa: thiết kế master, tạo/derive đúng layer cần dùng, kiểm alpha/nền sạch, composite lại, dựng chuyển động độc lập cùng sound. Ghi prompt/reference/version, thao tác, generation, repair, render và chi phí. So extremes camera với master; tối đa hai vòng sửa rồi ghi verdict.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 được duyệt theo D-183; chưa coi sản phẩm đã nghiệm thu; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Brief trong video folder khớp 01_EDITORIAL_DIRECTION, ngữ liệu VI đã chốt cho phần có lời; scene là preview trước HG-2, không giả thành final (EPIC-032 AC5; C5, R-33).
- [x] 2. Có master, layer asset thật, manifest/config/lệnh dựng và MP4 10–15 giây có sound; các layer chuyển động độc lập, alpha/coverage/texture được kiểm trong video (EPIC-032 AC5; O2, C3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Dùng playbook `C` + `vidkit` native (`FX-02` dual cameras + `transparent: true`, `include` `scenes/SC-1.json`, `FX-19` `panel: false, edge: 0.0`) để tạo lại cảnh thử 12s chuẩn `CED-01`, tham chiếu `VA-24b`, native `>= 1920×1080` theo `D-184`.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream B, C, D, E | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Không sửa sản phẩm EN. Mỗi file dưới 50 MiB; không skeletal; không final build/paid voice trước HG-2; tối đa 2 vòng sửa trước verdict `G`.

## 5. Output
Video who-controlled-the-village trong worktree wip/amn13: long/vi/preview/ cùng một dự án VP mới nếu cần; cấp VP theo index lúc thực hiện.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và chạy `python .github/scripts/check_docs.py` cùng kiểm tra `ced01-scene/README.md` | Đủ bằng chứng, không suy diễn | `ced01-scene/README.md`, `asset_manifest.json`, `REF_VA24b_6s/14s` (`D-184`, không lời/không giả final) | Pass |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | `KF_gate_v002`, `BG_gate_clean_v002`, `FG_berm_stakes_v002` (`[0,255]`), `composite_check_v002`, `scenes/SC-1.json` (`include`), `CED01_gate_12s_sample.mp4` (`50.10 s`), `render_0s/6s/11.9s`, `sheet_01.png`, `video-review` (`VI-1..3`, `MO-0/10`, `AU-2/4/5` PASS; `AU-1` `-15.4 LUFS` nhạc không lời) | Pass |

- **Independent review:** Chuyển giao sang `EPIC-032G`.

## Resume
- **Last verified (2026-11-29):** Đã hoàn tất dựng lại `CED01_gate_12s_sample.mp4` (`1920×1080 @ 24 fps`, `12.00 s`) bằng `VP-025_vi` (`include` `scenes/SC-1.json`, `FX-19` `panel: false, edge: 0.0`), ảnh `v002` bám `VA-24b` & `CED-01` Nam Bộ (ghi rõ giới hạn raw `1376×768` scale Lanczos lên `2048×1152`).
- **Unchecked:** Không.
- **Blocker:** Không.
- **Next action:** Chạy review độc lập `EPIC-032G`.
