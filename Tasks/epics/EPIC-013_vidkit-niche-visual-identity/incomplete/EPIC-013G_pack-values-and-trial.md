# EPIC-013G — AMN-8: ghi giá trị vào gói, dựng thử, owner duyệt (phiên của ngách AMN-8 làm)

**Status:** 🟡 In progress
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A đến EPIC-013E (EPIC-013F nếu đã có); làm bởi phiên đang giữ ngách AMN-8

---

## 1. Context and problem

### 1.1 Context
Giá trị đã đề xuất ở [PRO-003 mục 4](../../../proposal/PRO-003.md). AMN-13 có task riêng, [EPIC-013H](EPIC-013H_amn13-pack-values-and-trial.md).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã mới chưa có giá trị thật nên chưa thấy bằng mắt | Giá trị nằm ở hai ngách, ngoài mã | D-111, D-112 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một video mẫu mỗi ngách dựng ra đúng hình mẫu đã duyệt | Owner xem trên máy và duyệt (không có số đo khác) | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `pack.json` của AMN-8 ghi khối `theme` mới và vai trò chữ; `video-check` qua. (O3, PB-48) — đã ghi 2026-11-15; `video-check` của video Đông Sơn (VP-001, VP-002) qua; kiểm tra module của gói qua
- [ ] 2. Video cuộn Nam tuần dựng thử, ảnh khung đối chiếu hình mẫu PRO-003. (O3, PB-48) — một phần: năm khung thử 1920 × 1080 dựng từ gói thật ([theme-trial](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/theme-trial/G1_info-card.jpg)); cả video chờ giọng và bản Việt duyệt
- [ ] 3. Script tạm `museum_plates.py` (ba đồ họa chuỗi ảnh) được thay bằng đồ họa của bộ công cụ nơi đã có (E, F), hoặc ghi rõ cái còn lại. (O3, PB-48)
- [ ] 4. Owner duyệt. (O3, PB-48)

## 4. Approach
Việc cuối của epic; làm khi các task trước xong.

## 5. Output
`Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`, khung đối chiếu trong thư mục video.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
- **Làm xong (2026-11-15):** gói AMN-8 ghi khối `theme` (PRO-003 mục 4) và `fonts` (Source Serif 4 cộng Be Vietnam Pro, D-111); nạp được; năm khung thử 1920 × 1080 dựng từ gói thật bằng bộ công cụ ([theme-trial](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/theme-trial/G1_info-card.jpg)).
- **Đạt:** thẻ thông tin, thẻ câu hỏi, thẻ kết ra đúng kiểu nhãn bảo tàng phẳng, vạch vàng, chữ có chân (G1 đến G3); thang thời gian kiểu thước ra thước, đoạn đứt, vùng gạch chéo (G4).
- **Lỗi của bộ công cụ thấy ở khung thử (không phải lỗi của gói), chuyển cho phiên viết mã:**
  1. Chữ in hoa giãn chữ (`caps_tracking`) vẽ ô chữ lệch dòng: chữ có dấu cao (Â, Ả, Ỏ) và dấu chấm của "FIG." bị hạ hoặc nâng khỏi đường cơ sở ([G6](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/theme-trial/G6_caps-defect-zoom.jpg)).
  2. Thang thời gian: dòng chú thích của vùng im lặng đè lên dòng chân trang ([G4](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/theme-trial/G4_ruler-timeline.jpg)).
  3. Tấm bản đồ ở khung ngang: tiêu đề bị cắt ở mép phải, nhãn thành phố chồng nhau, bản đồ lệch trái ([G5](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/theme-trial/G5_map-plate-defect.jpg)); bản dọc có ảnh vàng nên chưa thấy.
- **Chưa làm:** tiêu chí 3 (thay `museum_plates.py` bằng đồ họa của bộ công cụ): thang thời gian thay được sau khi sửa lỗi 1 và 2; bản đồ thay được sau khi sửa lỗi 3, trong lúc đó giữ ảnh tĩnh `VA-05`. Tiêu chí 4: owner duyệt khung thử.
- **Việc kế tiếp:** (1) owner xem năm khung thử và duyệt hoặc chỉnh giá trị trong `pack.json`; (2) phiên viết mã sửa ba lỗi trên; (3) dựng thử cảnh có thẻ và thang trong video cuộn Nam tuần khi có giọng.
