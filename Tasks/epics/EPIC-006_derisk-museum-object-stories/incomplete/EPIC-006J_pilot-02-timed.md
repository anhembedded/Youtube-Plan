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
- [ ] 4. Đăng sau khi owner nghiệm thu bản dựng (D-038, thay phần chờ của D-032).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/` | Thư mục video 02 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-07):** owner xem v1 (cắt nhảy, SRC-242) và v2 (zoom ra vào chóng mặt, quỹ đạo lệch, SRC-243); bản v3 `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/final/amn8-02-namban-screen-v5.mp4` (VA-11): mỗi cận cảnh một lần zoom thẳng từ toàn cảnh, chi tiết xa thì cắt về toàn cảnh (AX-12, PB-27); 120,7 giây, −14,6 LUFS, BT.709, 46 MB, không C2PA; `check` đạt trên 11 cảnh. v4: SC-6 zoom vào tàu Bồ Đào Nha, màu nhạt dần ở "were barred" thay nền mờ 6 giây (SRC-244); SC-7 trên cả cặp. Đã gửi owner xem. v5: rọi sáng chi tiết (PB-28, owner duyệt SRC-246). Âm thanh: owner chọn tiếng động tự tạo (D-039, SRC-247). v6 (chưa đưa vào repo): SC-1 giữ toàn cảnh, zoom ở "Here they are" (SC-2); 12 tiếng động; đang chờ kiểm độc lập (Sonnet) rồi mới gửi owner bản cuối.
- **Unchecked:** tiêu chí 3 (giờ owner xem bản dựng và đăng), 4.
- **Next action:** sửa lỗi chặn từ kiểm độc lập của v6, đưa bản cuối vào `final/`, gửi owner; owner xem trên điện thoại, góp ý theo danh sách nghiệm thu (Editor-Brief §8 của video 01 dùng làm mẫu); ghi số phút xem và số vòng sửa vào Results §1. Sửa thì dựng lại cảnh đổi (`segments.py <out> N srt=… voice=… final=… tail=3`). Nghiệm thu xong: owner đăng ngay (D-038).
- **Đăng:** ngay khi owner nghiệm thu bản dựng (D-038 thay phần chờ của D-032); giữ khung giờ đăng như video 01.
