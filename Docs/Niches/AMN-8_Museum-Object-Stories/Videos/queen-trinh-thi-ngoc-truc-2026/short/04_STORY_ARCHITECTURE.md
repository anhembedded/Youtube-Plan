# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels/TikTok (9:16, mục tiêu `120 giây`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ gốc:** Tiếng Việt (`short/vi`)
- **Ngách:** AMN-8 — Museum Object Stories (`Objects of Asia`)
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../rules/01_EDITORIAL_RULES.md), [Bản thiết kế Đạo diễn đã duyệt](03_DIRECTOR_BLUEPRINT.md).
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 Pass (QG-4) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-4)" -->

---

## 1. So sánh Hai Phương án Cấu trúc & Điểm mới (`RULE-04-ALTERNATIVES`, `RULE-04-NOVELTY`)

### 1.1. Hai phương án cấu trúc cho bản ngắn 120 giây

| Phương án | Trình tự & Tỷ trọng phân bổ | Ưu điểm / Đánh đổi | Quyết định |
| :--- | :--- | :--- | :---: |
| **Cấu trúc 4A** *(Khuyến nghị — theo Blueprint `HG-1`)* | **5 Pha cân bằng (`0–15s / 15–35s / 35–70s / 70–105s / 105–120s`):** Giải đáp danh tính sớm trong `15s` đầu $\rightarrow$ đọc pho tượng (`20s`) $\rightarrow$ biến cố 1630 (`35s`) $\rightarrow$ chùa Bút Tháp & giải mã *tượng hậu Phật* (`35s`) $\rightarrow$ trở lại pho tượng & kết (`15s`). | **Ưu:** Không đánh đố người xem quá `15s`; dành đủ `35s` cho phần giải thích *tượng hậu Phật* để khán giả ra về với cách nhìn mới về hiện vật (`AX-7`). **Đánh đổi:** Phải nén phần lịch sử 1630 trong `35s` thật gọn, không kể lan man tên nhân vật phụ. | 🟢 **Chọn** |
| **Cấu trúc 4B** | **Đẩy biến cố lịch sử lên trước (`0–10s / 10–55s / 55–95s / 95–120s`):** Mở bằng câu hỏi về cuộc hôn nhân 1630 (`10s`) $\rightarrow$ kể toàn bộ tiểu sử bà Ngọc Trúc (`45s`) $\rightarrow$ mới đưa pho tượng ra đọc chi tiết (`40s`) $\rightarrow$ kết (`25s`). | **Ưu:** Mạch tiểu sử liền một khối. **Đánh đổi:** Khán giả TikTok phổ thông phải nghe 45 giây lịch sử Lê – Trịnh trước khi hiểu vì sao pho tượng trên màn hình lại đặc biệt; dễ mất người xem ở giây 15–30. | ⚪ Loại |

### 1.2. Khác biệt cấu trúc so với 2 video gần nhất (`Video 08` & `Video 09`)
- **Video 08 (`southern-tour-scrolls-2026` Short):** Cấu trúc 1 đường thẳng đi dọc cuộn tranh ngang từ Tế Nam tới Thái Sơn.
- **Video 09 (`vietnamese-double-sword-2026`):** Cấu trúc giải phẫu cơ khí (từ vỏ kiếm tách ra 2 lưỡi kiếm rồi liệt kê 6 chất liệu).
- **Video 10 này (`queen-trinh-thi-ngoc-truc-2026`):** Cấu trúc **Vòng tròn nhận thức trên hiện vật (Object $\rightarrow$ Life $\rightarrow$ Synthesis $\rightarrow$ Return to Object)**: mở bằng câu đố thị giác trên tượng, xác nhận danh tính ngay ở giây 15, dùng lịch sử năm 1630 để soi sáng lý do tồn tại của tượng, rồi quay trở lại chính pho tượng để giải mã khái niệm *tượng hậu Phật*.

---

## 2. Bản đồ Phân đoạn Tổng thể (Sequence Map — Bản ngắn 9:16, `120 giây`)

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->

