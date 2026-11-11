# EPIC-006M — Video thử 05: "Một cái hầm ở Đức Phổ", tư liệu lưu trữ, câu mời bình luận tinh tế (D-054)

**Status:** 🟡 In progress
**Source:** [D-052](../../../../Docs/Decisions/D-052_amn8-video05-duc-pho-tunnel.md), [D-051](../../../../Docs/Decisions/D-051_amn8-public-domain-archive-for-vietnam-wartime.md), [D-049](../../../../Docs/Decisions/D-049_amn8-cta-ab-test.md)
**Risk:** 🟠
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** D-051
**Who:** Trợ lý làm dữ kiện, kịch bản, hình, dựng; owner tạo giọng, ghi giờ phần mình, duyệt, đăng

---

## 1. Context and problem
Phép thử đầu tiên của hướng 3: chủ đề Việt Nam thời chiến bằng ảnh lưu trữ miền công cộng (R-14, R-16, R-17), giọng trung lập, hai phía nguồn.

## 3. Acceptance criteria
- [x] 1. Dữ kiện F-n có nguồn hai phía (SRC-311 phía Việt, SRC-307 và SRC-312 phía Mỹ); trang catalog gốc của NARA đối chiếu cho hai ảnh (PB-8, PB-12, PB-30).
- [ ] 2. Kịch bản S-2 xong, tự kiểm hai lăng kính (D-041), không nói hầm trong ảnh là hầm Sầu Đâu hay Củ Chi (PB-8, PB-29); owner duyệt. (Bản 0.2 đã tự kiểm hai vòng; chờ owner duyệt.)
- [ ] 3. Bản dựng đạt kiểm bản dựng và kiểm trước khi đăng; owner nghiệm thu trên điện thoại.
- [ ] 4. Giờ owner và giờ máy ghi ở `Results.md` (KPI-7, R-18).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/duc-pho-tunnel-1967/` | Thư mục video 05 |

## Resume (optional; while unfinished)
- **Last verified (2026-11-11):** owner đã duyệt kịch bản và gửi giọng tiếng Anh (69,7 s) và tiếng Việt (80,5 s); phụ đề tiếng Anh `clips/VA-10_subtitles.srt`; bản cuối tiếng Anh `final/amn8-05-duc-pho-tunnel-en-v2.mp4` (74,33 s, 25,2 MiB, −14,8 LUFS, không C2PA, sha256 `2e2a78ad96c3`), kiểm bản dựng đã ghi ở Results §2b; `Publish-Pack.md` có bình luận nguồn (D-053), `prepublish.py` PP-3, PP-10, PP-12, PP-13 đạt.
- **Unchecked:** owner xem bản tiếng Anh trên điện thoại; bản Việt (phụ đề, dựng với chữ tiếng Việt, `Publish-Pack_vi.md`, đăng TikTok theo D-048); số phút đọc của owner; tiêu chí 3, 4.
- **Blocker:** chờ owner xem bản tiếng Anh.
- **Next action:** gửi owner bản tiếng Anh; làm bản Việt: `make_srt.py` từ `vi/S2_script_vi.md` và `vi/clips/VA-10_voice_vi.mp3`, tham số hóa `segments.py` cho chữ tiếng Việt, dựng `vi/final/`, kiểm bản dựng, `Publish-Pack_vi.md`.
