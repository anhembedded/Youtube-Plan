# EPIC-039 — `vidkit` dựng lại chỉ cảnh đã đổi, có cú pháp cảnh dễ cho AI viết, và lớp nền tốt hơn ở chỗ đang chậm

- **Status:** 🟡 In progress
- **Origin:** Owner, chat 2026-12-03 ([SRC-547](../../../Docs/README.md#7-source-register)): *"C. va cac de xuat "Các lớp nền vidkit đang dùng (đọc từ mã) và hướng thay" tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*. Nghĩa là: làm cả dựng lại theo cảnh lẫn sửa cú pháp cảnh (lựa chọn C), mở việc nâng lớp nền, được thiết kế lại khi thêm tính năng, không viết đề xuất PRO riêng.
- **North star:** [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) (năm nguyên tắc AI-first, module `intent`) và [D-200](../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) (số đo chi phí); bản thiết kế của epic là D-205, do EPIC-039A viết.
- **Phases:** Charter: bỏ, owner duyệt phạm vi trong chat (SRC-547) và nói không cần đề xuất · Discover: bỏ, dữ kiện là mã hiện có (soát 2026-12-03 ở §2) · De-risk: sẽ viết ở EPIC-039C (`Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md`), đo lớp nền thay thế trước khi thêm gói
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-205](../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md) (Proposed; EPIC-039A viết xong, owner đã trả lời Q-051 đến Q-054, chờ EPIC-039B qua rà lại).
- **Dependencies:** [EPIC-036](../EPIC-036_vidkit-compositing-and-motion/README.md) (đã đóng 2026-12-02, D-201).

---

## 1. Decisions already made
1. **Làm cả hai:** dựng lại chỉ cảnh đã đổi, và sửa cú pháp cảnh cho AI (owner chọn C, SRC-547).
2. **Giữ JSON và giản đồ;** sửa bộ từ khóa, không đổi cú pháp: hiệu ứng có tên, một hệ đơn vị, mặc định ở gói, mốc theo lời đọc, `shots` mặc định, trường `note`.
3. **Không bỏ vidkit sang framework khác.** Giữ ffmpeg, Remotion (PRO-009), `multiprocessing`, OpenCV Lucas-Kanade; thử thay ở chỗ chậm: Skia hoặc numpy/OpenCV cho vẽ và lọc, mô hình tách nền khác trong rembg, đọc âm thanh bằng numpy.
4. **Thêm gói vào đường dựng chính cần owner duyệt** sau khi có số đo của EPIC-039C; tới lúc đó Pillow là mặc định.
5. **Được thiết kế lại** khi thêm tính năng (owner), với ba điều kiện: dựng từng phần ra cùng khung như dựng toàn bộ (so băm khung đã giải mã, trước bước mã hóa cuối); chuyển video cũ không đổi hình (so khung, sai lệch chỉ được siết); lớp nền mới (H) là cài đặt chọn thêm, Pillow vẫn mặc định, ảnh vàng của Pillow không đổi, ảnh vàng hay sai lệch riêng cho lớp nền mới cần owner duyệt.
6. **Thứ tự:** D trước (không đổi tệp cảnh nào), rồi E, F, G; dấu vân tay của D tính trên dạng cảnh đã chuẩn hóa nên E và F nối vào D; H sau C, sau D (mã nhận dạng lớp nền nằm trong dấu vân tay) và sau câu trả lời của owner.

## 1a. Vấn đề đã thấy (soát mã 2026-12-03)

**Cú pháp tệp cảnh** (ví dụ lấy từ `scenes/SC-4.json` của VP-025_vi; số đếm trên mọi tệp cảnh dưới `Docs/Niches/`). Task E, F, G sửa các vấn đề này; task A thiết kế cách sửa.

| # | Vấn đề | Ví dụ | Hệ quả khi AI viết cảnh | Task |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Hiệu ứng gọi bằng số | `"fx": "info-card"`, `"source-tag"` | Phải tra bảng mới biết là chú thích hay dòng nguồn; dễ chọn nhầm | E |
| 2 | Hai hệ đơn vị trong một tệp | `"x": 960, "w": 1920` (pixel) bên cạnh `"y": 0.76` (tỉ lệ) | Đổi sang khổ dọc 9:16 là hỏng; dễ trộn lẫn hai hệ | E |
| 3 | Thời gian ghi cứng bằng giây | `"span": [6.8, "end"]`, `[-0.3, 14.3]` | Đổi giọng đọc là mọi mốc lệch; không gắn được với câu thoại hay beat | F |
| 4 | Lặp lại mặc định ở từng lớp | `"size": 24, "edge": 0.0, "panel": false` | Tệp dài; sửa phong cách kênh phải sửa hàng trăm chỗ | E |
| 5 | Có tầng ý định `shots` nhưng không video thật nào dùng | 1734 chỗ ghi `"fx": "FX-nn"`, 0 tệp video dùng `shots` | Trái quy tắc AI-first của vidkit (viết ý định trước, tọa độ sau cùng) | G |

**Dựng lại chỉ cảnh đã đổi** (task D; task A thiết kế, task F nối với mốc theo lời đọc). Cột phải của các dòng "Cách làm" là đề xuất, A xác nhận trong D-205.

| Phần | Nội dung |
| :--- | :--- |
| Đã có | `build-manifest.json` băm đầu vào, nhưng chỉ để biết **cả dự án** có đổi; Remotion có bộ đệm theo nội dung (`ContentAddressedMotionCache`); clip footage có proxy; `video-frame --scene` và `video-storyboard --only SC-n` xem được từng cảnh, nhưng chỉ là ảnh xem trước |
| Chưa có | Đệm từng cảnh khi dựng thật: sửa một chữ ở SC-4 thì SC-1 đến SC-5 đều vẽ lại |
| Cách làm đề xuất | Mỗi cảnh có một dấu vân tay: nội dung JSON của cảnh (sau khi gộp `include` và mặc định của gói), băm các ảnh, clip, phông nó dùng, phiên bản vidkit, khổ hình và mức chất lượng. Cảnh trùng dấu vân tay lấy lại đoạn đã dựng trong `build/cache/scenes/`; cảnh đổi thì dựng lại; rồi ghép các đoạn, trộn âm thanh, mã hóa lần cuối |
| Dấu vân tay phải gồm (thêm khi rà 2026-12-03) | thời điểm bắt đầu và độ dài tuyệt đối của cảnh (đổi khi cảnh trước đổi độ dài hay `"end"` theo giọng); đoạn âm thanh mà lớp đọc (`react`, tiếng động, nhạc); gói ngách, theme và mặc định sau khi gộp `include`; phiên bản gói và tham số Remotion, khóa của bộ đệm motion, bản proxy footage, đường bám, hạt giống ngẫu nhiên; mã nhận dạng lớp nền (Pillow hay lớp mới của H); phần của cảnh bên cạnh mà chuyển cảnh dùng |
| Bốn chỗ phải xử lý | (1) chuyển cảnh nằm vắt qua ranh giới hai cảnh; (2) phụ đề đốt vào hình ở bước cuối, không theo từng cảnh; (3) đoạn đệm lưu dạng không mất dữ liệu (khung thô hay mã hóa không suy hao), không lưu mp4 rồi ghép lại vì mất chất lượng mỗi lần; (4) đệm nằm trong `build/` (đã bỏ khỏi Git), có trần dung lượng và lệnh dọn |
| Cách kiểm | Băm từng khung đã giải mã, trước bước mã hóa cuối, của dựng từng phần bằng dựng toàn bộ; bản trộn âm thanh so cùng cách |
| Được gì | Sửa 1 trong 5 cảnh thì bỏ được khoảng 80% thời gian vẽ (ước tính, chưa đo; task A đo mốc trên VP-025_vi) |

**Lớp nền vidkit đang dùng và hướng thay** (đọc từ mã; phần "được gì" là nhận định chưa đo, task C đo). Gói mới vào đường dựng chính chỉ sau khi owner chọn (task H).

| Lớp | Đang dùng | Có thể thay bằng | Được gì (giả thuyết, C đo) | Hướng |
| :--- | :--- | :--- | :--- | :--- |
| Vẽ khung: chữ, hình, ghép lớp, blur, glow, màu | Pillow + raqm (CPU, một luồng) | Skia (skia-python), viết thành một cài đặt mới của cổng `Canvas` | Chữ, nét vector, gradient mịn hơn; blur, glow nhanh hơn; có chế độ hòa trộn | Thử trước (C) |
| Bộ lọc nặng (blur, LUT, glow) | Pillow (nhóm kèm adjust 53 ms, glow 73 ms, adjust blur 119 ms, LUT khoảng 35 ms; D-200 §2, D-199 mục chi phí LUT) | numpy hoặc OpenCV (đã có trong extra `motion`) | Nhanh hơn ở đúng chỗ chậm | Thử (C) |
| Đồ họa động phức tạp | Remotion, nối qua chuỗi PNG RGBA (PRO-009) | Motion Canvas, Lottie | Ít | Giữ |
| Mã hóa, đọc video, trộn tiếng, phụ đề | ffmpeg qua subprocess | PyAV | Bỏ được bước pipe, nhanh hơn chút | Giữ |
| Bám chuyển động | OpenCV Lucas-Kanade (1,18 px, 3,7 ms/khung) | CoTracker, SAM 2 | Bám tốt hơn khi bị che | Giữ; nặng, cần GPU |
| Tách nền ảnh hiện vật | rembg + pymatting | Mô hình khác trong rembg (ví dụ BiRefNet) | Viền tóc, mép vật đẹp hơn | Thử (C) |
| Đọc độ to âm thanh (`react`) | Thư viện chuẩn `wave` (chỉ WAV 16 bit) | numpy hoặc soundfile | Đọc được mp3, nhanh hơn | Thử (C) |
| Dựng song song | `multiprocessing` | — | — | Giữ |

## 2. Goals — measurable
| Metric | Today (soát mã 2026-12-03) | When the epic is done |
| :--- | :-: | :-: |
| Sửa 1 cảnh thì vẽ lại | Cả video | Chỉ cảnh đổi; khung giống dựng toàn bộ |
| Thời gian dựng lại khi sửa 1 trong 5 cảnh | Chưa đo (A đo mốc trên VP-025_vi) | Ví dụ dưới 30% dựng toàn bộ (A đặt) |
| Khóa hiệu ứng `FX-nn` trong cảnh gọi được bằng tên | 0 trên 25 (6 khóa khác như `group`, `adjust` đã có tên) | 25 trên 25 |
| Hệ đơn vị vị trí trong một tệp cảnh | 2 (pixel và tỉ lệ) | 1 |
| Mốc thời gian gắn vào lời đọc | Không | Có |
| Video thật viết bằng `shots` | 0 tệp (1734 chỗ `"fx": "FX-nn"`) | Mọi video đang làm, hình không đổi |
| Nhóm kèm adjust / glow / adjust blur (ms/khung, 1080p) | 53 / 73 / 119 (D-200) | C đo; đích theo lựa chọn của owner |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-039A](completed/EPIC-039A_design-cache-syntax-infra.md) | Bản thiết kế D-205 cho cả ba phần (`Design` · Reasoning: `High`) | None | 🔴 | ✅ Done (2026-12-03) |
| [EPIC-039D](completed/EPIC-039D_scene-cache.md) | Dựng lại chỉ cảnh đã đổi (`Execution` · Reasoning: `High`) | A, B | 🔴 | ✅ Done (2026-12-03) |
| [EPIC-039G](incomplete/EPIC-039G_shots-default-and-migration.md) | `shots` mặc định (lệnh chuyển cảnh cũ đã bỏ, D-209) (`Execution` · Reasoning: `High`) | E, F | 🔴 | 🟡 In progress (bỏ chuyển cảnh cũ theo D-209; còn TUTORIAL bằng `shots`) |
| [EPIC-039B](completed/EPIC-039B_review-design.md) | Rà độc lập D-205 (`Review` · Reasoning: `Medium`) | A | 🟡 | ✅ Done (2026-12-03) |
| [EPIC-039C](completed/EPIC-039C_spike-infrastructure.md) | Đo lớp nền thay thế (`Research` · Reasoning: `High`) | None | 🟡 | ✅ Done (2026-12-03) |
| [EPIC-039E](incomplete/EPIC-039E_names-units-defaults.md) | Hiệu ứng có tên, một hệ đơn vị, `note`, mặc định ở gói (`Execution` · Reasoning: `Medium`) | A, B, D | 🟡 | 🟡 In progress (AC1, AC3, AC4 xong; AC2 chờ quyết đơn vị) |
| [EPIC-039F](incomplete/EPIC-039F_narration-time-anchors.md) | Mốc thời gian gắn vào lời đọc (`Execution` · Reasoning: `High`) | A, B, D | 🟡 | 🟡 In progress (AC1, AC4 xong; AC2, AC3 một phần) |
| [EPIC-039H](completed/EPIC-039H_adopt-infrastructure.md) | Đưa lớp nền đã chọn vào vidkit (`Execution` · Reasoning: `High`) | C, D, owner | 🟡 | ✅ Done (2026-12-03; −13% cả lần dựng, D-210) |
| [EPIC-039I](completed/EPIC-039I_review-and-remeasure.md) | Rà độc lập D đến H, đo lại mục tiêu (`Review` · Reasoning: `Medium`) | D đến G, và H nếu owner chọn | 🟡 | ✅ Done (2026-12-03; 2 lỗi chặn sửa, hai đích đo chưa đạt, xem Notes) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | D-205 Accepted, rà không còn lỗi chặn; DoR của D đến G điền đủ | D-205, nhật ký rà của B |
| Đo lớp nền | Bảng ms/khung và ảnh so; owner trả lời câu hỏi gói | `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md`, Q-nnn đóng |
| Cài đặt | D đến H xong, guard xanh, video đang làm chuyển xong và so khung giống | Notes của từng task |
| Đóng | Rà độc lập, đo lại §2, owner duyệt đóng | Notes của I |

## 5. Out of scope
- Đổi vidkit sang framework khác (Remotion, Motion Canvas, MoviePy).
- Vẽ bằng GPU (moderngl, shader) và bám chuyển động bằng mô hình nặng (CoTracker, SAM 2).
- Chuyển video đã đăng; chỉ làm khi owner bảo.

## Notes (newest first)
- **2026-12-03** — Lập epic theo SRC-547; 9 task, A và C sẵn sàng chạy.
