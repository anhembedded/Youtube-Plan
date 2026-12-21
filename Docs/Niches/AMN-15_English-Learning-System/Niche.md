# AMN-15 — English Learning System (Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng)

> **Định vị hiện hành (2026-12-15):** [Hiến chương The Corner Stories](rules/00_PROJECT_CONSTITUTION.md) · [D-231](../../Decisions/D-231_amn15-entertainment-first-brand-vision.md).

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.5 (2026-12-03: duyệt [D-207](../../Decisions/D-207_vidkit-comic-module-and-character-bundles.md) mở [EPIC-040](../../../Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/README.md) xây dựng `vidkit.comic` + `Character Bundles`) · 1.4 ([D-206](../../Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)) · 1.3 (2026-12-03: [Creative Vision](Research/Creative-Vision-and-Animation-Direction.md)) · 1.2 (2026-12-02: `No Vietnamese Narration`) · 1.1 ([D-204](../../Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)) · 1.0 · 0.3 · 0.2 · 0.1 |
| Genre Profile | **`Profile 2 — Story / Comic / Learning`** ([`README.md §1.1`](../../Documentary-System/README.md#11-phân-nhánh-theo-loại-ngách-genre-profiles--chống-mỏ-neo)): ưu tiên nhân vật, hội thoại A2–B1, bố cục panel (`QG-1, QG-3/HG-1, QG-4..QG-8`); không ép kiểm toán sử học dày hay chuẩn `AMN-13`. |
| Trạng thái | **De-risk bước 1a (`EPIC-038D/E` + `EPIC-040A..F`: xây lát cắt Đợt 1 `vidkit.comic` & chạy Spike `S-2` `15–20s` `Gemma × Cap`; giữ khóa Pilot dài `EPIC-038B`)** |
| Nối với | [Creative Vision (`2026-12-03`)](Research/Creative-Vision-and-Animation-Direction.md) · [CVLS `v0.1`](Research/Comic-Visual-Language-System_CVLS.md) · [Spike `S-2` (`15–20s`)](Research/S2_cvls-coffee-spill-spike.md) · [Hồ sơ Kênh (`Channel/`)](Channel/README.md) · [Discover của ngách](Research/Discover.md) · [Ứng viên SL-04](Research/Series-28-Day-Evaluation.md) · [Mẫu M-01](Research/Sample_Show-Dont-Explain_I-Didnt-Mean-To.md) · [Ý tưởng ZUP-01](Research/Character-Universe_Zodiac-Urban-Pop_ZUP01.md) · [Character Bible (`6` nhân vật)](Channel/Zodiac-Universe_Character-Bible.md) · [Visual References (`BP-01..BP-28`)](Channel/visual-references/README.md) · [Nguồn riêng](Sources.md) · [EPIC-037](../../../Tasks/epics/EPIC-037_discover-english-learning-system/README.md) · [EPIC-038](../../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md) · [EPIC-040](../../../Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/README.md) · [Clarify G1, G2, G3](../../Project-Management/Initiation-phase/Clarify/Clarify.md) · [Niche-Criteria](../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |

[Bàn giao Pilot 01 trên PC](HANDOVER.md) · trạng thái Long/Short, file cần chuyển và bước tiếp theo.

## At a glance
| | |
| :--- | :--- |
| Định vị hiện hành | **The Corner Stories** là sitcom truyện tranh giải trí dẫn dắt với nhân vật làm trung tâm. Người học A2–B1 tiếp thu tiếng Anh hội thoại qua tình huống theo Meaning Through Experience. [Hiến chương](rules/00_PROJECT_CONSTITUTION.md) |
| Kết quả Discover | Bản `v1.0` đã chứng minh nhu cầu tại VN (`SRC-546.tsv`) và loại nhánh SGK THPT (`SL-01`). Khi chuyển sang **bỏ lời dẫn tiếng Việt (`v1.1`)**, sản phẩm mở thêm thị trường quốc tế nhưng làm phát sinh khoảng trống **chưa đo nhóm đối thủ *Comprehensible Input* quốc tế (`CR-24`, `DA-7`)** và tăng yêu cầu thiết kế cảnh *Show, Don't Explain*. |
| Điều kiện & rủi ro chính | Giữ khóa sản xuất (`EPIC-038B` chưa mở); kiểm soát gánh nặng thiết kế cảnh đa ngữ cảnh (`R-42`, `A43`) trong trần `35 giờ/tuần` chia `4` ngách (`C3`), độ rõ nghĩa không cần bản dịch (`A38`, `R-44`), và *Inauthentic Content* (`R-43`, `A40`). Phần thoại EN đã test đạt cặp giọng **`Jessica` + `Mark`** (`S-1`). |
| Cần owner | Chọn bước tiếp: (1) rà nhanh `DA-7` quốc tế (*Comprehensible Input*) & cập nhật quyết định phạm vi thay `D-203`/`D-204` trong lúc vẫn giữ chưa sản xuất, hoặc (2) duyệt test `1` bài kiểm chứng không lời dẫn Việt cho `A38`. |
| Tiếp theo | **Chưa mở sản xuất**; giữ `AMN-15` ở bước rà soát thiết kế trên `wip/amn15` chờ owner chốt. |

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Khoảng trống thị trường nằm ở trải nghiệm *"À, hóa ra mình hiểu được!"* (*Discovery-first*) kết hợp thực hành sắc thái tự nhiên và gợi nhớ chủ động cho người Việt trưởng thành (`ND-2`, `CR-30` ✅, `CR-36` ✅); tách hẳn khỏi học sinh nhỏ để né *Made for Kids* ([SRC-86](../../README.md#7-source-register)). Xem bảng `AX-1..AX-7` tại [Discover §4.2a](Research/Discover.md#42a-trải-nghiệm-người-xem-ax-1ax-7).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Nhu cầu kế bên đã chứng minh qua nhiều video `100k–3,6M` lượt xem ở các dải `4–6`, `8–15` và `20+` phút (`SRC-546.tsv`, `CR-32` ✅). YPP mở cho Việt Nam ([SRC-114](../../README.md#7-source-register)), từ `2027-02-01` cần `1.000` sub + `8.000` giờ xem ([SRC-340](../../README.md#7-source-register) — video `< 8` phút vẫn tính giờ xem; `≥ 8` phút mở mid-roll [SRC-57](../../README.md#7-source-register)). RPM giáo dục tiếng Anh VN giữ `❔` (`R-46`).

## 3. Nguồn và quyền (DA-6)
Kho câu nói và tình huống tự viết vượt `50+` tập (`CR-23` ✅, `CR-34` ✅, [SRC-54](../../README.md#7-source-register)); cấm tuyệt đối dùng clip BBC/VOA hoặc sách giáo khoa. Owner hiểu tiếng Anh nhưng không phải bản ngữ nên cần *linguistic QA* (`CR-41` 🟡, `R-44`). Nghiên cứu Kim & Webb (2022) ([SRC-545](../../README.md#7-source-register)) chỉ xác nhận nguyên lý học ngắt quãng nói chung.

## 4. Đối thủ (DA-7)
`SRC-546.tsv` cho thấy `3` nhóm đối thủ lớn tách rời nhau (nói mẹo *Active Recall*, đọc 100 câu thụ động lặp khuôn, và truyện song ngữ thiếu gợi nhớ), để ngỏ khoảng trống cho `SL-04` (`CR-31` 🟡). Riêng mảng từ vựng SGK THPT đã phủ dày (`VietJack`, `OLM`) với lượt xem mới rất thấp (`25–923`).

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
**Tạm giữ chưa mở sản xuất (cập nhật 2026-12-02):** Sau khi nhận định hướng mới **`Meaning Through Experience` & `No Vietnamese Narration`** (`SL-04 v0.3`), worktree `wip/amn15` đã đồng bộ triết lý và giữ nguyên khóa sản xuất (`EPIC-038B` chưa chạy). Cặp giọng hội thoại EN (`Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations`) đã được owner nghe đạt ở `S-1`; bước tiếp theo chờ owner quyết định giữa bổ sung `DA-7` quốc tế ở bước Discover trước khi chỉnh lại `D-204`, hoặc cho chạy thử `1` bài kiểm chứng không lời dẫn Việt để đo tiêu chí hiểu không cần bản dịch (`A38`).
