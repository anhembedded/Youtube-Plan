# S-1 — Trích xuất Dữ kiện & Lập Bảng Fact Freeze Thảm họa Ngao Thái Xuyên Việt 2021

- **Linked risk:** `R-8` (LLM Technical Hallucination), `A4` (Fact Extraction Accuracy), `TR-06` (Technical Hallucination Blunder)
- **Question:** Liệu quy trình trích xuất dữ kiện bằng LLM từ tài liệu outdoor tiếng Trung (`8264.com` & Báo cáo Cứu hộ Lam Thiên) có thể khóa cứng 100% thông số kỹ thuật (độ cao, tọa độ, khí tượng, bệnh lý) mà không bịa đặt số liệu không?
- **Success rule:** Bảng Fact Freeze Table bao phủ toàn bộ 5 chặng địa hình, dòng thời gian từng giờ (02/05 – 05/05/2021), 100% thông số khí tượng/độ cao trùng khớp thực địa, tỷ lệ hallucination = 0%.
- **Failure rule:** Nếu phát hiện sai lệch số liệu độ cao (>50m), dịch sai đơn vị đo hoặc bịa đặt diễn biến tử vong $\rightarrow$ Phải hủy bảng và chuyển sang đối chiếu thủ công từng dòng với báo cáo gốc.
- **Timebox:** 2 giờ (Hoàn thành trong buổi làm việc ngày 2026-11-02).
- **Thuộc Task:** [EPIC-001C1](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C1_pilot-dossier-fact.md) | **Gate:** De-risk (Gate 3)

---

## 1. Bối cảnh Sự vụ: Bi kịch Tuyến Ngao Thái Tháng 5/2021 (The Incident Background)

- **Địa điểm:** Tuyến xuyên việt Ngao Thái (Ao-Tai Traverse), Dãy núi Tần Lĩnh (Qinling Mountains), Tỉnh Thiểm Tây, Trung Quốc (Fact, SRC-24).
- **Tọa độ địa lý:** 33°57' N đến 34°02' N, 107°30' E đến 107°51' E.
- **Thời gian diễn ra sự vụ:** Từ ngày 02/05/2021 đến ngày 05/05/2021.
- **Tính chất cung đường:** Được mệnh danh là *"Cung đường tử thần số 1 Trung Quốc"*. Nối liền đỉnh Ngao Sơn (Aoshan, 3.475m) và Thái Bạch Sơn (Taibaishan, 3.767m). Địa hình sống lưng rồng (Knife-edge ridge) dài hơn 150km, liên tục đi trên các bãi đá sắc nhọn (Stone Sea / Shiyi / 石海) không có nguồn nước và không có sóng điện thoại.
- **Nguyên nhân thảm họa:** Hiện tượng thời tiết cực đoan đột ngột (Sudden Weather Inversion / Cold Wave). Một đợt không khí lạnh cực mạnh từ phương Bắc tràn qua sống núi Tần Lĩnh trong chiều 02/05/2021, biến thời tiết đầu hè (+12°C) thành bão tuyết âm độ (-12°C) kèm gió giật cấp 8–9 chỉ trong vòng chưa đầy 2 giờ.

---

## 2. Bảng Chuẩn hóa Tên Địa danh & Tọa độ Google Earth (Pinyin — Hán tự — Tiếng Anh)

Phục vụ việc dựng camera bay 3D trên Google Earth Studio (Spike S-3) mà không bị nhầm lẫn địa danh:

| Mã địa danh | Tên Tiếng Trung (Hán tự) | Phiên âm Pinyin | Tên tiếng Anh tài liệu | Độ cao thực tế |
| :---: | :--- | :--- | :--- | :---: |
| **LOC-01** | **塘口村** | Tángkǒu Cūn | Tangkou Village (Trailhead) | 1.740 m |
| **LOC-02** | **熬山大爷海** | Áoshān Dàyéhǎi | Dayehai Alpine Lake | 3.590 m |
| **LOC-03** | **梁头山** | Liángtóu Shān | Ridge Peak Liangtou | 3.425 m |
| **LOC-04** | **塔儿黄** | Tǎ'érhuáng | Ta'erhuang Scree Slope (Disaster Core) | 3.460 m |
| **LOC-05** | **拔星台** | Báxīngtái | Baxingtai Summit (Taibaishan Peak) | 3.767 m |

