# Brief — Song kiếm chung một vỏ (AMN-8, Video 09)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-15) |
| Status | Draft — owner duyệt hiện vật `VN-01` (*"OK, duyệt nhé, làm theo process nhé"*); cấu trúc phục vụ cả bản Short 9:16 lẫn bản Dài 16:9 |
| Task | Sáng tạo video 09 của AMN-8 |
| Subject | Hiện vật *Double Sword with Scabbard* (The Met `36.25.1452a–c`, [`SRC-413`](Sources.md)); 3 ảnh gốc `CC0` (`VA-01`..`VA-03`); tài liệu đối chiếu [`SRC-414`](Sources.md)..[`SRC-416`](Sources.md) |
| Next step | Lập bảng dữ kiện `F-n` và kịch bản song ngữ Anh–Việt ([D-053](../../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-055](../../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md)); kiểm tra 2 lăng kính độc lập |

## At a glance
| | |
| :--- | :--- |
| Khán giả và lời hứa | Khán giả tò mò về lịch sử vật thật, võ thuật truyền thống và văn hóa Việt Nam. Lời hứa: Thấy được bí mật giấu sau một vỏ kiếm khảm xà cừ thời Nguyễn và hiểu được triết lý võ học tự vệ của cổ nhân. |
| Insight | Bên ngoài là vỏ khảm xà cừ hoa mỹ trông như một thanh gươm quý đơn độc, nhưng khi rút ra lại là hai thanh kiếm thực chiến ốp phẳng khít thành một chuôi đôi — triết lý võ học tự vệ Đại Nam: ẩn giấu thực lực, lấy sự bất ngờ để hóa giải nguy nan. |
| Định dạng | **Thiết kế song hành (Dual Architecture):**<br>1. **Bản Ngắn (Shorts / Reels / TikTok 9:16, 60–75s):** Tập trung vào cú giật mình thị giác (Visual Paradox) ngay 2 giây đầu và tính bất ngờ của kiếm đôi tự vệ.<br>2. **Bản Dài (YouTube Landscape 16:9, 6–8 phút):** Đi sâu vào kỹ nghệ rèn ghép phẳng, nghệ thuật cẩn xà cừ cung đình, 6 chất liệu chế tác, so sánh kiếm đôi Đông Á và B-roll Tầng 3 ([D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)). |
| Không làm | Không bịa chuyện võ hiệp hư cấu; không gán xuất thân danh gia hay hoàng tộc cụ thể khi nguồn bảo tàng không ghi; không dùng thuật ngữ kiếm pháp sai lệch; không dùng ảnh có bản quyền chưa xác minh. |
| Xong khi | Mọi PB có trạng thái; kịch bản đạt 2 lăng kính độc lập; owner đọc to duyệt kịch bản và bản dựng. |

---

## 1. Requirements

