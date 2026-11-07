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
- [x] 2. Làm theo [quy trình video](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md): brief có PB, kịch bản có SC và VA, kiểm độc lập, owner duyệt kịch bản (C7). Xong: bản 0.10, D-037.
- [ ] 3. Giờ từng khâu của owner và thời gian máy chạy ghi ở `Results.md` của video 02 (KPI-7, R-18); không ước tính thay số đo.
- [ ] 4. Chưa đăng tới khi KPI-1 đến KPI-4 của video 01 đã ghi (D-032).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/` | Thư mục video 02 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-07):** owner duyệt kịch bản bản 0.10 ([D-037](../../../../Docs/Decisions/D-037_pilot02-script-approved.md)); 10 phút đọc và duyệt ghi ở Results §1.
- **Unchecked:** tiêu chí 3 (giờ các khâu còn lại), 4.
- **Next action:** owner tạo giọng từ khối §4 của [S-2](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/S2_facts-and-script.md) trên ElevenLabs (giọng Nichalia Schwartz, Eleven v4, khoảng 1.933 credit), lưu `clips/VA-03_voice.mp3`, báo số phút, số lần tạo lại, credit trước và sau. Song song trợ lý làm VA-04 (bản đồ Dejima), VA-06 (thẻ đường đi), VA-07 (hình người so độ lớn), VA-08 (thẻ đối xứng) và mẫu dựng theo `segments.py` của video 01.
- **Không được:** đăng video 02 trước khi EPIC-006E ghi xong KPI của video 01 (sớm nhất 2026-11-14).
