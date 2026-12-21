# Donghua 3D — nhánh sản xuất trong AMN-16

> Chốt của chủ kênh (2026-12-19): **Donghua 3D là một nhánh sản xuất bên trong
> AMN-16** (World Tales Retold in Vietnamese), **không phải niche mới**. Nó chạy
> song song/cạnh tranh chất lượng với nhánh tranh/ảnh tĩnh hiện tại của cùng
> AMN-16: cùng truyện, cùng kênh, cùng rule kể chuyện; khác ở lớp hình
> (clip 3D bán hiện thực chuyển động thay cho tranh tĩnh zoom chậm).

**Từ 2026-12-21:** nhánh này chỉ chạy khi chủ kênh ra lệnh riêng ([rules/01 §4](../../rules/01_EDITORIAL_RULES.md)).

## Tệp của nhánh

- [Quy trình donghua](Quy-trinh-donghua.md): quy trình và rule duy nhất.
- [Mẫu diagram liên kết](Diagram-mau.md).
- [Chống đè tiếng và lip-sync](Rule-chong-de-tieng-lip-sync.md), [QC 3D 4 vòng](QC-3D-4-vong.md).
- Hồ sơ tập Ali Baba V7: [khóa nhân vật](../../Videos/ali-baba-forty-thieves-2026/donghua/01-CHARACTER-WARDROBE-LOCK.md), [sổ liên tục](../../Videos/ali-baba-forty-thieves-2026/donghua/02-So-lien-tuc-continuity-ledgers.md), [prompt và clip](../../Videos/ali-baba-forty-thieves-2026/donghua/03-Prompt-nguyen-van-va-clip-inventory.md), [prompt clip chèn](../../Videos/ali-baba-forty-thieves-2026/donghua/04-Prompt-gui-AI-khac-tao-clip-chen-thoai-AliBaba-V7.md), [meme](../../Videos/ali-baba-forty-thieves-2026/donghua/05-Meme-5-va-CHIEF-01-Vao-hang.md), [builder v12](../../Videos/ali-baba-forty-thieves-2026/donghua/BAO-CAO-BUILDER-V12.md), [final v13](../../Videos/ali-baba-forty-thieves-2026/donghua/BAO-CAO-FINAL-V13.md).
- [Dữ liệu meme](../../Research/meme/README.md).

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
   đẩy thoại gốc lùi lại nguyên vẹn — không đè, không mất câu gốc (Rule-chong-de-tieng-lip-sync).
6. Cường độ giọng khớp hành động trên hình: hô lệnh là hô lớn uy quyền,
   không yếu như nói lén (Rule-chong-de-tieng-lip-sync).
7. Dựng sạch một lần từ base ổn định + clip mới; không vá chồng lên bản test
   đã chồng chéo, không ghi đè/méo source gốc.
8. Không ghi chữ “Minh họa do AI vẽ” lên khung hình; khai báo AI trong mô tả
   và màn hình ghi công cuối.
9. Repo là kho chính: media của video (ảnh, clip, giọng, nhạc, bản cuối) nằm trong thư mục video của repo, mỗi tệp dưới 50 MiB (D-028), không lấy từ Drive.
10. Git: theo [rules/01 §4](../../rules/01_EDITORIAL_RULES.md), mục Git workflow.

## Trạng thái Ali Baba Donghua 3D V7 (2026-12-19)

- Nguồn: 21 gói `Ali7pack01–21` chủ kênh cung cấp (161 clip 720p im lặng +
  track tiếng + phụ đề), cộng 6 clip chèn im lặng 1080p từ AI khác
  (INS-01..05, CHIEF-01). Không tạo video AI mới cho bản này.
- v12 dựng sạch: test thấp 640×360 (901,96s) + bản 1920×1080 (901,97s, upscale;
  phần base chỉ có bản 640×360 nên không phải chi tiết 1080 thật ở phần base —
  xem báo cáo builder). Chi tiết, SHA-256, số đo: `../../Videos/ali-baba-forty-thieves-2026/donghua/BAO-CAO-BUILDER-V12.md`.
- Chủ kênh đã chốt không tạo CHIEF-02; giữ đoạn thủ lĩnh cải trang thương nhân/
  dự tiệc như nguồn dù mặt/dáng/trang phục lệch form chuẩn, không tốn thêm hạn
  mức AI khác cho đoạn đó.
- Chưa tuyên bố final được duyệt cho tới khi đủ 4 QC độc lập pass (QC-3D-4-vong)
  và chủ kênh duyệt nội dung/QC.
