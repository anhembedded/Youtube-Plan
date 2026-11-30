# EPIC-034E — Đọc khung bằng dữ liệu: cảnh, beat, lớp, hộp, chữ, phụ đề ở một giây

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — gom dữ liệu từ mô hình cảnh đã dựng, kể cả hộp camera và chuyển động.
**Readiness:** Draft — chờ thiết kế (EPIC-034A, EPIC-034B).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — hộp sai với hình thật (chuyển động, lớp Remotion) làm người dùng tin nhầm.
**Size:** M — một lệnh hay cờ mới, một dạng JSON mới.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
Muốn biết ở giây t trên hình có gì, người dùng phải đọc `scenes.json` và tính tay, hoặc nhìn ảnh. Mô hình cảnh đã dựng (`built.scene.placed_layers()`) có sẵn lớp và thời gian.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người kiểm phải nhìn ảnh để biết trên khung có gì | Công cụ chỉ trả ảnh, không trả mô tả khung | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `StandardFrameCommand.run` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule._map_rects` (cách tính nét chữ) | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** lệnh hay cờ theo thiết kế; dạng JSON; test so hộp với điểm ảnh của khung vẽ thật; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** luật lint mới (EPIC-034F).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Nhanh | Dưới 5 giây trên `VP-021_en` (đo 2026-11-30: `video-frame` 2 khung 3,7 giây) | PRB-1 |
| CR-2 | Đúng với hình | Hộp khớp vùng điểm ảnh của lớp trên khung vẽ thật, sai số trong ngưỡng của thiết kế | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Ở một giây, lệnh in cảnh, beat, các lớp đang hiện kèm hộp điểm ảnh, chữ đang in và câu phụ đề đang bật, trong khung JSON (CR-1, CR-2).
- [ ] 2. Test so hộp với khung vẽ thật trên một cảnh có chuyển động camera; số đo thời gian trên `VP-021_en` ghi trong Notes.
- [ ] 3. Lệnh hay cờ mới có hàng trong `tools/vidkit/docs/USAGE.md` §2 và được nêu trong hướng dẫn `.agents/skills/use-vidkit/SKILL.md`, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** chưa khóa; EPIC-034A chọn phương án và điền mục này, §4.2 và §4.3 trước khi đặt `Ready`.
- **Rationale:** thiết kế trước, rồi mới viết mã (EPIC-034 §1).
- **Decision / authority reference:** SRC-530; `D-nnn` của EPIC-034A.

### 4.2 Execution plan
EPIC-034A điền khi khóa thiết kế.

### 4.3 Conditional handling and stop conditions
EPIC-034A điền khi khóa thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Lệnh hay cờ mới, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