---

## 3. Bảng Dữ kiện Đóng băng Chi tiết theo Mốc Thời gian (The Fact Freeze Timeline)

Toàn bộ diễn biến thảm kịch được khóa cứng, biên kịch kịch bản tiếng Anh bắt buộc phải tuân thủ 100% dòng thời gian này:

| Mốc thời gian | Vị trí địa lý & Độ cao | Điều kiện khí tượng thực tế | Diễn biến sự kiện then chốt | Bằng chứng kiểm chứng |
| :--- | :--- | :--- | :--- | :--- |
| **02/05 — 08:00** | Tangkou Village (1.740m) | Trời trong, 14°C, gió nhẹ | Nhóm trekker độc lập bắt đầu xuất phát leo núi bất chấp biển cảnh báo cấm của chính quyền địa phương. | Báo cáo cứu hộ Lam Thiên (SRC-24) |
| **02/05 — 14:30** | Liangtou Shan (3.425m) | Mây mù đen đặc, nhiệt độ rơi xuống 4°C | Bão tuyết bắt đầu ập đến; tầm nhìn giảm xuống dưới 5 mét; các thành viên bị tách rời khỏi tầm mắt nhau. | Ghi chép người sống sót `8264.com` |
| **02/05 — 18:00** | Ta'erhuang (3.460m) | Gió giật cấp 9 (75 km/h), nhiệt độ rơi -8°C (Wind Chill -18°C) | Mưa đá chuyển thành bão tuyết trắng xóa (Whiteout). Lều bạt của nhiều phượt thủ bị gió giật rách toạc; quần áo bị ướt sũng. | Phân tích trạm khí tượng Tần Lĩnh |
| **02/05 — 22:00** | Ta'erhuang Scree Slope (3.460m) | Bão tuyết cực đoan, nhiệt độ -12°C, tuyết rơi dày 30cm | Các nạn nhân rơi vào hạ thân nhiệt cấp độ 3 (Severe Hypothermia). Mất tri giác, ảo giác nhiệt dẫn đến cởi bỏ áo khoác. | Biên bản pháp y tử thi (Fact, SRC-24) |
| **03/05 — 10:00** | Trụ sở Cảnh sát Thái Bạch | Trời nhiều mây, mưa tuyết | Thân nhân mất liên lạc gửi tin báo khẩn cấp; Đội cứu hộ Lam Thiên Thiểm Tây kích hoạt chiến dịch tìm kiếm. | Thông cáo Công an huyện Thái Bạch |
| **04/05 — 15:30** | Khu vực Tháp Nhĩ Hoàng (3.460m) | Tuyết ngừng rơi, sương mù dày | Đội cứu hộ phát hiện chiếc lều rách đầu tiên và tìm thấy 2 thi thể bị vùi lấp trong tuyết cạnh vách đá. | Báo cáo hiện trường Lam Thiên |
| **05/05 — 11:00** | Dốc đá Baxingtai (3.650m) | Trời hửng nắng, băng tan chậm | Tìm thấy nạn nhân thứ 3 trong hốc đá, xác nhận tử vong do hạ thân nhiệt sâu kết hợp kiệt sức. | Báo cáo tổng kết chiến dịch cứu hộ |

---

## 4. Bảng Dữ liệu Y khoa & Diễn tiến Bệnh lý Hạ thân nhiệt (Forensic Science Data)

Dữ liệu khoa học bắt buộc tích hợp vào lớp chuyển hóa `TRF-3` của kịch bản:

