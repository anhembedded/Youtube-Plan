# Đạo diễn Hình ảnh & Cảnh truyện Chuyển động (`CH-8`: *Motion-Comic & Cinematic Storytelling* · `AMN-16`)

- **Hồ sơ cha:** [`README.md`](README.md) · **Tham chiếu:** [`visual-references/README.md`](visual-references/README.md) · [`../Workflow/Production-Standard.md`](../Workflow/Production-Standard.md)
- **Nguồn cảm hứng phương pháp:** Chuẩn đạo diễn *Motion-Comic & Cinematic Environment Grammar* (`CH-7`) đã kiểm chứng tại [`AMN-15` (`pilot01-weekend-plans`)](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md), điều chỉnh toàn vẹn sang chất liệu **tranh sơn dầu tài liệu trầm cho người lớn** (`D-226`) của `AMN-16`.

---

## 1. Nguyên tắc Cốt lõi: Đạo diễn Kể chuyện Trước, Không Dựng Slideshow Tĩnh

> **"Làm cho khung tranh có sự sống ngay cả khi nhân vật không nhúc nhích; diễn hoạt câu chuyện chứ không chỉ lướt từng bức ảnh."**

1. **Cấm công thức `1 câu / 10–15 s = 1 tranh tĩnh zoom nhẹ rồi mờ dần`:** Người xem không xem slide thuyết trình. Mỗi cảnh phải được **đạo diễn từ ý định nhân vật, hành động, phản ứng, điểm nhìn, chuyển đổi không gian và nhịp hài/hồi hộp** trước khi chia số lượng ảnh cần vẽ.
2. **Thứ tự thiết kế tại Tầng 6:**
   1. Xác định khán giả cần cảm nhận gì ở từng beat (gài bẫy tự tin, cú hụt im lặng, căng thẳng bên ngoài vs bên trong, chuyển điểm nhìn).
   2. Chọn bố cục khung (`HERO_PLATE`, `ACTING_SHEET`, `COMIC_PAGE` nhiều ô, `Split-Screen`, `Inset Panel`), quỹ đạo máy, lớp ánh sáng/hạt môi trường và cue âm thanh (`J/L-cut`, khoảng im).
   3. Chỉ sau khi chốt ý đồ đạo diễn mới xuất prompt tạo các tờ ghép & tờ diễn xuất khớp chính xác nhu cầu từng cut.
3. **Không *skeletal animation*, không *morph* mặt, không nhại lại *zoom* máy móc:** Toàn bộ diễn xuất hình ảnh thực hiện qua thay trạng thái tư thế (`pose swapping`), mở/đóng panel có chủ đích và chuyển động đa lớp trong `vidkit`.

---

## 2. Ba Phương thức Tạo & Phối hợp Hình ảnh trong Một Cảnh

Thay vì vẽ tất cả bằng các khung rời rạc không liên kết, mỗi video `AMN-16` phối hợp linh hoạt `3` loại tài sản trên nền sơn dầu tài liệu:

