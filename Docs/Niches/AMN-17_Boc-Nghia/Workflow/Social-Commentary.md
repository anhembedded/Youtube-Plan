# Quy trình video bình luận xã hội · AMN-17

**Thể loại:** Think Deep – Social Commentary, Nathan bình luận trực diện, hình kể chuyện bằng comic animation 2D theo nhịp lời. [D-246](../../../Decisions/D-246_amn17-comic-animation.md) ghi hướng owner chốt. Nguồn cho thể loại và cách xử lý bản lời owner: [SRC-685 và SRC-686](../Sources.md). [Quy chuẩn biên tập](../rules/01_EDITORIAL_RULES.md) · [Quy chuẩn hình và tiếng](../rules/03_STYLE_GUIDE.md).

## Bắt đầu từ đầu vào của tập

1. **Nếu owner đã chọn kịch bản:** Dùng bản đó trực tiếp làm Tầng 5. Giữ tiêu đề, thứ tự các phần và lời. Chỉ biên tập khi owner giao cụ thể. Lưu nhận xét về dữ kiện, quyền hoặc câu khó đọc bên cạnh kịch bản.
2. **Nếu cần viết mới:** Dùng luận điểm và giọng trong brief hiện hành. Chọn cách vào đề, miếng hài và độ dài theo chủ đề. Tham khảo [MCI](MCI.md) khi hữu ích.
3. **Nếu owner giao làm tiếng hoặc hình:** Lấy nguyên thoại từ bản hiện hành trong Tracking. Chỉ dẫn giọng, khoảng ngắt, phụ đề và hình minh họa phục vụ nhịp bài bình luận. Khi cần tách lời để thu, kiểm phần lời thu khớp bản đã chọn. Đưa ghi chú kỹ thuật ra ngoài lời đọc. Khi lên hình hoặc duyệt bản dựng, mở [nhận diện CH-8](../Channel/BRAND-IDENTITY.md), [spec CH-9](../Channel/ART-STYLE-SPEC-genz-machiavelli-red.md) và [chỉ mục BP](../Channel/visual-references/README.md).
4. **Khi có bản dựng:** Rà tiếng rõ, nhịp mỉa tự nhiên, hình theo ý và nguồn hoặc nhãn minh họa cần thiết. Kiểm điều kiện nền tảng và phạm vi đăng trong bước duyệt tương ứng.

Tên các tầng dùng để định vị công việc. Tầng 5 là bản lời, Tầng 6 là cách đưa hình và tiếng đi theo bản lời. Các mẫu tra cứu của dự án không tự cấp quyền đổi thể loại, viết lại nội dung hay thêm hồ sơ. Cấu trúc tư liệu, lời dẫn báo cáo, ma trận cảnh và tài liệu phim tài liệu chỉ dùng khi một tập được giao theo hướng đó.

## Từ lời thoại đến comic animation

Khi làm storyboard Tầng 6 từ bản lời đã chọn, áp dụng `.agents/skills/direct-2d-animation/SKILL.md`. Mỗi screen là một trang. Dàn các ô quanh một chuyển biến của bài bình luận, chẳng hạn từ tình huống đời thường đến chỗ lộ tiêu chí ngầm. Lời Nathan đặt điểm rơi, còn thứ tự nhìn và phản ứng do trang truyện kể.

Mở [CH-5](../rules/03_STYLE_GUIDE.md), [CH-8](../Channel/BRAND-IDENTITY.md), [CH-9](../Channel/ART-STYLE-SPEC-genz-machiavelli-red.md) và [BP-05](../Channel/visual-references/README.md#bp-05--comic-animation). Dùng Pilot 01 để tham chiếu cách dàn trang và chuyển động. Dùng Gen Z Machiavelli Red và hướng mỹ thuật đã duyệt của tập nếu có cho prompt.

Ghi một prompt và một master đầy đủ cho mỗi trang, rồi cắt từng ô từ master để chuyển động cả ô và đưa chữ thoại vào theo cue. Hình bên trong ô giữ tĩnh. Dùng [mẫu bàn giao trang truyện](../../../Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) để lưu tọa độ crop và trạng thái theo từng cue. Nếu chưa có take, neo cue vào cụm lời và đánh dấu thời gian tạm. Khi có phạm vi dựng, giao trang, lớp hình và cue sang Vidkit để ráp thử. Giữ nhãn minh họa và kiểm thứ tự đọc, độ rõ phụ đề và nhịp mỉa trên màn hình đích.

Ví dụ minh họa cho BN-01. Trang mở bằng ô lớn cho thấy một buổi hẹn. Ô chen để lộ góc hồ sơ dưới bàn tay. Tới “vòng phỏng vấn”, ô hồ sơ mở rộng và người xem nhận ra bố cục giống bàn tuyển dụng. Cả ba ô được tạo chung trong một master. Crop ô hồ sơ từ master để dựng inset và cue lộ ô riêng.

## Áp dụng BN-01

[Tracking](../Videos/bn01-hai-thuoc-do-2026/TRACKING.md) dẫn đến bản bình luận nguyên văn sáu phần, thời lượng đề xuất 6–8 phút. File đó là đầu vào cho bàn đọc, chia beat và đạo diễn trang comic. Phương án short và bản thử 44 giây nằm trong lịch sử của tập.
