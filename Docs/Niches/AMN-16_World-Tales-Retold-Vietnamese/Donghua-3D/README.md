# Donghua 3D — nhánh sản xuất trong AMN-16

> Chốt của chủ kênh (2026-12-19): **Donghua 3D là một nhánh sản xuất bên trong
> AMN-16** (World Tales Retold in Vietnamese), **không phải niche mới**. Nó chạy
> song song/cạnh tranh chất lượng với nhánh tranh/ảnh tĩnh hiện tại của cùng
> AMN-16: cùng truyện, cùng kênh, cùng rule kể chuyện; khác ở lớp hình
> (clip 3D bán hiện thực chuyển động thay cho tranh tĩnh zoom chậm).

## Vị trí trong repo

Thư mục này là nhà chuyên dụng của nhánh 3D, đặt cạnh — không thay thế — các
tài liệu sẵn có:

- `../Workflow/Rule-nhat-quan-donghua-3D.md`, `../Workflow/Bo-kit-nhat-quan-donghua.md`,
  `../Workflow/Diagram-lien-ket-nhan-vat-donghua.md`,
  `../Workflow/Quy-trinh-Rule-donghua-hoan-chinh-AMN16.md` — rule/kit/sơ đồ gốc.
- `../Workflow/Production-Standard.md`, `../Workflow/Bang-Rule-AMN16-van-tat.md` —
  chuẩn sản xuất và bảng rule chung của AMN-16 (áp dụng cho cả hai nhánh).
- `../Videos/ali-baba-forty-thieves-2026/` — hồ sơ tập Ali Baba nhánh tranh tĩnh.

## Cấu trúc thư mục này

| File | Nội dung |
|---|---|
| `01-CHARACTER-WARDROBE-LOCK.md` | Khóa nhân vật + khóa trang phục: mẫu thẻ, form chuẩn thủ lĩnh cướp, bảng phối đối chiếu |
| `02-So-lien-tuc-continuity-ledgers.md` | Sổ liên tục: đạo cụ, trang phục, cơ thể/vết thương, bối cảnh, giọng, trạng thái theo thời điểm truyện |
| `03-Prompt-nguyen-van-va-clip-inventory.md` | Quy tắc lưu prompt nguyên văn + inventory clip Ali Baba V7 (21 gói, 161 clip, 6 clip chèn) |
| `04-Prompt-gui-AI-khac-tao-clip-chen-thoai-AliBaba-V7.md` | Prompt nguyên văn đã gửi AI khác tạo 6 clip chèn im lặng (INS-01..05, CHIEF-01) |
| `05-Meme-5-va-CHIEF-01-Vao-hang.md` | 5 meme đã duyệt + CHIEF-01 “Vừng ơi, mở ra! Vào hang!”: câu, vị trí, cách lồng |
| `06-Rule-chong-de-tieng-lip-sync-cuong-do-giong.md` | Chống đè tiếng/giữ thoại gốc, một lớp tiếng, lip-sync, cường độ giọng khớp hành động |
| `07-QC-3D-4-vong.md` | QC 3D 4 vòng độc lập (2 vòng hình ảnh riêng) trước khi giao |
| `Ali-Baba-V7/BAO-CAO-BUILDER-V12.md` | Báo cáo builder v12 nguyên văn (dựng sạch từ base v10 + 6 clip chèn) |
| `Research-Meme/README.md` | Nguồn dữ liệu meme 1.858 dòng + cách chọn lọc an toàn |
| `Research-Meme/Cau-noi-meme-toan-bo-2010-2026.csv` | Dữ liệu meme gốc do chủ kênh cung cấp (text, ~1,5 MB) |

## Nguyên tắc không đổi của nhánh

1. Truyện là chủ đề, kỹ thuật phục vụ truyện — như mọi nhánh AMN-16.
2. Semi-realistic 3D donghua như người thật, nét cả xa lẫn cận; cấm trôi về
   2D/anime/cartoon/cel-shading/2.5D/tranh sơn dầu tĩnh (STYLE LOCK nguyên văn
   trong mọi prompt).
3. Không trôi mặt/cảnh/chi tiết/nhân vật: CHARACTER LOCK + WARDROBE LOCK +
   sổ liên tục + sơ đồ liên kết chi tiết từng tập; Muse chủ động bổ sung liên kết.
4. Thoại nói thành tiếng phải nhép miệng đúng nhân vật đó; phân biệt thoại /
   suy nghĩ nội tâm (miệng khép, giọng vang vọng, sub nghiêng) / lời người dẫn.
   Nhãn “suy nghĩ” không được dùng để né lip-sync cho câu nói thành tiếng.
5. Thoại chèn thêm: một lớp tiếng duy nhất, chèn vào khoảng lặng/clip im lặng,
   đẩy thoại gốc lùi lại nguyên vẹn — không đè, không mất câu gốc (file 06).
6. Cường độ giọng khớp hành động trên hình: hô lệnh là hô lớn uy quyền,
   không yếu như nói lén (file 06).
7. Dựng sạch một lần từ base ổn định + clip mới; không vá chồng lên bản test
   đã chồng chéo, không ghi đè/méo source gốc.
8. Không ghi chữ “Minh họa do AI vẽ” lên khung hình; khai báo AI trong mô tả
   và màn hình ghi công cuối.
9. GitHub chỉ giữ text/script/hồ sơ; media lớn (clip, video, ảnh gốc) ở
   Drive/source-goc, không đẩy vào repo.
10. Git: nhánh riêng trên fork `VoTaTuan/Youtube-Plan`, PR vào fork `main` để
    chủ kênh merge; không push thẳng bất kỳ `main` nào; sau đó đồng bộ upstream
    `anhembedded/Youtube-Plan` bằng nhánh/PR riêng.

## Trạng thái Ali Baba Donghua 3D V7 (2026-12-19)

- Nguồn: 21 gói `Ali7pack01–21` chủ kênh cung cấp (161 clip 720p im lặng +
  track tiếng + phụ đề), cộng 6 clip chèn im lặng 1080p từ AI khác
  (INS-01..05, CHIEF-01). Không tạo video AI mới cho bản này.
- v12 dựng sạch: test thấp 640×360 (901,96s) + bản 1920×1080 (901,97s, upscale;
  phần base chỉ có bản 640×360 nên không phải chi tiết 1080 thật ở phần base —
  xem báo cáo builder). Chi tiết, SHA-256, số đo: `Ali-Baba-V7/BAO-CAO-BUILDER-V12.md`.
- Chủ kênh đã chốt không tạo CHIEF-02; giữ đoạn thủ lĩnh cải trang thương nhân/
  dự tiệc như nguồn dù mặt/dáng/trang phục lệch form chuẩn, không tốn thêm hạn
  mức AI khác cho đoạn đó.
- Chưa tuyên bố final được duyệt cho tới khi đủ 4 QC độc lập pass (file 07)
  và chủ kênh duyệt nội dung/QC.
