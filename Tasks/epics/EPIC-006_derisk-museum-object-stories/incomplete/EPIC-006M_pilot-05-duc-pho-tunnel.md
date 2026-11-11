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
- **Last verified (2026-11-11):** S-2 bản 0.3 (khoảng 185 từ) đã tự kiểm hai vòng và kiểm một review ngoài do owner gửi (D-041); catalog NARA đối chiếu cho VA-01 và VA-02; VA-01 là bản quét 3.000 px của owner; `strip_voice_tags.py` và `check_docs.py` đạt.
- **Unchecked:** tiêu chí 2 (owner duyệt), 3, 4; VA-04 chưa đối chiếu catalog gốc.
- **Blocker:** không; chờ owner duyệt kịch bản.
- **Next action:** sau khi owner duyệt: viết `examples/amn8-05/segments.py` (VA-01 làm cảnh mở, cắt bỏ viền đen và vạch phim), dựng mẫu và bản ghép không tiếng, ghi số phút đọc kịch bản của owner ở Results §1, owner tạo giọng AI (D-025), SRT, bản cuối, `review-video`, Publish-Pack.