### 1.1. Quy tắc cố định của cả kênh (áp dụng cho mọi video của `AMN-8`)
| ID | Requirement (chuẩn cố định của kênh) | Answers | Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| PB-1 | Kịch bản tổng hợp ít nhất hai nguồn ngoài bản ghi bảo tàng, có góc riêng; không diễn lại thẻ mô tả | R-14, R-17, A10, C5 b, CH-6 | So từng câu với bảng `F-n` | Not yet |
| PB-2 | Mỗi dữ kiện truy được về một dòng `F-n` có nguồn; điều chưa chắc ghi là chưa chắc hoặc bỏ | R-8, CH-7 | Bảng dữ kiện | Not yet |
| PB-3 | Câu mở trong khoảng 2 giây đầu đặt một câu hỏi hoặc khoảng trống tò mò về vật trên khung hình lớn; không lặp câu mở video trước | CR-43, KPI-1, DS-6, R-16, AX-1 | Đọc câu mở, kiểm khung hình 0–2s | Not yet |
| PB-5 | Có một bài học người xem áp dụng được ngoài video (triết lý tự vệ / thẩm mỹ cổ truyền) | O4, AC5, AX-7, CH-7 | Mục trong checklist | Not yet |
| PB-7 | Không có hình AI trông như ảnh chụp thật; khai báo AI và không giữ C2PA theo D-018, D-031, D-033 | C5 d, C5 e, R-6, AX-8, CH-9 | Kiểm từng hình; `grep -c -a c2pa` = 0 | Not yet |
| PB-11 | Ghi bảo tàng là nguồn ảnh kèm 5 dấu hiệu tin cậy ([D-033](../../../../Decisions/D-033_trust-signals-and-c2pa.md)): dòng trên đầu, thẻ cuối, khối minh bạch mô tả | C1, C7, AX-8, CH-9 | Đọc mô tả và thẻ đầu/cuối | Not yet |
| PB-12 | Chỉ dùng ảnh `CC0` của Met (`VA-01`..`VA-03`) và tư liệu mở đã kiểm bản quyền; mỗi ảnh có dòng nguồn | C1, C7, CH-6, D-113 | Sổ tài nguyên kịch bản | Met (đã tải 3 ảnh gốc) |
| PB-13 | Owner ghi số phút từng khâu của mình; ghi thời gian máy chạy ([D-032](../../../../Decisions/D-032_amn8-second-pilot-timed.md)) | R-18, KPI-7, C3 | `Results.md` | In progress |
| PB-14 | Giọng AI nằm trong gói ElevenLabs đã duyệt (`Nichalia Schwartz`, Eleven v4, [D-025](../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md)) | R-4, C2, CH-8 | Đếm ký tự kịch bản | Waiting |
| PB-15 | Kiểm 2 lăng kính độc lập (dữ kiện và chính sách; người xem và biên tập) tối đa 2 vòng | R-17, C5 c, D-035, CH-7 | Nhật ký kiểm | Not yet |
| PB-16 | Câu hỏi cuối tinh tế (`CH-12`, [D-054](../../../../Decisions/D-054_amn8-subtle-comment-prompt-every-video.md)): mở, rút từ Insight, không chữ "comment", "like"; bình luận ghim nhắc lại | KPI-3, A12, A21, R-12, AX-9 | Đọc cảnh cuối | Not yet |
| PB-17 | Giọng AI đọc đúng tên riêng bằng IPA (Song kiếm, Nguyễn, Huế, Hà Nội, Oger, George Stone); thẻ giọng hợp lệ | R-8, KPI-2, AX-10, CH-8 | Bảng phiên âm kịch bản | Not yet |
| PB-18 | Mọi tài nguyên có một dòng nguồn và giấy phép, mỗi cái một mã `VA-nn` | C1, C7, DS-1 | Sổ tài nguyên | Not yet |
| PB-21 | Khác video liền trước về cấu trúc cảnh, câu mở và nhịp điệu | R-14, R-17, CH-7 | So với Video 07/08 | Not yet |
| PB-22 | Không có đoạn nghe như kết thúc trước ~80% thời lượng; có bản lề giữa bài | AX-2, KPI-2, CH-7 | Đọc kịch bản theo dòng thời gian | Not yet |
| PB-23 | Mỗi cảnh một ý chính, khoảng 40 từ trở xuống; ý thứ hai tách nhịp hình | AX-3, AX-5, KPI-2, CH-7 | Đếm từ từng cảnh | Not yet |
| PB-26 | Mỗi cảnh ghi tầng (S, C, I); áp dụng Lưỡi dao biên tập ([D-036](../../../../Decisions/D-036_editorial-razor-and-positioning-c.md)); câu kết quay về Insight | AX-11, AX-7, KPI-2, CH-7 | Đọc kịch bản | Not yet |
| PB-31 | Dòng kết của kênh ([D-062](../../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md)): lời hứa vật thật và lời mời theo dõi nhẹ nhàng | AX-8, AX-9, KPI-3, CH-3 | Đọc cảnh cuối | Not yet |
| PB-32 | Diễn giải biên tập làm trước kịch bản ([D-063](../../../../Decisions/D-063_amn8-editorial-interpretation-layer-and-manifesto.md)): mục 1b có EI-1 đến EI-6; nêu nguyên tắc `CH-13` | R-14, R-17, A12, CH-13 | Đọc mục 1b kịch bản | Not yet |
| PB-38 | Người kể là người dẫn đường qua lịch sử ([D-102](../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md)): mọi chi tiết trỏ về nguồn; không gán động cơ chủ quan | AX-5, AX-6, R-17, O4 | So câu tả với nguồn | Not yet |

