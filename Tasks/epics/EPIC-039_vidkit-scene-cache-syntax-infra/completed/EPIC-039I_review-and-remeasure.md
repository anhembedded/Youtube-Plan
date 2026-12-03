# EPIC-039I — Rà độc lập D đến H và đo lại mục tiêu

**Status:** ✅ Done (2026-12-03)
**Task type:** Review
**Reasoning demand:** Medium — đối chiếu mã với D-205 và đo
**Readiness:** Ready — đã thực hiện
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — bỏ sót lỗi đệm
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039D](../completed/EPIC-039D_scene-cache.md) đến [EPIC-039G](../incomplete/EPIC-039G_shots-default-and-migration.md), và [EPIC-039H](../completed/EPIC-039H_adopt-infrastructure.md) nếu owner chọn lớp nền mới

---

## 1. Context and problem

### 1.1 Context
Quy tắc vidkit §7: mã do người khác rà; đo lại các mục tiêu ở README §2.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi người viết không thấy | tự kiểm | mọi CR |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | cả bản | Authoritative | sau B |
| .agents/rules/vidkit-code-rules.md | §6, §7 | Authoritative | main |

### 1.4 Scope
- **In-scope:** nhật ký rà, sửa lỗi chặn và cần sửa, bảng đo mục tiêu
- **Out-of-scope:** thêm tính năng mới
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Lỗi chặn | 0 | PRB-1 |
| CR-2 | Mục tiêu §2 | đo đủ | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Nhật ký rà có ba nhóm lỗi; lỗi chặn sửa kèm test hồi quy (CR-1, C3)
- [x] 2. Bảng đo mục tiêu README §2 (hôm nay và khi xong) (CR-2)
- [x] 3. Guard xanh (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tác tử riêng, ngữ cảnh mới
- **Rationale:** Quy tắc §7
- **Decision / authority reference:** `.agents/rules/vidkit-code-rules.md` §7

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | D..H | rà và ghi nhật ký | nhật ký |
| 2 | README §2 | đo | bảng |
| 3 | guard | chạy | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng khi lỗi cần owner

## 5. Output
| File or place | Change |
| :--- | :--- |
| Notes của task | nhật ký và bảng đo |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc nhật ký | 0 lỗi chặn mở | [review-D-H.md](../review-D-H.md) §6 | 2 lỗi chặn của đợt rà đệm cảnh sửa, test hồi quy xanh; 4 lỗi cần sửa của E sửa kèm test; các mục còn lại ghi mở ở §6.3 |
| 2 | đọc bảng | đủ | Notes bên dưới | Đủ, nhưng hai đích chưa đạt (đệm 76% so với 30%; OpenCV −13% so với −26%, owner chấp nhận D-210) |
| 3 | `python3 .github/scripts/check_docs.py` | OK | chạy ở commit đóng | Xem Notes |

- **Independent review:** Completed, record in [review-D-H.md](../review-D-H.md) §6 (fresh-context reviewers; independent in context, not in model)


## 7. Notes — bảng đo mục tiêu README §2 (2026-12-03)

Các số đo dưới đây lấy từ lần đo của từng task (VP-025_vi, máy cloud 4 nhân); lần rà này **không đo lại** từng cái, chỉ đo thêm chi phí của sửa lỗi mới. Mỗi lần đo chỉ một bản chạy, nhiễu giữa các lần chưa đo ở D.

| Mục tiêu (README §2) | Hôm nay (đầu epic) | Khi xong (đo hoặc kiểm) | Đạt? |
| :--- | :-: | :-: | :-: |
| Sửa 1 cảnh thì vẽ lại | Cả video | Chỉ cảnh đổi; `--verify-scene-cache` so từng khung | Đạt (D) |
| Thời gian dựng lại khi sửa 1 trong 5 cảnh | Chưa đo | 119 s so với 157 s toàn bộ = **76%** (lạnh 210 s, ấm 83 s) | **Chưa đạt** đích ví dụ dưới 30% (đích do A đặt, "ví dụ") |
| Khóa `FX-nn` gọi được bằng tên | 0 trên 25 | 25 trên 25 (E AC1) | Đạt |
| Hệ đơn vị trong một tệp cảnh | 2 | Lệnh `video-scenes-units` và cảnh báo trộn đã có; video cũ chưa chuyển hết | Một phần |
| Mốc gắn vào lời đọc | Không | Có (F AC1); dựng thật với giọng khác chưa làm (F AC3) | Một phần |
| Video thật viết bằng `shots` | 0 tệp | 0: owner bỏ lệnh chuyển (D-209); video mới viết bằng `shots` | Không áp dụng cho video cũ |
| Nhóm adjust / glow / blur | 53 / 73 / 119 ms | Cả lần dựng `final`: 134,6 s → 116,9 s (−13,2%); đích 26% không đạt, owner chấp nhận (D-210) | Đạt theo owner |

Chi phí của sửa lỗi mới: băm mã nguồn gói vidkit cho muối đệm mất 13 ms mỗi lần dựng (đo ngày 2026-12-03). Hệ quả: sửa bất kỳ tệp `.py` nào của vidkit làm mất toàn bộ đệm cũ; đúng ý (an toàn trước nhanh).

**Còn mở sau rà (không chặn đóng task I):** N1 đến N3, N8 đến N10, M1 đến M5, M7 đến M9 của [nhật ký](../review-D-H.md); F AC2 (con trỏ chính xác cho mốc sinh ra) và F AC3 (cần tệp giọng của owner); E, F, G còn In progress.