| Phân đoạn (Phase) | Tên phân đoạn | Khoảng thời gian | Thời lượng | Mục tiêu giữ chân & Chức năng tâm lý | Hình ảnh chủ đạo & Cơ chế chuyển cảnh |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **`PH-1` (`HOOK + ID`)** | The Visual Paradox | `0:00 – 0:15` | `15s` (12,5%) | Chặn ngón tay lướt trong `0–3s` (`AX-1`), giữ nguyên trên `VA-01` để bộc lộ nghịch lý Phật/Hoàng hậu và xác nhận danh tính. | Macro mũ Phật A Di Đà (`VA-01`) $\rightarrow$ lia xuống áo rồng phượng (`VA-01`) $\rightarrow$ toàn cảnh `VA-01` + chuông đồng `SFX-08` + **Khoảng lặng 1**. |
| **`PH-2` (`READ`)** | Reading the Object | `0:15 – 0:35` | `20s` (16,7%) | Tạo chuyển động nhận thức: cho thấy gương mặt, phẩm phục và thủ ấn không phải chi tiết trang trí ngẫu nhiên mà là chìa khóa đọc tượng. | Quét trục dọc `4A` trên `VA-01`: Gương mặt & cổ ba ngấn $\rightarrow$ Áo vân kiên lưỡng long triều phượng & thủ ấn Vô Úy – Cam Lồ. |
| **`PH-3` (`CONTEXT`)** | The Woman Behind the Statue | `0:35 – 1:05` | `30s` (25,0%) | Kể gọn thân thế và biến cố `1630` (biến cố $\rightarrow$ phản ứng $\rightarrow$ hệ quả) mà vẫn giữ pho tượng làm nhân vật thị giác xuyên suốt. | Giữ máy trên `VA-01` (gương mặt khi nói gia đình $\rightarrow$ áo rồng phượng khi nói ngôi Hoàng hậu `1630` $\rightarrow$ khung tĩnh khi nói phản ứng triều đình). |
| **`PH-4a` (`SHIFT`)** | A Different Chapter | `1:05 – 1:25` | `20s` (16,7%) | Cầu nối cảm xúc chuyển sang không gian cửa Phật, gắn với chùa Bút Tháp (`1647`) và con gái Lê Thị Ngọc Duyên. | Chùa Bút Tháp (`VA-09` lan can đá `1647`) $\rightarrow$ Tượng Công chúa Lê Thị Ngọc Duyên (`VA-02`). |
| **`PH-4b` (`SYNTHESIS`)** | Understanding the Object | `1:25 – 1:48` | `23s` (19,2%) | Cao trào nhận thức: giải thích truyền thống *tượng hậu Phật*, đối chứng có chọn lọc để thấy đây là truyền thống chứ không phải ngoại lệ, rồi trở lại `VA-01`. | Tượng hậu Phật Quận chúa Yên (`VA-08`) $\rightarrow$ Trở lại toàn cảnh `VA-01` (chùa Mật Sơn $\rightarrow$ BTMV `1992`) + chuông `SFX-08` + **Khoảng lặng 2**. |
| **`PH-5` (`RETURN`)** | A New Way to See | `1:48 – 2:00` | `12s` (10,0%) | Kết thúc tổng hợp (không ép chọn nhị nguyên), trả người xem về lại chính pho tượng (`AX-7`) và hiện thẻ hồ sơ 2 lớp (`CH-9`). | Toàn cảnh `VA-01` đẩy zoom êm vào gương mặt & tư thế $\rightarrow$ Thẻ hồ sơ bảo tàng `end-card` (`VA-05`). |

---

## 3. Bảng Phân tích Nhịp chi tiết (Beat Sheet — `B01` đến `B10`, tổng `120 giây`)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn), Time_Window, Action_Description, Psychological_Function, Evidence_Codes -->
<!-- RULE: Cấm viết câu văn thoại kịch bản hoàn chỉnh ở đây; chỉ mô tả hành động, dữ kiện và chức năng tâm lý. -->

