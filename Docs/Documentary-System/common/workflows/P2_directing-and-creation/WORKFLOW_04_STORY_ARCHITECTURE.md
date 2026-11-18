# WORKFLOW-04 — Xây dựng Cấu trúc Chuyện kể (Story Architecture)

- **Tầng:** Tầng 4 (Quy trình 2: Đạo diễn & Sáng tác)
- **Cổng chất lượng:** `QG-4`
- **Sản phẩm bàn giao:** `[format]/04_STORY_ARCHITECTURE.md` (trong đó `[format]` là `long` hoặc `short`)
- **Mẫu hồ sơ:** [04_STORY_ARCHITECTURE.template.md](../../artifact-templates/04_STORY_ARCHITECTURE.template.md)
- **Tài liệu phương pháp liên quan:** [GUIDE_DOCUMENTARY_DIRECTING.md](../../guides/GUIDE_DOCUMENTARY_DIRECTING.md)

---

## 1. Role (Vai trò Sở hữu)
- **Kiến trúc sư Cấu trúc Chuyện kể (Story Architect) / Biên tập viên Cấu trúc (Story Editor).**
- Đóng vai trò là người chuyển hóa tầm nhìn nghệ thuật của Đạo diễn từ Blueprint thành một khung xương cơ khí và tâm lý học kể chuyện vững chắc.

---

## 2. Objective (Mục tiêu Cốt lõi)
- Chuyển đổi các module cảm xúc và ý niệm trừu tượng trong `03_DIRECTOR_BLUEPRINT.md` thành:
  1. **Bản đồ Phân đoạn (Sequence Map):** Phân chia tổng thể tập phim thành các phân đoạn lớn có mục tiêu tâm lý và thời lượng định lượng.
  2. **Bảng Phân tích Nhịp chi tiết (Beat Sheet):** Từng bước chuyển động thông tin, cảm xúc nhỏ nhất (Beat), xác định rõ chức năng tâm lý và mã bằng chứng gắn kèm.

---

## 3. Inputs (Đầu vào Bắt buộc)
1. `03_DIRECTOR_BLUEPRINT.md` (Đã được Owner phê duyệt tại Cổng cứng `HG-1` / `QG-3`).
2. `02_SOURCE_DOSSIER.md` (Đã đạt `QG-2`): Bảng dữ kiện mã hóa `F-n`, `I-n`, `H-n`, `U-n`.
3. `01_EDITORIAL_DIRECTION.md` (Đã đạt `QG-1`): Phạm vi nội dung và ranh giới.

---

## 4. Non-negotiable rules (Nguyên tắc Bất biến)
1. **Cấm viết kịch bản chi tiết & hội thoại:** Tầng 4 chỉ xác định cấu trúc phân đoạn và nội dung tóm tắt của từng beat; tuyệt đối không viết thành các đoạn văn thoại hoàn chỉnh hay trích dẫn hội thoại chi tiết. Lời thoại và văn phong tự sự thuộc về Tầng 5.
2. **Tuân thủ Blueprint đã duyệt:** Cấu trúc phân đoạn phải khớp hoàn toàn với đường cong cảm xúc (Emotional Arc), câu hỏi kịch tính và bản đồ khoảng lặng mà Owner đã duyệt ở Tầng 3.
3. **100% Beat chứa dữ kiện phải truy vết được nguồn:** Mọi beat có chứa thông tin lịch sử hoặc sự thật đều phải gắn mã `F-n`, `I-n` từ Sổ bằng chứng; cấm đưa dữ kiện không có trong hồ sơ nguồn vào cấu trúc.
4. **Mỗi beat chỉ có duy nhất một chức năng tâm lý chính:** Không nhồi nhét nhiều thông điệp xung đột vào một beat gây loãng cảm xúc.

---

## 5. Tasks / Steps (Các Bước Thực hiện)

### Bước 1: Thiết lập Bản đồ Phân đoạn Tổng thể (Sequence Map)
- **Đối với bản dài (16:9):** Xây dựng cấu trúc 3 hồi / 5 phân đoạn chuẩn điện ảnh tài liệu:
  - *Sequence 1: Mở đầu — Bối cảnh & Nghịch lý (0 - 15% thời lượng):* Đặt vấn đề, kích hoạt tò mò, giới thiệu chủ thể và nghịch lý.
  - *Sequence 2: Thâm nhập — Lần theo dấu vết (15 - 40% thời lượng):* Cung cấp dữ kiện nền, tạo cảm giác phiêu lưu/khám phá sự thật.
  - *Sequence 3: Xung đột — Những mâu thuẫn bị che giấu (40 - 70% thời lượng):* Đẩy kịch tính lên cao trào, phơi bày những góc khuất, sự bế tắc hoặc áp lực lịch sử.
  - *Sequence 4: Cao trào — Lời giải & Sự thật (70 - 85% thời lượng):* Bùng nổ nhận thức, trả lời câu hỏi kịch tính trung tâm.
  - *Sequence 5: Dư ba — Chiêm nghiệm thời đại (85 - 100% thời lượng):* Lắng đọng, triết lý, để lại dư âm sâu sắc.
