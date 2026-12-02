# AMN-15 — English Learning System (Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.1 (2026-12-02: Gate 2 PASS có điều kiện theo `OPT-A` / [D-201](../../Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md), mở De-risk hẹp ở [EPIC-037](../../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md)) · 1.0 (2026-12-02) · 0.3 · 0.2 · 0.1 |
| Trạng thái | **Gate 2 đã duyệt (`OPT-A`, [D-201](../../Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)), ở De-risk hẹp** ([EPIC-037](../../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md), worktree `wip/amn15`); bước 1: `S-1` kiểm giọng AI + `1` tập Pilot |
| Nối với | [Hồ sơ Kênh (`Channel/`)](Channel/README.md) · [Discover của ngách](Research/Discover.md) · [Ứng viên SL-04](Research/Series-28-Day-Evaluation.md) · [Nguồn riêng](Sources.md) · [EPIC-036](../../../Tasks/epics/EPIC-036_discover-english-learning-system/README.md) · [EPIC-037](../../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md) · [Clarify G1, G2, G3](../../Project-Management/Initiation-phase/Clarify/Clarify.md) · [Niche-Criteria](../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |

## At a glance
| | |
| :--- | :--- |
| Ngách & định vị đề xuất | Hệ thống thực hành tiếng Anh giao tiếp tự nhiên cho **người lớn / sinh viên mất gốc** (`SL-04`), kết hợp *Natural English* (`Core Value`), *Active Recall + Cross-video Spacing* (`Learning Engine`, Level 1–2) và `4` format *Learning by Entertainment* (*Situation, Nuance, Stories, Memory Challenge*). |
| Kết quả Discover | **Đủ cơ sở đề xuất Gate 2 PASS có điều kiện** theo `SL-04`: cầu giao tiếp/phản xạ/truyện song ngữ đạt `100k–3,6M` lượt xem (`SRC-544.tsv`) và còn khoảng trống kết hợp *Story + Nuance + Recall*. Ngược lại, nhánh từ vựng SGK THPT *Global Success* (`SL-01`) bão hòa nặng (`25–923` lượt cho video mới), không nên làm mũi nhọn chính. |
| Điều kiện & rủi ro chính | Giữ phạm vi De-risk bước 1 ở **`1` Spike giọng AI (`A41`) + `1` tập Pilot đo giờ (`A43`)** (hoặc tạm dừng 1 ngách khác) để không làm vỡ tổng quỹ `35 giờ/tuần` chia `4` ngách (`C3`, `R-42`); kiểm soát *Inauthentic Content* (`R-43`, `A40`) và tụt giữ chân ở khoảng chờ *Active Recall* (`R-45`, `A39`). |
| Cần owner | Duyệt **Gate 2** cho `AMN-15` (OPT-A vào De-risk hẹp `1` Spike giọng + `1` Pilot, hay OPT-B giữ ở Discover). |
| Tiếp theo | Chờ quyết định Gate 2 của owner; chưa lập kênh, chưa dựng video và chưa xây `Vocabulary Database`. |

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Khoảng trống thị trường nằm ở trải nghiệm *"À, hóa ra mình hiểu được!"* (*Discovery-first*) kết hợp thực hành sắc thái tự nhiên và gợi nhớ chủ động cho người Việt trưởng thành (`ND-2`, `CR-30` ✅, `CR-36` ✅); tách hẳn khỏi học sinh nhỏ để né *Made for Kids* ([SRC-86](../../README.md#7-source-register)). Xem bảng `AX-1..AX-7` tại [Discover §4.2a](Research/Discover.md#42a-trải-nghiệm-người-xem-ax-1ax-7).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Nhu cầu kế bên đã chứng minh qua nhiều video `100k–3,6M` lượt xem ở các dải `4–6`, `8–15` và `20+` phút (`SRC-544.tsv`, `CR-32` ✅). YPP mở cho Việt Nam ([SRC-114](../../README.md#7-source-register)), từ `2027-02-01` cần `1.000` sub + `8.000` giờ xem ([SRC-340](../../README.md#7-source-register) — video `< 8` phút vẫn tính giờ xem; `≥ 8` phút mở mid-roll [SRC-57](../../README.md#7-source-register)). RPM giáo dục tiếng Anh VN giữ `❔` (`R-46`).

## 3. Nguồn và quyền (DA-6)
Kho câu nói và tình huống tự viết vượt `50+` tập (`CR-23` ✅, `CR-34` ✅, [SRC-54](../../README.md#7-source-register)); cấm tuyệt đối dùng clip BBC/VOA hoặc sách giáo khoa. Owner hiểu tiếng Anh nhưng không phải bản ngữ nên cần *linguistic QA* (`CR-41` 🟡, `R-44`). Nghiên cứu Kim & Webb (2022) ([SRC-543](../../README.md#7-source-register)) chỉ xác nhận nguyên lý học ngắt quãng nói chung.

## 4. Đối thủ (DA-7)
`SRC-544.tsv` cho thấy `3` nhóm đối thủ lớn tách rời nhau (nói mẹo *Active Recall*, đọc 100 câu thụ động lặp khuôn, và truyện song ngữ thiếu gợi nhớ), để ngỏ khoảng trống cho `SL-04` (`CR-31` 🟡). Riêng mảng từ vựng SGK THPT đã phủ dày (`VietJack`, `OLM`) với lượt xem mới rất thấp (`25–923`).

## 5. Chính sách và rủi ro (DA-8)
Không vướng *Made for Kids* khi nhắm người lớn/SV và bỏ hình ảnh trẻ em ([SRC-86](../../README.md#7-source-register), [SRC-95](../../README.md#7-source-register)); *Inauthentic Content* ([SRC-228](../../README.md#7-source-register)) kiểm soát bằng `4` format đa dạng nhưng vẫn cần đo khi xét duyệt (`R-43`, `A40`). Sáu rủi ro riêng `R-42..R-47` đã ghi vào `Approach §7`.

## 6. Sản xuất và chi phí (DA-9)
Dùng ElevenLabs đã có (`SRC-27`, `D-006`) + đồ họa tự dựng bằng `vidkit` (`CR-35` ✅, `CR-37` 🟡). Giờ làm `CR-22` (`❔`) và chất lượng ngữ điệu AI (`A41`) chuyển đo ở De-risk; biến số nghẽn chính là quỹ `35 giờ/tuần` chia `4` ngách (`C3`, `R-42`).

## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Đã kiểm `3` câu hỏi bác bỏ, `3` bẫy hệ thống và `TR-1..TR-5` tại [Discover §4 DA-10](Research/Discover.md#da-10-hệ-thống-và-phản-chứng), khóa `6` giả thuyết bác bỏ `H1..H6` (`H1` yếu cho SGK THPT; `H2–H6` chuyển kiểm thực địa ở Pilot/MVP).

## 8. Chấm theo Niche-Criteria
- **Lớp 0:** `CR-36, CR-35, CR-40` ✅; `CR-42, CR-41` 🟡.
- **Lớp 1:** `CR-30, CR-32` ✅; `CR-31, CR-33, CR-43` 🟡.
- **Lớp 2:** `CR-23, CR-34` ✅; `CR-39, CR-37, CR-44` 🟡; `CR-38, CR-22` ❔; `CR-24` `N/A`.
Chi tiết: [Discover §5](Research/Discover.md#5-chấm-theo-niche-criteria).

## 9. Kết luận và bước tiếp
**Gate 2 đã duyệt (`D-201`, `OPT-A`):** Đang mở De-risk hẹp tại [EPIC-037](../../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md) (trên worktree `wip/amn15`): bước 1 là **`S-1` kiểm định giọng AI song ngữ + *linguistic QA* (`A41`)** và **`1` tập Pilot đầu tiên đo `KPI-7` (`A43`)**. Chưa mở chuỗi `MVP 20` cụm (`12–16` video), chưa lập kênh công khai và chưa chi tiền mới.
