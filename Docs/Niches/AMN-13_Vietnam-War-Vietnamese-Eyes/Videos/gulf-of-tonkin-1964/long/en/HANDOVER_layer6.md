# Bàn giao Tầng 6, bản dài tiếng Anh (`long/en`) — 2026-11-20

Dành cho phiên AI tiếp theo. Đọc kỹ mục 1, 2 và 3 trước khi làm việc.

## 1. Hiện trạng & Những gì đã xây xong (Sự thật đã kiểm chứng)

- **Đã xong Tầng 6 (Visual Storyboard & Audio Design):**
  - [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md) (77 shot, 27 beat của [`05_SCRIPT.md`](05_SCRIPT.md), 12:45).
  - [`06b_AUDIO_DESIGN.md`](06b_AUDIO_DESIGN.md) (53 mã âm thanh/hình ảnh).
  - Trang duyệt cục bộ: [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html) (đã sửa lỗi tương phản CSS `.alts` cho giao diện tối tại tập lệnh `storyboard_html.py`).
  - Đã kiểm: `check_stock.py` thoát mã 0; trang duyệt báo `0 named files missing`; `check_docs.py --diff` đạt.
- **Đã giải quyết & Chốt xong phương án Visual / VFX cho Bản đồ (Shot S01 và toàn bộ bản đồ):**
  - **Quyết định của Owner:** Owner đã trực tiếp xem xét các concept và **chính thức phê duyệt**: *"duyệt các bản đồ làm làm theme đó hết. giờ sang bước tiếp theo đi"*.
  - **Theme được duyệt:** **Hướng A (Sa bàn kính chiến thuật phòng tác chiến - War Room Tactical Glass Display)**, góc nghiêng nhẹ (subtle tilt ~5°), nền than tối (`#0F1216`), đường hải trình ngà phát sáng (`#E0D4BA`), bloom đồng (`#D6A84E`), viền đồng vát cạnh. Không dùng ảnh AI 3D giả lập thuần túy ("nhìn AI quá"), mà dùng quy trình 2 giai đoạn (tĩnh + animation) bảo toàn 100% tọa độ, chữ và số gốc của hải đồ lịch sử giải mật `VA-20b`.
  - **Công cụ tái sử dụng đã xây xong:** Tập lệnh `.agents/skills/write-storyboard/scripts/war_room_glass.py`. **Sửa 2026-11-21 (QG-7 `ERR-10`): shot S01 dùng theme này trên bản đồ vịnh không nhãn trận; ảnh concept `S01_tactical_glass_final.jpg` (hải đồ trận chiều 2/8 có nhãn Mỹ) chỉ còn là mẫu theme và phải dựng lại cho S01.** Hỗ trợ các tham số `--tilt subtle|flat|dramatic`, `--out`, gắn thẻ nhãn tác chiến chuẩn mực.
  - **Tài sản mẫu & Demo:** Nằm tại thư mục `concept/`:
    - `S01_tactical_glass_final.jpg`: Khung hình tĩnh 16:9 chuẩn mực.
    - `S01_tactical_glass_animated_env.mp4`: Video 12s hoàn chỉnh với hiệu ứng ánh sáng quét (light sheen), hạt bụi nổi trong phòng tối (dust motes), hải trình chuyển động khớp tọa độ gốc, hòa âm `BGM-08` + `SFX-09`.
    - `demo_compare.html`: Bảng đối sánh trực quan các phương án.
  - **Phạm vi áp dụng:** Áp dụng đồng bộ cho tất cả các cảnh bản đồ của video: `S01`, `S08`, `S12`, `S14`, `S17`, `S23`, `S31`, `S45`, `S58`, `S74`.
- **Trạng thái cổng:** `long/en` QG-5 🟢; QG-6 🟢 (Nội dung và theme bản đồ đã được duyệt); chuẩn bị bước vào thẩm định độc lập QG-7.

## 2. Việc cần làm tiếp theo (Theo thứ tự ưu tiên)

1. **Chốt lựa chọn còn lại duy nhất của Owner trong Storyboard (Shot S48):**
   - Xem mục §2b trong `06_VISUAL_STORYBOARD.md`: Shot `S48` (Tài liệu Hồi ký Đại tướng Võ Nguyên Giáp).
   - Chọn **Phương án A** (2 cú quay cận cảnh lướt trang 208 `ĐỒNG CHÍ` rồi trang 207 `TÀU CHIẾN` — **Khuyến nghị**) hoặc **Phương án B** (Chia đôi màn hình Split-screen).