| Phương thức | Định nghĩa & Cách dùng | Khi nào ưu tiên dùng |
| :--- | :--- | :--- |
| **1. `COMIC_PAGE` (Đa ô · `Split` · `Inset` · `1→2→3`)** | Mở dần hoặc chia khung có chủ đích trên một không gian màn hình thống nhất (lưới `2×4` cấp các ô, sau đó `vidkit.comic` cắt & mở lần lượt `1 → 2 → 3` ô, `FX-06 Split`, `FX-05 Inset`). | Chuỗi nhân–quả (*setup → hành động → phản ứng*), đối chiếu giàu–nghèo, hai không gian xảy ra cùng lúc (ví dụ trong hang tối vs ngoài rừng). |
| **2. `ACTING_SHEET` / `Master + Controlled Edit` (Tờ Diễn xuất Cùng Góc Máy)** | **Khóa cứng** góc máy, bối cảnh, trang phục và hướng sáng; chỉ đổi nét mặt, ánh mắt, vị trí tay/đạo cụ qua `2–4` ô (`2×2` hoặc một phần của tờ `2×4`). | Màn hài *deadpan*, ngập ngừng, thử sai liên tiếp (như Cassim thử hết các tên hạt trước cửa đá), phản ứng mắt/vai trước khoảng lặng — tạo cảm giác nhân vật đang diễn thật chứ không nhảy góc máy vô cớ. |
| **3. `HERO_PLATE` + Hệ thống FX `vidkit` của ngách truyện (`AMN-15`)** | Do hình nguồn đều là **tranh tĩnh**, `AMN-16` **khuyến khích sử dụng trọn bộ FX dựng truyện của `AMN-15` trong `vidkit`** để tạo sức sống, lực va chạm và nhịp cảm xúc mà không cần vẽ thêm khung hay dùng *skeletal animation*: `comic-motion` (`breath`, `bob`, `slide_in`, `parallax`), `comic-panel` (`inset` scale/trượt, `diagonal_split` có `split_keys`, `panel_breaking`), `comic-fx` (`speed_lines`, `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`, `impact_frame`, `color_shift`, `deadpan_hold`), `comic-manpu` (`sweat` lúc lúng túng), `comic-sfx` (chữ nhấn tiết chế), `warp` (rung/uốn nhẹ lửa/khói/áo), `particles` (`dust`, `embers`, `rain`), `effect` (`glow`, `light-sweep`, `vignette`, `film-grain`, `chromatic-offset`) và `adjust`. | Xuyên suốt từ hook `0–3 s`, pha hài *deadpan*, chuyển cảnh cao trào tới vùng tâm lý `[NO-HUMOR ZONE]` để biến tranh tĩnh thành trải nghiệm điện ảnh sống động. |

---

## 3. Ngữ pháp Dựng Cảnh & Chuyển Không gian (`ENV` vs `PANEL` vs `SHOT`)

1. **Phân biệt rõ ba cấp độ cắt:**
   - `PANEL`: Mở thêm ô mới, chèn `Inset` hoặc chia `Split` trong cùng nhịp kể để hé lộ nguyên nhân/hệ quả mới.
   - `SHOT`: Đổi cỡ cảnh (`WS → MS → ECU`) hoặc đổi sang ô tiếp theo của `ACTING_SHEET` theo đúng điểm rơi thoại hay cử chỉ.
   - `ENV`: Đổi địa điểm hoặc thời gian (*trong nhà → đường núi → trong hang → sân đêm*). Không mặc định fade mờ qua ảnh tiếp theo; ưu tiên chuỗi **tín hiệu chuẩn bị / `J/L-cut` âm thanh → chuyển cảnh có lý do (khe cửa khép, bóng đổ, ánh bình minh) → khung định vị nơi mới**.
2. **Mỗi hiệu ứng phải có nguyên nhân câu chuyện:** Không rải bụi/hạt/nháy sáng chỉ để "cho đẹp". Mọi hạt hoặc vệt sáng phải **tắt hẳn** hoặc rút về nền tối khi rơi vào khoảng lặng kịch tính (`S03`, `S11` im lặng).
3. **Đặt chữ & phụ đề sạch sẽ:** Không tự vẽ chữ lời thoại hay tem SFX vào prompt ảnh AI; toàn bộ nhãn thoại ngắn, chữ gạch sai và *End Card* (`FX-07`, `FX-21`, `FX-22`, `FX-29`) kết xuất bằng code `vidkit` tách hoàn toàn khỏi vùng phụ đề (`BP-02`).

---

## 4. Khuyến khích Dùng FX Ngách Truyện & Giới hạn Người lớn (`AMN-16`)