### 1.2. Riêng của video Song kiếm chung một vỏ
| ID | Requirement | Answers | Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| PB-49 | **[Cấu trúc kép Ngắn & Dài]** Kịch bản thiết kế theo kiến trúc module: lõi 60–75s cho bản dọc 9:16 (Shorts/Reels); bản ngang 16:9 mở rộng đào sâu vào kỹ nghệ rèn, cẩn xà cừ và võ học | D-012, D-046, D-109, AX-1, AX-2 | Đọc khung kịch bản hai bản | Not yet |
| PB-50 | **[Ranh giới dữ kiện thực chiến]** Phân biệt rõ song kiếm thực chiến (lưỡi thép mài vát mặt trong phẳng, ngàm kim loại chịu lực, chuôi ngà nguyên khối bền chắc) với gươm/kiếm quan lại nghi lễ triều Nguyễn (chủ yếu là biểu trưng phẩm hàm, bọc bạc mỏng trên lõi nhựa thông theo Dekker 2020) | R-14, R-17, CH-7, SRC-415 | So kịch bản với `SRC-415` | Not yet |
| PB-51 | **[Áp dụng Tư liệu 3 Tầng & Hàng rào Bản quyền ([D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md))]** Tầng 1 dùng ảnh Met `CC0`; Tầng 2 dùng ảnh kiếm đơn đối chứng; Tầng 3 dùng mộc bản thợ rèn/thợ khảm xà cừ của Henri Oger (1908, PD) làm B-roll có nhãn minh bạch. Tuyệt đối phát cảnh báo dừng nếu gặp ảnh vướng bản quyền | C1, C7, D-047, D-113, AX-8 | Bảng tài nguyên hình ảnh | Not yet |
| PB-52 | **[Trưng bày 6 chất liệu tinh hoa]** Giới thiệu tường minh 6 chất liệu trên một hiện vật: Thép (lưỡi), Ngà voi (chuôi), Gỗ quý (lõi vỏ), Xà cừ (khảm thân), Đồng & Bạc (bọc miệng/chóp vỏ) | AX-4, AX-6, CH-6, SRC-413 | Kiểm tra cảnh tả chi tiết vật | Not yet |

---

