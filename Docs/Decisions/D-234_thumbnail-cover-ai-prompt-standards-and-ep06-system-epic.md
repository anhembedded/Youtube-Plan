# D-234 — Chuẩn Prompt AI cho Thumbnail/Cover & Mở EPIC-051 Tự động hóa Hậu kiểm `EP-06`

- **Trạng thái:** Accepted (Chấp thuận theo chỉ đạo trực tiếp của Owner ngày 2026-12-16)
- **Ngày quyết định:** 2026-12-16
- **Người duyệt:** Owner (`Nathan Tran`)
- **Phạm vi:** Quy chuẩn sinh ảnh Thumbnail/Cover bằng AI (`.agents/rules/image-generation.md`, `.agents/skills/publish-video/references/packaging-and-hooks.md`, `checklist.md`) và toàn bộ backlog cải tiến chất lượng / giảm thao tác thủ công tại [EPIC-051](../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md).
- **Căn cứ:** [O2](../Project-Management/Initiation-phase/Clarify/Clarify.md), [O3](../Project-Management/Initiation-phase/Clarify/Clarify.md), [AC3](../Project-Management/Initiation-phase/Clarify/Clarify.md), [AC5](../Project-Management/Initiation-phase/Clarify/Clarify.md), [C3](../Project-Management/Initiation-phase/Clarify/Clarify.md), [C5](../Project-Management/Initiation-phase/Clarify/Clarify.md), [D-056](D-056_amn8-local-build-no-video-in-git.md), [D-173](D-173_per-niche-git-worktree-production.md), [D-233](D-233_audience-first-packaging-system-standard.md)

---

## 1. Quyết định về Quy trình Sinh Thumbnail / Cover bằng AI

1. **Giữ vai trò AI cho thẩm mỹ & bố cục bìa (Owner chạy gen, trợ lý lập prompt chuẩn + ref):** Thumbnail và Cover tiếp tục ưu tiên **Prompt chuẩn có quy chuẩn tổng thể** + **ảnh tham chiếu `VA-*` đính kèm** để Owner dùng công cụ tạo ảnh AI đạt sức hút thị giác cao hơn ghép chữ phẳng đơn thuần.
2. **Năm ràng buộc cứng của mọi Prompt Thumbnail / Cover:**
   - *Ảnh tham chiếu & Khóa cấu tạo (`Hardware / Anatomy Lock`):* Mọi khí tài, hiện vật hay nhân vật định danh **bắt buộc** đính kèm ảnh gốc `VA-*` (hoặc hồ sơ nhân vật) và khóa rõ thông số nhận diện chính trong prompt (ví dụ: đúng `6` nòng `106mm` trên `M50 Ontos`, đúng dáng thân/dấu hiệu quân chủng).
   - *Khóa nguyên bản biển chữ & số hiệu:* Khi tinh chỉnh ảnh tư liệu/bảo tàng thật, prompt phải cấm sửa chữ nền lịch sử/biển bảo tàng (`KHÔNG CÓ GÌ QUÝ HƠN...`) hoặc số hiệu xe (`USMC 226684`).
   - *Độ phân giải & Vùng an toàn (`Safe Zone`):* Yêu cầu rõ tỉ lệ đích (`16:9` `>= 1280×720` ưu tiên `1920×1080`; `9:16` `>= 1080×1920`); `16:9` chừa thoáng góc dưới phải cho nhãn thời lượng; `9:16` chừa sạch `15%` mép trên và `26%` mép đáy (cả tiêu đề lớn lẫn nhãn `ILLUSTRATION` / `MUSEUM PHOTO` đều nằm trong `16%–72%`).
   - *Minh bạch chất liệu (`[BAN-04]` & `Altered content`):* Nếu kết quả là tranh minh họa AI thay vì chỉnh màu ảnh lưu trữ thật, giữ nhãn `ILLUSTRATION` rõ nét trên bìa và đối chiếu lại mục `Altered content` của ngách trước khi đăng.
   - *Hậu kiểm trước khi ghi `photo-set/`:* Mọi ảnh AI trả về đều qua mắt kiểm **5 điểm** (số chi tiết khí tài, chính tả chữ & biển nền, độ nét `>= 720p/1080p`, vùng an toàn, khai báo AI). Nếu sai cấu tạo hoặc biến dạng chữ bảo tàng mà sửa prompt không dứt điểm, dùng lùi ghép Pillow trực tiếp trên ảnh gốc `VA-*`.

## 2. Mở `EPIC-051` cho các cải tiến kỹ thuật & quy trình hậu `EP-06`

Mở [EPIC-051](../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/README.md) để triển khai có kiểm chứng 2 nhóm việc còn lại:
1. Mã hóa chuẩn `BP-08` vào `vidkit lint` (`VA-nn` dwell, `MO-13` anti-double-crop, tách lớp chữ–camera, bản đồ `BP-06`, đa dạng camera/chuyển cảnh, sàn `BGM 8–15 dB`), thêm `--draft-fps 1` (`1080p @ 1 fps`) và lớp lưới `safezone` gỡ lỗi.
2. Nâng cấp `prepublish.py` (`PP-18` kiểm kích thước ảnh bìa + tìm `.mkv` xuyên worktree `D-173`), rút gọn cập nhật giấy tờ hậu `HG-2` cho sửa thẩm mỹ thuần kỹ thuật, và chuẩn hóa bước đóng tập sau đăng.
