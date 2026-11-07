# Dấu hiệu tin cậy: cho người xem thấy hiện vật thật, dữ kiện có nguồn, giọng là AI (AMN-8)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-07) |
| Status | Hồ sơ nghiên cứu (đã đóng): Owner duyệt cả 5 đề xuất và C2PA phương án A ([D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)); quy chuẩn chính thức của kênh nằm ở [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md) (`CH-9`) |
| Hỏi bởi | Owner: nội dung đã xác thực nhưng người xem không biết; có nên đưa thông tin hiện vật vào video và còn cách nào khác (chat, 2026-11-07) |
| Áp cho | Video thử 02 ([EPIC-006J](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006J_pilot-02-timed.md)) và các video sau |
| Next step | Đưa (1) đến (3) vào kịch bản video 02 và kiểu dựng chung; owner làm (4), (5) khi đăng |

## At a glance
| | |
| :--- | :--- |
| Kết luận | Nói được "ảnh thật của bảo tàng, dữ kiện có nguồn, giọng đọc là AI"; **không** được nói "không dùng AI" vì giọng là AI |
| Phát hiện mới | File giọng ElevenLabs mang chữ ký C2PA ghi "trainedAlgorithmicMedia"; bản cuối dựng lại bằng ffmpeg không còn chữ ký đó (đo, SRC-226). YouTube tự gắn nhãn AI khi file có C2PA và nhãn đó không gỡ được (SRC-224) |
| Bằng chứng về hiệu quả | Yếu: chưa có số đo nào cho thấy chữ ghi nguồn trên màn hình làm tăng lượt xem; một nghiên cứu nhỏ (12 người, CHI 2024, do trợ lý nghiên cứu báo lại, chưa đọc) cho thấy trích nguồn làm người xem chấm độ tin cao hơn. Mọi đề xuất dưới đây là nhận định, đo bằng KPI sau khi đăng |

## 1. Điều đã kiểm
| # | Điều | Nguồn |
| :--- | :--- | :--- |
| 1 | YouTube bắt khai báo nội dung AI "that seems realistic" (người thật nói điều không nói, cảnh không có thật, nhạc AI). Không phải khai báo: nội dung không giống thật, chỉnh nhỏ, kịch bản, phụ đề, giọng tự nhân bản của chính mình | SRC-224 (đọc lại SRC-192) |
| 2 | YouTube: nhãn cho âm thanh AI không phải nhạc nằm ở phần mô tả mở rộng; nhãn trên trình phát chỉ cho nhạc hoặc hình giống ảnh thật. Khai báo không giảm phân phối hay kiếm tiền | SRC-224 |
| 3 | YouTube tự gắn nhãn khi file có C2PA hoặc hệ thống phát hiện AI; nhãn từ C2PA không đổi được. Ai thường xuyên không khai báo có thể bị gắn nhãn tay hoặc phạt, kể cả tạm dừng Partner Program | SRC-224 |
| 4 | Cleveland: ảnh CC0 không bắt ghi nguồn; nếu ghi thì theo dạng "Artist. Title. Date. Medium. Dimensions. The Cleveland Museum of Art. Credit Line. Accession Number. URL"; ghi nguồn không có nghĩa bảo tàng xác nhận, và không được dùng nhãn hiệu của bảo tàng | SRC-225 (đọc lại SRC-127) |
| 5 | File giọng VA-13 của video 01 có C2PA do ElevenLabs ký, kiểu nguồn "trainedAlgorithmicMedia"; bản cuối v5 không có C2PA | SRC-226 (đo) |
| 6 | Shorts: link trong mô tả và bình luận không bấm được (do trợ lý nghiên cứu báo lại, chưa đọc trang) | Chưa kiểm, không dùng làm Fact |

