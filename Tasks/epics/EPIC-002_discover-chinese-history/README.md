# EPIC-002 — Discover ngách Lịch sử Trung Quốc kể lại (AMN-4)

- **Status:** ⏸️ Tạm dừng (2026-11-03): owner chuyển sang các ứng viên AMN-5 và AMN-6 sau khi số đo cho thấy ngách lịch sử đông; số đo và task giữ nguyên
- **Origin:** Owner, 2026-11-03: *"bắt đầu bước discover của ngách lịch sử đi, tạo dir riêng để làm là được, tạo epic để tracking"*; sau [D-011](../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md) (bỏ AMN-1)
- **North star:** [Discover của epic](../../../Docs/Niches/AMN-4_Chinese-History-Retold/Research/Discover.md); hồ sơ ngách [Niche.md](../../../Docs/Niches/AMN-4_Chinese-History-Retold/Niche.md); khung đánh giá chung [Discover §2](../../../Docs/Project-Management/Initiation-phase/Discover/Discover.md) và [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md)
- **Phases:** Charter: skipped — Clarify G1 và D-011 đã cho phạm vi · Discover: written — output [Docs/Niches/AMN-4_Chinese-History-Retold/Research/Discover.md](../../../Docs/Niches/AMN-4_Chinese-History-Retold/Research/Discover.md); epic folder holds only plan and tracking (`discover/README.md`) · De-risk: skipped lúc này, mở thành epic riêng nếu owner duyệt ngách (bài thử 2 phút, giờ thật) · Decisions: một decision record cuối epic (owner duyệt ngách)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** chưa có (quyết định chọn ngách ghi ở cuối epic)
- **Dependencies:** [D-011](../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md); thay thế [EPIC-001C6](../EPIC-001_project-start/cancelled/EPIC-001C6_rescore-niches-visual-cost.md)

---

## 1. Decisions already made
1. AMN-1 bị bỏ, chọn ngách mới theo quy trình ([D-011](../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)).
2. Ứng viên Discover là AMN-4 (lịch sử Trung Quốc), vì owner yêu cầu bắt đầu Discover cho ngách này (chat, 2026-11-03). Việc chọn hẳn là quyết định của owner ở cuối epic.

## 2. Goals — measurable
| Metric | Today (2026-11-03) | When the epic is done |
| :--- | :-: | :-: |
| Chủ đề mẫu có kết luận kho nguồn và độ phủ tiếng Anh (CR-1, CR-2) | 20 chủ đề đã đo độ phủ; kết luận CR-1, CR-2 chưa xong | 20 / 20 |
| Kênh lịch sử tiếng Anh được khảo sát có số liệu và nguồn (CR-3) | 0 | e.g. ≥ 10 kênh, mỗi số có link |
| RPM của ngách có nguồn đo thật (CR-4) | Unknown | Có nguồn, hoặc ghi Unknown kèm cách đo ở De-risk |
| Sự kiện thử lập bảng dữ kiện từ Hán văn cổ (CR-5) | 0 | ≥ 1, có số phút thật |
| Nguồn hình có giấy phép đã đọc (CR-6) | 3 (The Met, SRC-76 đến 77) | Mỗi nguồn dùng đều có giấy phép đã đọc |
| Trụ cột ma trận của AMN-4 ở trạng thái "chưa biết" | 3 / 5 ([Niche §6](../../../Docs/Niches/AMN-4_Chinese-History-Retold/Niche.md)) | 0 / 5 hoặc chuyển cho De-risk có lý do |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-002A](incomplete/EPIC-002A_sourcing-english-coverage.md) | Nguồn tư liệu và độ phủ tiếng Anh: đếm kho nguồn và khoảng trống trên mẫu 20 chủ đề | None | 🔴 | 🟡 In progress |
| [EPIC-002B](incomplete/EPIC-002B_competitors-market.md) | Đối thủ và thị trường: kênh lịch sử tiếng Anh, quy mô, định dạng, khoảng trống; RPM có nguồn hay Unknown | None | 🔴 | 🟡 In progress |
| [EPIC-002C](incomplete/EPIC-002C_verification-feasibility.md) | Khả năng kiểm chứng: thử lập bảng dữ kiện một sự kiện từ Hán văn cổ, đo công sức và độ chính xác dịch | None | 🔴 | 🔵 Planned |
| [EPIC-002D](incomplete/EPIC-002D_policy-ai-slop.md) | Chính sách YouTube cho nội dung lịch sử bằng AI: nội dung lặp lại, hàng loạt, bạo lực chiến tranh, khai báo AI | None | 🟡 | 🔵 Planned |
| [EPIC-002E](incomplete/EPIC-002E_visual-sources.md) | Nguồn hình: ảnh miền công cộng đủ dùng cho nhiều video không cần toạ độ chính xác; giấy phép từng nguồn | None | 🟡 | 🔵 Planned |
| [EPIC-002F](incomplete/EPIC-002F_micro-niche-hooks.md) | Ngách trong ngách và cách kể: chọn vòng sự kiện, cấu trúc hook, bài học theo L-1 đến L-5 | EPIC-002A, EPIC-002B | 🟡 | 🔵 Planned |
| [EPIC-002G](incomplete/EPIC-002G_synthesis.md) | Tổng hợp: ma trận đối chiếu Discover, DS findings, đề xuất quyết định cho owner | EPIC-002A đến F | 🟡 | 🔵 Planned |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Discover | Mọi mục DS của epic có kết luận hoặc được chuyển sang De-risk; ma trận 5 trụ cột của AMN-4 điền bằng số đo có nguồn | [Discover của epic](../../../Docs/Niches/AMN-4_Chinese-History-Retold/Research/Discover.md) §7; owner duyệt hoặc loại ngách (ghi vào [Docs/README.md](../../../Docs/README.md) §3) |

## 5. Out of scope
Dựng bài thử 2 phút và đo giờ làm (De-risk, epic riêng nếu ngách được duyệt); sản xuất video xuất bản; mở kênh. Ngách AMN-2 giữ ở dự phòng, không thuộc epic này.

## Notes (newest first)
- **2026-11-03** — Tạm dừng: owner chuyển sang ứng viên AMN-5 (EPIC-003), rồi AMN-6.
- **2026-11-03** — Đo 20 chủ đề mẫu trên YouTube và quy mô 16 kênh: ngách đông ở sự kiện nổi tiếng (7 trên 20 chủ đề có video trên 100.000 lượt xem), cung thấp ở 8 chủ đề hạng hai; chưa chứng minh nhu cầu. Xem Discover §4.
- **2026-11-03** — Lập epic theo yêu cầu của owner; tạo thư mục `discover/` riêng cho ngách.