2. **Xử lý 10 điểm ghi chú lệch kịch bản ở §4 của Storyboard (Nếu Owner duyệt sửa):**
   - Đạo diễn không tự ý sửa kịch bản. Các điểm quan trọng cần xác nhận:
     - **B19:** Sửa "In 2001" thành "In a 2002 study declassified in 2007", gán nguồn rõ quan điểm của Robert Hanyok (NSA) theo F-25.
     - **B13:** Xác nhận âm thanh pháo xa `SFX-13` -30 dB (khuyến nghị) hay chớp pháo không tiếng.
     - **B20:** Gán nguồn số liệu 64 phi vụ ném bom là theo báo cáo phía Mỹ/Lầu Năm Góc theo F-18.
     - **B25:** Xác nhận trích dẫn AP 1995 theo F-15.
3. **Thực hiện Cổng Thẩm định Tiền kỳ Độc lập (QG-7):**
   - Khi Owner chốt các điểm trên, tiến hành chạy Cổng `QG-7` bằng kỹ năng `review-preproduction`.
   - **Lưu ý nguyên tắc repo:** Người viết storyboard không tự chấm bài mình (tách biệt vai trò QA độc lập). Phiên AI mới đảm nhiệm vai trò QA Reviewer để rà soát toàn bộ gói tiền kỳ (Kịch bản, Storyboard, Audio Design, Sổ bằng chứng) theo checklist 5 lăng kính của `review-preproduction`.
4. **Dựng các khung hình xem trước (Preview frames) nếu cần:**
   - Dùng vidkit sinh ảnh xem trước cho các shot thẻ chữ/bản đồ vào `long/en/preview/` theo hướng dẫn `.agents/skills/use-vidkit/SKILL.md`.

## 3. Hướng dẫn kỹ thuật & Các lệnh thường dùng

- **Máy chủ xem duyệt:**
  - Nếu cần mở lại web server xem storyboard và demo:
    `python -m http.server 8765 --bind 127.0.0.1 --directory Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964`
  - URL Storyboard: `http://127.0.0.1:8765/long/en/06_VISUAL_STORYBOARD_review.html`
  - URL Demo Map: `http://127.0.0.1:8765/long/en/concept/demo_compare.html`
- **Tạo ảnh Sa bàn kính chiến thuật bằng công cụ vừa xây:**
  ```powershell
  python .agents/skills/write-storyboard/scripts/war_room_glass.py --chart Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/stock/VA-20b_tonkin_track_chart_aug2_1964.png --tilt subtle --out output.jpg
  ```
- **Sinh lại trang HTML Storyboard sau khi chỉnh sửa markdown:**
  ```powershell
  python .agents/skills/write-storyboard/scripts/storyboard_html.py Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964 --format long --lang en
  ```
- **Kiểm tra kho tài nguyên và tín hiệu bài bản:**
  ```powershell
  python .agents/skills/write-storyboard/scripts/check_stock.py Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964 --format long --lang en
  python .agents/skills/write-storyboard/scripts/craft_signals.py Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964 --format long --lang en
  ```
- **Kiểm tra quy chuẩn trước khi commit:**
  ```powershell
  python .github/scripts/status_page.py
  python .github/scripts/check_docs.py --diff
  ```

## 4. Cam kết & Ranh giới bắt buộc tuân thủ

- Giao tiếp với Owner (Nathan Tran) bằng tiếng Việt ngắn gọn, đưa kết luận lên đầu.
- **Bảo toàn tính chân thực lịch sử (`[RED-04]`):** Tuyệt đối không tạo chân dung nhân vật lịch sử giả mạo bằng AI. Mọi bản đồ, đồ họa mô phỏng phải dán nhãn rõ ràng `[T4-EXPLANATORY]` hoặc `[T5-RECONSTRUCTION]`.
- **Bản quyền tư liệu:** Chỉ sử dụng tư liệu CC0/Public Domain đã xác minh (`02_SOURCE_DOSSIER.md`). Không dùng tư liệu có bản quyền khi chưa có sự phê duyệt rõ ràng từ Owner.
- Mọi thay đổi kịch bản hoặc cổng phê duyệt đều cần xác nhận từ Owner.