- **Đối với bản ngắn (9:16 - Shorts / Reels):** Xây dựng cấu trúc nén 4 bước:
  - *Hook (0 - 3s):* Thị giác dị thường + nghịch lý trí tuệ ngay câu đầu tiên.
  - *Retention Context (3 - 15s):* Giữ chân bằng thông tin gây ngạc nhiên, đặt người xem vào tình thế.
  - *Twist / Climax (15 - 45s):* Lật ngược vấn đề, giải mã chi tiết cốt lõi.
  - *Resolution / Loop (45 - 60s):* Đóng lại bằng câu chốt triết lý hoặc vòng lặp mượt mà quay về đầu video.

### Bước 2: Thiết lập Điểm neo Chuyển đoạn (Transitions)
- Xác định cách chuyển từ phân đoạn này sang phân đoạn khác: cú đẩy máy, chuyển biến ánh sáng, thay đổi nhịp nhạc nền, hoặc một khoảng lặng dứt khoát.

### Bước 3: Xây dựng Bảng Phân tích Nhịp chi tiết (Beat Sheet)
- Bẻ nhỏ từng phân đoạn thành các Beat (mỗi beat kéo dài từ 10 - 45 giây tùy nhịp độ):
  - Đánh số mã Beat rõ ràng (`B01`, `B02`, `B03`...).
  - Ghi rõ khoảng thời gian dự kiến (Timing) của từng beat.
  - Mô tả diễn biến hành động hoặc thông tin cốt lõi diễn ra trong beat.
  - Định nghĩa chức năng tâm lý cụ thể (ví dụ: *Tò mò thị giác, Nghịch lý nhận thức, Căng thẳng tăng dần, Đồng cảm sâu sắc, Vỡ òa thức tỉnh*).
  - Gắn mã tham chiếu bằng chứng (`F-n`, `I-n`, `H-n`, `U-n`) trực tiếp cho từng beat.

### Bước 4: Kiểm tra Nhịp điệu & Độ cân bằng
- Rà soát toàn bộ chuỗi beat: có đoạn nào bị dồn thông tin quá dày khiến người nghe nghẹt thở không? Có đoạn nào bị rỗng thông tin gây chán không?
- Đảm bảo các điểm rơi của khoảng lặng (đã định hình ở Tầng 3) được dành riêng các beat độc lập.

---

## 6. Output format (Định dạng Sản phẩm Bàn giao)
Sản phẩm là tệp markdown hoàn chỉnh tại:
- `long/04_STORY_ARCHITECTURE.md` (cho bản dài 16:9)
- `short/04_STORY_ARCHITECTURE.md` (cho bản ngắn 9:16)
Tuân thủ đầy đủ bảng biểu mẫu tại [04_STORY_ARCHITECTURE.template.md](../../artifact-templates/04_STORY_ARCHITECTURE.template.md).

---

## 7. Acceptance criteria (Tiêu chí Nghiệm thu Cổng QG-4)
- [ ] Bản đồ phân đoạn (Sequence Map) phân bổ thời lượng logic, phù hợp với thời lượng mục tiêu của video.
- [ ] Bảng Beat Sheet có đầy đủ thông tin: Mã Beat, Phân đoạn, Thời lượng, Diễn tiến, Chức năng tâm lý, Mã bằng chứng.
- [ ] 100% dữ kiện sử dụng trong Beat Sheet đều có mã bằng chứng truy vết được về Sổ bằng chứng `02_SOURCE_DOSSIER.md`.
- [ ] Không có beat nào trùng lặp chức năng tâm lý liên tiếp gây nhàm chán.
- [ ] Tệp hoàn toàn không chứa các câu văn kịch bản lời thoại đầy đủ.

---

## 8. Self-critique / Pre-gate checklist (Tự kiểm tra Trước cổng)
1. *Nếu đọc riêng danh sách chức năng tâm lý từ Beat 1 đến Beat cuối, người đọc có cảm nhận được sự chuyển động kịch tính rõ ràng không?*
2. *Cao trào ở Sequence 4 có thực sự là điểm bùng nổ nhận thức giải đáp cho câu hỏi ở Sequence 1 không?*
3. *Đã tách biệt hoàn toàn giữa cấu trúc beat và văn phong kịch bản chưa?*

---

## 9. Handoff / Next layer & Backtrack
- **Chuyển giao thuận (Forward):** Khi đạt Cổng `QG-4`, bàn giao cấu trúc Beat Sheet sang Nhà biên kịch để thực hiện **Tầng 5 — Viết Kịch bản Hoàn chỉnh 3 lượt (`WORKFLOW_05`)**.
- **Cơ chế quay lui (Backtrack):**
  - Nếu trong quá trình lập beat phát hiện thiếu dữ kiện lịch sử để lấp đầy chuỗi logic $\rightarrow$ Quay lui về **Tầng 2 (`QG-2`)** để bổ sung vào Sổ bằng chứng. Tuyệt đối không tự bịa beat.
  - Nếu thấy cung bậc cảm xúc không thể triển khai khả thi $\rightarrow$ Quay lui về **Tầng 3 (`QG-3`)** để thảo luận điều chỉnh Blueprint cùng Đạo diễn.