- **Chủ trương khuyến khích (`Owner 2026-12-16`):** Vì toàn bộ nguyên liệu hình ảnh của `AMN-16` đều là **tranh tĩnh**, Owner **chủ động khuyến khích dùng hệ thống FX của ngách truyện `AMN-15`** ([`KEYS.md`](../../../../tools/vidkit/docs/fx/KEYS.md) § `comic-*`, `effect`, `particles`, `warp`, `adjust`) để thổi chuyển động, nhịp hài và sức nặng điện ảnh cho từng khung tranh.
- **Điều tiết đúng tông người lớn (`D-222`, `D-226`):** Chọn bảng màu hiệu ứng trầm hợp sơn dầu (vàng đồng, xám khói, đỏ sẫm, than chì thay vì màu neon sặc sỡ trẻ em); dùng `comic-fx` (`radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_frame`, `impact_burst`, `color_shift`) ở mức độ vừa phải (`opacity ~0.18–0.35`, tắt hoặc giảm trong `[NO-HUMOR ZONE]` nếu mang sắc thái hài); `comic-manpu` (như `sweat`) và `comic-sfx` dùng đúng chỗ đắt giá và tránh trùng đè lên phụ đề.
- Mọi khung AI đều giữ nhãn `"Minh họa do AI vẽ"` (`FX-19`) và khai `Altered content = Yes` khi xuất bản.

---

## 5. Mười Phương diện Đạo diễn Cut & Chống Split-Attention (Kế thừa `AMN-15 CH-7`)

1. **Mười phương diện rà soát cho từng cut hoặc chuyển đoạn:**
   (1) Artwork & diễn xuất nhân vật; (2) Camera & bố cục; (3) Chuyển động môi trường; (4) Ánh sáng điện ảnh; (5) `comic-fx` / `comic-motion`; (6) Sound design & Foley đúng vật liệu; (7) Nhạc nền & khoảng im (`deadpan_hold`); (8) Chuyển cảnh (`J/L-cut`, *match-on-action*, *graphic match*, *eyeline reveal*, *foreground occlusion*, *page wipe*); (9) Nhịp mở–đóng panel; (10) Typography biên tập.
2. **Chống `Split-Attention` & Bảo vệ Câu Đinh:** Không xả đồng thời *impact_burst*, *comic-sfx* lớn và chuyển bố cục gắt ngay trên âm tiết của câu mật khẩu, câu đinh hoặc tên riêng lạ (`"Vừng ơi, mở ra!"`, `"Lúa mạch ơi, mở ra!"`, `Cogia Houssain`, `Hanna Diyab`). Khi đặt `deadpan_hold`, khóa ít nhất `0,8–1,0 s` im lặng trước khi buông câu *punchline*.
3. **Khóa địa lý & nhịp tốc độ chuẩn (`30 fps`):** Trước khi viết prompt tạo ảnh, xác định sẵn vị trí cửa, trục nhìn, hướng sáng để tránh lật trục. Mốc khởi điểm nhịp dựng: bật phản ứng `4–8 frame`; mở ô panel `8–16 frame`; chuyển đoạn/che khuất `15–30 frame`. Mọi chuyển động đều có `attack → travel → settle`.

---

## 6. Kiểm duyệt Ảnh AI Sau Khi Gen (`10` Tiêu chí Visual QA — Kế thừa `AMN-15 ZUP-01 §4`)

Trước khi cắt bất kỳ tờ `2×4` hay `ACTING_SHEET` `2×2` nào đưa vào `images/`, bắt buộc chấm đạt đủ `10` tiêu chí sau ở cỡ xem thực tế trên điện thoại:

