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
| Định dạng | **Thiết kế song hành (Dual Architecture, [D-114](../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)):**<br>1. **Bản Ngắn (Shorts / Reels 9:16, trung bình 2 phút, 110–130s):** Cú giật mình thị giác (Visual Paradox) ngay 2 giây đầu, đi sâu khám phá kết cấu hai lưỡi giấu kín, 6 chất liệu và tính bất ngờ của song kiếm tự vệ.<br>2. **Bản Dài (YouTube Landscape 16:9, 8–15 phút):** Phim tài liệu chuyên sâu chuẩn mid-roll monetization: kỹ nghệ rèn thép tam giác ghép phẳng, nghệ thuật cẩn xà cừ dơi thọ, đối chiếu kiếm quan lại nghi lễ vs song kiếm thực chiến, võ phái cổ truyền và tư liệu 3 tầng ([D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)). |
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
| PB-49 | **[Cấu trúc kép Ngắn & Dài ([D-114](../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md))]** Kịch bản thiết kế theo kiến trúc chuẩn: bản dọc 9:16 trung bình 2 phút (110–130s cho Shorts/Reels); bản ngang 16:9 mở rộng 8–15 phút (chuẩn mid-roll) đào sâu vào kỹ nghệ rèn, cẩn xà cừ, bối cảnh triều đại và võ học thực chiến | D-012, D-046, D-109, D-114, AX-1, AX-2 | Đọc khung kịch bản hai bản | Not yet |
| PB-50 | **[Ranh giới dữ kiện thực chiến]** Phân biệt rõ song kiếm thực chiến (lưỡi thép mài vát mặt trong phẳng, ngàm kim loại chịu lực, chuôi ngà nguyên khối bền chắc) với gươm/kiếm quan lại nghi lễ triều Nguyễn (chủ yếu là biểu trưng phẩm hàm, bọc bạc mỏng trên lõi nhựa thông theo Dekker 2020) | R-14, R-17, CH-7, SRC-415 | So kịch bản với `SRC-415` | Not yet |
| PB-51 | **[Áp dụng Tư liệu 3 Tầng & Hàng rào Bản quyền ([D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md))]** Tầng 1 dùng ảnh Met `CC0`; Tầng 2 dùng ảnh kiếm đơn đối chứng; Tầng 3 dùng mộc bản thợ rèn/thợ khảm xà cừ của Henri Oger (1908, PD) làm B-roll có nhãn minh bạch. Tuyệt đối phát cảnh báo dừng nếu gặp ảnh vướng bản quyền | C1, C7, D-047, D-113, AX-8 | Bảng tài nguyên hình ảnh | Not yet |
| PB-52 | **[Trưng bày 6 chất liệu tinh hoa]** Giới thiệu tường minh 6 chất liệu trên một hiện vật: Thép (lưỡi), Ngà voi (chuôi), Gỗ quý (lõi vỏ), Xà cừ (khảm thân), Đồng & Bạc (bọc miệng/chóp vỏ) | AX-4, AX-6, CH-6, SRC-413 | Kiểm tra cảnh tả chi tiết vật | Not yet |

---

