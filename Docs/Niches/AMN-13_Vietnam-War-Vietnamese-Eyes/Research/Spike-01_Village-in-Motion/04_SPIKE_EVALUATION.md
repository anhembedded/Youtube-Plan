# 04 — Đánh Giá Nghiệm Thu `SPIKE-01` (11 Tiêu Chí), Chi Phí Thực Đo & Đề Xuất Kiến Trúc

- **Thuộc task:** [EPIC-027E](../../../../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027E_evaluate-spike-and-godot-comparison.md) (`✅ Done` — Owner đã chốt **`OPT-A`** tại [D-175](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md))
- **Ngày tổng hợp số đo:** `2026-11-29`
- **Vật phẩm kiểm chứng:** `spike-01-village-in-motion.mp4` (`produce/VP-901_vi/build/spike-01-village-in-motion.mp4`, `30.00 s`, `1920×1080`, `24 fps`, `11.38 MiB`, git-ignored trong `build/`) · 6 khung trích kiểm mắt: [out/render_frames/](out/render_frames/frame_03s.png) (`03, 10, 14, 18, 25, 29 s`) · Mã nguồn Remotion: [`VillageMotionSpike.tsx`](../../../../../tools/vidkit/remotion/src/components/VillageMotionSpike.tsx) (`372` dòng).

---

## 1. Số đo chi phí, thời gian & hiệu năng thực tế (Fact)

| Hạng mục đo | Kết quả thực đo (`EPIC-027A..D`) | Ghi chú kiểm chứng |
| :--- | :--- | :--- |
| **Tổng thời gian thực thi AI + pipeline (`git log`)** | **`~62 phút`** (`02:57:23` → `03:59:45`, `2026-11-29`) | Bao gồm thiết kế `A`, tách/chuẩn hóa ảnh `B`, ghép tĩnh `C`, lập trình + 2 vòng render sửa lỗi `D`. **Không** tính thời gian Owner tự gen 15 ảnh ngoài |
| **Nguồn tài sản hình ảnh (`assets_manifest.json`)** | `15` ảnh sheet do Owner cung cấp (`seed_01..15`) + `6` lượt AI subagent gọi sinh ảnh (`1` đạt `gen_01`, `5` dính quota `~4h59m`) | `17` PNG chuẩn hóa (`< 4.1 MB/tệp`); dùng thực tế **`14`** PNG (`VA-01..14`) trong `VP-901_vi/images/` |
| **Vòng tinh chỉnh tĩnh & animation (`C` → `D`)** | Cổng tĩnh `1` vòng sửa viền cỏ/lốp → `"OK"`; vòng render `.mp4` **`2` lần build** | Build #1 bị mũi Jeep đè rào ruộng (`18s`) và đèn dầu bị lá chuối cắt (`25s`); Build #2 sửa xong hoàn toàn |
| **Tốc độ `vidkit video-build --quality final`** | **`162.32 s`** (`0.70 s` scene + `0.00 s` lint + `1.22 s` audio + **`159.7 s`** Remotion `720` khung @ `222 ms/khung` + `h264_nvenc`) | Hệ số thời gian render Remotion = **`~5.4×` thời lượng** (`160s` cho `30s`). Nếu render 100% một tập `10 phút` bằng Remotion thuần ở `24 fps` sẽ mất khoảng `~54 phút` (cần mô hình Hybrid để tránh nghẽn) |
| **Chỉ số QA tự động (`vidkit video-review`)** | `AU-1 = -14.0 LUFS` PASS · `AU-2 = -1.8 dBTP` PASS · `VI-1..3` PASS (`0` đen, `0` đóng băng, `0` nháy gắt) · `MO-9` median `1.72` / p95 `2.88` · `MO-10 = 0 s` PASS | Âm thanh `SFX-44/42/47/26/15` + `BGM-19` trộn trực tiếp qua `FfmpegSoundMixer`, không đụng Python lõi `vidkit` |
| **Công cụ Godot đối chứng trên máy** | **Chưa cài đặt** (`Get-Command godot*` và `Program Files` trống) | Muốn chạy nhánh đối chứng Godot `8–20s` cần Owner duyệt cài Godot |

---

## 2. Đánh giá thẳng thắn 11 tiêu chí nghiệm thu (`SPIKE-01`)

> *Nguyên tắc `EPIC-027E`: không nhận xét cảm tính *"trông ổn"* — phân tách rành mạch điểm đã chứng minh và trần giới hạn kỹ thuật thực tế quan sát được từ 6 khung hình + chỉ số `vidkit`.*