1. **Nhất quán tạo hình & trang phục:** Cassim, Ali Baba, Morgiana, Thủ lĩnh cướp giữ đúng áo choàng, màu vải, khăn/mũ giữa mọi tờ?
2. **Diễn xuất kể được tình huống:** Biểu cảm mắt, đầu, vai và vị trí tay ở từng ô `ACTING_SHEET` (`VA-12..15`) có thực sự phân tách rõ từng trạng thái (*tự tin → khựng đơ → loay hoay → xụi lơ*) không?
3. **Chất liệu sơn dầu người lớn (`D-226`):** Da lì tự nhiên, thấy nét cọ dầu, phân biệt được vải thô/lụa/đá/kim loại; **không** bóng nhựa CGI, **không** cam gắt, **không** nét hoạt hình thiếu nhi.
4. **Đủ pixel sau cắt bỏ gutter:** Đo pixel từng ô sau khi cắt; kiểm độ nét của mắt và tay ở độ phân giải đích (`1080×1920` Short / `1920×1080` Long), không chấp nhận phóng mờ bể nét.
5. **Khớp trục tuyệt đối cho `Master-swap` & `ACTING_SHEET`:** Trên các ô khóa máy (`VA-01→03`, `VA-08→09`, `VA-12..15`), nền đá, đường chân trời và hướng sáng phải đứng yên đồng trục.
6. **Ánh sáng theo kịch bản:** Kho báu giữ tương phản vàng–đá; `[NO-HUMOR ZONE]` tối sâu và lạnh dần đúng tâm lý.
7. **Không lỗi giải phẫu / chữ AI rác:** Không thừa ngón tay, không cận mặt trực diện biến dạng, không chữ/watermark/logo hiện đại lọt trong tranh.
8. **An toàn bố cục (`Safe Zone`):** Chủ thể chính nằm gọn giữa (`55%` trung tâm ở `9:16`), chừa thoáng `15%` trên & `26%` dưới cho chữ `vidkit` và phụ đề `P1`.
9. **Sạch mép khi chia `Split` & `Inset`:** Viền và đường chia giữ sạch, không hở viền trống hoặc lỡ cắt cụt đầu/tay nhân vật khi animate `diagonal_split`.
10. **Không tận dụng ảnh lỗi:** Ô nào lệch tạo hình hoặc sai diễn xuất thì gen lại/sửa đích danh, không recolor qua loa đưa vào dựng.

---

## 7. Quy trình QC Chuyển động, Animatic & Bản dựng Cuối (Kế thừa `AMN-15 ANIMATIC-QC` & `08_FINAL_QC`)

1. **Dựng Animatic kiểm nhịp trước bản cuối (`Animatic-First`):** Khi có WAV thật và ảnh cắt thật, dựng trước bản animatic/draft MP4 bằng `vidkit` qua đủ lệnh cổng: `video-check` → `video-build --lint-only` (`0` cảnh báo `LINT-SUBJECT` / `LINT-SAFE-AREA` / `SplitAttention`) → `video-timeline` → `video-frame --info`.
2. **Soi từng khung hình ở `2–3 fps` (`Frame-Level Audit`):**
   - Xuất contact sheet **`2 fps`** toàn video (và `3 fps` tại các nhịp chuyển nhanh: `inset`, `split_keys`, `acting swap`) để soi bằng mắt: đảm bảo `0` frame chớp đen/trắng, `0` nền hở mép, `0` chữ/SFX đè mặt nhân vật.
   - Giải mã kiểm `100%` số frame của MP4 xuất bản (`0` dropped frame), lưu **SHA-256 rút gọn**, thời lượng và tổng số frame thực đo vào `08_FINAL_QC.md`.
3. **Kiểm âm định lượng (`video-sound` & `LUFS / dBTP`):**
   - Chạy kiểm `video-sound` xác nhận **`0` khoảng lặng ngoài ý muốn** (chỉ giữ đúng các khoảng `deadpan_hold` / thở đã thiết kế).
   - Đo file xuất bản cuối đạt **`-14.0 LUFS (±1.0 LUFS)`**, đỉnh thực **`≤ -1.0 dBTP`**, `clipping = none`.
4. **Kiểm `1×` trên điện thoại (`🔴 HG-3`):** Xem liền một lượt ở tốc độ thật trên điện thoại (loa ngoài) để xác nhận độ nét ảnh cắt, cỡ chữ/phụ đề, độ rõ lời thoại dưới Foley/nhạc và sự liền mạch cảm xúc trước khi ký duyệt xuất bản.
