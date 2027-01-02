# D-056 — AMN-8: dựng bản cuối cục bộ bằng một lệnh; video không đưa vào Git; file tóm tắt khóa phiên bản (từ video 06)

**Scope:** AMN-8, mọi video từ video 06; video 01 đến 05 giữ nguyên
**Date:** 2026-11-11
**Status:** Accepted; thay phần "lưu video trong repo" của [D-028](D-028_store-videos-and-assistant-final-edit.md) cho video từ 06 (phần còn lại của D-028 vẫn đúng: phụ đề làm từ file giọng của owner, trợ lý dựng bản cuối); mở rộng ra toàn dự án (mọi ngách, mọi media nặng mới) bởi [D-253](D-253_stop-committing-heavy-media-in-git.md) từ ngày 2027-01-02
**Decided by:** The owner hỏi: *"trong ngách này, mình ko push video, nhưng có thể xây cơ chế build local ko? script build? tl ko code"* (chat, 2026-11-11); sau khi trợ lý đề xuất, owner trả lời: *"đồng ý, làm đi. 2 vẫn có thể gửi file qua chat"* (chat, 2026-11-11), đồng ý với phương án trợ lý đề xuất: để nguyên video 01 đến 05, áp dụng từ video 06, vẫn gửi file qua chat.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Dựng một video là nhiều bước chạy tay nối nhau (phụ đề từ giọng, kiểm khung hình, dựng từng ngôn ngữ, kiểm bản dựng, chép vào `final/`, commit). File `.mp4` nằm trong repo theo D-028 (mỗi file dưới 50 MiB) và làm repo nặng thêm mỗi lần dựng lại. Trong buổi làm video 05, một lần đẩy lên `main` đã lệch guard vì các bước nối tay (một bước kiểm bị bỏ).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ như cũ | Không đổi gì | Repo nặng dần; nhiều bước tay; dễ sót bước |
| B. Một lệnh dựng cục bộ, bản `.mp4` ngoài Git, file tóm tắt (manifest) trong Git | Repo nhẹ; một lệnh thay sáu bước; dựng lại được trên máy owner; khóa phiên bản không cần file video | Mã băm video khác nhau giữa các máy, nên khóa theo đầu vào và số đo; cần Python, ffmpeg, Pillow, font trên máy dựng |
| C. B và xóa mọi `.mp4` cũ khỏi `main` | Gọn nhất | Lịch sử Git vẫn giữ file; video 01 đến 05 đã có Publish-Pack trỏ tới file |

## 3. Decision
🟢 Phương án B, từ video 06; video 01 đến 05 giữ file như cũ (guard có danh sách ngoại lệ, chỉ được co lại).
1. **Một lệnh** (`build.py` trong công cụ của quy trình làm video) cho mỗi video và mỗi ngôn ngữ: kiểm đầu vào, làm phụ đề từ giọng, chạy `check` của `segments.py`, dựng bản cuối, đo và chạy bộ kiểm bản dựng, ghi manifest.
2. **Bản `.mp4`** nằm ở `build/` trong thư mục video (Git bỏ qua). Trợ lý vẫn gửi file cho owner qua chat để xem trên điện thoại; owner cũng tự dựng được trên máy mình bằng cùng lệnh.
3. **Manifest** `build-manifest.json` (tiếng Anh) và `vi/build-manifest_vi.json` (tiếng Việt) nằm trong Git: phiên bản kịch bản, mã băm của văn bản lời đọc, của file giọng, phụ đề, `segments.py`, `render_lib.py`, mã băm và số đo của bản dựng (độ dài, độ to, đỉnh, C2PA), kết quả bộ kiểm, công cụ đã dùng.
4. **Khóa phiên bản:** `Results.md` ghi mã băm của bản dựng đã kiểm như trước; manifest cho biết bản đó dựng từ đầu vào nào. Guard báo lỗi khi văn bản lời đọc, file giọng hoặc phụ đề đổi sau khi dựng (phải dựng và kiểm lại); `prepublish.py` đọc số đo từ manifest khi file không có trong repo.
5. **Guard:** thư mục video từ 06 trở đi có `final/*.mp4` trong repo thì báo lỗi; mọi manifest phải đủ khóa và còn khớp đầu vào.
6. Đăng bài, bình luận ghim và tài khoản vẫn là việc của owner.

## 4. Consequences
- Công cụ: `build.py`; sửa `check_docs.py` (mục 7d, 7e) và `prepublish.py`; `.gitignore` ghi rõ `build/` của thư mục video.
- Tài liệu: [Video-Workflow](../Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) §6, bước 8 và 9; Publish-Pack của video từ 06 ghi đường dẫn bản dựng bằng chữ, không bằng liên kết.
- Rủi ro đã nêu: mã băm video không giống nhau giữa các máy (ffmpeg khác phiên bản cho byte khác); vì vậy khóa theo đầu vào và số đo.
- Ảnh hưởng (mã): R-18 (giờ dựng), D-028, D-032, D-053, C3.
