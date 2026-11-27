# TASK-011 — Mở rộng quy mô sản xuất hàng loạt (P2): Series Content Ledger, theo dõi chi phí sản xuất và vòng lặp phản hồi Analytics

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** Medium — Cần thiết kế cơ chế gọn, gắn vào các bảng hiện có mà không làm phình quy trình
**Readiness:** Draft — Chờ hoàn tất kiểm thử Đợt ưu tiên 0 + P1 và có thêm dữ liệu sản xuất thực tế sau các tập thử đầu ([D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md))
**Priority:** P2
**Board:** Mở rộng P2 cho hệ thống 3×8 sau pilot: `SERIES_CONTENT_LEDGER`, theo dõi chi phí sản xuất và vòng lặp Analytics về Tầng 0–1 (`D-161`).
**Source:** Owner chốt lộ trình trong chat 2026-11-27: *"Đồng ý triển khai kế hoạch [Đợt ưu tiên 0] + P1, giữ nguyên kiến trúc 3 Processes × 8 Layers theo D-141. P2 đưa vào backlog, chưa triển khai đồng thời."*
**Risk:** 🟡 — Nếu gộp chung vào đợt nâng cấp Ưu tiên 0 + P1 sẽ làm phình biểu mẫu và chậm tiến độ sản xuất thử video thực tế.
**Size:** M — Chạm 3 khu vực (`Results` / `Channel-Results`, `Topic-Pool`, và khung series nhiều tập) sau khi đã có số đo thật.
**Gate (optional):** De-risk
**Depends on:** [D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md) và kết quả đo thực tế của các video thử đầu tiên.

---

## 1. Context and problem

### 1.1 Context
Đợt nâng cấp Tầng 1 theo [D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md) chỉ triển khai các thay đổi `Ưu tiên 0 + P1` để giữ hệ thống gọn và ưu tiên quay lại sản xuất thử video thực tế. Ba hạng mục mở rộng hàng loạt (`P2`) được tách riêng sang backlog để tránh phình quy trình trước khi có dữ liệu thực nghiệm.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Series dài (10–20 tập) có nguy cơ lặp lại câu hỏi, hình ảnh chủ đạo hoặc tiết lộ sớm nội dung tập sau | Kiểm tra `N-1` hiện tại chỉ đọc tập liền trước, chưa có sổ tổng hợp cấp series | `O4`, `AC5`, `D-161` |
| PRB-2 | Thiếu vòng lặp đưa số liệu kênh thực tế và chi phí sản xuất ngược về hiệu chuẩn Tầng 0–1 | `Results.md` và `Channel-Results.md` mới lưu số đo thụ động, chưa có cơ chế cập nhật giả định đóng gói và độ phức tạp sản xuất | `KPI-1`..`KPI-8`, `C3`, `D-161` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md` | §2 & §3 | Authoritative | 2026-11-27 |
| `Docs/Documentary-System/common/artifact-templates/Results.template.md` | §2–§3 | Reference | 2026-11-27 |
| `Docs/Documentary-System/niche-template/Channel-Results.template.md` | §1–§2 | Reference | 2026-11-27 |

### 1.4 Scope
- **In-scope:** Thiết kế `SERIES_CONTENT_LEDGER` dùng chung cho series `>= 3–4` tập; bổ sung trường chi phí sản xuất thực tế và lịch sử thử nghiệm đóng gói; chuẩn hóa vòng lặp phản hồi số liệu từ `Results.md` / `Channel-Results.md` về Tầng 0–1.
- **Out-of-scope:** Thay đổi quy trình Đợt ưu tiên 0 + P1 của [D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md); triển khai tự động hóa thu thập số liệu YouTube API.
- **Invariants to preserve:** Giữ nguyên nguồn chân lý duy nhất; phân biệt trùng lặp thừa với bối cảnh cần thiết để mỗi tập xem độc lập; không làm tăng gánh nặng thủ công cho video đơn lẻ.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chống trùng lặp cấp series | Sổ `SERIES_CONTENT_LEDGER` kiểm tra đủ câu hỏi trung tâm, bằng chứng chính, hình ảnh chính và phần chủ đề giữ cho tập sau mà không bắt đọc lại toàn bộ kịch bản cũ | PRB-1 |
| CR-2 | Vòng lặp phản hồi số đo & chi phí | Kết nối trực tiếp `Results.md` / `Channel-Results.md` và `TRACKING.md` §5 với bước hiệu chuẩn ở Tầng 0–1 (`KPI-1`..`KPI-8`, `C3`) | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Thiết kế biểu mẫu `SERIES_CONTENT_LEDGER` cho series `>= 3` tập, tách rõ *trùng lặp thừa* và *bối cảnh cần nhắc lại để xem độc lập* (`O4`, `AC5`).
- [ ] 2. Bổ sung trường theo dõi chi phí sản xuất thực tế, lịch sử thử nghiệm tiêu đề/thumbnail và quy trình đưa dữ liệu `Results.md` / `Channel-Results.md` ngược về hiệu chuẩn Tầng 0–1 (`C3`, `KPI-1`..`KPI-8`).
- [ ] 3. Cập nhật hướng dẫn đọc số liệu kênh và kiểm tra vượt `python3 .github/scripts/check_docs.py` (`D-161`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tạm giữ ở backlog `Draft` và chỉ mở thiết kế chi tiết sau khi có số liệu thực nghiệm từ ít nhất một video hoàn chỉnh chạy trên quy trình Đợt ưu tiên 0 + P1.
- **Rationale:** Tránh thiết kế cơ chế đo lường và sổ series trên giả thuyết trước khi quan sát độ ma sát thực tế ở tập thử.
- **Decision / authority reference:** [D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md) (Owner phê duyệt đưa P2 vào backlog ngày 2026-11-27).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/backlog/TASK-011_p2-series-ledger-cost-and-analytics-feedback.md` | Theo dõi backlog các hạng mục P2 tách khỏi đợt nâng cấp `D-161` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra biểu mẫu `SERIES_CONTENT_LEDGER` (chạy khi kích hoạt task) | Đủ trường chống trùng lặp và bối cảnh độc lập | Not done | Not done |
| 2 | Kiểm tra liên kết `Results.md` → Tầng 0–1 | Có luồng cập nhật chi phí & số liệu thực tế | Not done | Not done |
| 3 | `python3 .github/scripts/check_docs.py` | 0 findings | Not done | Not done |

- **Independent review:** Pending fresh reviewer context when moved from Draft/Backlog to execution.
