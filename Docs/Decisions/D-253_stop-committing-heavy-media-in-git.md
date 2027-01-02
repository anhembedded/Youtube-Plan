# D-253 — Dừng commit media nặng mới vào Git; chuyển sang Google Drive/local + `media-manifest.json` (Phương án A)

**Scope:** Toàn dự án (`Docs/Niches/*/Videos/`, `Docs/Niches/*/Evidence/`, `Docs/Resources/Audio/`, worktrees sản xuất theo [`D-173`](D-173_per-niche-git-worktree-production.md))
**Date:** 2027-01-02
**Status:** Accepted (chỉ chặn media **mới** và cập nhật chính sách; **chưa** gỡ lịch sử Git cũ cho tới khi hoàn tất các điều kiện §4)
**Decided by:** Owner (`Nathan Tran`) duyệt **Phương án A** trong chat ngày `2027-01-02` (`$0` GitHub).
**Amends:** Thay thế phần "lưu media `< 50 MiB` trong repo" của [`D-028`](D-028_store-videos-and-assistant-final-edit.md) (các phần khác của `D-028` vẫn giữ nguyên); mở rộng [`D-056`](D-056_amn8-local-build-no-video-in-git.md) ra toàn dự án; cập nhật [`D-173`](D-173_per-niche-git-worktree-production.md) §2.2 (junction media master ngoài Git).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | chủ kênh chốt trực tiếp |
| ⏳ Pending gate | điều kiện bắt buộc chưa xong trước khi dọn lịch sử Git cũ |

## 1. Context

- Quy tắc cũ [`D-028`](D-028_store-videos-and-assistant-final-edit.md) cho phép lưu media `< 50 MiB` trong repo; [`D-056`](D-056_amn8-local-build-no-video-in-git.md) đã bắt đầu tách bản dựng `.mp4`/`.mkv` khỏi Git cho `AMN-8` từ video 06.
- Khi dự án mở rộng sang nhiều ngách và series dài (hình AI độ phân giải cao, hàng trăm tệp thoại `.wav`/`.mp3`, nhạc nền, PDF, gói `owner-review/` và `final/`), kho Git phình nhanh, tốn thời gian đồng bộ và tạo rủi ro chạm ngưỡng lưu trữ GitHub miễn phí (`$0`).
- Các tệp media nhị phân không có giá trị `git diff`, trong khi mã nguồn `tools/vidkit/`, tài liệu dự án, kịch bản và hồ sơ băm SHA256 cần được quản lý phiên bản chặt chẽ.

## 2. Options Considered

| Option | Chi phí GitHub | Mô tả | Đánh giá |
| :--- | :--- | :--- | :--- |
| **A. `.gitignore` media nặng mới + Google Drive/local + `media-manifest.json` SHA256** | `$0` | Chặn media nặng mới ngay lập tức; giữ tệp gốc ngoài Git (ổ cục bộ & Google Drive) và khóa toàn vẹn bằng `media-manifest.json` trong Git | **Được chọn** |
| B. Git LFS | Trả phí khi vượt quota | Giữ trải nghiệm kéo/thả theo Git nhưng phát sinh chi phí băng thông/lưu trữ và phụ thuộc hạ tầng bên ngoài | Không chọn |
| C. Tiếp tục commit media `< 50 MiB` theo `D-028` | `$0` ngắn hạn | Repo tiếp tục phình vô hạn và khó duy trì trên máy local/GitHub | Không chọn |

## 3. Decision (🟢 Owner decision)

1. **Chặn media nặng mới trong Git ngay lập tức qua `.gitignore`:**
   - Định dạng âm thanh/video (`*.mp4`, `*.mkv`, `*.mov`, `*.webm`, `*.avi`, `*.wav`, `*.mp3`, `*.m4a`, `*.flac`) dưới `Docs/Niches/*/Videos/` và `Docs/Resources/Audio/`.
   - Các thư mục nhị phân và tài liệu nặng (`images/`, `assets/`, `owner-review/`, `final/`, `plates_rendered/`, `*.pdf`) dưới `Videos/` và `Evidence/`.
   - Luôn giữ lại (whitelist): `media-manifest.json` và `build-manifest*.json`.
