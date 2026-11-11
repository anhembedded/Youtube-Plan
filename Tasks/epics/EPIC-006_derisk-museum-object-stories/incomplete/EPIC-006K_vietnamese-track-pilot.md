# EPIC-006K — Video tiếng Việt đầu tiên: bản tiếng Việt của một video, đo giờ biên, đăng TikTok

**Status:** 🟡 In progress
**Source:** [D-048](../../../../Docs/Decisions/D-048_amn8-vietnamese-track-tiktok.md)
**Risk:** 🟡 — thêm giờ của owner (C3); TikTok không phải nguồn tiền ở Việt Nam (C8)
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** video nguồn đã có brief, dữ kiện và hình (đề xuất video 02)
**Who:** Trợ lý viết kịch bản tiếng Việt, dựng, làm bộ chữ đăng; owner chọn giọng và thu hoặc tạo giọng, nghiệm thu, tạo tài khoản TikTok, đăng

---

## 1. Context and problem
Owner thêm một bản tiếng Việt cho TikTok (D-048). Chưa biết giờ biên của một ngôn ngữ nữa (KPI-7, R-18) và phản ứng của người xem Việt; mục đích chưa nêu (Q-019).

## 3. Acceptance criteria
- [x] 1. Owner chọn video nguồn và giọng (D-048); không tạo tài khoản hay chi tiền thay owner (C7). *(Video 02 `namban-screen-2026`; owner chốt toàn ngách AMN-8 dùng giọng AI và gửi `clips/VA-03_voice_vi.mp3` ngày 2026-11-11).*
- [x] 2. `vi/S2_script_vi.md`: viết lại theo giọng kênh (D-034), cùng mã SC và VA, mỗi dữ kiện truy về F-n (CH-7), bảng tên riêng có lựa chọn Hán Việt hay tên gốc; tự kiểm hai lăng kính như kịch bản tiếng Anh ([Video-Workflow bước 3](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md); kiểm độc lập tạm dừng, D-041). *(Bản 0.2 đã tiếp thu góp ý đọc thành tiếng của owner, đạt `check_vi.py` 0 FLAG).*
- [ ] 3. Giọng và phụ đề SRT tiếng Việt từ chữ của kịch bản; bản dựng `vi/final/` đạt kiểm bản dựng (loudness, thẻ màu, chữ có dấu không lỗi, chữ không đè mặt); owner nghiệm thu trên điện thoại. *(Đã xong `vi/VA-09_subtitles_vi.srt`, bản dựng `v4` `sha256: c5be7da99e9e` kèm thẻ cuối 2 lớp tách rõ chất liệu/kích thước/biên tập độc lập & âm kết `SFX-07` đạt `review-video` 0/0/0; chờ owner kiểm trên điện thoại).*
- [ ] 4. Giờ owner và giờ máy của bản tiếng Việt ghi ở `vi/Results.md`, tách bản tiếng Anh (KPI-7, R-18); không ước tính thay số đo.
- [ ] 5. Owner đăng TikTok theo `vi/Publish-Pack_vi.md`; sau 7 ngày ghi số đo ở `vi/Results.md`; không gộp vào KPI-6 của bản tiếng Anh (D-046).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/<video>/vi/` | Kịch bản, giọng, bản dựng, bộ chữ đăng, số đo tiếng Việt |
| [Video-Workflow §5](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) | Sửa theo giờ biên đo được |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** đã xuất bản dựng tiếng Việt `v4` cho Video 02 (`namban-screen-2026/vi/final/amn8-02-namban-screen-vi-v4.mp4`, `sha256: c5be7da99e9e`, `46,8 MiB`, `121,20 s`, ảnh `6800 px` HIRES, thẻ cuối 2 lớp tách rõ chất liệu/kích thước `Mỗi tấm: 146,7 × 337,2 cm (cao × rộng)` / `Nghiên cứu & biên tập: Objects of Asia` / `Giọng đọc: AI`, âm kết `SFX-07` `'linger'`), đạt `segments_vi.py check` + `review-video` (`0` lỗi kỹ thuật). Ngoài ra đã viết sẵn nháp `vi/S2_script_vi.md` cho Video 01 (`dong-duong-planetary-deity-2026`) chờ owner duyệt và gửi giọng.
- **Unchecked:** phần nghiệm thu trên điện thoại của tiêu chí 3, tiêu chí 4 (báo giờ owner), tiêu chí 5 (đăng TikTok + đọc số liệu ngày 7).
- **Blocker:** chờ owner kiểm bản cắt `v4` trên điện thoại, báo số phút làm (`KPI-7`), và đăng TikTok (tài khoản do owner tạo, `C7`).
- **Next action:** nhận phản hồi/số phút của owner sau khi xem `amn8-02-namban-screen-vi-v4.mp4` trên điện thoại; nếu đạt, chạy `publish-video` handoff TikTok theo `vi/Publish-Pack_vi.md`.
