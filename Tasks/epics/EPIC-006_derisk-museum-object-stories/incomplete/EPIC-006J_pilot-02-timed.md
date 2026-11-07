# EPIC-006J — Video thử 02: làm theo quy trình đã viết, ghi giờ từng khâu (KPI-7)

**Status:** 🟡 In progress
**Source:** [D-032](../../../../Docs/Decisions/D-032_amn8-second-pilot-timed.md)
**Risk:** 🔴
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** EPIC-006A (danh sách hiện vật); đăng chờ EPIC-006E tiêu chí 2
**Who:** Trợ lý làm kịch bản, hình, dựng; owner tạo giọng, ghi giờ phần mình, duyệt, đăng

---

## 1. Context and problem
Video thử 01 không có số giờ làm (PB-13 Not met). Gate 3 và Plan cần KPI-7 thật (C3).

## 3. Acceptance criteria
- [x] 1. Owner chọn hiện vật trong [S-1](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/S1_object-shortlist.md), khác dạng chuyện với video 01 (R-16). Xong: số 11, bình phong Nhật "Người man di phương Nam đến" (Cleveland 1960.193), owner: *"OK chọn số 11"* (SRC-218).
- [ ] 2. Làm theo [quy trình video](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md): brief có PB, kịch bản có SC và VA, kiểm độc lập, owner duyệt kịch bản (C7).
- [ ] 3. Giờ từng khâu của owner và thời gian máy chạy ghi ở `Results.md` của video 02 (KPI-7, R-18); không ước tính thay số đo.
- [ ] 4. Chưa đăng tới khi KPI-1 đến KPI-4 của video 01 đã ghi (D-032).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/` | Thư mục video 02 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-07):** [kịch bản S-2](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/S2_facts-and-script.md) 0.3: kiểm độc lập lần 1 chưa đạt (đã sửa), lần 2 đạt cho owner (§10); khối giọng 2.026 ký tự, kiểm thẻ đạt. Đã gửi owner duyệt.
- **Unchecked:** tiêu chí 2 (owner duyệt kịch bản), 3, 4.
- **Next action:** chờ owner duyệt lời đọc (§2), số phút đọc duyệt, chọn văn phong ở [Văn phong của kênh](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Tone-Discover.md) (lời đọc giữ lại tới khi chọn); dấu hiệu tin cậy đã duyệt (D-033) ở [Dấu hiệu tin cậy](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Trust-Signals.md) (thẻ hiện vật, dòng "Real museum photograph", khối mô tả, bình luận ghim, trang giới thiệu, C2PA); ghi số phút vào Results §1, câu duyệt vào một decision record. Sau khi duyệt: owner tạo giọng theo §4 (hỏi số phút, số lần tạo lại, credit); song song trợ lý làm VA-04 (bản đồ Nhật Bản), VA-06 (thẻ đường đi) và mẫu dựng theo `segments.py` của video 01.
- **Không được:** đăng video 02 trước khi EPIC-006E ghi xong KPI của video 01 (sớm nhất 2026-11-14).
