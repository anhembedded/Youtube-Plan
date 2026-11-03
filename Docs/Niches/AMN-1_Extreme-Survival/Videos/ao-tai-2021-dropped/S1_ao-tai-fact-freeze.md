# S-1 — Trích xuất Dữ kiện & Lập Bảng Fact Freeze Thảm họa Ngao Thái Xuyên Việt 2021

> **Lịch sử, không dùng làm nguồn.** Tệp này ghi S-1 v1–v2 cho vụ Ngao Thái 5/2021, vụ đã bị bỏ; các bảng dữ kiện trong tệp không được dùng cho kịch bản hay tài liệu khác. Chỉ giữ lại để biết vì sao S-1 v1 bị xem là Failed ([D-004](../../../../Decisions/D-004_choose-new-pilot-case.md)). Bảng dữ kiện hiện hành là [S-1 v3 (Bạch Ngân)](../baiyin-2021/S1_baiyin-fact-freeze.md).

- **Linked risk:** `R-8` (LLM Technical Hallucination), `A4` (Fact Extraction Accuracy), `TR-06` (Technical Hallucination Blunder)
- **Question:** Liệu quy trình trích xuất dữ kiện bằng LLM từ tài liệu outdoor tiếng Trung (`8264.com` & Báo cáo Cứu hộ Lam Thiên) có thể khóa cứng 100% thông số kỹ thuật (độ cao, tọa độ, khí tượng, bệnh lý) mà không bịa đặt số liệu không?
- **Success rule:** Bảng Fact Freeze Table bao phủ toàn bộ 5 chặng địa hình, dòng thời gian từng giờ (02/05 – 05/05/2021), 100% thông số khí tượng/độ cao trùng khớp thực địa, tỷ lệ hallucination = 0%.
- **Failure rule:** Nếu phát hiện sai lệch số liệu độ cao (>50m), dịch sai đơn vị đo hoặc bịa đặt diễn biến tử vong $\rightarrow$ Phải hủy bảng và chuyển sang đối chiếu thủ công từng dòng với báo cáo gốc.
- **Timebox:** 2 giờ (Hoàn thành trong buổi làm việc ngày 2026-11-02).
- **Thuộc Task:** [EPIC-001C1](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C1_pilot-dossier-fact.md) | **Gate:** De-risk (Gate 3)

---

## 1. Bối cảnh Sự vụ (bản cũ — ĐÃ HỦY, xem §7)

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

## 3. Bảng Dữ kiện theo Mốc Thời gian (bản cũ — ĐÃ HỦY, xem §7)

> ⚠️ Bảng dưới đây đã bị hủy sau khi đối chiếu nguồn (§6). Giữ lại làm lịch sử; **không được dùng cho kịch bản**.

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

## 4. Các giai đoạn hạ thân nhiệt (kiến thức chung — chưa có nguồn y khoa; không gán cho nạn nhân vụ này)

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

**Nguồn tìm được** (đăng ký trong source register, `Docs/README.md` §7). Báo chí trước, diễn đàn 8264.com sau:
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

