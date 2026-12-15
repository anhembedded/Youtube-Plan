# ZUP-01 v2.0 · Hồ sơ thử mỹ thuật AMN-15

**2026-12-15 · Đã dựng thử và rà sơ bộ. Chờ Owner nghiệm thu.** Phạm vi theo [D-220](../../../../../../Decisions/D-220_amn15-zup01-v2-art-direction-trial.md) và [Prompt Kit](../../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md). Các thử nghiệm là bản riêng và chưa đi vào cut Pilot.

## Bằng chứng hình và đoạn dựng

- [A/B giữ nguyên hình học](ab-locked-color.jpg). Trái là plate nguồn, phải là cùng plate chỉnh gamma, cân bằng kênh và saturation bằng FFmpeg. Thứ tự A, B, C, D. Đây là đối chiếu kiểm soát để cô lập tác động màu. Các thông số B/Pilot ngoài trời là gamma 1.12, gamma đỏ 0.96, gamma xanh dương 1.08 và saturation 1.07. Cảnh đêm giữ gamma 1.01 và chỉ tách màu nhẹ. Các thông số này thuộc lượt thử, không phải preset kênh.
- [A/B ImageGen](ab-imagegen.jpg). Trái là nguồn kế thừa, phải là ảnh thử v2.0. Đối chiếu riêng vì phép sinh ảnh có thể dịch nét và crop. Ảnh A và D giữ khung 16:9 nhưng đổi kích thước raster. B và C giữ kích thước nguồn.
- [Đoạn dựng A/B 11,6 giây](zup01-v2-ab-review.mp4). Bản tĩnh cắt nối, không thoại. 0:00 A café, 0:02,4 B ngoài trời, 0:05 C reaction, 0:06,4 D đêm, 0:09 E sprite. Reaction có hold ngắn để xem cú chốt khi chuyển cảnh. Video 1280 × 360, 30 fps, 348 frame, đã giải mã toàn bộ bằng FFmpeg. Kiểm trên điện thoại thật thuộc lượt Owner xem.

