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
Cập nhật 2026-11-13. Owner chọn chủ đề đầu là Vịnh Bắc Bộ 1964 ([D-093](../../../../Docs/Decisions/D-093_amn13-first-topic-gulf-of-tonkin.md)). **Đã có:** nguồn Việt (SRC-366 đến SRC-371: báo Nhân Dân, VnExpress, VOV1, Báo Quảng Ninh, đính chính của Moïse) và [bản trình bày nháp](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Tonkin-Treatment.md). **Tiêu chí 1 vẫn chưa đạt:** điều kiện quyền từng ảnh và tài liệu Mỹ chưa đọc (DocsTeach, catalog trả 403 hoặc rỗng): owner mở catalog xem "Use Restriction(s)". **Việc kế:** (1) đọc nguồn Mỹ (bài Hanyok, trang NSA, hồ sơ Hải quân) cho ngày 2 và 4/8; (2) owner xem quyền từng bản ghi; (3) kết luận A25 và đóng spike; (4) chuyển EPIC-012B (bản yêu cầu PB, bảng dữ kiện F-nn).