| # | Tiêu chí | Đánh giá sơ bộ của Trợ lý (chỉ dựa trên bằng chứng đo & 6 ảnh trích) | Hạn chế / Rủi ro quan sát được | Chấm cuối của Owner |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Art consistency** *(Đồng nhất nét vẽ/bảng màu)* | **Đạt rõ:** Toàn bộ 14 lớp (nền đường đất, nhà sàn, dừa, tiền cảnh rào tre, 4 dáng đi, Jeep, đèn dầu) ăn khớp chất *Ligne-Claire* + mực `#252820` và bảng màu đất/ô-liu | Đạt nhờ quy trình *Master Scene First* + Owner cấp 4 sheet bổ sung cùng mạch; nếu AI tự gen lẻ từng prompt khi quota hẹp vẫn rủi ro lệch nét | *[Chờ Owner xem .mp4]* |
| 2 | **Character identity** *(Giữ mặt, tỷ lệ, trang phục)* | **Đạt:** Nhân vật nữ áo bà ba, nón lá, giỏ mây giữ đúng nhân dạng qua 4 dáng `s01..s04` | Mới kiểm trên 1 nhân vật đi ngang profile; chưa thử quay góc mặt cận hoặc biểu cảm nói/hoảng hốt | *[Chờ Owner]* |
| 3 | **Motion quality** *(Không kéo ảnh tĩnh trượt trên màn hình)* | **Đạt mức *Limited Animation* (`4` dáng bước):** Cây dừa rung đa tần số, khói bếp + bụi lốp bay seed tất định, xe nẩy `±0.7px` + bánh quay góc thật | **Trần kỹ thuật của Remotion:** 4 sprite bước chân nhảy mỗi `~205 ms` (~5 lần đổi dáng/giây) ở góc toàn/trung trông hợp mắt, nhưng sẽ thấy giật nếu phóng cận mặt/chân hoặc đòi diễn xuất xương khớp mượt `24 fps` | *[Chờ Owner]* |
| 4 | **Foot contact** *(Chân tiếp đất, bánh không trượt)* | **Đạt tương đối:** Neo `foot_anchor` chạm mặt đường kèm bóng đổ riêng; bánh xe quay theo công thức quãng đường `hypot(dx, dy) / chu_vi` | Vết đi chuyển từ 4 khung rời rạc (`s01..s04`) nên độ bám bước chân dựa vào khớp nhịp chu kỳ (`0.82s`) — dùng cho dáng đi trung cảnh được, không thay thế rigging xương cho hành động phức tạp | *[Chờ Owner]* |
| 5 | **Lighting** *(Ánh sáng & bóng chiều tối `20–30s`)* | **Đạt mức 2D atmospheric:** Lớp `sky_dusk_16x9` mask chuyển sắc + `ColorGrade` + đèn dầu hiên nhà sàn `mixBlendMode: screen` tạo không khí chiều tối rõ rệt | **Giới hạn 2D:** Quầng đèn chỉ là radial wash CSS phẳng, không tự đổ bóng thật theo hình khối cột nhà/vách tre như đèn `PointLight2D` + normal/occluder trong Godot | *[Chờ Owner]* |
| 6 | **Cinematography** *(Camera parallax & chiều sâu)* | **Đạt:** 4 lớp độ sâu (`CameraRig` push/pan + parallax hàng rào tiền cảnh + rặng dừa + chòi trung cảnh) tách lớp rõ không gian | Không áp cho góc quay 3D đổi phối cảnh mạnh trên cùng một nền 2D | *[Chờ Owner]* |
| 7 | **Sound design** *(Âm thanh môi trường & SFX)* | **Đạt kỹ thuật (`-14.0 LUFS`, `-1.8 dBTP`, 0 clipping):** Nối vòng mượt `SFX-44`, `SFX-42`, `SFX-47`, `SFX-26`, `SFX-15` và `BGM-19` | **Trợ lý không nghe bằng tai được:** Cần Owner nghe trực tiếp `.mp4` xem tiếng bước chân/động cơ đã vừa tai với hình hay cần tinh chỉnh dB | *[Chờ Owner nghe .mp4]* |
| 8 | **Automation** *(AI lập trình toàn bộ, 0 keyframe tay)* | **Đạt 100%:** `VillageMotionSpike.tsx` tính toán hoàn toàn bằng code toán học/interpolator & seeded pseudo-random | Với chuyển động phức tạp dọc địa hình cong (như Jeep vòng đường đất), AI vẫn mất `1–2` vòng nhìn ảnh để chỉnh tọa độ chuẩn | *[Chờ Owner]* |
| 9 | **Reproducibility** *(Lệnh chạy lại ra kết quả giống hệt)* | **Đạt 100%:** Đã kiểm `vidkit video-check` & `video-build --quality final` từ `produce/VP-901_vi/` + `ContentAddressedMotionCache` | `spike-01-village-in-motion.mp4` (`11.38 MiB`) xuất lại ổn định đúng hash tài sản đầu vào | *[Chờ Owner]* |
| 10 | **Integration** *(Gắn sạch vào `vidkit` / `AMN-13/pack.json`)* | **Đạt 100%:** Chạy nguyên bản ở `24 fps`, `subtitles: false`, `voice_mean_db: -16.0`, vượt `AMN-13/pack.json` lint & `run_tests.py` (`984` tests PASS, bỏ regression) không sửa Python lõi | Tốn thêm `node_modules` cục bộ của Remotion (`tools/vidkit/remotion/`, đã nằm trong `.gitignore`) | *[Chờ Owner]* |
| 11 | **Production cost** *(Số lượt gen, công giờ vs `C3`)* | **Khả thi có điều kiện (mô hình Hybrid):** `~62 phút` lập trình/chuẩn hóa cho `30s` đẹp, nhưng **lệ thuộc nguồn gen 15 ảnh sheet chất lượng** & tốc độ render Remotion `~5.4×` | **Không khả thi nếu render 100% mọi giây của tập `8–12 phút` bằng Remotion + nhân vật đóng vai liên tục.** Chỉ kinh tế khi dùng Remotion cho **`3–6` hero motion beats/tập** (`~30–90s`), còn lại dùng lớp tranh tĩnh/`micro-push`/02/Polaroid sẵn có của `vidkit` | *[Chờ Owner]* |

