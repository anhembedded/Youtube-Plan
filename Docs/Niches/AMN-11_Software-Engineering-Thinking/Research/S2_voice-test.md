# S-2 (AMN-11) — Thử giọng tiếng Việt có thuật ngữ tiếng Anh, đo niềm tin

| Mục | Nội dung |
| :--- | :--- |
| Status | Có phản ứng đầu của owner (§6); Blueprint ready: kịch bản thử và phiếu nghe đã viết; chờ owner tạo giọng và mời người nghe (chưa có số đo) |
| Version | 0.1 (2026-11-10) |
| Epic | [EPIC-008C](../../../../Tasks/epics/EPIC-008_derisk-software-engineering-thinking/incomplete/EPIC-008C_voice-trust-spike.md) |
| Kiểm | A14, R-23, AX-6, AX-7 ([Discover §6a](Discover.md)) |
| Official spec | Chưa có; kết luận đi vào [Channel/README](../Channel/README.md) nếu owner duyệt |

## At a glance
- **Vấn đề:** người làm phần mềm có tin một kênh giọng AI, không lộ mặt, khi giọng đọc sai hoặc lạ ở thuật ngữ (A14)? Chưa nghe thử lần nào.
- **Làm gì:** đoạn đọc 30–45 giây có năm thuật ngữ bắt buộc; 5–10 người làm kỹ thuật nghe và chấm theo phiếu §3.
- **Chưa làm:** tạo giọng, mời người nghe, đọc kết quả. Mọi con số ở §4 là ngưỡng đề xuất (e.g.), chưa là số đo.
- **Chờ owner:** tạo giọng trên ElevenLabs (Q-016: tài khoản và công cụ trả tiền do owner), mời người nghe, gửi lại phiếu đã gộp.
- **Bước tiếp:** kết luận giữ giọng AI, đổi giọng, hay owner cân nhắc giọng thật (R-23), rồi EPIC-008D.

## 1. Gói và model
Fact (D-025, owner 2026-11-05): loạt AMN-8 dùng model Eleven v4 trên tài khoản của owner, nên model có trong gói đang dùng. Fact (SRC-254, kiểm 2026-11-10): Eleven v4 hỗ trợ tiếng Việt. Chưa biết: chất lượng tiếng Việt và cách đọc thuật ngữ tiếng Anh; đó là điều bài thử này đo (A14).

## 2. Kịch bản thử (lời đọc, tiếng Việt; từ tiếng Anh viết phiên âm)
Quy tắc của owner ([D-044](../../../Decisions/D-044_amn11-english-terms-phonetic.md)): mọi từ tiếng Anh trong lời đọc viết bằng phiên âm tiếng Việt, không dán nguyên chữ Anh vào giọng. Chủ đề theo [D-042](../../../Decisions/D-042_amn11-first-topic-deep-vs-shallow-copy.md); dữ kiện đã chạy code kiểm ([S-1 §1](S1_animation-spike.md)). Năm thuật ngữ bắt buộc: dependency injection, race condition, unit testing, system architecture, RTOS.

Bảng phiên âm dùng trong đoạn thử (bản nháp của trợ lý; owner nghe và sửa chỗ nào đọc chưa giống người làm nghề hay nói):

| Từ gốc | Viết phiên âm |
| :--- | :--- |
| shallow copy | sa-lâu cóp-pi |
| deepcopy | đíp-cóp-pi |
| socket | sóc-két |
| Python | Pai-thần |
| module | mô-đun |
| dependency injection | đi-pen-đần-xi in-giếc-sần |
| unit testing | diu-nít tét-ting |
| system architecture | xít-tồm ác-ki-téc-chờ |
| race condition | rết cần-đi-sần |
| RTOS | A-R-T-O-S, đọc từng chữ: "a rờ tê ô ét" |

> Bạn nghĩ sao chép một đối tượng là chép hết mọi thứ bên trong? Với sa-lâu cóp-pi, bản sao dùng chung sóc-két với bản gốc. Đóng bản gốc, bản sao cũng mất kết nối. Còn đíp-cóp-pi của Pai-thần thì báo lỗi, vì không thể sao chép một sóc-két. Vậy sao chép là chuyện ai sở hữu tài nguyên, không chỉ là chép bộ nhớ. Cách hay dùng là đi-pen-đần-xi in-giếc-sần: đưa kết nối từ bên ngoài vào, để diu-nít tét-ting thay nó bằng một đối tượng giả, không cần mạng. Trong xít-tồm ác-ki-téc-chờ, quyết định này nằm ở ranh giới giữa các mô-đun. Còn trên a rờ tê ô ét, hai tác vụ cùng đụng một tài nguyên mà không có khóa sẽ gây ra rết cần-đi-sần.