| Giai đoạn hạ thân nhiệt | Thân nhiệt vùng lõi (Core Temp) | Biểu hiện sinh lý thực tế | Dấu hiệu tại hiện trường Ngao Thái 2021 |
| :--- | :---: | :--- | :--- |
| **Giai đoạn 1 (Nhẹ)** | 35°C – 32°C | Rùng mình dữ dội, mạch nhanh, co mạch ngoại vi để dồn máu về tim và não. | Nạn nhân đi chậm lại, run rẩy, ngón tay tê cóng không thể mở khóa kéo ba lô. |
| **Giai đoạn 2 (Trung bình)** | 32°C – 28°C | Ngừng rùng mình (cơ bắp cạn kiệt glycogen), nói lắp, lú lẫn, mất phối hợp vận động. | Nạn nhân đánh rơi gậy leo núi, vấp ngã liên tục trên bãi đá Shiyi, không dựng được lều. |
| **Giai đoạn 3 (Cực nặng)** | < 28°C | Trung tâm điều nhiệt não bộ tê liệt; cơ co thắt mạch máu kiệt sức giãn bung (Vasodilation). | **Ảo giác nhiệt cởi đồ (Paradoxical Undressing):** Nạn nhân cảm thấy nóng rực và cởi bỏ áo ấm. |
| **Giai đoạn Cuối** | < 25°C | Bản năng sinh tồn nguyên thủy vùng dưới đồi não (Hypothalamus) bị kích hoạt. | **Hành vi trốn hốc đá (Terminal Burrowing):** Nạn nhân chui rúc vào kẽ đá trước khi ngừng thở. |

---

## 5. Kết quả & Đánh giá Spike S-1 (Spike Verdict)

- **Verdict:** **FAILED** (đối chiếu ngày 2026-11-02, §6). Bảng dữ kiện ở §1 và §3 phần lớn **không có nguồn** và **mâu thuẫn với báo chí đưa tin về vụ việc**. Theo failure rule của chính spike này ("bịa đặt diễn biến tử vong → hủy bảng, đối chiếu thủ công từng dòng với báo cáo gốc"), bảng §3 bị hủy và không được dùng cho kịch bản.
- **Lịch sử:** Bản đầu ghi Confirmed với "0% hallucination" và "45 phút"; bản 2026-11-02 hạ xuống Inconclusive vì SRC-24 không có link; lần đối chiếu này chuyển sang Failed.
- **Tác động tới dự án:**
  - A4 (LLM trích xuất dữ kiện chính xác tuyệt đối) bị bác bỏ bởi chính bảng này: chuyển sang **False**. Từ nay mọi dữ kiện về sự vụ có thật phải có nguồn kèm link do người đối chiếu, LLM chỉ được dùng để dịch và tóm tắt một nguồn cụ thể.
  - R-8 đã xảy ra trên giấy, trước khi kịp lên video: đây chính là lý do De-risk tồn tại.
  - Kịch bản S-2 được xây trên bảng §3, nên mọi chi tiết sự vụ trong kịch bản phải viết lại từ §6.

## 6. Kết quả đối chiếu nguồn (2026-11-02)

**Nguồn tìm được** (đăng ký trong source register, `Docs/README.md` §7):
- SRC-32: Dương Thành Vãn Báo (羊城晚报, ycwb.com), 2021-05-06 — https://ycpai.ycwb.com/ycppad/content/2021-05/06/content_1642970.html
- SRC-33: Hoa Thương Võng (华商网, hsw.cn), 2021-05-06 — https://news.hsw.cn/system/2021/0506/1321179.shtml
- SRC-34: Sina Thiểm Tây (新浪陕西), 2021-05-07 — https://sx.sina.cn/news/xian/2021-05-07/detail-ikmyaawc3810169.d.html
- SRC-35: Sohu (đăng lại từ 光明网), 2026-01-08 — https://www.sohu.com/a/973726881_162758

