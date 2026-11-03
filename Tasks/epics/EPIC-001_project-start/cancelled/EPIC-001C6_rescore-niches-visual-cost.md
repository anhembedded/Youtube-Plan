# EPIC-001C6 — Discover: Chọn ngách lần 2 (sau khi bỏ AMN-1, D-011)

**Status:** ❌ Cancelled (2026-11-03; thay bằng [EPIC-002](../../EPIC-002_discover-chinese-history/README.md): owner yêu cầu làm Discover riêng cho ngách lịch sử)
**Risk:** 🔴 — Nếu chi phí hình ảnh mỗi video vượt hạn mức C3 hoặc C2, kênh không sản xuất lặp lại được (AC3) và ngách đã chọn phải đổi
**Size:** M — Ba lần dựng thử 2 phút, một bảng chấm lại, cập nhật D-002 nếu ngách đổi
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover (Gate 2, mở lại một phần theo D-010)
**Depends on:** [D-010](../../../../Docs/Decisions/D-010_reopen-niche-choice-on-visual-cost.md); [D-009](../../../../Docs/Decisions/D-009_pilot-visuals-data-graphics-first.md)

---

## 1. Context and problem

### 1.1 Bối cảnh
Pilot Baiyin không dựng được clip bản đồ CAM-2, CAM-3 vì không xác định được toạ độ ([Clip-Spec](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Clip-Spec.md)). Mọi video AMN-1 gắn với địa điểm thật nên vấn đề lặp lại. Con số "6–8 giờ mỗi video" của D-002 dựa trên SRC-24, nguồn chưa kiểm chứng (DS-15).

### 1.2 Vấn đề
- **PRB-25:** chi phí hình ảnh mỗi video của từng ngách chưa có số đo, nên điểm ngách (AMN-1 9,25; AMN-2 9,00) không phản ánh được rủi ro này.

## 2. Tiêu chí đánh giá
[CR-22](../../../../Docs/Project-Management/Initiation-phase/Discover/Discover.md#91-tiêu-chí-bổ-sung-cr-22-mở-lại-chấm-ngách-d-010): giờ và USD mỗi video khi không có toạ độ chính xác và không dùng tư liệu bên thứ ba.

## 3. Acceptance criteria
- [ ] **Tiêu chí 1 (Đoạn thử):** hai đoạn 2 phút dựng thử theo [đề bài](../../../../Docs/Project-Management/Initiation-phase/Discover/CR-22_Visual-Cost-Test.md): T-A (địa điểm, AMN-1) và T-B (vụ án, đại diện AMN-2 và DS-14, vì cùng loại hình ảnh), không dùng tư liệu bên thứ ba.
- [ ] **Tiêu chí 2 (Số đo):** owner ghi giờ thật và chi phí thật cho từng đoạn; số nhân ra cả video ghi là ước tính.
- [ ] **Tiêu chí 2a (Đếm nguồn, trợ lý làm):** hai bảng 20 vụ ứng viên (AMN-1, AMN-2) với liên kết nguồn, đếm CR-23 (kho nguồn) và CR-24 (khoảng trống tiếng Anh), theo [Niche-Red-Team §4](../../../../Docs/Project-Management/Initiation-phase/Discover/Niche-Red-Team.md).
- [ ] **Tiêu chí 3 (Chấm lại):** bảng chấm lại ba ngách theo CR-22, CR-23 và CR-24 trong Discover, kèm kết luận giữ hay đổi ngách.
- [ ] **Tiêu chí 4 (Quyết định):** nếu ngách đổi, ghi decision record mới thay D-002 (cần owner duyệt); nếu giữ, ghi lý do vào D-010.

## 4. Approach
1. DS-14 dùng chung T-B cho phần hình ảnh; phần ngôn ngữ và thị trường của DS-14 vẫn chưa có bằng chứng và không được suy từ thử nghiệm này.
2. Owner dựng thử, trợ lý chỉ chuẩn bị đề bài và bảng ghi giờ.
3. Không dùng công cụ trả phí mới khi chưa có owner duyệt.

## 5. Output
| File | Thay đổi |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Bảng chấm lại theo CR-22 |
| `Docs/Decisions/D-010_reopen-niche-choice-on-visual-cost.md` | Kết luận giữ hay đổi ngách |

## 6. Resume
Đề bài đã soạn. Việc tiếp theo: owner dựng T-A theo đề bài; T-B đã có vụ Hugjiltu, bản dữ kiện và lời đọc ([Facts-and-Script (Hugjiltu)](../../../../Docs/Niches/AMN-2_Dark-Asian-Investigative/Videos/hugjiltu-1996-2014/Facts-and-Script.md)); owner tạo giọng đọc rồi dựng.


## 7. Cập nhật 2026-11-03 (D-011)
Owner bỏ AMN-1. Phạm vi task đổi thành: đối chiếu ngách ứng viên với khung có sẵn của [Discover](../../../../Docs/Project-Management/Initiation-phase/Discover/Discover.md) (ma trận 5 trụ cột, TR-1 đến TR-5, ba bẫy hệ thống). Ứng viên đầu tiên: [AMN-4 Chinese History Retold](../../../../Docs/Niches/AMN-4_Chinese-History-Retold/Niche.md). Các tiêu chí nghiệm thu ở trên về T-A không còn áp dụng; T-B giữ cho phương án dự phòng. Task xong khi owner duyệt một ngách và bài thử 2 phút của ngách đó có số đo giờ thật.