---

## 3. Ba phương án quyết định cho Owner (cần chốt trước khi đóng `EPIC-027E`)

| Phương án | Nội dung | Ưu điểm | Nhược điểm & Chi phí | Khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| **`OPT-A`** **Chốt Hybrid `vidkit` + Remotion cho Pilot `AMN-13 VI`, bỏ qua Godot ở v1** | Khóa Decision Record (`D-nnn`): (1) `AMN-13 VI` dùng quy trình *Master Scene First* + cầu nối `VK-91` Remotion; (2) chỉ dựng Remotion cho **cảnh khí quyển / xe / toàn cảnh / nhân vật trung-xa (`30–90s/tập`)**, phần giải thích/tư liệu giữ `vidkit` (``micro-push`/02/19/24..29`); (3) chưa tích hợp Godot cho tới khi gặp nhu cầu nhân vật diễn cận bắt buộc xương 2D | Tận dụng 100% code vừa kiểm chứng; không thêm dependency mới hay học lại pipeline; tốc độ dựng cả tập `8–10 phút` giữ dưới ngưỡng ngân sách `C3` | Không có xương nhân vật `Skeleton2D` mượt hoặc đổ bóng `PointLight2D` thật trên từng vách tre | **Khuyến nghị chọn (`OPT-A`)** nếu xem `spike-01-village-in-motion.mp4` thấy chuyển động & không khí đã đủ sức thuyết phục khán giả lịch sử |
| **`OPT-B`** **Mở nhánh đối chứng `Godot` trên đúng cảnh `8–20s`** | Tải/cài **Godot 4 headless CLI**, dựng lại **đúng phân đoạn `SC-2` (`8–20s`)** với cùng `14` PNG + `Skeleton2D` cho nhân vật nữ + đèn `PointLight2D` rồi xuất PNG vào `vidkit` để so A/B trực tiếp | Có bằng chứng đối chứng thực nghiệm 1-1 cho chuyện *walk cycle* mượt và ánh sáng động | Tốn thêm `1` tool mới + thời gian dựng cảnh mẫu trên Godot (`~1–2 ngày`) trước khi qua Pilot thật của kênh | Chọn nếu sau khi xem `.mp4`, bạn thấy chuyển động 4 dáng đi ở `8–20s` hoặc ánh sáng `20–30s` **chưa đủ mượt** |
| **`OPT-C`** **Giữ tranh tĩnh có camera/FX nhẹ, chưa dùng Motion Comic nhiều lớp** | Dừng hướng tách 14 lớp nhân vật/xe cho tập dài; quay về tranh minh họa *Ligne-Claire* + camera pan/zoom (``micro-push`/02`) + VFX phủ mờ (``footage-clip`/25`) | Chi phí tạo asset thấp nhất (`1` ảnh/cảnh thay vì `10–15` lớp tách Alpha) | Bỏ mất chiều sâu điện ảnh đặc trưng của *Hồ Sơ Bằng Tranh* | Chỉ chọn nếu bạn thấy công tách/gen nhiều lớp vượt quá quỹ thời gian hàng tuần (`C3`) |

---

## 4. Phê duyệt của Owner (`2026-11-29`)

- **Kết quả chốt:** Owner đã duyệt nhánh đối chứng **`OPT-B`** trước để kiểm chứng `Godot 4.7.2` (`05_GODOT_COMPARISON_8_20S.md`), sau đó chốt quyết định cuối là **`OPT-A`** (*"Vậy làm OPT-A thui, OPT-C nó rủi ro quá"*) → ghi nhận chính thức tại [D-175](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md).
