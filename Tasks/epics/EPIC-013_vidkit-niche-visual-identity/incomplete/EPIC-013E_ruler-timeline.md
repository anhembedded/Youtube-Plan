# EPIC-013E — Thang thời gian kiểu thước (FX-15)

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🟡 — đổi mã dùng chung; chặn bằng mặc định giữ hành vi cũ và ảnh vàng hiện có
**Size:** M — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B

---

## 1. Context and problem

### 1.1 Context
Hình mẫu: [B2c](../../../proposal/PRO-003_assets/B2c_timeline-ruler.jpg) và hai thang `VA-08a`, `VA-08b` vẽ bằng `museum_plates.py` (tạm thời). `fx/impl/timeline.py` hiện có kiểu riêng.
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thang thời gian hiện tại không vẽ được đoạn đứt, vùng gạch chéo và đường kích thước | Chỉ một kiểu vẽ | D-111 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hai thang mẫu (`VA-08a`, `VA-08b`) dựng lại từ dữ liệu, khớp ảnh mẫu | So ảnh vàng, dung sai chỉ siết | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. FX-15 nhận kiểu `ruler` qua tham số hoặc `theme`, có: vạch chia, nhãn năm, đoạn đứt, vùng gạch chéo có nhãn, đường kích thước có mũi tên, nhãn sự kiện xếp tầng. (O3, PB-48)
- [ ] 2. Kiểu cũ giữ nguyên; thêm lớp, không sửa lớp cũ. (O3, PB-48)
- [ ] 3. Ảnh vàng cho hai thang mẫu; mọi số và chữ từ dữ liệu cảnh, không hằng số (mục 9). (O3, PB-48)

## 4. Approach
Cùng nguyên tắc với EPIC-013C; dùng vai trò chữ của EPIC-013B.

## 5. Output
`fx/impl/` (lớp mới hoặc mở rộng có kiểm soát), `docs/fx/README.md`, tests, ảnh vàng.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
