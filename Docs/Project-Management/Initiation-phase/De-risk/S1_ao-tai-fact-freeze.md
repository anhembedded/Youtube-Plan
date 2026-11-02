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

- **Đã làm được (bản giấy):**
  1. Soạn Bảng Fact Freeze Table cho sự vụ Ngao Thái tháng 5/2021 (§3), bảng địa danh Pinyin - English (§2) và bảng các giai đoạn hạ thân nhiệt (§4).
  2. Các dữ kiện được ghi là lấy từ diễn đàn `8264.com` và thông cáo của Đội Cứu hộ Lam Thiên (SRC-24).
- **Chưa kiểm chứng được:**
  - SRC-24 không có đường link tới bài gốc nào, nên chưa ai đối chiếu được từng dòng của bảng với nguồn gốc. Vì vậy **không thể khẳng định tỷ lệ hallucination = 0%** hay "độ chính xác 100%" (Assumption, A4).
  - Bảng có chi tiết pháp y về người đã mất. Trước khi đưa vào kịch bản, mỗi chi tiết cần một nguồn có link (dữ kiện phải có nguồn kiểm chứng được).
- **Số liệu:** Không có số đo thật. Các con số "45 phút", "$0.02" và "0% hallucination" trong bản trước là ước lượng của trợ lý AI, không phải số đo, nên đã được gỡ (2026-11-02).
- **Verdict:** **INCONCLUSIVE** — Bảng dữ kiện đã có bản nháp; cần owner (hoặc trợ lý, với nguồn có link) đối chiếu từng dòng với bài gốc trên `8264.com` và thông cáo cứu hộ, ghi link vào SRC-24, rồi mới chuyển sang Confirmed.
- **Tác động tới dự án:** A4 vẫn Open; R-8 và TR-06 giữ nguyên mức rủi ro cho tới khi đối chiếu xong.
