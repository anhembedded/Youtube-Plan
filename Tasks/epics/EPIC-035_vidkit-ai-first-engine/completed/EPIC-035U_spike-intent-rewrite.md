# EPIC-035U — Spike: một cảnh thật viết bằng ý định dựng ra đúng cảnh cũ, ngắn hơn nhiều

**Status:** ✅ Done (2026-12-02)
**Task type:** Research
**Reasoning demand:** High — phải tự thiết kế cú pháp ý định tạm và bộ dịch đủ để bung đúng một cảnh thật.
**Readiness:** Ready — owner yêu cầu spike trước khi thiết kế (chat 2026-12-02).
**Source:** Owner, chat 2026-12-02: *"khả thi ko, tui can co task spike cho y dinh đó, có before, afert luôn"* (cần một spike chứng minh ý định khả thi, có trước và sau).
**Risk:** 🔴 — nếu ý định không diễn tả được cảnh thật, hướng của cả epic sai.
**Size:** S — một cảnh, mã tạm ngoài `tools/vidkit`.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** None (chạy trước EPIC-035A)

---

## 1. Context and problem

### 1.1 Context
EPIC-035 chọn hướng module `intent` (README §1). Chưa có bằng chứng ý định diễn tả được một cảnh thật, hay làm tệp cảnh ngắn hơn.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết ý định có đủ thông tin để dựng đúng một cảnh thật | Chưa thử | Hướng của EPIC-035 |
| PRB-2 | Chưa biết ngắn hơn bao nhiêu | Chưa đo | Mục tiêu "dòng mỗi phút" |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en/scenes.json` | cảnh `SC-3` | Authoritative | bản ở `main` 2026-12-02 |
| [README EPIC-035](../README.md) | §1 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** cú pháp ý định tạm, bộ dịch tạm ngoài `tools/vidkit`, so điểm ảnh bằng `video-frame --compare`, đếm dòng, ghi spike ở `Docs/`.
- **Out-of-scope:** mã trong `tools/vidkit`; sửa `scenes.json` thật.
- **Invariants to preserve:** không ghi vào dự án `VP-021_en` (ảnh ra thư mục tạm); không thêm gói.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng | Mức 1: 12/12 khung `diff` = 0 | PRB-1 |
| CR-2 | Ngắn | Phần riêng của cảnh giảm ít nhất một nửa | PRB-2 |

## 3. Acceptance criteria
- [x] 1. Mức 1 cho 12/12 khung `diff` = 0 (CR-1).
- [x] 2. Số dòng trước và sau; giảm ít nhất một nửa (CR-2).
- [x] 3. Ảnh trước và sau trong tệp spike.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** ba tầng dữ liệu (gói, sổ video, cảnh); bộ dịch tạm; mức 1 rồi mức 2.
- **Rationale:** thử rẻ nhất trước khi thiết kế.
- **Decision / authority reference:** yêu cầu của owner 2026-12-02.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `SC-3` | Viết ý định, gói, sổ | Ba tệp tạm |
| 2 | Bộ dịch | Bung, so cấu trúc | Lớp giống bản gốc |
| 3 | `video-frame --compare` | So điểm ảnh 12 khung | `diff` |
| 4 | Spike | Ghi kết quả và ảnh | Tệp ở `Docs/` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None.
- **Stop conditions:** mức 1 không ra `diff` = 0.

## 5. Output
| File or place | Change |
| :--- | :--- |
| [S-1](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/S1_intent-rewrite-sc3.md), [De-risk index](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/De-risk.md) | Spike, ảnh trước và sau |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `video-frame <VP-021_en> --scene SC-3 --count 12 --compare <bản bung mức 1>` | 12 khung `diff` 0 | S-1 §Kết quả, 2026-12-02: 12/12 `mean 0.0, changed 0.0` | Pass |
| 2 | Đếm dòng JSON thụt lề như tệp thật | Giảm ≥ 50% | 487 → 75 (mức 1), 66 (mức 2) | Pass |
| 3 | Mở tệp spike | Hai ảnh trước và sau | `images/S1_L1_…`, `images/S1_L2_…` | Pass |

- **Independent review:** không cần (spike, mã tạm, kết quả là số đo do lệnh `--compare` cho); EPIC-035C rà thiết kế dùng nó.

## Notes (2026-12-02)
- Mức 1: 12/12 khung giống từng điểm ảnh; phần riêng của cảnh 487 → 75 dòng (-85%). Mức 2: máy quay từ ý định, 66 dòng (-86%); `pull` ra đúng khung tay, `push` vào hộp chủ thể ra khung hơi khác (shot 3, chỉ ở nền tối dưới đồ họa).
- Chi phí một lần: gói ngách 82 dòng, sổ video 199 dòng (dùng chung 15 cảnh). Số cả tệp chưa đo.
- Thấy thêm: `video-frame --compare` không dùng chung với `--scenes`.