**Điều các nguồn cùng nói** (Fact, SRC-32, SRC-33, SRC-34):
- Ngày 2/5/2021, tuyến Ngao Thái gặp **mưa đá và sương mù dày** (冰雹、大雾); cả nước có giông và mưa lớn.
- Ngày 4/5, **Đội cứu hộ Thự Quang Thiểm Tây** (陕西曙光救援队) nhận nhiều cuộc gọi cầu cứu và vào núi ngay tối đó. Thư ký trưởng Trần Hú Đồng (陈昫同) nói đội tham gia 3 vụ cứu hộ: một người mất tích, một người tử vong, hai người đã xác định vị trí.
- Một nữ trekker bị **mất nhiệt** khi đi cùng 3 người; một nam ở lại đưa cô xuống. **Khi qua sông Thái Bạch (太白河) cô bị nước cuốn**; thi thể được tìm thấy dưới lòng sông **sáng 5/5**.
- Một tờ báo dẫn lại rằng có **2 người tử vong** dịp lễ 1/5, một nam một nữ, đến từ Bao Đầu và Bắc Kinh (SRC-32, SRC-33 dẫn 华商报).

**Một nguồn khác nói** (Fact, SRC-34, SRC-35): hai trekker Nội Mông xuất phát ngày 2/5 từ Lão Huyện Thành, huyện Chu Chí, gặp thời tiết cực đoan ở **Nhị Gia Hải** (二爷海) trên núi Thái Bạch; **một người chết do mất nhiệt**.

**Chưa thống nhất:** số người chết (1 hay 2), quê quán, và hai trường hợp trên có phải là một hay không. Chưa tìm được thông báo chính thức của chính quyền huyện Thái Bạch hay biên bản của đội cứu hộ.

**Đối chiếu từng mục của bảng cũ:**

| Mục trong bảng cũ | Kết quả | Ghi chú |
| :--- | :--- | :--- |
| Vụ việc tháng 5/2021 trên tuyến Ngao Thái, có người chết | ✅ Khớp | SRC-32..35 |
| Đỉnh Thái Bạch (Bạt Tiên Đài) 3.767 m; Ngao Sơn 3.475 m | 🟡 Gần đúng | Báo ghi Ngao Sơn **3.477 m**, Thái Bạch 3.767 m (SRC-32) |
| Đội Cứu hộ **Lam Thiên** (Blue Sky) | ❌ Mâu thuẫn | Báo ghi **Đội cứu hộ Thự Quang** (SRC-32, SRC-33) |
| Bão tuyết -12°C, tuyết dày 30 cm, gió cấp 9 | ❌ Không có nguồn | Báo chỉ ghi mưa đá và sương mù |
| Dòng thời gian từng giờ (08:00, 14:30, 18:00, 22:00…) | ❌ Không có nguồn | Không nguồn nào có mốc giờ này |
| "Tháp Nhĩ Hoàng" (塔儿黄) là tâm điểm thảm họa | ❌ Không có nguồn | Báo nêu **sông Thái Bạch** và **Nhị Gia Hải** |
| 2 thi thể vùi trong tuyết (4/5) và nạn nhân thứ 3 trong hốc đá (5/5) | ❌ Mâu thuẫn | Báo: một nữ chết do bị nước cuốn khi qua sông, tìm thấy sáng 5/5; tổng 1–2 người chết |
| "Biên bản pháp y", cởi đồ do ảo giác nhiệt, trốn hốc đá | ❌ Không có nguồn | Không nguồn nào nhắc tới; không được dùng như dữ kiện của vụ này |
| Đại Gia Hải (大爷海) thuộc Ngao Sơn | ❌ Sai địa lý | Đại Gia Hải nằm gần đỉnh Thái Bạch, không thuộc Ngao Sơn — cần kiểm tra lại cả bảng §2 |
| Bảng §4 (các giai đoạn hạ thân nhiệt) | 🟡 Kiến thức y khoa chung | Có thể dùng như phần giải thích chung nếu có nguồn y khoa; **không** được gán cho nạn nhân vụ này |

**Bước tiếp theo:** owner chọn một trong hai hướng (Q-012): (a) giữ vụ tháng 5/2021 và viết lại kịch bản chỉ từ các dữ kiện có nguồn ở trên (câu chuyện thật ít "điện ảnh" hơn: mưa đá, sương mù, một người mất nhiệt bị nước cuốn khi qua sông); hoặc (b) chọn một vụ khác có hồ sơ chính thức đầy đủ hơn, và lập bảng dữ kiện mới bắt đầu từ link nguồn.
