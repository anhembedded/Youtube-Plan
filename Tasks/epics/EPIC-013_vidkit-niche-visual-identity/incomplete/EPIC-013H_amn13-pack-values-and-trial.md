# EPIC-013H — AMN-13: ghi giá trị vào gói, dựng thử, owner duyệt (phiên của ngách AMN-13 làm)

**Status:** 🟡 In progress
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A đến EPIC-013E (EPIC-013F nếu đã có); làm bởi phiên đang giữ ngách AMN-13, không phải phiên viết mã bộ công cụ

---

## 1. Context and problem

### 1.1 Context
Giá trị đã đề xuất ở [PRO-004 mục 4](../../../proposal/PRO-004.md). `pack.json` của AMN-13 đang giữ bảng màu nền tối của D-110 để phụ đề đọc được ([D-112](../../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md) mục 2.4); khi `subtitle_text`, `subtitle_stroke` có (EPIC-013A) thì đổi.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã mới chưa có giá trị thật nên chưa thấy bằng mắt | Giá trị nằm ở hai ngách, ngoài mã | D-111, D-112 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một video mẫu mỗi ngách dựng ra đúng hình mẫu đã duyệt | Owner xem trên máy và duyệt (không có số đo khác) | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `pack.json` của AMN-13 ghi khối `theme` mới và vai trò chữ; nền sáng hồ sơ hoặc nền tối đã chọn có phụ đề đọc được; `video-check` qua. (O3, PB-48)
- [ ] 2. Một cảnh mẫu của video Vịnh Bắc Bộ dựng thử, ảnh khung đối chiếu hình mẫu PRO-004. (O3, PB-48)
- [ ] 3. Đồ họa tạm của ngách được thay bằng đồ họa của bộ công cụ nơi đã có (D, E, F), hoặc ghi rõ cái còn lại. (O3, PB-48)
- [ ] 4. Owner duyệt. (O3, PB-48)

## 4. Approach
Việc cuối của epic; làm khi các task trước xong.

## 5. Output
`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json`, khung đối chiếu trong thư mục video.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
- **Làm xong (2026-11-15):** (1) `pack.json` của AMN-13 ghi khối `theme` theo PRO-004 (giấy `[228,223,211]`, mực `[28,27,25]`, bốn màu loại nguồn, `card_style` `label`, `corner_radius` 0, `panel_opacity` 1.0, `pulse` false, `subtitle_text` và `subtitle_stroke` tách khỏi `text`) và khối `fonts` (Source Serif 4 cộng Be Vietnam Pro, như AMN-8, D-111). (2) `video-check` của VP-005 nạp được gói, không báo khóa lạ; hai lỗi còn lại là thiếu giọng và phụ đề, việc của owner (D-055). (3) Dựng thử bằng bộ công cụ từ gói thật: mười hai khung 1920 × 1080 và 1080 × 1920 trong [theme-trial](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/README.md); nội dung các khung lấy từ nguồn đã có của video (SRC-411, SRC-412, `VA-20`, Hanyok, báo *Nhân Dân* 2004, VOV 2025).
- **Lý do chọn nền (D-112 mục 2.4):** khung video giữ nền tối `[15,18,22]`, phụ đề chữ kem `[245,242,234]` viền gần đen `[12,14,18]`, vì phụ đề nằm trên ảnh tư liệu đen trắng, bản đồ và nền tối; giấy báo chỉ xuất hiện trên các thẻ, và thẻ tự mang chữ mực. Chưa dựng thử phụ đề trên khung thật vì thiếu giọng. 🟡 Màu nhấn `accent` `[214,148,104]` (gỉ sáng) là màu **suy ra** từ HỒ SƠ `#8C4A2F` cho dễ đọc trên nền tối, chưa phải giá trị của PRO-004; owner xem rồi chốt.
- **Lệch so với ảnh mẫu PRO-004 ([C4](../../../proposal/PRO-004_assets/C4_card-family.jpg), [C2](../../../proposal/PRO-004_assets/C2_gulf-plate.jpg)):**
  1. Thẻ nguồn (`source-tag`): màu huy hiệu đúng bốn loại (xanh mực, nâu gỉ, xám phim, xanh lục xám), nhưng nước xuất xứ nằm **ngoài** huy hiệu và tô màu nhấn, còn mẫu ghi "LỜI KỂ · VIỆT NAM" trong một huy hiệu; chi tiết nguồn là chữ mực thường, mẫu là chữ có chân đậm tô màu loại nguồn kèm dòng nghiêng và vạch dưới; thẻ nhỏ, không đủ cỡ thẻ của mẫu.
  2. Thẻ thông tin và dòng định vị (`dateline`): có vạch dọc màu nhấn bên trái (mẫu chỉ có viền mực mảnh quanh thẻ); chữ dòng định vị in hoa giãn chữ.
  3. Thang thời gian kiểu thước: mốc sự kiện tô màu nhấn, không theo màu loại nguồn; khung giấy lệch trái (lề phải rộng hơn lề trái) ở 1920 × 1080.
  4. Bản đồ: đường biên giới vẽ **nét liền** dù `border_policy` là `dashed` (mẫu C2: nét đứt); mốc địa danh màu nhấn, mẫu là vòng mực.
