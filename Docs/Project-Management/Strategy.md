# Chiến lược — danh mục ngách, đường kiếm tiền, nhật ký đổi hướng

**Phiên bản:** 1.0 (2026-11-04) · Tầng chiến lược của [PRO-002](../../Tasks/proposal/PRO-002.md) · Trạng thái hằng ngày: [Docs/Status.md](../Status.md) (tự sinh)

## At a glance
| | |
| :--- | :--- |
| Hướng hiện tại | Kiểm chứng ngách bằng video ngắn trên nhiều nền tảng; tiền từ YouTube; video dài sau khi có tiền ([D-012](../Decisions/D-012_validate-niche-with-short-video-first.md)) |
| Đang làm | Xem [Trạng thái §3](../Status.md#3-ngách) (tự sinh từ Sổ ngách) |
| Đường kiếm tiền | Giữ O1, AC1; chọn Shorts hay video dài ở Plan khi có số đo (R-13, [D-016](../Decisions/D-016_owner-queue-follow-recommendations.md)) |
| Mọi lần đổi hướng | Theo checklist ở §4, ghi một dòng ở §3 |

## 1. Danh mục ngách
Nguồn duy nhất: [Sổ ngách](../Niches/README.md) (thư mục, epic, trạng thái từng ngách). Quy tắc của danh mục:
- **Tối đa 4 ngách** cùng ở Discover hoặc De-risk (nền tảng ban đầu 2 ngách ở [PRO-002](../../Tasks/proposal/PRO-002.md) / D-015; nới tạm lên 3 ngách ở [D-158](../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md); tăng `+1` lên **4 ngách** theo [D-202](../Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md): AMN-16 thế suất AMN-8 theo [D-223](../Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)).
- **Gate tính theo từng ngách** ([Approach §5](Initiation-phase/Approach.md#5-gates-and-exit-criteria)).
- **Tiêu chí bỏ một ngách:** sau hai loạt thử mà người xem vẫn không theo dõi (KPI-3, [Chiến lược kiểm chứng §5](Initiation-phase/Discover/Frameworks/Validation-Strategy.md)), hoặc một giả định rủi ro nhất ra False mà không đổi góc được ([Approach §5](Initiation-phase/Approach.md#5-gates-and-exit-criteria)).

## 2. Đường kiếm tiền
| Mốc | Nội dung | Nguồn |
| :--- | :--- | :--- |
| Giai đoạn 1 | Kiểm chứng ngách bằng video ngắn; chưa có tiền | D-012 |
| Giai đoạn 2 | YouTube Partner Program nhóm doanh thu quảng cáo (AC1) | Clarify C5 a, C8 |
| Chưa quyết | Shorts hay video dài là đường tiền chính sau giai đoạn 1: Shorts chỉ chia tiền ở tháng có 10 triệu lượt xem trong 90 ngày (từ 2027-02-01) | R-13, DS-22, SRC-139 |

## 3. Nhật ký đổi hướng
| Ngày | Đổi hướng | Quyết định |
| :--- | :--- | :--- |
| 2026-11-02 | Chọn AMN-1 (sinh tồn) | [D-002](../Decisions/D-002_select-amn1-extreme-survival-niche.md) |
| 2026-11-03 | Mở lại chọn ngách vì chi phí hình mỗi video | [D-010](../Decisions/D-010_reopen-niche-choice-on-visual-cost.md) |
| 2026-11-03 | Tạm dừng AMN-4 (lịch sử Trung Quốc): số đo cho thấy ngách đông | Không có quyết định riêng (EPIC-002); `TODO` ghi quyết định nếu mở lại |
| 2026-11-03 | Bỏ AMN-1, chọn ngách lại | [D-011](../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md) |
| 2026-11-04 | Video ngắn trước, tiền từ YouTube, video dài sau | [D-012](../Decisions/D-012_validate-niche-with-short-video-first.md) |
| 2026-11-04 | Hai ứng viên video thử: N2 (AMN-8), TP-7 (AMN-9) | [D-013](../Decisions/D-013_pilot-candidates-n2-and-tp7.md) |
| 2026-11-04 | Hệ vận hành mới; Discover mỏng | [D-015](../Decisions/D-015_operating-system-thin-discover-independent-review.md) |
| 2026-11-04 | Giữ O1, AC1 tới Plan; AMN-5, AMN-7 tạm dừng | [D-016](../Decisions/D-016_owner-queue-follow-recommendations.md) |
| 2026-11-04 | AMN-8 vào De-risk trước, AMN-9 sau | [D-017](../Decisions/D-017_amn8-derisk-first-amn9-later.md) |
| 2026-11-10 | Discover AMN-11 (tư duy kỹ sư phần mềm thời AI, Việt Nam trước) theo yêu cầu owner; chiếm chỗ thứ hai, AMN-9 chờ | [D-040](../Decisions/D-040_discover-amn11-software-engineering-thinking.md) |
| 2026-11-10 | AMN-11 qua Gate 2 vào De-risk có điều kiện; tiếng Việt cho loạt thử; kênh riêng; kiểm độc lập bằng trợ lý tạm dừng | [D-041](../Decisions/D-041_amn11-gate2-pass-to-derisk.md) |
| 2026-11-26 | Mở Discover mỏng AMN-14 (*Everything Explained* / *Kỹ sư chơi ghita*) dưới ngoại lệ tạm thời 3 ngách; tiếng Việt; `16:9` + Shorts phễu | [D-157](../Decisions/D-157_open-amn14-everything-explained-discover.md) |
| 2026-11-26 | Duyệt Gate 2 AMN-14 (`ConMeoBietBoi`) vào De-risk dưới ngoại lệ tạm thời 3 ngách ở De-risk; mở tập thử `TOPIC-09` (*chạy rô-đai xe mới*) | [D-158](../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) |
| 2026-11-27 | Chốt chiến lược biên tập 2 chế độ + Cụm `Know → Understand → Apply` linh hoạt cho `AMN-14` (`Cấp 3` standalone `16:9` từng mẫu xe, `Shorts` là định dạng phân phối); làm lại Pilot 01 `Cấp 1`; cập nhật `C3` lên tổng `35 giờ/tuần` toàn bộ các kênh | [D-170](../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md) |
| 2026-12-15 | Mở Discover mỏng `AMN-16` (cổ tích và thần thoại thế giới kể bằng tiếng Việt) theo ngoại lệ tạm thời chỉ cho Discover; trần 4 ngách ở De-risk giữ nguyên | [D-220](../Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md), [D-221](../Decisions/D-221_amn16-discover-only-cap-exception.md) |
| 2026-12-02 | Mở ngách ứng viên `AMN-15` (Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng) vào Discover mỏng và tăng trần số ngách active cùng lúc lên `+1` (`4` ngách: `AMN-8`, `AMN-13`, `AMN-14` ở De-risk + `AMN-15` ở Discover) | [D-202](../Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md) |
| 2026-12-02 | Duyệt Gate 2 `AMN-15` (`OPT-A`: vào De-risk hẹp theo góc `SL-04` người lớn/SV, bỏ mũi nhọn SGK THPT; bước 1 chỉ `1` spike giọng AI `S-1` + `1` tập Pilot đo `KPI-7`) | [D-204](../Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) |
| 2026-12-15 | Duyệt Gate 2 `AMN-16` vào De-risk hẹp (có bản tiếng Anh), tạm dừng `AMN-8` để giữ trần 4; thử trước, đổi hình thức nếu không ổn | [D-223](../Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md) |
| 2026-12-19 | Mở một phiên Discover mỏng AMN-17 BÓC NGHĨA theo ngoại lệ danh mục. Trần De-risk giữ 4 | [D-238](../Decisions/D-238_amn17-discover-only-cap-exception.md) |
| 2026-12-19 | Duyệt Gate 2 cho một tập thử BN-01 theo góc hẹp. Đã giao brief và rà Reels; thực thi De-risk chờ suất | [D-239](../Decisions/D-239_amn17-gate2-bn01-narrow.md) |

## 4. Checklist đổi hướng
Khi một quyết định bỏ hay đổi một ngách, một định dạng, một nền tảng hoặc đường kiếm tiền, cùng một lần sửa phải:
1. Ghi quyết định (D) và một dòng ở §3.
2. Cập nhật trạng thái ngách ở [Sổ ngách](../Niches/README.md) và trạng thái epic (tạm dừng hoặc hủy, kèm lý do).
3. Xét lại rủi ro (Approach §7), giả định (sổ giả định) và câu hỏi mở bị ảnh hưởng; đóng những gì không còn đúng, kèm lý do.
4. Xét lại các mã của Clarify bị ảnh hưởng; việc cần owner đưa vào hàng chờ (`Docs/README.md` §1a).
5. Cập nhật bảng công việc và sinh lại trang trạng thái.

## 5. Tiếp theo
De-risk của AMN-8 (video thử đầu tiên). Owner duyệt từng bước cần tài khoản, tiền hoặc đăng bài (D-016).