Khoảng 115 từ; ước tính 35–45 giây khi đọc (Assumption: chưa đo, owner báo độ dài thật). Cách tạo: dán nguyên văn, không thêm thẻ cảm xúc ở lần đầu. Nếu một từ nghe lạ, chỉ đổi cách viết phiên âm của từ đó rồi tạo lại, ghi cả hai bản để so (đổi một thứ mỗi lần). Điều thử đo vì thế là: giọng đọc phiên âm có nghe tự nhiên và đúng như người làm nghề nói không (A14).

## 3. Phiếu nghe (gửi người nghe; không thu tên hay dữ liệu cá nhân)
Người nghe: 5–10 người đang làm phần mềm, nghe một lần trên điện thoại. Mỗi câu chấm 1 (rất kém) đến 5 (rất tốt).

| Câu | Hỏi | Kiểm |
| :--- | :--- | :--- |
| 1 | Giọng nghe tự nhiên đến mức nào? | AX-6 |
| 2 | Năm thuật ngữ (kể tên từng cái) nghe giống cách người làm nghề hay nói đến mức nào? Ghi thuật ngữ nào nghe lạ | AX-7 |
| 3 | Bạn tin nội dung đến mức nào khi nghe giọng này? | A14 |
| 4 | Nếu kênh này ra video đều đặn, bạn có theo dõi không? (có / không / tùy giọng) | A14, KPI-3 |
| 5 | Giọng thật của người làm nghề sẽ khiến bạn tin hơn không? (hơn / như nhau / kém hơn) | R-23 |
| 6 | Một câu: điều làm bạn khó chịu nhất khi nghe | — |

Mức kinh nghiệm (dưới 2 năm / 2–5 / trên 5) hỏi như một ô chọn, không hỏi nơi làm việc.

## 4. Đọc kết quả (ngưỡng đề xuất, owner duyệt trước khi nghe)
| Kết quả | Kết luận đề xuất |
| :--- | :--- |
| Trung vị câu 1–3 đều từ 4 trở lên (e.g.) và đa số "có/tùy giọng" ở câu 4 | Giữ giọng AI; A14 giữ nguyên Open tới khi có KPI-3 thật |
| Câu 2 thấp nhưng câu 1 cao | Sửa cách đọc thuật ngữ (phiên âm, đổi voice), nghe lại |
| Câu 1–3 thấp, hoặc đa số chọn "hơn" ở câu 5 | Đổi giọng; nếu vẫn thấp, owner cân nhắc giọng thật (cần owner quyết, C7 và Q-009) |

Giới hạn: mẫu 5–10 người owner mời là mẫu thuận tiện (thiên lệch chọn mẫu, có thể quen owner nên chấm nhẹ tay); không thay KPI-3 đo trên người xem thật. Chỉ dùng để loại giọng rõ ràng tệ, không để khẳng định giọng tốt.

## 5. Bước tiếp
Owner tạo giọng và mời người nghe → trợ lý gộp phiếu, ghi §6, cập nhật A14 và R-23, viết D nếu đổi giọng. Duyệt: owner.

## 6. Kết quả
- **Phản ứng đầu của owner (2026-11-10, SRC-270):** nghe bản giọng AI đọc phiên âm, owner thấy rất tệ và nghĩ tới việc tự thu âm. Đây là một người nghe (chính owner, đã biết kịch bản), chưa phải phiếu 5–10 người; chưa có tệp trong repo nên chưa biết lỗi nằm ở phiên âm, ở giọng hay ở nhịp. Chưa kết luận, nhưng R-23 đang có tín hiệu thật.
- **Kết luận (D-045, SRC-271):** owner tự thu âm; không cần nghe thử 5–10 người để chọn giọng. §3 và §4 giữ lại làm tham khảo nếu sau này đổi sang giọng AI. Bước kế: mẫu thu của owner, đo âm lượng và độ ồn.
- **So sánh đề xuất (không còn dùng):** ba bản cùng đoạn: (1) giọng AI đọc phiên âm; (2) giọng AI đọc để nguyên chữ Anh; (3) owner tự đọc, nói thuật ngữ như vẫn nói với đồng nghiệp. Người nghe không biết bản nào là bản nào.