| Nhóm | Nguồn và ảnh thử | Quan sát QA và xử lý sau nghiệm thu |
| :--- | :--- | :--- |
| A · Café ban ngày | [MF-06](../../assets/images/MF-06_cafe-overplanned.jpg) · [A v2](A-cafe-v2.png) | Khung v2 mở sắc xanh qua cửa sổ, đọc rõ vải và nét mực. Gemma cười lớn, Cap giữ cái nhìn khó chịu nhẹ. Nét và chi tiết trang sổ, viền đồ vật có sai khác nhỏ. Giữ MF-06 hiện tại. Ưu tiên grade trên plate nếu cảnh cần khớp pixel với insert. |
| B · Ngoài trời | [VA-334 gallery arrival](../../assets/images/final-pacing/transitions/VA-334_env06-gallery-arrival.png) · [B v2](B-street-v2.png) | Kem sáng và xanh trời tách khỏi nền tốt hơn. Mảng tweed, denim, bóng đổ và dáng đi vẫn đọc được. Rà texture chi tiết và màu local trong toàn cụm street → gallery cùng nguồn sáng. Đây là nhóm ưu tiên sửa có chọn lọc. |
| C · Reaction | [VA-301 Cap mug](../../assets/images/final-pacing/VA-301_art-08-02-cap-mug-reaction.png) · [C v2](C-reaction-v2.png) | Màu ly và nền tách tốt, Cap vẫn diễn tiết chế. Nét ở kính và tóc cần soi cùng shot đứng trước. Giữ thời điểm reveal và biểu cảm hiện tại. |
| D · Đêm | [BP-14 Rio và Libby](../../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [D v2](D-night-v2.png) | Đèn dây và skyline vẫn có tương phản ấm/lạnh, bối cảnh vẫn đọc là đêm. Tương phản của hai nhân vật vẫn nhẹ, đúng cảnh. Giữ BP-14 làm chuẩn chất liệu. Lượt sinh lại chỉ là stress test, không có lý do thay nguồn. |
| E · Sprite Cap | [Sprite kế thừa](../../../../Channel/characters/cap/sprites/cap_tactile_listening.png) · [E v2 RGBA](E-sprite-v2.png) · [Ghép thử cạnh nhau](E-sprite-composite-ab.jpg) | Alpha có cả 0 và 255. Ghép cùng nền Corner Café, cùng vị trí và chiều cao để soi tóc, da, tweed và mép. Mẫu v2 tách nền được, nhưng chưa chốt độ khớp bóng và registration với plate sản xuất. Đây là phép thử ghép chất liệu, chưa khóa occlusion/mặt bàn Mode B. Giữ sprite hiện tại. Chỉ sửa hoặc tạo lại sprite cho riêng cảnh nếu vào bản dựng thật vẫn lộ viền, ánh sáng hoặc điểm neo. |

## Rà asset Pilot

Đã đối chiếu các plate A–C, sprite dùng lại và [contact sheet v2.37](../qg7-v237/contact-sheet-v237.jpg) của toàn tập, đồng thời kiểm kê [shot table v2.41](../qg7-audio-revision/v241-shot-table.json). Bản MP4 v2.41 không có tại đường dẫn bàn giao trên máy chạy kiểm. Các nhận xét màu dưới đây là rà nhóm asset và ảnh đại diện, chưa phải nghiệm thu từng shot của v2.41. Thư mục AMN-15 hiện có một video. Short, Notebook và Passive Listening truy vết theo asset Pilot dùng chung.

| Nhóm | Khuyến nghị sau Owner Gate |
| :--- | :--- |
| Giữ | Nội thất tối có đèn bàn, cảnh sofa/điện thoại đêm, ngoại cảnh theo hoàng hôn có chủ đích, chất giấy Notebook và local colors đã khóa. Giữ câu chuyện, nhịp dựng, sprite được duyệt và asset gốc trong cut hiện tại. |
| Ưu tiên đối chiếu và sửa có chọn lọc | Café ban ngày, arrival/gallery và market: kiểm mảng cam/nâu và mức tách màu khi so các góc cùng sequence. Thử cùng một grade trên cụm có chung nguồn sáng và duyệt chỗ nối. |
| Chỉ tạo lại khi thấy lỗi nguồn | Cận Opening đã có lịch sử lệch nét/da, insert bị mất texture và sprite lệch bóng/viền sau ghép. Dùng [shot hiện hành](../../long/06_VISUAL_STORYBOARD.md) để kiểm chính xác plate trước khi quyết định. Chưa có lệnh thay hàng loạt hoặc chỉ định thay plate nào trong bản dựng khóa. |

## Truy vết phụ thuộc và validator

- Thay nội dung prompt kit tại đường dẫn đầu mối cũ. Đồng bộ rule tạo ảnh, CH-7/CH-10, Style Guide, Visual QA của QG-6 AMN-15, hồ sơ kênh, Presentation Design System và storyboard đang dùng. Quy tắc đính BP-14 vô điều kiện được thay bằng lựa chọn theo vai trò. Banner/poster và các prompt cũ còn giữ ánh đèn, palette và ảnh neo theo đúng lượt dựng lịch sử.
- [Registry](../../../../Channel/visual-references/README.md#color-and-mood-references) ghi ba Color and Mood References đã so SHA-256 với ảnh gửi. Giữ ID và vai trò material của BP-14. Dùng đường dẫn thật cho banner, không cấp mã mới.
- Đã rà Niche.md, Character Bible, sáu profile.json, Character Canon, các tập tin prompt_references, schema/loader của vidkit, token UI, hướng dẫn dựng và cổng chung. Những mục này không cần đổi dữ liệu canonical, vai trò renderer hoặc mặc định UI vì màu cảnh nằm ở Layer 5, ở ngoài schema canon. AMN-15 hiện không có Visual-Style-and-Workflow.md. Giữ kết quả, manifest và register của các revision cũ làm hồ sơ nguồn.
- Đã chạy validator tài liệu và 4 bài kiểm contract nhân vật/comic. Đã đọc kích thước ảnh, alpha của sprite và giải mã clip A/B.

## Owner Gate

Owner chọn các mẫu dùng làm benchmark sau khi xem A–E, clip trên điện thoại và mức khớp sprite. Sau đó mới áp dụng v2.0 vào production, xác nhận phạm vi các plate ban ngày cần chỉnh và kiểm continuity trên đúng bản dựng. Hồ sơ này chưa ghi Approved, QG PASS hay kết quả nghiệm thu trên Studio.
