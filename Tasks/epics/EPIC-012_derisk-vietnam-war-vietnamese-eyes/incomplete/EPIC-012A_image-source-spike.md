# EPIC-012A — Spike nguồn hình và nguồn kiểm chứng cho mười chủ đề (A25)

**Status:** 🟡 In progress
**Source:** Gate 2 của AMN-13 ([D-092](../../../../Docs/Decisions/D-092_amn13-gate2-pass-to-derisk.md))
**Risk:** 🔴 — Không có hình và nguồn kiểm chứng có quyền rõ thì ngách không làm được video (R-29, A25)
**Size:** M
**Epic:** [EPIC-012](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem
A25: mỗi chủ đề kể được trong video bằng ảnh và hồ sơ có quyền rõ, không dùng tư liệu UCI (D-090), không cảnh đồ họa. Chưa biết bao nhiêu chủ đề đạt.

## 2. Evaluation criteria
[Discover AMN-13](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Discover.md): CR-34 (quyền của nguồn), CR-35 (hình không cần dữ liệu khó), CR-23 (kho nguồn), A25, R-29, R-32. Time-box: một buổi làm việc của trợ lý.

## 3. Acceptance criteria
- [ ] 1. Mười chủ đề ứng viên (từ đo SRC-350 và hồ sơ Cục Lưu trữ Quốc gia Mỹ), mỗi chủ đề có: nguồn hình đã đọc điều kiện quyền (A25, R-29), nguồn kiểm chứng độc lập (hồ sơ gốc hay nghiên cứu), và nhận xét có cảnh đồ họa không (R-32).
- [ ] 2. Mỗi chủ đề được đánh dấu "đủ nguồn", "thiếu hình", "thiếu kiểm chứng" hay "bị loại" kèm lý do; chủ đề không đạt không bị ép (A25 có thể là False).
- [ ] 3. Đề nghị chủ đề đầu cho owner, với lý do; kết quả ghi vào Discover AMN-13 và A25.
- [ ] 4. Không dùng tư liệu UCI; mọi nguồn chưa đọc được ghi rõ là chưa đọc.

## 4. Approach
Tìm trong nguồn có quyền rõ trước: Cục Lưu trữ Quốc gia Mỹ (SRC-352), hồ sơ công khai; đọc điều kiện từng bản ghi; nguồn kiểm chứng ưu tiên tài liệu gốc.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/S1_image-source-spike.md` | Bảng mười chủ đề và kết quả |
| `Docs/README.md` §6 | Cập nhật A25 |

## 6. Verification
`python3 .github/scripts/check_docs.py`; không có tư liệu UCI trong kết quả.

## Resume
Cập nhật 2026-11-13. **Kết quả vòng 1:** [S-1](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/S1_image-source-spike.md): mười chủ đề, sáu chủ đề đủ hình hay tài liệu và kiểm chứng; đề nghị chủ đề đầu là Vịnh Bắc Bộ 1964, dự phòng Sài Gòn 1975. **Tiêu chí 1 chưa đạt:** điều kiện quyền từng bản ghi chưa đọc, vì DocsTeach và catalog.archives.gov trả HTTP 403 hoặc rỗng với công cụ của trợ lý. **Chặn:** owner mở catalog xem "Use Restriction(s)" (hoặc cách đọc khác). **Việc kế:** (1) owner chọn chủ đề đầu; (2) tìm nguồn phía Việt Nam cho chủ đề đó (tài liệu tiếng Việt có quyền rõ); (3) khi đọc được quyền, ghi kết luận A25 và đóng spike.