2. **Lưu trữ ngoài Git & khóa toàn vẹn:**
   - Tệp media gốc lưu tại thư mục cục bộ dùng chung ngoài Git và sao lưu trên Google Drive.
   - Mỗi gói video/asset được khóa phiên bản bằng `media-manifest.json` chứa danh sách đường dẫn tương đối, dung lượng, mã băm SHA256 và trường `"status"` (dùng `"status": "archived"` khi media đã chuyển khỏi repo).
   - Các worktree sản xuất theo [`D-173`](D-173_per-niche-git-worktree-production.md) trỏ tới kho media master ngoài Git bằng directory junction (Windows) thay vì nhân bản hoặc commit nhị phân.
3. **Ngoại lệ nhị phân siêu nhỏ được phép giữ trong Git:**
   - `Docs/Resources/Fonts/`
   - `tools/vidkit/tests/regression/golden/`
   - `Docs/Niches/*/Channel/brand-kit/` (`<= 25 MiB/ngách`)
   - `Docs/Niches/*/Channel/visual-references/` *(tạm giữ trong Git chờ Owner chốt gói Google Drive & nén mẫu)*
4. **Hỗ trợ kiểm tự động (`check_docs.py` §7e):**
   - Khi có tệp `media-manifest.json` với `"status": "archived"` nằm cùng thư mục với `build-manifest*.json`, bỏ qua kiểm tra tồn tại trên ổ đĩa repo cho các tệp input đã lưu trữ ngoài Git (giữ nguyên mọi kiểm tra khác khi tệp vẫn có trên máy).
   - Giữ `check_file_sizes()` hoạt động bình thường, không làm lỗi các tệp cũ đang được Git theo dõi.

## 4. Điều kiện bắt buộc trước khi gỡ lịch sử Git cũ (⏳ Pending gate)

Quyết định này **chỉ áp dụng chặn media mới** ở giai đoạn hiện tại. **Tuyệt đối không** chạy `git filter-repo`, `git rm`, `git gc`, `force-push`, hay di chuyển/xóa bất kỳ tệp media nào đang có cho tới khi hoàn tất đủ cả 5 bước:

1. **Kiểm dung lượng Google Drive trống:** xác nhận đủ chỗ chứa toàn bộ kho media master và dự phòng tăng trưởng.
2. **Tạo mirror backup trên ổ `C:\`:** sao lưu đầy đủ toàn bộ kho Git và media cục bộ trước khi đụng vào lịch sử *(tuyệt đối KHÔNG dùng ổ `D:\` — hiện còn `0 GB` trống)*.
3. **Xác minh SHA256 `100%`:** đối chiếu mã băm toàn bộ media đã sao lưu của `AMN-15`, `AMN-13` và `AMN-8`.
4. **Bảo vệ commit cục bộ:** đảm bảo sao lưu và không làm mất `8` commit chưa push trên `main` cùng `23` commit trên các nhánh local.
5. **Chờ `AMN-16` hoàn tất:** chỉ lên kế hoạch gỡ lịch sử sau khi `AMN-16` sản xuất xong 7 tập *Làm Đĩ* và chốt toàn bộ tệp gốc.

## 5. Consequences

- Mọi tệp media mới phát sinh sau ngày `2027-01-02` bị chặn bởi `.gitignore`, giúp repo ngừng phình dung lượng ngay lập tức.
- Các tệp media cũ đang tracked vẫn giữ nguyên trong working tree và lịch sử Git cho tới khi hoàn thành §4 và có lệnh thực thi riêng từ chủ kênh.
- Tài liệu chính sách liên quan được đồng bộ: [`D-028`](D-028_store-videos-and-assistant-final-edit.md), [`D-056`](D-056_amn8-local-build-no-video-in-git.md), [`D-173`](D-173_per-niche-git-worktree-production.md), `.gitignore`, `.github/scripts/check_docs.py` §7e, và các tệp hướng dẫn gốc của dự án.
