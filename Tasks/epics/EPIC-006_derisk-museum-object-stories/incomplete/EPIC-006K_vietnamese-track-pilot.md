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
- [ ] 1. Owner chọn video nguồn và giọng (D-048); không tạo tài khoản hay chi tiền thay owner (C7).
- [ ] 2. `vi/S2_script_vi.md`: viết lại theo giọng kênh (D-034), cùng mã SC và VA, mỗi dữ kiện truy về F-n (CH-7), bảng tên riêng có lựa chọn Hán Việt hay tên gốc; tự kiểm hai lăng kính như kịch bản tiếng Anh ([Video-Workflow bước 3](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md); kiểm độc lập tạm dừng, D-041).
- [ ] 3. Giọng và phụ đề SRT tiếng Việt từ chữ của kịch bản; bản dựng `vi/final/` đạt kiểm bản dựng (loudness, thẻ màu, chữ có dấu không lỗi, chữ không đè mặt); owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy của bản tiếng Việt ghi ở `vi/Results.md`, tách bản tiếng Anh (KPI-7, R-18); không ước tính thay số đo.
- [ ] 5. Owner đăng TikTok theo `vi/Publish-Pack_vi.md`; sau 7 ngày ghi số đo ở `vi/Results.md`; không gộp vào KPI-6 của bản tiếng Anh (D-046).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/<video>/vi/` | Kịch bản, giọng, bản dựng, bộ chữ đăng, số đo tiếng Việt |
| [Video-Workflow §5](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) | Sửa theo giờ biên đo được |

## Resume (optional; while unfinished)
- **Last verified (2026-11-10):** owner quyết thêm bản tiếng Việt, đăng TikTok (D-048); quy trình hai ngôn ngữ ghi ở Video-Workflow §5.
- **Unchecked:** tiêu chí 1 đến 5.
- **Blocker:** chờ owner chọn video nguồn và giọng; tài khoản TikTok tiếng Việt do owner tạo.
- **Next action:** khi owner chọn, mở `vi/` trong thư mục video nguồn và viết kịch bản tiếng Việt (tiêu chí 2).
