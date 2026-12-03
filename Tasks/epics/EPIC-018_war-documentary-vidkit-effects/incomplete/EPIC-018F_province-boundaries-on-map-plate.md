# EPIC-018F — Bản đồ nền tối vẽ được ranh giới tỉnh (khung bản đồ của Short "Two Readings, One Report")

**Status:** ⚪ Dropped (Owner, 2026-11-19: *"đường tỉnh khó quá thì bỏ đi bạn"*, dịch: ranh giới tỉnh khó quá thì bỏ)
**Source:** Owner, chat 2026-11-19, khi xem khung bản đồ của Short: *"bản đồ chi tiết 1 tí"*, rồi *"thêm đường ranh giới tỉnh. và các địa điểm nổi tiếng"*. Dịch: bản đồ cần chi tiết hơn: thêm ranh giới tỉnh và địa điểm nổi tiếng.
**Risk:** 🟡 — ranh giới tỉnh hiện nay không trùng ranh giới năm 1964; nếu vẽ không ghi chú là sai lịch sử
**Size:** M — mã trong `vidkit` (nguồn dữ liệu cấp tỉnh, lớp vẽ, SPEC, SAD, test bốn cấp, review độc lập)
**Epic:** [EPIC-018](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-018A](../completed/EPIC-018A_dark-battlefield-map-style.md)

---

## 1. Context and problem

### 1.1 Context
Khung xem trước của Short (`short/en/preview/S03_preview.jpg`, `S04`, `S10`) đã có địa danh nổi tiếng (Hà Nội, Hải Phòng, Hạ Long, Thanh Hóa, Vinh, Hòn Mê, Bạch Long Vĩ, Haikou, Hainan), lưới tọa độ và thước tỷ lệ, do lớp `MapPlate` (`map-journey`) có sẵn vẽ. Lớp này chỉ vẽ đường bờ biển, đất, biên giới quốc gia (`border_policy`), địa danh, lưới và thước tỷ lệ ([`fx.md`](../../../../tools/vidkit/docs/modules/fx.md) dòng `MapPlate`); không có ranh giới tỉnh.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bản đồ không cho thấy ranh giới tỉnh như Owner muốn | `MapPlate` không có dữ liệu hay lớp cấp tỉnh | Short S03, S10 |
| PRB-2 | Ranh giới tỉnh hiện nay khác ranh giới hành chính năm 1964 (tỉnh đã gộp, tách, Hà Nội mở rộng) | Dữ liệu hiện đại vẽ lên bối cảnh 1964 là sai thời điểm nếu không ghi chú | D-108, quy tắc "hình không khẳng định hơn nguồn" |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Ranh giới tỉnh vẽ được trong tấm bản đồ, nền tối, đọc được ở 1080×1920 | Khung thử S03 có đường ranh giới mảnh, không át đường bờ biển và địa danh | PRB-1 |
| CR-2 | Không gây hiểu nhầm về thời điểm | Mọi khung có ranh giới tỉnh ghi rõ nhãn nguồn và thời điểm của ranh giới (ví dụ "Present-day provincial boundaries") | PRB-2 |
| CR-3 | Tương thích ngược | Video và ảnh vàng hiện có không đổi điểm ảnh nào khi không khai khóa mới | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `MapPlate` (hoặc lớp mới) có khóa bật ranh giới tỉnh; khung thử của S03 và S10 đạt CR-1 (trả lời CR-1, PRB-1).
- [ ] 2. Khung có ranh giới tỉnh luôn kèm nhãn thời điểm theo lựa chọn của Owner ở mục 4 (trả lời CR-2, PRB-2).
- [ ] 3. 4 tầng test và `check_docs.py` xanh; ảnh vàng cũ không đổi (trả lời CR-3).

## 4. Approach
**Owner chọn phương án B (chat, 2026-11-19): *"1964, có chú thích 1964"*.** Ranh giới tỉnh theo hành chính năm 1964, mỗi khung có ranh giới ghi nhãn "Provincial boundaries as of 1964" (dịch: ranh giới tỉnh năm 1964).

Nguồn dữ liệu (chưa dùng, chưa kiểm giấy phép; mọi tư liệu bên thứ ba phải là CC0 hoặc phạm vi công cộng đã xác minh):
- **S-1. Bản đồ hành chính Bắc Việt Nam, tình hình tháng 1/1964** do Quân đội Hoa Kỳ lập, đăng ở CIA Reading Room ([CIA-RDP, tài liệu 403321](https://www.cia.gov/readingroom/node/403321)). Là bản đồ giấy, nguồn chính phủ Hoa Kỳ (khả năng cao là phạm vi công cộng, cần xác minh trang tài liệu). Phải tự định vị tọa độ và vẽ lại ranh giới (số hóa).
- **S-2. OpenHistoricalMap**, khẳng định đóng góp vào phạm vi công cộng; có thực thể "Việt Nam Dân chủ Cộng hòa 1954-1976" ([quan hệ 2745244](https://openhistoricalmap.org/relation/2745244)). Chưa biết có ranh giới cấp tỉnh năm 1964 hay không; cần kiểm các thành viên của quan hệ.
Đề xuất: kiểm S-2 trước (rẻ nhất); nếu thiếu thì số hóa S-1. Không dùng dữ liệu tỉnh hiện nay (Natural Earth), vì sai thời điểm.

Hệ quả cần Owner duyệt sau khi biết nguồn: thêm dữ liệu bên thứ ba vào kho (ghi vào `Sources.md` và `Image-Rights-List.md`/thư viện dữ liệu), và phần mã trong `tools/vidkit/` theo quy tắc `vidkit-code-rules.md`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` (lớp bản đồ, SPEC, SAD, test) | Lớp ranh giới tỉnh theo quy tắc `.agents/rules/vidkit-code-rules.md` |
| `short/en/preview/S03_preview.jpg`, `S10_preview.jpg` | Khung thử có ranh giới tỉnh |

## 6. Verification
Tiêu chí 1 đến 3: Not done.

## Resume
Owner bỏ việc này (2026-11-19) vì không có nguồn dữ liệu ranh giới tỉnh năm 1964 dùng được ngay. Không làm gì thêm. Nếu mở lại: kiểm OpenHistoricalMap quan hệ 2745244 hoặc số hóa bản đồ CIA tháng 1/1964.
