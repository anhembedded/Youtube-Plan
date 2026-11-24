# EPIC-021F — Rà soát độc lập `D-070` cho bộ nâng cấp `vidkit` và hồi quy `VP-016_en`

**Status:** ✅ Done (2026-11-24)
**Task type:** Review
**Reasoning demand:** High — Đánh giá độc lập trong ngữ cảnh mới cả thiết kế, mã nguồn, 4 tầng test `vidkit` và kết quả thực tế trên dự án thật `VP-016_en` (tránh tự kiểm chứng chéo).
**Readiness:** Ready — Đã hoàn thành rà soát độc lập `D-070` tại [design_epic021.md](../../../../tools/vidkit/docs/reviews/design_epic021.md) (`PASS`).
**Source:** Quy chuẩn rà soát độc lập `D-070` và hậu kiểm Tập 2 (2026-11-24).
**Risk:** 🟡 — Bỏ sót lỗi rò rỉ phụ thuộc, hàm vượt ngưỡng 40 dòng hoặc suy giảm ảnh vàng ở cấu hình mặc định.
**Size:** S — Kiểm chứng đọc tách ngữ cảnh + chạy đối chiếu lệnh, lập biên bản tại `tools/vidkit/docs/reviews/`.
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-021B](../completed/EPIC-021B_vidkit-audio-only-remux-and-scene-music.md), [EPIC-021C](../completed/EPIC-021C_vidkit-alpha-overlay-and-map-hud-lint.md), [EPIC-021D](../completed/EPIC-021D_amn13-ep3-workflow-and-pack-hardening.md), [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

---

## 1. Context and problem

### 1.1 Context
Mọi thay đổi thiết kế và mã trong `tools/vidkit/` bắt buộc có một lượt đọc độc lập ở ngữ cảnh tách biệt (`D-070`), phân loại rõ lỗi thực thi (trả về người thực thi sửa) vs lỗi thiết kế/hợp đồng (trả về người lập kế hoạch).

### 1.2 Core problems (`PRB-1`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không được phép tự nghiệm thu các thay đổi cốt lõi của `vidkit` (`D-070`) | Người viết dễ bỏ qua vi phạm kiến trúc DI hoặc cạnh biên trên dự án thật | Độ tin cậy `vidkit` cho Tập 3+ |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/SPEC.md`, `CONTRACTS.md`, `modules/{project,fx,qa}.md` | Các mục sửa bởi `EPIC-021A..C` | Authoritative | Phiên bản sau `EPIC-021A` |
| `.agents/rules/vidkit-code-rules.md` | `#1`–`#9` | Authoritative | `D-069`, `D-072`, `D-076` |
| `EPIC-021B`, `EPIC-021C`, `EPIC-021D` | Mục `## 6 Verification` và `## Notes` | Reference | Hoàn tất trước khi mở F |

### 1.4 Scope
- **In-scope:** Đọc kiểm tra mã & thiết kế trong ngữ cảnh mới theo đúng danh mục kiểm `vidkit-code-rules.md` §7, chạy kiểm chứng độc lập `tools/vidkit/run_tests.py` và `check_docs.py`, viết biên bản rà soát (tối đa 2 vòng) và phân loại lỗi nếu có.
- **Out-of-scope:** Tự viết lại thiết kế kiến trúc mới hoặc tự sửa mã thay cho người thực thi.
- **Invariants to preserve:** Không nới lỏng dung sai ảnh vàng, không tự chứng nhận thay người rà soát độc lập, giới hạn tối đa 2 vòng rà soát.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kiểm định đầy đủ 4 tầng và kiến trúc DI | 0 lỗi blocking (`Execution defect` = 0, `Design defect` = 0); mọi `VK-85..88` đều có test định danh | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Lập biên bản rà soát độc lập tại `tools/vidkit/docs/reviews/design_epic021.md` phân loại rõ findings (`Blocking` / `Needs fixing` / `Minor` và nguồn gốc Execution vs Design) (PRB-1, CR-1, D-070).
- [ ] 2. Toàn bộ phát hiện `Blocking`/`Needs fixing` được xử lý xong và xác nhận lại bằng `run_tests.py` + `check_docs.py` đạt 0 lỗi (không tính sai lệch subpixel FreeType sẵn có đã ghi nhận ở `fx/README.md`) (CR-1, D-069).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chạy một phiên rà soát độc lập chỉ đọc các tệp thiết kế/mã đích và bộ quy tắc (`vidkit-code-rules.md` §7), chạy lệnh kiểm tra thực tế và đối chiếu trên `VP-016_en`.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 4.2 Execution plan
*(Mở `Readiness: Ready` sau khi `EPIC-021B`, `EPIC-021C`, `EPIC-021D` chuyển sang `Done`.)*

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát hiện `Execution defect`, trả lại `EPIC-021B`/`C` sửa trong phạm vi hợp đồng; nếu phát hiện `Design defect`, hạ `Readiness` của task lỗi và trả về `EPIC-021A`.
- **Stop conditions:** Quá 2 vòng rà soát mà vẫn còn lỗi `Blocking`, dừng và báo cáo chủ dự án.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/reviews/design_epic021.md` | Biên bản rà soát độc lập `D-070` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra tồn tại `tools/vidkit/docs/reviews/design_epic021.md` đủ phân loại lỗi & kết luận | Biên bản đầy đủ bằng chứng cho từng `VK-85..88` | Not done | Not done |
| 2 | `python3 tools/vidkit/run_tests.py && python3 .github/scripts/check_docs.py --skip-tests` | Không còn lỗi `Blocking`/`Needs fixing` trong phạm vi `EPIC-021` | Not done | Not done |

- **Independent review:** Đây là task rà soát độc lập (tác giả của `B`/`C` không tự thực hiện task này).