## 2. Đề xuất
| # | Làm gì | Ở đâu, tốn bao nhiêu | Vì sao |
| :--- | :--- | :--- | :--- |
| 1 | Thẻ hiện vật theo dạng ghi nguồn của bảo tàng (tên, niên đại, chất liệu, kích thước, bảo tàng, số hiệu) | 3 giây cuối video; kiểu dựng chung từ video 02 | Người xem thấy vật thật, tự tra được (§1 dòng 4) |
| 2 | Dòng nhỏ "Real museum photograph · The Cleveland Museum of Art" ở góc trên trong 2 đến 3 giây đầu, như dòng ghi nguồn ảnh 1918 ở video 01; thẻ cuối có thêm "Narration: AI voice" | Không thêm giây | Chống hiểu lầm hình là AI khi người xem thấy nhãn AI (§1 dòng 2) |
| 3 | Mô tả mở đầu bằng một khối minh bạch: ảnh thật CC0 và số hiệu; kịch bản do kênh viết từ các nguồn; bản đồ và chữ do kênh làm; "Narration: AI voice (synthetic)"; rồi danh sách nguồn đánh số | Khoảng 30 giây mỗi video theo mẫu | Thay dòng "Narration: AI voice" đơn lẻ (D-031) bằng câu đầy đủ hơn |
| 4 | Bình luận ghim: nguồn và đường báo lỗi ("Spotted an error? Reply here; we correct it and note the change") | Owner đăng, khoảng 1 phút | Cho thấy kênh sửa lỗi công khai |
| 5 | Trang giới thiệu kênh: "How we make these videos" (ảnh CC0 của bảo tàng, kịch bản tự viết có nguồn, giọng AI, cách sửa lỗi) | Một lần, owner dán, khoảng 30 phút | Giải thích cho người xem và cho người xét Partner Program (nội dung không làm hàng loạt) |
| 6 | Quyết định về C2PA (§1 dòng 3, 5): xem §3 | — | Owner chọn |

**Không làm:** viết "no AI" hay "100% human"; tự vẽ huy hiệu "Verified" (dễ giống dấu xác minh của nền tảng); dùng logo bảo tàng hay chữ "official", "in partnership with" (§1 dòng 4); mã QR hay link trong video; chụp trang web bảo tàng đưa vào video.

## 3. C2PA của file giọng
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ như video 01: dựng lại bằng ffmpeg (chữ ký mất), tự khai báo bằng chữ (D-031) | Nhãn do kênh chọn chỗ; người xem không thấy nhãn AI chung cho cả video | Chữ ký nguồn gốc bị bỏ; nếu nền tảng tự phát hiện giọng AI thì vẫn gắn nhãn (YouTube cho sửa, §1 dòng 3) |
| B. Giữ chữ ký C2PA trong bản cuối | Minh bạch tối đa, đúng chuẩn ngành | YouTube và có thể TikTok tự gắn nhãn AI cho cả video, không gỡ được (§1 dòng 3); người xem có thể nghĩ hình là AI |
| C. A, và trên YouTube chọn "AI use: Yes" | Nhãn chỉ ở mô tả mở rộng cho âm thanh AI (§1 dòng 2); tránh rủi ro "không khai báo" (§1 dòng 3) | Không bắt buộc với giọng đọc chung (§1 dòng 1); câu nhãn của YouTube có thể nói chung "âm thanh hoặc hình" |

Đề xuất của trợ lý: A cho video thử 02, như video 01, để KPI hai video so được; xét lại C ở Plan, khi đọc được nhãn thật trên Studio của video 01.

## 4. Lan ngược
| Mã | Thay đổi |
| :--- | :--- |
| D-018, D-031 | Chưa đổi; đề xuất 3 và đề xuất 6 cần owner quyết |
| PB-7, PB-11 | Thêm cách kiểm trong brief video 02 khi owner chọn |
| R-6 | AI-rule thay đổi: thêm nguy cơ nhãn tự động từ C2PA (§1 dòng 3, 5) |

## Sources
SRC-224, SRC-225, SRC-226 ([Docs/README.md §7](../../../README.md#7-source-register)).
