# Đạo diễn Hình ảnh & Cảnh truyện Chuyển động (`CH-8`: *Motion-Comic & Cinematic Storytelling* · `AMN-16`)

- **Hồ sơ cha:** [`README.md`](README.md) · **Tham chiếu:** [`visual-references/README.md`](visual-references/README.md) · [`../Workflow/Production-Standard.md`](../Workflow/Production-Standard.md)
- **Nguồn cảm hứng phương pháp:** Chuẩn đạo diễn *Motion-Comic & Cinematic Environment Grammar* (`CH-7`) đã kiểm chứng tại [`AMN-15` (`pilot01-weekend-plans`)](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md), điều chỉnh toàn vẹn sang chất liệu **tranh sơn dầu tài liệu trầm cho người lớn** (`D-226`) của `AMN-16`.

---

## 0. Định dạng gốc (`CH-9`): Phim kể chuyện minh họa — Người dẫn kể ý đồ, ảnh AI chỉ minh họa

> **Owner chốt 2026-12-27:** Quá trình sản xuất là AI gen ảnh, nên có những ý đồ không thể dùng ảnh nói được theo kiểu `show don't tell`, mà phải do người dẫn kể. Đây là **phim kể chuyện có minh họa hình ảnh và âm thanh**.

1. **Người dẫn là kênh kể chính.** Ý đồ ngầm, tâm lý nhân vật, quan hệ nhân quả, bước ngoặt và payoff phải nằm rõ trong lời người dẫn. Không viết kịch bản trông cậy khán giả tự suy ra từ ánh mắt, cử chỉ nhỏ hay chi tiết nền trong ảnh AI.
2. **Ảnh AI là minh họa, không phải diễn viên.** Hình ảnh minh họa bối cảnh, không khí, nhân vật, hành động lớn và vật chứng rõ. Block hình viết đơn giản, gen được: một bối cảnh, một hành động rõ, một cảm xúc chung.
3. **Không giấu cốt truyện trong block hình.** Chi tiết quan trọng cho mạch truyện không được chỉ xuất hiện ở `[HÌNH/ÂM — KHÔNG ĐỌC]`; nếu khán giả không nhìn thấy chi tiết đó trong ảnh, câu chuyện vẫn phải hiểu trọn qua lời kể.
4. **Thoại nhân vật là điểm nhấn, không gánh mạch.** Giữ thoại ở câu chốt cần nghe tiếng nhân vật; chuyển cảnh, giải thích động cơ và nối nhân quả do người dẫn đảm nhiệm.
5. **Kiểm tra đúng định dạng:** Nghe không nhìn phải hiểu trọn câu chuyện; nhìn không nghe chỉ cần nhận ra bối cảnh, nhân vật và không khí, không bắt buộc đọc được toàn bộ cốt truyện từ hình. Các kỹ thuật motion-comic ở §1–§7 phục vụ nhịp minh họa, không thay thế lời kể.

## 1. Nguyên tắc Cốt lõi: Đạo diễn Kể chuyện Trước, Không Dựng Slideshow Tĩnh

> **"Làm cho khung tranh có sự sống ngay cả khi nhân vật không nhúc nhích; diễn hoạt câu chuyện chứ không chỉ lướt từng bức ảnh."**

1. **Cấm công thức `1 câu / 10–15 s = 1 tranh tĩnh zoom nhẹ rồi mờ dần`:** Người xem không xem slide thuyết trình. Mỗi cảnh phải được **đạo diễn từ ý định nhân vật, hành động, phản ứng, điểm nhìn, chuyển đổi không gian và nhịp hài/hồi hộp** trước khi chia số lượng ảnh cần vẽ.
2. **Thứ tự thiết kế tại Tầng 6:**
   1. Xác định khán giả cần cảm nhận gì ở từng beat (gài bẫy tự tin, cú hụt im lặng, căng thẳng bên ngoài vs bên trong, chuyển điểm nhìn).
   2. Chọn bố cục từng trạng thái của trang (`HERO_PLATE`, `ACTING_SHEET`, `COMIC_PAGE` nhiều ô, `Split-Screen`, `Inset Panel`), thứ tự điểm nhìn, góc máy, diễn xuất và cue âm thanh (`J/L-cut`, khoảng im).
   3. Chốt các trạng thái theo §2a rồi đối chiếu tranh sẵn, ghi hình còn thiếu và xuất prompt theo nhu cầu từng ô. Sau đó chọn ánh sáng, môi trường và FX theo cue đã ghi.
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

## 2a. Ngôn ngữ trang truyện và thứ tự điểm nhìn

**Đơn vị đạo diễn là một trang truyện có nhiều trạng thái.** Một trang có thể bắt đầu bằng một khung lớn. Khi tác nhân chen vào, giữ ô cũ để người xem còn thấy trạng thái trước đó. Ô mới chiếm vị trí và kích thước đủ để đổi điểm nhìn. Phản ứng xuất hiện khi nó bổ sung thông tin. Sang nơi, thời gian hoặc mục đích mới thì đóng trang và xác lập khung chủ mới. Phân biệt **tờ tài sản** (dùng để cắt ảnh) với **trang xuất hiện trên màn hình** (bố cục được đạo diễn theo thời gian).

