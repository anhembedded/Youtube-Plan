# EPIC-034H — Âm thanh thành bảng chữ theo cảnh: độ to, khoảng lặng, tiếng động, giọng bị lấn

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — dùng lại bộ đo độ to và kế hoạch trộn đã có.
**Readiness:** Draft — chờ thiết kế (EPIC-034A, EPIC-034B).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — số đo từ kế hoạch trộn lệch với tệp trộn thật.
**Size:** M — một lệnh hay cờ mới, một bảng JSON.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
Hàng `AU-` của `video-review` đo âm thanh cả video và cần video đã dựng; `video-pacing` chỉ đo nhịp giọng. Người không nghe được cần bảng chữ theo cảnh để kiểm trước khi dựng.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không nghe được thì không kiểm được âm thanh trước khi dựng | Số đo âm thanh chỉ có sau khi dựng cả video, và không chia theo cảnh | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | `FfmpegMeter` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/meter_video_checks.py` | hàng `AU-` | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/impl/project_audio_planner.py` | kế hoạch trộn | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_pacing_cli.py` | bảng theo cảnh | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** lệnh hay cờ theo thiết kế; bảng theo cảnh; test; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** nghe thay người, nhận diện giọng (`VO-1` vẫn là việc của người, D-186).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khớp với tệp trộn thật | Độ to theo cảnh lệch với số đo trên tệp trộn thật trong ngưỡng của thiết kế, đo trên một dự án thật | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Bảng JSON theo cảnh có độ to, khoảng lặng, tiếng động kèm giây và mức giọng so với nền (CR-1).
- [ ] 2. So với số đo trên tệp trộn thật của một dự án; độ lệch ghi trong Notes.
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
