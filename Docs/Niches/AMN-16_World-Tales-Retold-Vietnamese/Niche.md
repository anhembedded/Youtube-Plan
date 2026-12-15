# AMN-16 — World Tales Retold in Vietnamese (Cổ tích và thần thoại thế giới kể lại bằng tiếng Việt)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-12-15) |
| Trạng thái | Ứng viên, Discover mỏng đang làm ([D-220](../../Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md), [D-221](../../Decisions/D-221_amn16-discover-only-cap-exception.md)); chưa được chọn |
| Nối với | [PRO-022](../../../Tasks/proposal/PRO-022.md), [EPIC-048](../../../Tasks/epics/EPIC-048_discover-world-tales-vietnamese/README.md), [Sàng lọc §2.6](../../Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md), [AMN-5](../AMN-5_Vietnamese-Legends-for-Sleep/Niche.md) |

## At a glance
| | |
| :--- | :--- |
| Ngách là gì | Truyện cổ và thần thoại thế giới (*Nghìn lẻ một đêm*, thần thoại Hy Lạp, Bắc Âu, Ai Cập, truyền thuyết Việt) kể lại bằng tiếng Việt cho người lớn, giọng chậm, mỗi truyện ghi nguồn; lời kể là lời mới, nguồn là bản cổ miền công cộng |
| Đạt ở đâu | Discover mỏng xong (2026-12-15): không có ❌ ở lớp 0; nguồn cổ ở miền công cộng; có khoảng trống góc nguồn gốc (Aladdin, Hanna Diyab); thị trường tiếng Việt có nhu cầu nhưng bị audiobook đọc nguyên văn chiếm |
| Chưa biết | RPM thật của khán giả Việt (chỉ báo $0,136 mỗi 1.000 lượt xem), có bị nhãn trẻ em hay nội dung không xác thực không, giờ mỗi video, bản số hóa có giấy phép dùng được |
| Cần owner duyệt | Đã duyệt Gate 2 PASS có điều kiện ([D-223](../../Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)); còn duyệt từng bước cần tài khoản, tiền, đăng bài |
| Bước tiếp | Owner duyệt [kịch bản S1](Videos/aladdin-hanna-diyab-2026/S1_aladdin-hanna-diyab.md); rồi dựng, đăng và đo ([EPIC-049C](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md)) |

Hồ sơ ngách là bản tóm tắt; số đo và nguồn ở [Research/Discover.md](Research/Discover.md) và [Sources.md](Sources.md).

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Khán giả là người lớn ([D-222](../../Decisions/D-222_amn16-adult-audience.md)). Góc đầu tiên SL-01: nguồn gốc và so sánh các bản, video dọc 1 đến 3 phút; truyện ngủ dài (SL-02) để sau. Xem [Discover §4](Research/Discover.md).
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
