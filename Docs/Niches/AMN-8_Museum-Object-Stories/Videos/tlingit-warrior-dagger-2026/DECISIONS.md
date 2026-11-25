# Sổ Quyết định Nội bộ Video (Video Decision Log)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-25

Tập hợp các quyết định sáng tạo, lựa chọn kỹ thuật và thỏa hiệp biên tập phát sinh trong quá trình sản xuất và thử nghiệm hồ sơ này.

---

## Danh mục Quyết định

| Mã Quyết định | Ngày | Khâu công việc | Vấn đề / Lựa chọn | Quyết định cuối cùng | Lý do & Đánh đổi (Trade-off) | Người quyết định |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| `VD-01` | 2026-11-25 | Tầng 1 (`QG-1`): Định hướng Biên tập | Chọn góc kể giữa Phương án A (Lịch sử luyện kim Tây Bắc), Phương án B (Giải phẫu đối lập giữa Lưỡi thép và Chuôi ngà chạm khắc trên `1916.720`, đối chứng `1916.719`), và Phương án C (Chiến tranh Tlingit – Nga ở Sitka) | **Chọn Phương án B** | Bám sát từng milimet ảnh `CC0` thật (`2357×3400 px`, `AX-1`, `AX-6`), kết hợp trọn vẹn hai trục công năng chiến đấu và ý nghĩa văn hóa mà không suy diễn hay sai niên đại; đánh đổi: phải tiết chế thuật ngữ bản địa và giữ ranh giới dè dặt với lịch sử riêng của chiếc dao. | Biên tập viên (trong phạm vi hồ sơ thử nghiệm) |
| `VD-02` | 2026-11-25 | Tầng 0 (`QG-0`): Ranh giới phạm vi kênh (`CH-1`, `CH-6`) | Hiện vật Tlingit (Alaska, Bắc Mỹ) nằm ngoài phạm vi hiện vật **châu Á** của kênh `Objects of Asia` (`AMN-8`). | **Mở hồ sơ thử nghiệm trong `AMN-8/Videos/` theo lệnh Owner** (`"ok, lập hồ sơ là số 1"` ngày 2026-11-25); **chặn xuất bản công khai lên `@objectsofasia`** nếu chưa có phê duyệt tách kênh hoặc đổi định vị kênh từ Owner. | Tận dụng ngay chuẩn 8 tầng và bộ công cụ `vidkit` của `AMN-8` để Owner thử nghiệm trên hiện vật Mỹ bản địa sạch bản quyền `CC0`, đồng thời giữ nguyên kỷ luật thương hiệu `CH-1`/`CH-6`. | Nathan Tran (Owner) & Chiến lược gia kênh |
| `VD-03` | 2026-11-25 | Tầng 1–2 (`QG-1`, `QG-2`): Rà soát sau phản biện độc lập | Phản biện Tầng 1 chỉ ra 9 điểm rủi ro (lỗi trọng yếu: biến giả thuyết chuyển hóa của riêng `1916.720` thành kết luận lịch sử, tự đánh dấu `QG-1` Pass sớm; lỗi biên tập: đánh đồng *crest* và *at.óow*, định nghĩa *koo.éex'* quá hẹp, tên gọi "chiến binh" giả định chủ nhân, trì hoãn đáp án tới 80%, tách Core Discovery vs. Central Insight, nâng cấp câu hỏi tương tác `AX-9`). | **Tiếp thu toàn bộ các điểm đúng và rà sửa `01_EDITORIAL_DIRECTION.md` + `02_SOURCE_DOSSIER.md` + `SRC-475.txt`:** đổi tiêu đề sang *Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao*; chuyển luận điểm về ranh giới *"That may be the case"*; tách *crest* vs. *at.óow*; bổ sung Dauenhauer (1990) & Worl (Smithsonian) cho *koo.éex'*; đổi nhịp mở khóa 3 tầng; hạ `QG-1` về **`🟡 Revised`** để chờ Owner chốt 4 điểm `D1–D4`. | Khắc phục triệt để lỗi nâng cấp giả thuyết thành sự thật (`CH-13`, `CH-16`), làm sạch thuật ngữ văn hóa Tlingit và giữ kỷ luật quản trị cổng trước khi mở Tầng 3. | Biên tập viên & Người kiểm soát bằng chứng (từ phản biện Tầng 1) |
| `VD-04` | 2026-11-25 | Tầng 1 (`QG-1`): Chốt `D1–D4` & mở Tầng 3 | Xác nhận của Owner cho 4 điểm `D1–D4` để khóa `QG-1` và chọn định dạng thiết kế Tầng 3. | **Owner duyệt cả 4 điểm (`"1. Đây chỉ là thử nghiệm là Video en ngắn. 2. như đề xuất. 3. duyệt. 4. duyệt"`):** giữ thử nghiệm nội bộ, chọn luận điểm B, tiết chế thuật ngữ văn hóa, ưu tiên duy nhất **Bản ngắn 9:16 tiếng Anh (`short/en`)**. Khóa `QG-1 = 🟢 PASS` và mở `short/03_DIRECTOR_BLUEPRINT.md`. | Chốt phạm vi thử nghiệm gọn nhẹ trong 1 biến thể `short/en` để đo quy trình và cách kể mới mà không làm phình khối lượng sang bản dài hoặc tiếng Việt. | Nathan Tran (Owner) |
