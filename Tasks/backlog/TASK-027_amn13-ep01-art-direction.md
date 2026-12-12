# TASK-027 — Ba phương án mỹ thuật để chọn cho EP-01 long/en

**Status:** ✅ Done (2026-12-12)
**Task type:** Design
**Reasoning demand:** High — ba cách tổ chức ảnh và chữ với cùng nhiệm vụ kể chuyện.
**Readiness:** Ready — đã có brief, storyboard, tư liệu đã duyệt và bộ shot đối chiếu.
**Priority:** P1
**Board:** Đã dựng 18 khung và trang so sánh cho EP-01 long/en; chờ Owner chọn hướng mỹ thuật.
**Source:** Owner, 2026-12-12, “Ok viết task xong làm nhé”, sau nhận xét mỹ thuật EP-01.
**Risk:** 🟡 — cách ghép ảnh hoặc nhãn có thể làm sai quan hệ nguồn.
**Size:** M — 18 khung tĩnh và trang đối chiếu.
**Gate:** Implement
**Depends on:** D-215, HG-1 đã khóa và QG-6 v2.0 làm mốc (SRC-586).

## 1. Context and problem

### 1.1 Context

Sau QG-6 v2.0, bộ khung đã dựng cho thấy tựa mở, cảnh hội tụ hồ sơ và callback cần sửa cách dẫn mắt. Owner yêu cầu ghi task và thực hiện vòng thử mỹ thuật trước khi áp dụng một hướng cho cả tập.

### 1.2 Core problems

| ID | Vấn đề | Cơ chế | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| PRB-1 | Điểm nhấn khó nhận ra ở các shot quan trọng | Ảnh, tựa và nhiều thẻ đồng trọng lượng | D-215, BP-01, BP-03, BP-04 |
| PRB-2 | Chữ trên hình có thể gây hiểu nhầm hoặc tranh sự chú ý với phụ đề | Nhãn nguồn và mốc lời kể bị trộn, mã hồ sơ lộ ra công khai | AX-6, BAN-06 |

### 1.3 Required inputs

| Input | Phạm vi | Role | Mốc |
| :--- | :--- | :--- | :--- |
| [Editorial direction](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/01_EDITORIAL_DIRECTION.md) và [Blueprint](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/03_DIRECTOR_BLUEPRINT.md) | Lời hứa, bản sắc và payoff | Authoritative | 01 v1.2, 03 v1.3 |
| [Storyboard](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06_VISUAL_STORYBOARD.md) | S03, S06, S27, S29, S46, S51 và các khung v2.0 | Reference | QG-6 v2.0 |
| [Manifest](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md) và [Best-Practice Visuals](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md) | Quyền, định danh, crop và trình bày | Authoritative | 46 tệp, BP-01–04 |

### 1.4 Scope

- **In-scope:** 18 khung tĩnh, trang so sánh riêng theo shot và ghi rõ lỗi cần xử lý khi triển khai.
- **Out-of-scope:** đổi storyboard v2.0, lời thoại, giọng, nhạc, short/en, QG-7 chính thức, HG-2, AMN-15 và EPIC-042.
- **Invariants to preserve:** MANIFEST.md, BAN-06 và không skeletal animation. VA-07 giữ contain; VA-14 giữ vai trò hiện vật thu giữ; VA-16 cắt viền; VA-18 ghi đúng bảo tàng Hà Nội; VA-25 lấy phần dưới, VA-26 giữ hàng ngang đã khóa; VA-31 chỉ toàn cảnh; VA-41 giới hạn ở đoạn 67.a khi rọi. Không gán năm cho Type 50. Giữ VP-021_en và giới hạn 50 MiB/tệp. Ảnh đính kèm chỉ làm tham chiếu mỹ thuật.

## 2. Evaluation criteria

| ID | Tiêu chí | Bằng chứng | Vấn đề |
| :--- | :--- | :--- | :--- |
| CR-1 | Nhiệm vụ và dữ kiện nhất quán giữa các hướng | Sáu hàng, mỗi hàng có ba cách tổ chức ảnh và chữ | PRB-1 |
| CR-2 | Điểm nhìn và nghĩa rõ trên màn hình nhỏ | Đọc ảnh ở chiều rộng 390 px và rà chữ/nguồn trực tiếp | PRB-1, PRB-2 |

## 3. Acceptance criteria

- [x] 1. Dùng 01 v1.2 và 03 v1.3 làm brief; giữ đúng chức năng của sáu shot đã chọn (D-215, BP-01–04).
- [x] 2. Có 18 khung 16:9 và trang đối chiếu v2.0 cùng ba hướng theo shot (CR-1, CR-2).
- [x] 3. Rà các giới hạn tư liệu, nhãn và tính toàn vẹn của v2.0; ghi các lỗi ngoài sáu shot để xử lý sau khi chọn hướng (AX-6, BAN-06, MANIFEST).

## 4. Approach

### 4.1 Selected solution

- **Approach:** Thử collage lưu trữ, trưng bày điện ảnh và tạp chí lịch sử minh họa trên cùng sáu shot.
- **Rationale:** Giữ chức năng của từng shot để so phân cấp, vật liệu và tương phản giữa chương; Owner chọn sau khi xem.
- **Authority:** D-215, blueprint khóa qua SRC-586 và yêu cầu của Owner ngày 2026-12-12.

### 4.2 Execution plan

| Bước | Đích | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Gói thử EP-01 | Dựng sáu bố cục theo mỗi hướng từ ảnh trong manifest | 18 khung |
| 2 | Trang so sánh và tracking | Đối chiếu ở kích thước điện thoại, ghi ưu nhược và cập nhật mốc | Gói sẵn để Owner chọn hướng |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Dùng lại ảnh đã duyệt. Chi tiết thiếu nguồn có thể trình bày bằng nhãn tiếng Anh, như nhánh Type 50 và ảnh hưởng MAT-49.
- **Stop conditions:** Chọn hướng mỹ thuật, đổi quyết định cấp ngách hoặc cập nhật gói v2.0 phải qua bước Owner chọn; nếu thiếu quyền tư liệu thì loại ảnh đó khỏi mẫu.

## 5. Output

| File hoặc nơi | Thay đổi |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/` | Khung và trang so sánh |
| `TRACKING.md`, board và index | Ghi bản thử và quyết định cần Owner |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu chức năng theo 01, 03 và sáu hàng 06 | Cùng phạm vi và nhiệm vụ | Sáu hàng theo 06 v2.0, đối chiếu bằng mắt ngày 2026-12-12 | Pass |
| 2 | Đếm ảnh, kiểm kích thước, mở trang và rà ở chiều rộng 390 px | 18 ảnh, đủ sáu hàng | 18 ảnh 1280 × 720 và 6 ảnh mốc, 24 liên kết ảnh hợp lệ, xem mẫu ở chiều rộng 390 px | Pass |
| 3 | Đối chiếu với manifest và diff; chạy `python .github/scripts/status_page.py`, sau đó `python .github/scripts/check_docs.py` | Các điều kiện còn nguyên | Đối chiếu danh mục nguồn trong gói so sánh, ảnh lớn nhất 283.683 byte; kiểm cấu trúc tài liệu và diff | Pass |

- **Independent review:** QG-7 áp dụng sau khi tích hợp hướng đã chọn vào gói tiền kỳ. Lượt này nộp ba phương án để so.

## Notes

Đã dựng [gói đối chiếu](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/README.md). Đề xuất C làm hướng chính cho tập. Owner chọn hướng trước khi thay 06 và preview v2.0. QG-7 và HG-2 còn chờ.
