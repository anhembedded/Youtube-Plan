# AMN-16 — World Tales Retold in Vietnamese (Cổ tích và thần thoại thế giới kể lại bằng tiếng Việt)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.1 (2026-12-16: nâng cấp chuẩn Tầng 0 & Kênh cho Narrator Personality, Meme Văn hóa, Diễn xuất Giọng đọc & Đồng bộ `05`/`05b` theo [D-228](../../Decisions/D-228_amn16-production-standard.md), [D-237](../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md)) |
| Genre Profile | **`Profile 2 — Story / Comic / Learning` + `Profile 4 — Video AI / Generative Visuals`** ([`README.md §1.1`](../../Documentary-System/README.md#11-phân-nhánh-theo-loại-ngách-genre-profiles--chống-mỏ-neo)): *Entertainment-first Storytelling*, giọng người bạn kể chuyện có cá tính/hài *deadpan*; hình thức **comic + Video AI** (kiểm đồng nhất nhân vật, prompt sheet, gắn nhãn AI, QC chuyển động ở `QG-6..QG-8`); không biến kịch bản thành bài giảng hay kiểm toán sử học kiểu `AMN-13`. |
| Trạng thái | **Gate 2 đã duyệt (`D-223`) · De-risk hẹp** (tạm dừng AMN-8 để nhường chỗ); mở song song thử nghiệm `aladdin` (Shorts `EPIC-049`) và `ali-baba` (`long/vi`) |
| Nối với | [PRO-022](../../../Tasks/proposal/PRO-022.md), [EPIC-048](../../../Tasks/epics/EPIC-048_discover-world-tales-vietnamese/README.md), [EPIC-049](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/README.md), [Hồ sơ Kênh (`Channel/`)](Channel/README.md), [Luật Tầng 0 (`rules/`)](rules/00_PROJECT_CONSTITUTION.md), [Production-Standard](Workflow/Production-Standard.md) |

## Đọc theo thứ tự này (cửa vào duy nhất)

Khi hai tài liệu lệch nhau, bản mới hơn thắng ([D-244](../../Decisions/D-244_amn16-consolidation-newest-rule-wins.md)). **Sửa vào đúng tệp dưới đây, không tạo tệp luật mới.**

| Thứ tự | Đọc | Trả lời câu hỏi |
| :---: | :--- | :--- |
| 1 | [HANDOVER.md](HANDOVER.md) | Đang làm tới đâu |
| 2 | [rules/00](rules/00_PROJECT_CONSTITUTION.md) | Ranh giới đỏ |
| 3 | [rules/01](rules/01_EDITORIAL_RULES.md) | Biên tập, **cổng 0–6**, Git, bản địa hóa 3 ngôn ngữ |
| 4 | [rules/02](rules/02_EVIDENCE_RULES.md), [rules/03](rules/03_STYLE_GUIDE.md) | Chứng cứ; giọng, hình, comic-panel |
| 5 | [Channel/](Channel/README.md) | Chuẩn kênh `CH-n`, `AX-n` |
| 6 | [Production-Standard](Workflow/Production-Standard.md) | Cách làm và bảng QC |
| Chỉ khi được lệnh | [Workflow/donghua/](Workflow/donghua/README.md) | Nhánh donghua 3D |

Thư mục khác: `Research/` (khảo sát, dữ liệu meme; chưa chính thức), `Videos/<slug>/` (mỗi video; bản cũ nằm trong `archive/`).

## At a glance
| | |
| :--- | :--- |
| Ngách là gì | **Kênh kể chuyện có chiều sâu (*Entertainment-first Storytelling*), KHÔNG phải kênh kiến thức dùng truyện làm ví dụ** (chỉ đạo Owner `2026-12-16`): truyện cổ và thần thoại thế giới kể lại bằng tiếng Việt cho khán giả người lớn ([D-222](../../Decisions/D-222_amn16-adult-audience.md)) — người bạn kể chuyện có cá tính, quan điểm, óc hài hước *deadpan*, bình luận tinh tế và văn hóa Gen Z phù hợp hoàn cảnh (`CH-2`/`CH-3`), dữ kiện/khảo cứu không biến kịch bản thành bài giảng (`CH-4`, tri thức chỉ xuất hiện khi phục vụ tình tiết/payoff hoặc chuyển vào Show Notes/mô tả) |
| Đạt ở đâu | Gate 2 PASS có điều kiện ([D-223](../../Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)); đã chuẩn hóa quy chuẩn sản xuất ([D-228](../../Decisions/D-228_amn16-production-standard.md)), luật Tầng 0 ([`rules/`](rules/00_PROJECT_CONSTITUTION.md)), hồ sơ kênh ([`Channel/`](Channel/README.md)), `Ali Baba` `long/vi` (`Rev 2.6`) + `short/vi` (`v3.0 Story Trailer`) & lịch sử `Aladdin` (`VP-036_vi`) ([`HANDOVER.md`](HANDOVER.md)) |
| Chưa biết | RPM thật của khán giả Việt (chỉ báo $0,136 mỗi 1.000 lượt xem), có bị nhãn trẻ em (`R-48`) hay nội dung không xác thực (`R-49`) không, giờ mỗi video (`KPI-7`), chốt `Voice ID` & `K1`/`K2` cho bản dài |
| Cần owner duyệt | Giữ quyền duyệt tại `HG-1`..`HG-3`, chốt `Voice ID`/cấu hình giọng qua **Voice Quality Gate** (không tự gen hàng loạt hay đổi giọng), nguồn/bản quyền ngoài phạm vi CC0 và việc đăng công khai |
| Bước tiếp | Xem [`HANDOVER.md`](HANDOVER.md): Owner nghe duyệt Scratch A/B `ali-baba` (`Trọng Nhân` vs `Tung Anh`, `K1`/`K2`) + hoàn tất `02_SOURCE_DOSSIER.md`; đồng thời tiếp tục `Aladdin` theo [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) |

Hồ sơ ngách là bản tóm tắt; số đo và nguồn ở [Research/Discover.md](Research/Discover.md) và [Sources.md](Sources.md).

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Khán giả là người lớn ([D-222](../../Decisions/D-222_amn16-adult-audience.md)). Định hướng từ `2026-12-16` (`Owner directive`): **kể chuyện có chiều sâu (*Entertainment-first Storytelling*)**, không phải kênh kiến thức dùng truyện làm ví dụ — bản dài (`16:9`) kể trọn mạch truyện nhập vai và payoff nhân vật; bản ngắn (`9:16`, độ dài tùy video) là **Story Narrative Trailer** trích một cung tình huống/cao trào dừng trước kết cục để dẫn sang bản dài (thay cho hướng short kiến thức nguồn gốc `Aladdin` trước đó; xem [Discover §4](Research/Discover.md)).
## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Chưa có số đo hành vi; chuyển De-risk. Số đo thị trường ở SRC-558. RPM Việt khoảng $0,136 mỗi 1.000 lượt xem (SRC-571). Xem [Discover §4](Research/Discover.md).
## 3. Nguồn và quyền (DA-6)
Nguồn chính (Galland, Lane, Burton, Golding, Garth, *Prose Edda*, *Lĩnh Nam chích quái*) ở miền công cộng theo ngày mất của tác giả; còn phải chọn bản số hóa và kiểm giấy phép hình (A49).
## 4. Đối thủ (DA-7)
Audiobook đọc nguyên văn chiếm lượt xem; kênh "truyện ngủ" thần thoại mới có lượt rất thấp; chưa có video góc nguồn gốc trong mẫu Aladdin.
## 5. Chính sách và rủi ro (DA-8)
Không có ô "người lớn" cho nhãn trẻ em; D-222 đúng hướng nhưng không bảo đảm (R-48); nội dung lặp lại hoặc không xác thực (R-49).
## 6. Sản xuất và chi phí (DA-9)
Dùng `vidkit` và ElevenLabs đã có; giờ mỗi video chưa đo (A50).
## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Ba bẫy và năm phản chứng ở [Discover](Research/Discover.md); kho góc nguồn gốc nhỏ (DS-10).
## 8. Chấm theo Niche-Criteria
Lớp 0: không ❌. Ô ❔: CR-38 (doanh thu), CR-22 (chi phí hình). Chi tiết ở [Discover §5](Research/Discover.md).
## 9. Kết luận và bước tiếp
Đề xuất PASS có điều kiện cho De-risk hẹp, chỉ khi có chỗ trong trần 4 ngách; owner quyết Gate 2 ([Discover §8](Research/Discover.md)).

## Ghi chú đánh số khi chuyển sang repo gốc
Khi chép ngách vào repo gốc (2026-12-16), các giả định cũ A44 đến A49 của ngách này được đánh số lại thành A45 đến A50 vì A44 đã dùng cho AMN-13. Riêng `Videos/aladdin-hanna-diyab-2026/S1_aladdin-hanna-diyab.md` vẫn ghi số cũ (A44, A45, A47, A49), vì sửa tệp này sẽ làm các bản dựng của video hết khớp. Khi đọc S1, cộng thêm 1 vào các số A đó.