**Diễn đàn 8264.com nói** (bài của người dùng, đọc nguyên văn bản GBK ngày 2026-11-02; đây là lời kể lại, không phải báo cáo chính thức):
- SRC-36 — bài tổng hợp ngày 2021-05-12 (https://bbs.8264.com/thread-5646728-1-1.html): *"2021年五一期间，目前已确认多人死亡，仍有人员处于失联。以上信息均来源于网络"* (dịp 1/5/2021 đã xác nhận nhiều người chết, vẫn có người mất liên lạc; thông tin lấy từ mạng). Bài cũng ghi độ cao: điểm xuất phát huyện Thái Bạch **1.740 m**, tháp mốc Ngao Sơn **3.475 m**, Thái Bạch Lương **3.523 m**, Bạt Tiên Đài **3.767 m**.
- SRC-37 — nhật ký chuyến đi 23–26/5/2021 của *夜色-无边*, đăng 2021-10-26 (https://www.8264.com/youji/5666164.html): *"今年五一又有三位驴友在鳌太穿越中遇难，其中2800下撤溺水一人，拔仙台滑坠一人，徒步途中失温一人"* (dịp 1/5 năm nay có **3 người chết**: một người **chết đuối khi xuống từ trại 2800**, một người **trượt ngã ở Bạt Tiên Đài**, một người **mất nhiệt trên đường đi**); thêm một người Thượng Hải lạc trong sương mù trên tuyến Quang Lộc Bào Băng và mất liên lạc. Phần nhật ký ghi thời tiết **ngày 25/5** (không phải 2/5): mưa, tuyết, mưa đá và gió mạnh làm rách lều.
- SRC-38 — bài của *xtnu2003*, đăng 2022-08-03 (https://www.8264.com/youji/5685356.html): *"2021年5月2日，两名来自内蒙古包头的驴友在秦岭鳌太线遭遇极端恶劣天气，其中一人不幸遇难。同一天，一名来自北京的女驴友穿越鳌太线时失温，下撤过河途中遇难。5月3日，一支13人的驴友队在穿越鳌太线时，一人失联，找到时已遇难。"* (ngày 2/5: hai người Bao Đầu gặp thời tiết cực xấu, một người chết; cùng ngày một nữ trekker Bắc Kinh mất nhiệt, chết khi qua sông lúc xuống núi; ngày 3/5: nhóm 13 người có một người mất liên lạc, khi tìm thấy đã chết).
- Bài tổng hợp tai nạn dã ngoại năm 2021 của 8264 (thread 5670896) đòi đăng nhập, chưa đọc được.

**Bức tranh ghép từ các nguồn** (Assumption, cần một nguồn chính thức để thành Fact): nhiều khả năng có **3 người chết** dịp 1/5/2021 — (1) một người Nội Mông/Bao Đầu mất nhiệt khoảng ngày 2/5 (báo ghi ở Nhị Gia Hải); (2) một nữ trekker Bắc Kinh mất nhiệt rồi bị nước cuốn khi qua sông lúc xuống núi, thi thể tìm thấy sáng 5/5; (3) một thành viên nhóm 13 người mất liên lạc từ 3/5, sau được tìm thấy đã chết (một nguồn 8264 nói là trượt ngã ở Bạt Tiên Đài). Không nguồn nào trong số này có bão tuyết -12°C, chôn vùi trong tuyết, hốc đá hay đội Lam Thiên.

**Chưa thống nhất:** số người chết (báo 1–2, diễn đàn 3), quê quán, và cách chết của người thứ ba. Chưa tìm được thông báo chính thức của chính quyền huyện Thái Bạch hay biên bản của đội cứu hộ.

**Đối chiếu từng mục của bảng cũ:**

| Mục trong bảng cũ | Kết quả | Ghi chú |
| :--- | :--- | :--- |
| Vụ việc tháng 5/2021 trên tuyến Ngao Thái, có người chết | ✅ Khớp | SRC-32..35 |
| Độ cao: xuất phát 1.740 m; Ngao Sơn 3.475 m; Bạt Tiên Đài 3.767 m | ✅ Khớp | Khớp bài 8264 (SRC-36). Báo ghi đỉnh Ngao Sơn 3.477 m (SRC-32): 3.475 m là tháp mốc |
| Đội Cứu hộ **Lam Thiên** (Blue Sky) | ❌ Mâu thuẫn | Báo ghi **Đội cứu hộ Thự Quang** (SRC-32, SRC-33) |
| Bão tuyết -12°C, tuyết dày 30 cm, gió cấp 9 | ❌ Không có nguồn | Báo chỉ ghi mưa đá và sương mù |
| Dòng thời gian từng giờ (08:00, 14:30, 18:00, 22:00…) | ❌ Không có nguồn | Không nguồn nào có mốc giờ này |
| "Tháp Nhĩ Hoàng" (塔儿黄) là tâm điểm thảm họa | ❌ Không có nguồn | Báo nêu **sông Thái Bạch** và **Nhị Gia Hải** |
| 2 thi thể vùi trong tuyết (4/5) và nạn nhân thứ 3 trong hốc đá (5/5) | ❌ Mâu thuẫn | Số 3 người chết có thể đúng (SRC-37, SRC-38), nhưng cách chết khác hẳn: mất nhiệt, bị nước cuốn khi qua sông, trượt ngã — không ai bị vùi trong tuyết hay chui vào hốc đá |
| "Biên bản pháp y", cởi đồ do ảo giác nhiệt, trốn hốc đá | ❌ Không có nguồn | Không nguồn nào nhắc tới; không được dùng như dữ kiện của vụ này |
| Đại Gia Hải (大爷海) thuộc Ngao Sơn | ❌ Sai địa lý | Đại Gia Hải nằm gần đỉnh Thái Bạch, không thuộc Ngao Sơn — cần kiểm tra lại cả bảng §2 |
| Bảng §4 (các giai đoạn hạ thân nhiệt) | 🟡 Kiến thức y khoa chung | Có thể dùng như phần giải thích chung nếu có nguồn y khoa; **không** được gán cho nạn nhân vụ này |

**Bước tiếp theo:** owner chọn một trong hai hướng (Q-012): (a) giữ vụ tháng 5/2021 và viết lại kịch bản chỉ từ các dữ kiện có nguồn ở trên (câu chuyện thật ít "điện ảnh" hơn: mưa đá, sương mù, một người mất nhiệt bị nước cuốn khi qua sông); hoặc (b) chọn một vụ khác có hồ sơ chính thức đầy đủ hơn, và lập bảng dữ kiện mới bắt đầu từ link nguồn.

## 7. Bảng dữ kiện có nguồn (v2, 2026-11-02) — vụ Ngao Thái 5/2021 (không dùng nữa, xem D-004)

> Owner ban đầu chọn giữ vụ này ([D-003](../../../../Decisions/D-003_keep-ao-tai-2021-sourced-facts.md)), rồi đổi sang chọn vụ khác cùng ngày ([D-004](../../../../Decisions/D-004_choose-new-pilot-case.md)). Bảng giữ lại làm lịch sử và làm mẫu cho cách lập bảng có nguồn.

Quy ước:
- **Fact** — có ít nhất một bài báo có link, hoặc hai nguồn độc lập nói giống nhau.
- **Assumption** — chỉ có lời kể trên diễn đàn, hoặc các nguồn mâu thuẫn. Kịch bản được dùng nhưng phải nói rõ là "theo lời kể" hay "các báo cáo khác nhau".
- Thứ không có trong bảng này thì kịch bản **không được khẳng định** là đã xảy ra.

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-01 | Tuyến Ngao Thái nối Ngao Sơn (đỉnh 3.477 m; tháp mốc 3.475 m) với Bạt Tiên Đài, đỉnh Thái Bạch, cao nhất Tần Lĩnh (3.767 m); được gọi là "xương sống rồng Trung Hoa" (中华龙脊) | Fact | SRC-32, SRC-36 |
| F-02 | Điểm xuất phát phía huyện Thái Bạch ở độ cao khoảng 1.740 m; tuyến dài khoảng 80 km, thường đi 6–7 ngày | Assumption (một bài diễn đàn) | SRC-36 |
| F-03 | Ngày 16/4/2018, Ban quản lý Khu bảo tồn quốc gia Thái Bạch Sơn và Phân cục 2 Công an lâm nghiệp Thiểm Tây cấm đi xuyên tuyến; phạt hành chính 3.000 tệ | Fact | SRC-32, SRC-33 |
| F-04 | Năm 2018 có báo đưa tin 46 người mất tích hoặc chết trên tuyến trong 5 năm (2012–2017) | Fact (con số do báo dẫn lại) | SRC-32, SRC-38 |
| F-05 | Ngày 2/5/2021 tuyến gặp mưa đá và sương mù dày đột ngột; cả nước có giông và mưa lớn | Fact | SRC-32, SRC-33 |
| F-06 | Ngày 4/5/2021, Đội cứu hộ Thự Quang Thiểm Tây (陕西曙光救援队) nhận nhiều cuộc gọi cầu cứu và vào núi ngay tối đó; thư ký trưởng Trần Hú Đồng (陈昫同) nói đội tham gia 3 vụ cứu hộ | Fact | SRC-32, SRC-33 |
| F-07 | Nguyên nhân theo đội cứu hộ: thời tiết, và nhiều nhóm "không có kinh nghiệm, chuẩn bị không đủ" (好多队伍没有经验，准备不充分) | Fact (lời trích) | SRC-32, SRC-33 |
| F-08 | Nạn nhân A: một nữ trekker đi cùng 3 người bị mất nhiệt; hai người đi tiếp, một nam ở lại đưa cô xuống; khi qua sông Thái Bạch (太白河) cô bị nước cuốn; thi thể tìm thấy dưới lòng sông sáng 5/5 | Fact | SRC-32, SRC-33 |
| F-09 | Nạn nhân A đến từ Bắc Kinh | Assumption (một báo dẫn lại và một bài diễn đàn) | SRC-33, SRC-38 |
| F-10 | Nạn nhân B: một trong hai người Nội Mông (Bao Đầu) xuất phát ngày 2/5 từ Lão Huyện Thành, huyện Chu Chí; gặp thời tiết cực xấu ở Nhị Gia Hải (二爷海), chết do mất nhiệt | Fact (nơi chết và nguyên nhân); Assumption (quê Bao Đầu) | SRC-34, SRC-35; SRC-38 |
| F-11 | Nạn nhân C: ngày 3/5 một nhóm 13 người có một người mất liên lạc, khi tìm thấy đã chết | Assumption (chỉ có diễn đàn) | SRC-38 |
| F-12 | Tổng số người chết dịp 1/5/2021: báo ghi 1–2, diễn đàn ghi 3 (chết đuối khi xuống từ trại 2800, trượt ngã ở Bạt Tiên Đài, mất nhiệt) | Assumption (các nguồn mâu thuẫn) | SRC-32..38 |
| F-13 | Cũng dịp đó, một trekker Thượng Hải lạc trong sương mù trên tuyến Quang Lộc Bào Băng (光鹿跑冰) và mất liên lạc hơn 20 ngày | Assumption (một bài diễn đàn) | SRC-37 |
| F-14 | Dù có lệnh cấm, người đi vẫn dùng đường mòn tự mở hoặc thuê dân địa phương dẫn đường | Fact | SRC-32, SRC-33 |

**Không có trong bảng (không được dùng):** mốc giờ cụ thể, nhiệt độ cụ thể, độ dày tuyết, tên hay tuổi nạn nhân, chi tiết pháp y, lời nói của nạn nhân, đội Lam Thiên, "Tháp Nhĩ Hoàng".

**Còn thiếu để bảng chắc hơn:** thông báo chính thức của huyện Thái Bạch hoặc Chu Chí, và báo cáo của đội Thự Quang. Nếu tìm được, F-09, F-11 và F-12 có thể chuyển thành Fact.

## 8. Đề xuất vụ mới cho pilot (2026-11-02) — chờ owner duyệt (Q-013)

**Đề xuất: Thảm kịch giải chạy việt dã 100 km Hoàng Hà Thạch Lâm, Bạch Ngân, Cam Túc, ngày 22/5/2021** (白银景泰"5·22"黄河石林百公里越野赛).

**Vì sao chọn vụ này:**
- Có **báo cáo điều tra chính thức đầy đủ** của Tổ điều tra liên hợp Tỉnh ủy và Chính quyền tỉnh Cam Túc, ký ngày 24/6/2021, đăng trên website chính quyền tỉnh ngày 25/6/2021 (Fact, SRC-41, SRC-42). Báo cáo có 6 phần: thông tin giải, diễn biến (thời tiết, chuẩn bị, sự việc, cứu hộ), nguyên nhân, trách nhiệm, bài học, kiến nghị.
- Dòng thời gian tính đến **từng phút**: xuất phát 9:00; mưa bắt đầu khoảng 10:30; tín hiệu cầu cứu GPS đầu tiên 11:50; khoảng 14:10 nhiều VĐV bỏ cuộc; 19:00 có 139 người an toàn và 33 người mất liên lạc; người cuối cùng được tìm thấy lúc 9:10 ngày 23/5 (Fact, SRC-41).
- Có **số liệu đo được**: 172 VĐV xuất phát; **21 người chết, 8 người bị thương**, 151 người được đưa về; độ cao từng điểm kiểm soát (CP3 ở 2.230 m); gió giật cấp 8–9 ở đoạn CP2–CP3; nhiệt độ cảm nhận -5 đến -3°C quanh 12:00 (Fact, SRC-41, SRC-42).
- Câu chuyện có chiều sâu ngoài thời tiết: báo cáo kết luận thời tiết **"chưa đạt tiêu chuẩn thời tiết cực đoan"** nhưng là "thời tiết ảnh hưởng lớn" với một cuộc đua 100 km; phần lớn VĐV mặc áo cộc tay, quần đùi; CP3 không có y tế và tiếp tế. Đây là bài học sinh tồn rõ ràng và có giá trị giáo dục.

**So với phương án còn lại:**

| Tiêu chí | Bạch Ngân 5/2021 (đề xuất) | Ngao Thái 5/2017 |
| :--- | :--- | :--- |
| Báo cáo chính thức | ✅ Báo cáo điều tra đầy đủ của tỉnh Cam Túc | ❌ Chưa tìm thấy; chỉ có thống kê chung 2012–2017 của hiệp hội leo núi |
| Dòng thời gian | ✅ Từng phút | 🟡 Theo báo chí và diễn đàn |
| Số người chết | ✅ 21, thống nhất | 🟡 Báo chí ghi 3 |
| Rủi ro | 🟡 Vụ rất nổi tiếng: đã có nhiều video tiếng Anh, cần một góc nhìn riêng | 🟡 Nguồn rời rạc, giống vụ 5/2021 |

**Lưu ý khi làm:**
- Báo cáo có tên thật của nạn nhân và cán bộ. Bảng dữ kiện và kịch bản **không dùng tên nạn nhân** (tôn trọng người đã mất và gia đình) và không ghi dữ liệu cá nhân.
- Vụ này là một **giải chạy có tổ chức**, không phải nhóm trekking tự phát. Nó vẫn nằm trong ngách AMN-1 (thảm họa sinh tồn), nhưng owner nên xác nhận.
- Đã có nhiều kênh nói về vụ này, nên cần kiểm tra thêm ở bước Plan về mức độ trùng lặp nội dung (A1, R-1).

**Nếu owner duyệt:** lập bảng dữ kiện mới (S-1 v3) chỉ từ báo cáo chính thức và các báo lớn, rồi làm lại kịch bản S-2 và bản đồ S-3 cho địa hình Hoàng Hà Thạch Lâm.