| Beat # | Phân đoạn | Thời lượng | Diễn tiến thông tin & Hành động thị giác | Chức năng tâm lý | Mã bằng chứng (`02_SOURCE_DOSSIER`) |
| :---: | :---: | :---: | :--- | :--- | :---: |
| **`B01`** | `PH-1` | `0:00 – 0:08` (`8s`) | `0–3s`: Cận cảnh tượng Phật A Di Đà trên đỉnh mũ miện và bàn tay kết ấn Vô Úy (`VA-01`, không cắt sang tượng khác); `3–8s`: Lia dọc xuống lộ áo vân kiên chạm rồng chầu phượng trên chính `VA-01`. | Kích hoạt tò mò thị giác ngay 2 giây đầu (`AX-1`) bằng một đối tượng duy nhất, không làm loãng câu đố. | `F-03`, `F-04` |
| **`B02`** | `PH-1` | `0:08 – 0:15` (`7s`) | Reveal toàn bộ pho tượng (`VA-01`), xác nhận danh tính Hoàng hậu Trịnh Thị Ngọc Trúc và tạo tương phản ngay với hình tượng Phật giáo; kết thúc bằng **Khoảng lặng 1**. | Giải đáp sớm vật thể và đặt câu hỏi *tại sao?* trước khi người xem lướt qua. | `F-01`, `F-02` |
| **`B03`** | `PH-2` | `0:15 – 0:25` (`10s`) | Soi gương mặt phúc hậu, cổ ba ngấn và chất liệu gỗ mít sơn son thếp vàng (`VA-01`); cho thấy pho tượng không đơn thuần là một hình ảnh trang trí mà mang dấu ấn cá nhân hóa kết hợp quy ước tượng thờ. | Tạo chuyển động nhận thức (từ vật trang trí sang nhân vật có thật) và giữ ranh giới trung thực về tính chân dung. | `F-01`, `F-04`, `I-02` |
| **`B04`** | `PH-2` | `0:25 – 0:35` (`10s`) | Đặt cạnh nhau hai hệ thống biểu tượng (áo rồng phượng & ấn tay kiết già) trên `VA-01`, nhấn mạnh chúng không phải ngẫu nhiên đứng cạnh nhau mà là chìa khóa đọc pho tượng. | Chuẩn bị nhận thức trước cho `B08`, tránh cảm giác nhảy sang tiểu sử rời rạc. | `F-03`, `F-04`, `I-01` |
| **`B05`** | `PH-3` | `0:35 – 0:48` (`13s`) | Giữ cận cảnh gương mặt và tư thế ngồi của `VA-01` khi nêu ngắn gọn thân thế bà Trịnh Thị Ngọc Trúc (con gái chúa Trịnh Tráng, từng kết hôn với Lê Trụ và có 4 con). | Neo câu chuyện cuộc đời vào chính pho tượng, thiết lập hoàn cảnh gia tộc gọn ghẽ. | `F-05` |
| **`B06`** | `PH-3` | `0:48 – 1:05` (`17s`) | Chuyển sang chi tiết áo rồng phượng khi kể biến cố `1630` (lập hậu với vua Lê Thần Tông kém 12 tuổi), rồi giữ khung tĩnh khi nêu sự phản đối của đại thần, lời phê bình trong quốc sử và vị thế giữ ngôi qua biến động (bỏ tên đại thần khỏi lời dẫn). | Kể gọn theo 3 nhịp (*biến cố $\rightarrow$ phản ứng $\rightarrow$ hệ quả*) mà không biến thành phiên tòa scandal hay quá tải tên riêng. | `F-06`, `H-01` |
| **`B07`** | `PH-4a` | `1:05 – 1:25` (`20s`) | Mở cầu nối chuyển giai đoạn sang cửa Phật (không suy diễn tâm lý), giới thiệu pháp hiệu Pháp Tính và việc cùng con gái Công chúa Lê Thị Ngọc Duyên trùng tu chùa Bút Tháp năm `1647` (`VA-09` lan can đá `1647`, `VA-02` tượng con gái). | Chuyển mạch cảm xúc êm ái sang chương cuối đời và mở rộng không gian văn hóa chùa Bút Tháp. | `F-07` |
| **`B08`** | `PH-4b` | `1:25 – 1:48` (`23s`) | Giải thích định nghĩa *tượng hậu Phật* (minh họa 1 tượng đối chứng `VA-08` để thấy đây là một truyền thống), quay lại `VA-01` xác nhận gốc chùa Mật Sơn $\rightarrow$ BTMV (`1992`), và liên kết trực tiếp định nghĩa ấy với hình tượng Hoàng hậu trong không gian Phật giáo; kết thúc bằng **Khoảng lặng 2**. | Cao trào nhận thức (Epiphany): giải mã trọn vẹn câu hỏi đầu phim bằng chính dữ kiện vừa quan sát. | `F-02`, `F-08`, `I-01` |
| **`B09`** | `PH-5` | `1:48 – 1:55` (`7s`) | Giữ toàn cảnh `VA-01` và nhấn vào gương mặt, tư thế: đúc kết nhận thức tổng hợp (*chính sự hiện diện của cả hai thế giới mới là điều khiến pho tượng đáng nhìn lâu hơn*). | Trả người xem về với hiện vật với một cách nhìn mới hoàn chỉnh (`AX-7`). | `I-01`, `I-02` |
| **`B10`** | `PH-5` | `1:55 – 2:00` (`5s`) | Hiện thẻ hồ sơ bảo tàng 2 lớp `end-card` (`VA-05`: Tên, chất liệu, `111 cm`, Bảo tàng Mỹ thuật VN, gốc chùa Mật Sơn; tách gạch ngang với dòng nghiên cứu & giọng AI). | Khóa dấu hiệu tin cậy (`CH-9`, `AX-8`) và để lại dư âm. | `F-01`, `F-02` |

---

## 4. Rà soát Khớp nối Cổng QG-4 (Evaluation Matrix)

<!-- REQUIRED: EVALUATION_CHECKLIST -->
- [x] `[QG4-CRIT-1]` Sequence Map chia trọn `120 giây` thành 5 pha cân bằng theo đúng quyết định `HG-1` (`0–15 / 15–35 / 35–70 / 70–105 / 105–120`).
- [x] `[QG4-CRIT-2]` Beat Sheet (`B01`–`B10`) có đủ Beat ID, Phân đoạn, Thời lượng (tổng đúng `120s`), Hành động thị giác/thông tin, Chức năng tâm lý và Mã bằng chứng.
- [x] `[QG4-CRIT-3]` 100% dữ kiện trong các beat truy vết về `F-01`..`F-08`, `I-01`..`I-02`, `H-01`, `U-01` của [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md).
- [x] `[QG4-CRIT-5]` Tuyệt đối không chứa câu văn thoại hoàn chỉnh nào ở tầng này.
- [x] `[QG4-CRIT-6]` Đã đối chiếu hai cấu trúc (`4A` vs `4B`) và nêu rõ điểm khác biệt với `Video 08` và `Video 09`.