## 1b. Audience experience (12 nguyên tắc `AX-1`..`AX-12`)
| AX | Vị trí trong video này | PB liên quan | Đo sau khi đăng |
| :--- | :--- | :--- | :--- |
| **AX-1** | 0–2s: Hình vỏ kiếm cẩn trai lấp lánh rút ra hóa thành 2 lưỡi kiếm riêng biệt | PB-3, PB-49 | `KPI-1` (tỷ lệ xem so với quẹt) |
| **AX-2** | 2–5s: Người xem nhận ra đây không phải gươm thông thường mà là vũ khí kép giấu kín | PB-22, PB-49 | Giữ chân 5 giây đầu |
| **AX-3** | 6–15s: Chi tiết mặt trong phẳng khít và chuôi ngà ghép đôi đối xứng | PB-23, PB-52 | Đoạn giữ chân Surface |
| **AX-4** | 16–25s: Ống kính soi vào lớp xà cừ óng ánh: họa tiết hoa lá và chữ chúc phúc | PB-52 | Điểm giữ chân chi tiết mỹ thuật |
| **AX-5** | 26–35s: Lý giải kỹ nghệ rèn thép: tại sao kiếm đôi khó rèn hơn kiếm đơn gấp bội | PB-23, PB-50 | Đoạn chuyển mạch Context |
| **AX-6** | 36–45s: So sánh công năng: gươm triều đình trang trí vs song kiếm tự vệ thực chiến | PB-38, PB-50 | Sự tin cậy vào bằng chứng |
| **AX-7** | 46–52s: Insight: Ẩn giấu thực lực đằng sau vẻ ngoài nhã nhặn | PB-5, PB-26 | Nhận thức giá trị bài học |
| **AX-8** | Xuyên suốt: Nhãn bảo tàng Met, ảnh thật, nhãn B-roll Oger 1908 rõ ràng | PB-7, PB-11, PB-51 | Đánh giá tính minh bạch |
| **AX-9** | Cảnh cuối: Câu hỏi mở về triết lý giấu mình của cổ nhân | PB-16, PB-31 | Tỷ lệ bình luận (`KPI-3`) |
| **AX-10**| Giọng đọc trầm ấm, phát âm chuẩn xác tên tiếng Việt và niên đại | PB-14, PB-17 | Phản hồi về giọng |
| **AX-11**| Cấu trúc phân tầng `S / C / I` mạch lạc, không loãng ý | PB-26 | Nhịp xem mượt mà |
| **AX-12**| Chuyển động lia máy mượt mà dọc thân kiếm, cận chuôi ngà, không giật hình | PB-27 | Trải nghiệm thị giác |

---

## 2. Coverage of known items
| Item | Covered by |
| :--- | :--- |
| `R-14` (Rủi ro nội dung mỏng, thiếu chiều sâu) | `PB-1`, `PB-50` (kết hợp bảo tàng Met + chuyên khảo Stone 1934 + Dekker 2020) |
| `R-15` (Rủi ro nguồn gốc cổ vật UNESCO 1970) | `PB-12` (sạch tuyệt đối: di tặng Stone 1935, vào kho Met 1936) |
| `R-16` (Đa dạng hóa đề tài) | Đổi sang cổ vật binh khí thời Nguyễn, kết hợp thủ công mỹ nghệ và võ học |
| `R-17` (Rủi ro suy diễn thiếu nguồn) | `PB-2`, `PB-38` (tuân thủ nghiêm ngặt hồ sơ) |
| `C1` / `C7` (Bản quyền và tư liệu bên thứ ba) | `PB-12`, `PB-51` (chỉ dùng ảnh CC0/PD, hàng rào đỏ D-113) |
| `C5 b` (Nội dung nguyên bản, không chép lại) | `PB-1` (tổng hợp góc nhìn mới *"A new way of seeing"*) |

---

## 2a. Objective trace
| ID | Đóng góp của video này | Đo bằng gì, khi nào | Chứng minh bởi |
| :--- | :--- | :--- | :--- |
| `O1` (Khán giả quốc tế đón nhận) | Đo lượt xem và tỷ lệ xem Shorts tiếng Anh trên YouTube | Ngày 7 sau đăng | Video này & Batch AMN-8 |
| `O2` (Quy trình sản xuất ổn định) | Đo giờ làm owner (`KPI-7`) và chi phí tạo giọng/ảnh | Sau khi hoàn thành | Video này |
| `O3` (Nội dung uy tín, dấu ấn kênh) | Tỷ lệ giữ chân người xem và bình luận tích cực | Ngày 7 sau đăng | Video này |
| `O4` (Kênh tôn trọng văn hóa & lịch sử) | Đánh giá của khán giả về tính chính xác và thẩm mỹ | Ngày 7 sau đăng | Video này |
| `AC1`..`AC6` | Đạt đầy đủ các tiêu chuẩn nghiệm thu của dự án | Kiểm toán trước khi đăng | Toàn bộ quy trình |

---

## 3. Open points
- Lập dàn ý phân cảnh (Storyboard/Outline) phân nhánh giữa kịch bản 60s (Shorts) và kịch bản 7 phút (Long video).
- Tiến hành soạn thảo bảng dữ kiện `F-n` và kịch bản song ngữ Anh–Việt.