- **Lỗi của bộ công cụ thấy ở khung thử, không sửa (nhiệm vụ không cho sửa mã `tools/vidkit`), chuyển cho phiên viết mã:**
  - Hai trong ba lỗi đã biết ở Resume của EPIC-013G thấy lại: chữ in hoa giãn chữ lệch dòng (huy hiệu nguồn, dòng định vị, chân trang thang) và tấm bản đồ ở khung ngang (tiêu đề bị cắt ở mép phải, bản đồ tràn ra ngoài khung giấy về phía trái và trên). Lỗi thứ ba, chú thích vùng im lặng của thang đè chân trang, chưa thử vì khung thử không có vùng im lặng.
  - **Mới:** `map-journey` kiểu tấm bản đồ do `project` dựng (`MapPlate` trong `layer_factories.py`) **không truyền nguồn dữ liệu bản đồ** (`map_source`), nên trong một cảnh thật tấm bản đồ không vẽ đất liền, bờ biển hay biên giới (kết luận từ việc đọc mã: `_draw_land` thoát sớm khi không có nguồn; chưa dựng một cảnh thật để thấy); khung thử phải tự nạp `CachedNaturalEarthSource`.
  - **Mới:** dòng định vị ở khung dọc 1080 × 1920 bị cắt ở mép phải (chữ dài không xuống dòng); ghi chú sự kiện cuối của thang ("VOV gọi là cái cớ") bị cắt ở mép phải cả hai khung; ở khung dọc thang và thẻ bị co nhỏ vì khung tham chiếu 1920 × 1080 (AMN-13 là video ngang nên khung dọc chỉ để kiểm).
  - Ghi chú, không phải lỗi: `InfoCard` dựng trực tiếp nhận `'---'` như chữ thường, chỉ `CardLine('', 'rule')` ra vạch kẻ; bộ dựng `scenes.json` tự đổi `'---'` (hàm `card_line`).
- **Chưa làm:** tiêu chí 3 (thay đồ họa tạm bằng đồ họa của bộ công cụ): thang thời gian thay được sau khi sửa lỗi thang; bản đồ thay được sau khi `map-journey` nhận nguồn dữ liệu và sửa cắt tiêu đề; hiện video Vịnh Bắc Bộ vẫn dùng bản đồ `VA-60` đến `VA-62` vẽ bằng `maps_zoom.py` (D-108). Tiêu chí 4: owner xem [theme-trial](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/README.md) và duyệt hay chỉnh `pack.json`; chưa ghi "đã duyệt".
- **Việc kế tiếp:** (1) owner xem mười hai khung; (2) phiên viết mã sửa các lỗi trên (đặc biệt `map_source`); (3) dựng thử phụ đề trên khung thật khi có giọng; (4) sau cùng một lượt đọc riêng của phiên khác (D-070).
