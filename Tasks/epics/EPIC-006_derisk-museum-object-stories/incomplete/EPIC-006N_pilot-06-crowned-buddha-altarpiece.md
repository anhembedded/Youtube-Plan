# EPIC-006N — Video thử 06: "Khám thờ Đức Phật đội vương miện" (`1942.149`), tượng đồng Angkor tìm thấy gần TP.HCM

**Status:** 🟡 In progress
**Source:** [D-056](../../../../Docs/Decisions/D-056_amn8-video06-crowned-buddha-altarpiece.md), [D-053](../../../../Docs/Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-055](../../../../Docs/Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** D-056
**Who:** Trợ lý làm brief, dữ kiện, kịch bản song ngữ, hình, dựng; phiên riêng kiểm 2 lăng kính; owner đọc to, duyệt, tạo giọng, ghi giờ, đăng

---

## 1. Context and problem
Mở mạch tượng đồng cổ phát hiện tại Việt Nam (`VN-08`, Cleveland `1942.149`, ngoại lệ hẹp cho `S-1` theo [D-056](../../../../Docs/Decisions/D-056_amn8-video06-crowned-buddha-altarpiece.md)) để thử kể câu chuyện biểu tượng học Mật tông Angkor thế kỷ 12 với giọng trang trọng (`CH-7`, `CH-8`) và đổi dạng chuyện hoàn toàn sau Video 05 (`R-16`).

## 3. Acceptance criteria
- [ ] 1. Brief & bảng dữ kiện `F-n` hoàn chỉnh dựa trên `SRC-322` (CMA `1942.149`), `SRC-323` (CMA Handbook 1958 + Freer `F1937.29a-d` Biên Hòa), `SRC-324` (`1970.63`), nêu rõ nguồn gốc Angkor Wat tìm thấy gần TP.HCM (`PB-8`, `R-15`).
- [ ] 2. Kịch bản song ngữ Anh–Việt (`D-053`, `D-055`) được biên tập lời kể cho tai, kiểm độc lập bởi phiên riêng tối đa 2 vòng không còn lỗi chặn, owner đọc to và duyệt cả hai bản.
- [ ] 3. Bản dựng cuối Anh (`YouTube/Reels`) và Việt (`TikTok`, `D-048`) đạt kiểm `segments.py check`, `review-video` (`0` FLAG, `CS-007` không che mặt tượng, `CH-9` thẻ 2 lớp, `SFX-07` cuối), `prepublish.py` (`PP-1`..`PP-13`), và owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ làm từng khâu của owner và giờ máy ghi tại `Results.md` (`KPI-7`, `R-18`).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/` | Thư mục Video 06 (brief, dữ kiện, kịch bản Anh & Việt, ảnh, bản dựng, Publish-Pack, Results) |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** đã hoàn tất `Pilot-Brief.md`, bảng `F-1`..`F-8`, kịch bản song ngữ `S2_facts-and-script.md` (`bản 0.3`, `224` từ) & `vi/S2_script_vi.md` (`bản 0.3`), kiểm máy `check_vi.py` / `check_narration.py` / `check_docs.py` đều `0` lỗi, và vượt qua vòng 2 kiểm độc lập 2 lăng kính (`88428131`: `0` lỗi chặn, `0` mức cao).
- **Unchecked:** tiêu chí 2 phần đọc to & duyệt của owner (`D-055`); tiêu chí 3 (dựng mẫu, giọng, SRT, bản cuối, nghiệm thu); tiêu chí 4 (báo giờ `KPI-7`).
- **Blocker:** chờ owner đọc to và duyệt kịch bản `bản 0.3` (Anh & Việt).
- **Next action:** nhận góp ý đọc to hoặc xác nhận duyệt + số phút đọc kịch bản từ owner (`D-055`), sau đó thực hiện `D-047` tìm thêm tư liệu bổ sung khớp kịch bản, dựng mẫu `examples/amn8-06/segments.py` và chuyển sang tạo giọng.

