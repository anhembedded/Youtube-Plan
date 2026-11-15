# EPIC-013G — Ghi giá trị vào gói AMN-8 và AMN-13, dựng thử, owner duyệt

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A đến EPIC-013E (EPIC-013F nếu đã có)

---

## 1. Context and problem

### 1.1 Context
Giá trị đã đề xuất: AMN-8 ở [PRO-003 mục 4](../../../proposal/PRO-003.md), AMN-13 ở [PRO-004 mục 4](../../../proposal/PRO-004.md). `pack.json` của AMN-13 đang giữ bảng màu nền tối của D-110 để phụ đề đọc được ([D-112](../../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md) mục 2.4); khi `subtitle_text`, `subtitle_stroke` có (EPIC-013A) thì đổi.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã mới chưa có giá trị thật nên chưa thấy bằng mắt | Giá trị nằm ở hai ngách, ngoài mã | D-111, D-112 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một video mẫu mỗi ngách dựng ra đúng hình mẫu đã duyệt | Owner xem trên máy và duyệt (không có số đo khác) | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `pack.json` của AMN-8 và AMN-13 ghi khối `theme` mới và vai trò chữ; `video-check` qua. (O3, PB-48)
- [ ] 2. Video cuộn Nam tuần (AMN-8) và một cảnh mẫu của video Vịnh Bắc Bộ (AMN-13) dựng thử, ảnh khung đối chiếu hình mẫu. (O3, PB-48)
- [ ] 3. Script tạm `museum_plates.py` (ba đồ họa chuỗi ảnh) được thay bằng đồ họa của bộ công cụ nơi đã có (E, F), hoặc ghi rõ cái còn lại. (O3, PB-48)
- [ ] 4. Owner duyệt. (O3, PB-48)

## 4. Approach
Việc cuối của epic; làm khi các task trước xong.

## 5. Output
`Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`, `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json`, khung đối chiếu trong thư mục video.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
