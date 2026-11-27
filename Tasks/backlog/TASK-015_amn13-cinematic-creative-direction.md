# TASK-015 — Where They Stood có chuẩn điện ảnh theo đề tài

**Status:** ✅ Done (2026-11-27)
**Task type:** Design
**Reasoning demand:** Medium — đồng bộ luật biên tập và kỹ thuật áp dụng
**Readiness:** Ready — Owner đã chỉ đạo trực tiếp
**Priority:** P1
**Board:** Ghi hướng điện ảnh của AMN-13 và chuyển công thức giữ chân thành mốc tham khảo.
**Source:** Chỉ đạo Owner “AMN-13 — CINEMATIC CREATIVE DIRECTION”, 2026-11-27
**Risk:** 🟡 — nhịp và cao trào có thể còn bị ép bởi bản sao quy tắc
**Size:** S — cập nhật tài liệu Tầng 0 và bản sắc kênh
**Depends on:** [D-166](../../Docs/Decisions/D-166_amn13-cinematic-creative-direction.md)

## 1. Context and problem

Các đề tài chính trị, dân sự và thể chế cần cách kể theo bằng chứng và theo hệ quả. Luật AMN-13 cũ còn gắn các tiêu chí đạt vào mốc quay lại, cao trào và khoảng lặng.

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Chủ trương của Owner và D-166 | Bản sắc, bằng chứng và nhịp kể | Authoritative | 2026-11-27 |
| CH-7, luật Ngách và Style Guide | Quy tắc và bảng kiểm hiện hành | Reference | `42e5dbe6` |

### 1.4 Scope

- **In-scope:** Tài liệu nhận diện và Tầng 0 của AMN-13.
- **Out-of-scope:** Phim đã duyệt, chuẩn chung và cấu hình dựng.
- **Invariants to preserve:** Sự thật, bản quyền, minh bạch, kiểm kỹ thuật và các cổng Owner.

## 3. Acceptance criteria

- [x] 1. Hướng sáng tạo được ghi tại CH-7 và đồng bộ qua hiến pháp, luật biên tập, chỉ dẫn hình âm và hồ sơ nhận diện. (D-166)
- [x] 2. Có thể chọn nhịp theo đề tài, giữ sự thật, nhãn tư liệu, vùng an toàn, các kiểm tra sản xuất và phê duyệt của Owner. (D-142, D-166)

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu CH-7, bảng gợi ý §3.2, HG-1 và chuẩn kỹ thuật | Chỉ mốc sáng tạo là tùy chọn | Quy tắc đối chiếu theo D-166 | Pass |
| 2 | Đối chiếu ca dân sự và thể chế | Hướng kể có thể linh hoạt mà giữ chứng cứ | Có thể mở bằng tài liệu và hệ quả với dân thường, dùng motif có nhãn và trả lời sớm khi hợp đề tài | Pass |
| 1–2 | `python3 .github/scripts/check_docs.py --diff` | Các tài liệu sửa đổi qua kiểm tra | Kết quả kiểm tra diff | Pass |

- **Independent review:** Not required for this update to the Owner-approved channel direction.

Không sửa phim đã duyệt trong lần đổi chuẩn này.