| Mốc Pilot 01 | Điều đã thấy | Áp dụng ở AMN-16 |
| :--- | :--- | :--- |
| [The Ping · bản B](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/dynamic-motion-comic/the-ping-b.mp4), 00:00–00:06,34 · [hồ sơ](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/dynamic-motion-comic/README.md) | Ready thiết lập Gemma. Inset điện thoại vào 2,85 s, panel mặt 3,21 s. Ba ô giữ cùng trang vừa đủ đọc trước khi tiếng bàn phím dẫn sang bố cục Cap mới. | Viết rõ khung nào giữ, tác nhân nào chen, phản ứng đến trễ bao lâu và khi nào reset cả trang. |
| [Outfit Chaos và Perfume](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md), 4,50–10,47 s và 16,27–22,97 s | Ô phân vân thu về trái, ô hành động lớn lên, ô trả nhịp đến ở trạng thái ba ô. Cú xịt thứ hai giữ hành động và phản ứng cùng trang rồi dừng 1,3 s. | Lớn nhỏ theo tầm quan trọng. Dùng khoảng im để khán giả đọc biểu cảm. Dừng các lớp cạnh tranh lúc giữ. |
| [Storyboard Pilot 01](../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md), mục “Trang truyện phố đến căn hộ v2.20” và S06b–S06c | Mặt tiền chiếm khung lớn hơn, cửa sổ và bước chân theo sau. Trang cuộn lịch bị cắt sạch để Cap nhìn, ngước và hỏi, sau đó Gemma mới chen vào. | Đi từ nơi chốn đến chi tiết và hành động. Reset toàn trang là một dấu chấm câu, dùng khi cách đọc câu chuyện thật sự đổi. |

**Hồ sơ cho mỗi trang ở Tầng 6**

1. Ghi khán giả biết gì ở đầu trang, phải nhận ra điều gì trước lời và thấy phản ứng/hệ quả ở đâu. Viết hành động, hướng mắt, hướng di chuyển, đạo cụ, trục máy và chỗ có khoảng trống để ô mới đi vào.
2. Vẽ các trạng thái theo timecode. Ghi ô chủ, ô giữ lại, ô chen, tỷ lệ và vị trí, ô nào đổi vai, ô nào rời, lúc tiếng động hoặc thoại dẫn mắt. Chỉ dùng số ô mà câu chuyện cần. Khi nhiều ô cùng hiện, mỗi thời điểm có một điểm nhìn chính. Viền ô có thể lướt qua đá, nền hoặc đạo cụ. Mắt, cằm, động tác tay và chữ phải còn đọc được. **Cấm lặp mặt/đầu cùng một nhân vật trên cùng màn hình (`anti-face-duplication`):** ô cận tay/đạo cụ bắt buộc cắt sạch không lọt nửa mũi/mắt/miệng vào mép ô, và nếu giữ nền cũ khi mở ô cận mặt mới thì phải che trọn đầu/mặt cũ ở nền (hoặc cắt toàn khung sang ảnh mới), kiểm lại tại đúng mốc các ô cùng mở ở `QG-7` và `QG-8`.
3. Chọn nguồn hình sau khi thiết kế trang. Dùng ảnh hoàn chỉnh cho mỗi ô. Cắt chi tiết từ master khi cần chung không gian và hướng sáng. Dùng master + controlled edit khi đổi nét mặt trên cùng trục. Viết phương thức, cỡ lớn nhất và ảnh nào dùng lại vì đọc đúng ý đồ. Chỉ lập prompt cho phần tranh còn thiếu.
4. Sau khi hình và tiếng kể rõ, mới thêm FX có chức năng cụ thể. Ghi vùng, thời điểm vào/rút và cue đồng bộ. Chuyển động viền ô là lựa chọn dàn trang; bụi, ánh sáng và đường nhấn chịu trách nhiệm riêng.
5. Quay lại đầu vòng nếu nghe không nhìn không hiểu được **việc gì xảy ra → ai nhận ra → chuyện đổi ra sao** (theo `CH-9`, ý đồ do người dẫn kể; xem tắt tiếng chỉ cần nhận ra bối cảnh, nhân vật và không khí). Trình khung trước, lúc ô xuất hiện, khi ổn định và sau reset, kèm bản có tiếng 1× ở cỡ điện thoại. Chuỗi tranh phủ kín thay nhau chỉ đáp ứng cảnh có lý do đạo diễn cho từng lần đổi điểm nhìn. Tờ ghép nguồn, FX, zoom và phụ đề tự chúng chưa chứng minh được trang truyện chuyển động.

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
- Không overlay nhãn AI trên khung hình; khai ở mô tả, màn cuối và `Altered content = Yes` khi xuất bản.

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
