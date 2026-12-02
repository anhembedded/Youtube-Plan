# Sổ Quyết định Nội bộ Video (Video Decision Log)

- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (Channel-vi)
- **Ngày lập:** 2026-12-02

Tập hợp các quyết định sáng tạo, lựa chọn kỹ thuật và thỏa hiệp biên tập phát sinh trong quá trình sản xuất tập phim này.

---

## Danh mục Quyết định

| Mã Quyết định | Ngày | Khâu công việc | Vấn đề / Lựa chọn | Quyết định cuối cùng | Lý do & Đánh đổi (Trade-off) | Người quyết định |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `VD-01` | 2026-12-02 | Tầng 0–1: Định vị kênh & Ngôn ngữ | Đặt ý tưởng essay triết học này vào đâu trong dự án (`Channel-vi/` AMN-13 vs. Tập 3 vs. ngách mới)? | Mở tập độc lập mới trên kênh tiếng Việt `Channel-vi/` (*Hồ Sơ Bằng Tranh*), dựng theo chuẩn `CED-01` trên worktree `wip/amn13` ([SRC-540](../../../../README.md#7-source-register)) | Tận dụng ngay kho bằng chứng Việt–Mỹ của 3 tập Ấp Chiến lược và pipeline `CED-01`, không làm rối Tập 3 (`TASK-019`) hay mở ngách ngoài quy trình | The owner |
| `VD-02` | 2026-12-02 | Tầng 1: Góc tiếp cận & `[PREC-02]` | Dung hòa thể loại *Philosophical History Essay* (Hobbes, Scott, Arendt) với luật `[ED-PRIN-01/02]` của `AMN-13` | Chọn Phương án C (Essay 4 tầng nhận thức tách bạch, mỗi phần triết học neo vào thực địa nông dân và đối chứng đa phương); lập ngoại lệ [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) trình Owner trước `HG-1` | Giữ trọn sức hút triết học phổ quát của Owner mà không biến nông dân thành giả định trừu tượng | Editorial Lead (`QG-1`) · chờ Owner ký `D-197` |
| `VD-03` | 2026-12-02 | Tầng 2: Quyền hình ảnh & Sách tham khảo | Link ảnh bìa *Seeing Like a State* từ `images.openai.com` trong đề bài và trang quét `RAND RM-3208` | Cấm dùng ảnh bìa từ URL tạm (`🔴 BLOCKED`) và không chèn ảnh trang quét RAND (`🔴 PERMISSION REQUIRED`); thay bằng sơ đồ khái niệm `T4` và trích dẫn văn bản quy nguồn rõ ràng | Bảo đảm 100% an toàn bản quyền YouTube (`[RED-04]`) mà vẫn truyền đạt trọn vẹn mô hình *legibility* của Scott và khảo sát Củ Chi | Evidence Lead (`QG-2`) |
| `VD-04` | 2026-12-02 | Tầng 3: Thiết kế Đạo diễn | Giữ `Phương án 1A` và nâng cấp `Blueprint v1.0 → v1.1` theo review `HG-1` lần 1 của Owner | Giữ `1A` (`APPROVE`), `CED-01`, `Packaging`; chỉnh `03_DIRECTOR_BLUEPRINT.md` sang `v1.1`: mở bằng tình huống hàng rào trong `30 s`, gặp vật thể/sự kiện trước triết gia sau, thêm 5 lớp `Wit/Irony`, giữ mở `3` giả thuyết thất bại, khóa phạm vi `75%/25%`, tách mốc `1963` vs `1964`, kết bằng câu hỏi mở | Owner (Review `HG-1` vòng 1: `8/10`, `REVISE`) & Director (`v1.1` chờ duyệt lại) |