## 1b. Audience experience
| AX | Where in this video | PB | Read after posting |
| :--- | :--- | :--- | :--- |
| AX-1 | SC-1, 0–10s: Bao kiếm khảm xà cừ quý phái mở đầu câu hỏi tò mò về phần chuôi | PB-3, PB-49 | KPI-1 (tỷ lệ xem so với quẹt) |
| AX-2 | SC-2: Rút kiếm hé lộ 2 lưỡi độc lập trong 1 vỏ gỗ, bẻ gãy suy đoán thông thường | PB-22, PB-49 | Biểu đồ giữ chân 15 giây đầu |
| AX-3 | Đổi nhịp liên tục: toàn cảnh vỏ khảm → rút 2 kiếm tách rời → macro chuôi ngà bán nguyệt → kính lúp đo mặt phẳng khít → thẻ 6 chất liệu → đồ họa đối chứng kiếm nghi lễ → macro sống kiếm tam giác | PB-23, PB-52 | Biểu đồ giữ chân theo cảnh |
| AX-4 | Trưng bày chi tiết 6 chất liệu (thép, ngà, gỗ quý, xà cừ, đồng, bạc) trên hiện vật dài 87,6 cm | PB-52 | Điểm giữ chân chi tiết mỹ thuật |
| AX-5 | Lời kể trò chuyện ấm áp ("you"), nhịp câu đa dạng đĩnh đạc 2 phút (D-055, D-114) | PB-23 | KPI-2 |
| AX-6 | Chứng cứ học thuật Dekker 2020: đối chứng gươm nghi lễ lõi nhựa thông vs song kiếm thép đặc | PB-38, PB-50 | Sự tin cậy vào chứng cứ |
| AX-7 | Bài học: triết lý tự vệ bất ngờ của cổ nhân — ẩn giấu thực lực sau vẻ ngoài tĩnh lặng | PB-5, PB-26 | Nhận thức giá trị bài học |
| AX-8 | Nhãn bảo tàng Met CC0 0–3s, thẻ cuối 2 lớp tách gạch ngang, nhãn minh bạch B-roll Oger 1908 (D-113) | PB-7, PB-11, PB-51 | Đánh giá tính minh bạch |
| AX-9 | SC-10: câu hỏi mở tinh tế về tác phẩm nghệ thuật hay vũ khí sinh tồn (CH-12, D-054) | PB-16, PB-31 | Tỷ lệ bình luận (KPI-3) |
| AX-10 | Phát âm chuẩn IPA: Vietnamese, scabbard, hilt, ivory, Nguyễn | PB-14, PB-17 | Phản hồi về giọng |
| AX-11 | Cấu trúc phân tầng S / C / I mạch lạc, câu kết quay về Insight | PB-26 | Nhịp xem mượt mà |
| AX-12 | Chuyển động lia máy mượt mà dọc thân kiếm, cận chuôi ngà, không giật hình | PB-27 | Trải nghiệm thị giác |

---

## 2. Coverage of known items
| Item | Covered by |
| :--- | :--- |
| R-14 | PB-1, PB-50 (kết hợp bảo tàng Met + chuyên khảo Stone 1934 + Dekker 2020) |
| R-15 | PB-12 (sạch tuyệt đối: di tặng Stone 1935, vào kho Met 1936) |
| R-16 | Đổi sang cổ vật binh khí thời Nguyễn, kết hợp thủ công mỹ nghệ và võ học |
| R-17 | PB-2, PB-38 (tuân thủ nghiêm ngặt hồ sơ) |
| C1 / C7 | PB-12, PB-51 (chỉ dùng ảnh CC0/PD, hàng rào đỏ D-113) |
| C5 b | PB-1 (tổng hợp góc nhìn mới "A new way of seeing") |

---

## 2a. Truy vết mục tiêu
| ID | Video này góp gì | Đo bằng gì, khi nào | Chỉ chứng minh được khi |
| :--- | :--- | :--- | :--- |
| O1 | Tuân thủ chính sách nội dung nguyên bản, ảnh CC0, khai báo giọng AI và ranh giới biên tập độc lập (PB-7, PB-11, PB-12) | Kiểm 2 lăng kính & probe.py | Cả kênh |
| AC1 | Như O1 | Trạng thái xét duyệt YPP | Cả kênh |
| O2 | Đo thời gian owner qua bước đọc to (D-055), thu giọng và nghiệm thu (PB-13) | Results.md §1, §2 | Sau loạt thử |
| AC3 | Như O2 | Như O2 | Như O2 |
| O3 | Áp dụng đủ chuẩn kênh (CH-6..CH-12) và chuẩn thời lượng mới (D-114) cho hiện vật binh khí độc đáo đầu tiên | Tài liệu & bản dựng Video 09 | Video này |
| AC4 | Như O3 | Như O3 | Video này |
| O4 | Bài học quan sát cách phân biệt kiếm nghi lễ và kiếm thực chiến (PB-5) | Kịch bản duyệt & phản hồi xem | Video này |
| AC5 | Như O4 | Như O4 | Video này |
| O5 | Thêm một điểm dữ liệu song ngữ (EN + VI) với câu mời bình luận tinh tế (CH-12) | Số liệu 7 ngày KPI-1..KPI-4 | Cả loạt thử |
| AC6 | Như O5 | Như O5 | Cả loạt thử |

---

## 3. Open points
- Lập dàn ý phân cảnh (Storyboard/Outline) phân nhánh giữa kịch bản 60s (Shorts) và kịch bản 7 phút (Long video).
- Tiến hành soạn thảo bảng dữ kiện `F-n` và kịch bản song ngữ Anh–Việt.
