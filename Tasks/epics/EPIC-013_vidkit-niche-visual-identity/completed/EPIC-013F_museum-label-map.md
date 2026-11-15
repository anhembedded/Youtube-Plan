# EPIC-013F — Kiểu bản đồ nhãn bảo tàng (FX-08)

**Status:** 🔵 Planned
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
**Risk:** 🔴 — đổi mã làm hình lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và ảnh vàng; số giờ chưa ước lượng (TODO → Plan phase)
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B; bộ công cụ vẽ được bản đồ (EPIC-009W, D-083 phần C)

---

## 1. Context and problem

### 1.1 Context
Hình mẫu: [B2a](../../../proposal/PRO-003_assets/B2a_map-plate.jpg) (AMN-8, không biên giới) và [C2](../../../proposal/PRO-004_assets/C2_gulf-plate.jpg) (AMN-13, có biên giới nét đứt, [D-108](../../../../Docs/Decisions/D-108_amn13-maps-borders-and-zoom-in.md)). Hiện bản đồ vẽ bằng script cũ `maps.py` và `maps_zoom.py`, chưa nằm trong bộ công cụ (D-083 phần C).
Đọc trước: `tools/vidkit/docs/SPEC.md`, `SAD.md`, `.agents/rules/vidkit-code-rules.md` (SOLID, lớp trừu tượng, bốn tầng test, mục 9 không giả định cứng), `.agents/skills/develop-vidkit/SKILL.md`, Vocabulary mục 4. Làm theo `vidkit-code-rules` mục 6 (xong khi: dẫn `VK-nn`, test bốn tầng, SPEC và SAD cùng commit, kiểm tài liệu qua).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bản đồ chưa do bộ công cụ vẽ, nên chưa có chỗ để gói quyết kiểu | Script cũ nằm ngoài kit | D-083 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Luật bản đồ của từng ngách (`pack.json` mục `map`: `forbidden_layers`, `forbidden_names`, `layers_allowed_in`) vẫn kiểm được | Test mô-đun kiểm vẫn bắt vi phạm | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Điều kiện đầu: bộ công cụ vẽ được bản đồ từ dữ liệu Natural Earth (task riêng thuộc EPIC-009; nếu chưa có, task này dừng và báo owner). (O3, PB-48)
- [ ] 2. Kiểu bản đồ đọc từ `theme` và khối `map` của gói: màu đất, bờ biển, tuyến, khung chia vạch, thang tỉ lệ, kiểu nhãn địa danh (chữ có chân). (O3, PB-48)
- [ ] 3. Khung không với tới Hoàng Sa và Trường Sa ([D-022](../../../../Docs/Decisions/D-022_map-from-natural-earth.md)); AMN-8 không vẽ biên giới, AMN-13 vẽ biên giới nét đứt theo D-108. (O3, PB-48)
- [ ] 4. Ảnh vàng cho hai bản đồ mẫu. (O3, PB-48)

## 4. Approach
Làm sau khi bản đồ vào bộ công cụ; không viết lại script cũ.

## 5. Output
Mô-đun bản đồ của bộ công cụ, `docs/`, tests, ảnh vàng.

## 6. Verification
Mỗi tiêu chí ở mục 3 kiểm bằng test ở tầng thấp nhất chứng minh được (`vidkit-code-rules` mục 3); chạy `python3 .github/scripts/check_docs.py` (chạy cả bốn tầng test). Not done: chưa làm.

## Resume
Chưa bắt đầu. Việc đầu: đọc các tài liệu ở mục 1.1, viết thiết kế ngắn của phần thay đổi (hợp đồng, trường mới, kiểm thử), rồi làm; sau cùng một lượt đọc riêng của phiên khác (D-070).
