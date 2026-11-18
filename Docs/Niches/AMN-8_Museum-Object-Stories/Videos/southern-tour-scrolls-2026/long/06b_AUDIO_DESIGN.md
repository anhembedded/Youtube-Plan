# 09 — Audio Design Sheet (lớp 2: âm thanh) — Cuộn tranh Nam tuần, video dài 16:9 (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-17) |
| Status | **Nháp để owner duyệt.** Dùng chung mã cảnh `SC-n` và mốc với [08_STORYBOARD.md](../08_STORYBOARD.md). Mốc là **ước tính** theo kịch bản khóa 1.4 (chưa có giọng): sau khi có giọng, đo lại và đổi mốc, không đổi cue. Thay thế bản thiết kế âm thanh cũ [Sound-Design.md](../Sound-Design.md) (lỗi thời) |
| Mức âm | Theo [D-135](../../../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md): nhạc nền mặc định 18 dB dưới giọng, cho phép 12 đến 26 ([D-138](../../../../../Decisions/D-138_all-channels-music-range-12-to-26.md)); mọi SFX cộng 6 dB vào mức ghi trong sổ (`sfx_gain_db`). Cột "mức sổ" dưới đây là mức **trước** khi cộng 6 dB |

## At a glance
| | |
| :--- | :--- |
| Là gì | Bảng cue âm thanh cho 32 cảnh: giọng đọc, nhạc nền, không gian, hiệu ứng, chuyển âm, khoảng lặng, mức và tài nguyên |
| Bốn lớp | **VO** giọng kể (trục dẫn chuyện); **BGM** nhạc nền; **Ambience** không gian (gió, suối, nền trầm); **SFX** hiệu ứng có chủ đích (lụa mở, bút, vó ngựa, chuông) |
| Nguyên tắc | Không cảnh nào cần đủ bốn lớp; nhiều cảnh chỉ có giọng và nhạc thấp; **khoảng lặng là cue** (mục D) |
| Chờ | Owner nghe và chọn take cho `SFX-34` đến `SFX-48` (chưa nghe chọn); nghe thử mức nhạc sau khi có giọng; giọng đọc |
| Tiếp theo | Giọng đọc → dựng nháp (nghe lại mọi mốc) |

## A. Voice-over (VO)
- **Là trục dẫn chuyện.** Mọi cue khác là phụ: nhạc luôn dưới giọng theo mức D-135; SFX không che từ nào.
- **Giọng:** bình tĩnh, chậm, mỗi dòng một hơi, dòng một hai chữ dừng lâu hơn. Chưa quyết giọng owner hay giọng AI của kênh ([D-048](../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md)); nếu AI, ghi `Narration: AI voice` trên thẻ cuối.
- **Tốc độ ước tính:** 2,6 chữ mỗi giây cộng khoảng lặng; tổng khoảng 8:48 (chưa đo).
- **Chỗ cần nghỉ thật (đọc theo dấu dòng trống và theo storyboard):** sau `SC-1` (2 s); sau `SC-4` (6 s hình thước); trong `SC-10` (khoảng 18 s gần như không lời); trước chữ "không" ở `SC-14`; sau `SC-19` (một nhịp); giữa `SC-31` và `SC-32` (3 s).
- **Cách đọc tên (thử trước khi thu):** `Khang Hy`, `Càn Long`, `Vương Huy`, `Từ Dương`, `Tế Nam`, `Thái Sơn`, `Đại Vận Hà`, `Hoàng Hà`, `Trường Giang`, `phong thiện`, `Metropolitan`, `Humanities`, `Maxwell Hearn`.
- **Thu theo đoạn cảm xúc:** năm chương của storyboard (1 kinh ngạc, 2 khám phá, 3 nghi ngờ, 4 tái diễn giải, 5 vỡ ra), mỗi chương một lượt thu, để giọng đổi sắc theo chương.

## B. Bảng cue (theo mốc ước tính)
Mỗi hàng: cảnh và mốc, lớp, cue, vào ra và mức, ghi chú. Mốc là cảnh cộng độ lệch ước tính.

| Cảnh · mốc | Lớp | Cue | Vào, ra, mức | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| `SC-1` · 0:00 | BGM | BGM-01 vào | từ −∞ lên 26 dB dưới giọng trong 1,5 s | Nền rất nhỏ; chỉ để không gian không chết |
| `SC-1` · 0:00 | Ambience | SFX-34 gió tường thành | mức sổ −30 dB (+6, D-135); lặp, vào 1 s | Gió trên tường thành; tắt dần ở `SC-4` |
| `SC-2` · 0:08 | SFX | SFX-35 vó ngựa trên cầu | mức sổ −26 dB (+6); khoảng 2 s, khớp lúc lia qua cầu | Rất khẽ; kiểm bản chọn (take 1, 2, 4) bằng tai |
| `SC-3` · 0:15 | SFX | SFX-48 hơi thở tiêu điểm | mức sổ −30 dB (+6); 2,0 s, đúng lúc nền dịu đi | Dùng đúng chức năng của nó: làm tối nền nổi chi tiết |
| `SC-4` · 0:27 | SFX | SFX-38 lụa mở dài | mức sổ −22 dB (+6); khoảng 5 s, trùm cú kéo lùi | Hình đi trước lời; khớp tốc độ lùi |
| `SC-4` · 0:36 | BGM | Chuyển BGM-01 → BGM-02 | hòa chéo 2 s: BGM-01 xuống, BGM-02 lên 22 dB dưới giọng | Nhạc đổi sau khi quy mô hiện ra |
| `SC-4` · 0:36 | Ambience | SFX-34 tắt dần | trong 2 s | Gió rời đi khi nhạc vào |
| `SC-5` · 0:40 | BGM | BGM-02 dâng nhẹ | từ 22 lên 20 dB dưới giọng, trong 6 s | Chuẩn bị cho cảnh bản đồ |
| `SC-6` · 0:49 | BGM | BGM-02 về 22 dB | từ 20 về 22 trong 3 s | Giữ 22 dB suốt `SC-6` đến `SC-9` |
| `SC-6` · 0:51 | SFX | SFX-46 nét bút vẽ đường | mức sổ −28 dB (+6); nối theo nhịp tuyến vẽ | Khớp chuyển động của tuyến, không khớp từng câu |
| `SC-8` · 1:36 | SFX | SFX-46 một nét ngắn | khi đoạn ba mươi dặm sáng lên | Chỉ một nét; im lặng sau đó |
| `SC-9` · 1:48 | BGM | BGM-02 giữ 22 dB |  | Bắt đầu cú lia |
| `SC-9` · 1:58 | SFX | SFX-35 vó ngựa (rất khẽ) | khi tới cầu đá; 2 s | Gieo cầu và vó ngựa cho `SC-26` |
| `SC-10` · 2:05 | BGM | BGM-02 dâng | từ 22 lên 18 dB dưới giọng trong 4 s | Chỗ nhạc to nhất của chương 2: cú lia dài ít lời |
| `SC-10` · 2:07 | Ambience | SFX-44 suối và làng xa | mức sổ −30 dB (+6); lặp, vào 2 s | Làng và cầu nối qua sông |
| `SC-10` · 2:13 | SFX | SFX-47 bước chân trên đường đất | mức sổ −30 dB (+6); 2 đến 3 s, một đến hai lần | Rất khẽ; bỏ nếu nghe rối |
| `SC-11` · 2:39 | BGM | BGM-02 hạ | từ 18 xuống 24 dB dưới giọng trong 2 s | Khi đỉnh núi hiện |
| `SC-11` · 2:39 | Ambience | SFX-44 tắt, SFX-42 gió núi vào | hòa chéo 2 s; SFX-42 mức sổ −30 dB (+6) | Chuyển từ làng sang núi |
| `SC-13` · 3:11 | SFX | SFX-43 một tiếng chuông xa | mức sổ −26 dB (+6); một lần | Khi hình tới chùa; ngân tự tắt |
| `SC-14` · 3:21 | Ambience | SFX-42 tắt dần | trong 2 s | Chuẩn bị khoảng lặng |
| `SC-14` · 3:23 | BGM | BGM-02 hạ gần ngừng | xuống 26 dB dưới giọng, giữ 2 đến 3 s quanh chữ "không" | Khoảng lặng chủ ý; giả thuyết cần thử, rút ngắn nếu biểu đồ giữ chân lõm |
| `SC-15` · 3:37 | BGM | BGM-02 trở lại | lên 22 dB dưới giọng trong 3 s | Sau khoảng lặng |
| `SC-15` · 3:37 | SFX | SFX-40 bút trên lụa | mức sổ −28 dB (+6); khẽ | Nhìn nét vẽ |
| `SC-16` · 3:43 | SFX | SFX-46 nét bút vẽ đường | mức sổ −28 dB (+6) | Tuyến chạy một mình |
| `SC-18` · 4:20 | SFX | SFX-39 mài mực | mức sổ −28 dB (+6); khi bước một hiện | Bản nháp |
| `SC-18` · 4:28 | SFX | SFX-40 bút trên lụa | mức sổ −28 dB (+6); khi bước ba hiện | Lụa và màu |
| `SC-19` · 4:37 | BGM | BGM-02 hạ | xuống 24 dB dưới giọng, giữ nửa câu | Sau "màu sắc đến sau sự đồng ý" im một nhịp |
| `SC-20` · 4:44 | BGM | BGM-02 về 22 dB | từ 24 về 22 trong 2 s | Sau nhịp hạ ở `SC-19` |
| `SC-21` · 4:58 | BGM | BGM-02 hạ thấp | xuống 26 dB dưới giọng trong 3 s | Chuẩn bị bóng tối |
| `SC-22` · 5:11 | SFX | SFX-41 cửa kho khép | mức sổ −24 dB (+6); một lần | Khi bóng tối vào |
| `SC-22` · 5:12 | Ambience | SFX-45 nền trầm rất khẽ | mức sổ −26 dB (+6); vào 2 s, giữ qua `SC-23` | Không để thành mảng âm nặng |
| `SC-23` · 5:39 | Ambience | SFX-45 tắt dần | trong 3 s | Trước khi sang chương 4 |
| `SC-24` · 5:42 | BGM | Chuyển BGM-02 → BGM-03 | hòa chéo 1,5 s; BGM-03 ở 20 dB dưới giọng | BGM-03 là bản khác của cặp piano và cello: nghe như cùng một họ nhạc, đổi sắc |
| `SC-24` · 5:48 | SFX | SFX-38 lụa mở (nhẹ) | mức sổ −22 dB (+6), hạ thêm 6 dB; khi ba dải hiện | Nhẹ hơn lần ở `SC-4` |
| `SC-25` · 6:03 | SFX | SFX-37 vải lọng lay | mức sổ −28 dB (+6); một lần, rất khẽ | Chiếc lọng bên mép nước |
| `SC-26` · 6:37 | SFX | SFX-35 vó ngựa (khẽ) | mức sổ −26 dB (+6); khi đoàn kỵ mã vào cổng | Gợi lại `SC-2` |
| `SC-27` · 6:51 | BGM | BGM-03 dâng | từ 20 lên 18 dB dưới giọng trong 6 s | Chiếc lọng thành luận điểm |
| `SC-27` · 6:58 | SFX | SFX-37 vải lọng lay (lần 1) | mức sổ −28 dB (+6); lúc lọng trên tường thành sáng ("Trên tường thành") | Ba lần khớp ba dòng lời, không khớp trước |
| `SC-27` · 7:00 | SFX | SFX-37 vải lọng lay (lần 2) | như trên; lúc lọng bên mép nước sáng | Hạ thêm 3 dB so với lần 1 |
| `SC-27` · 7:02 | SFX | SFX-37 vải lọng lay (lần 3) | như trên; lúc lọng giữa đoàn người sáng | Lần cuối; bỏ `SFX-45` ở cảnh này để khỏi dày |
| `SC-28` · 7:16 | BGM | BGM-03 giữ 20 dB |  | Hai câu nêu nguồn |
| `SC-30` · 8:10 | BGM | BGM-03 dâng tới đỉnh | lên 18 dB dưới giọng trong 4 s | Cuộn lùi ra |
| `SC-31` · 8:24 | BGM | BGM-03 hạ nhẹ | xuống 24 dB dưới giọng trong 2 s | Nhường cho câu hỏi |
| `SC-31` · 8:34 | Silence | Khoảng lặng 3 giây | không SFX, nhạc xuống 26 dB | Giữa câu hỏi cuối và câu "mép lụa"; giả thuyết cần thử |
| `SC-32` · 8:39 | BGM | BGM-03 tắt, BGM-12 nhạc kết vào | hòa chéo 2 s; BGM-12 vào ở 24 dB dưới giọng (dưới câu cuối) | Nhạc kết bắt buộc (D-117); không to hơn giọng ở câu cuối |
| `SC-32` · 8:43 | BGM | BGM-12 lên 18 dB | trong 1 s, khi giọng đã ngừng và thẻ hiện | Chỉ khi không còn lời |
| `SC-32` · 8:43 | SFX | SFX-05 hợp âm thẻ | mức sổ −16 dB (+6); khi thẻ hiện | Một lần; nếu va với `BGM-12` (hợp âm giải, nhạc không giải) thì bỏ `SFX-05`, giữ `SFX-07` |
| `SC-32` · 8:44 | SFX | SFX-07 âm vang kết | mức sổ −16 dB (+6); 4 s dưới thẻ | Kết lơ lửng, không giải về âm chủ; là âm kết bắt buộc của AMN-8 |
| `SC-32` · 8:46 | BGM | BGM-12 mờ dần | 1,5 s, kết thúc đúng cuối cảnh | Không để nhạc cắt đột ngột |

## C. Nhạc nền, không gian và chuyển đoạn
| Đoạn | Nhạc | Mức dưới giọng | Cách chuyển |
| :--- | :--- | :--- | :--- |
| `SC-1` đến `SC-4` | `BGM-01` (cung điện bảo tàng, không trống) | 26 dB | Hòa chéo 2 s sang `BGM-02` ở `SC-4` |
| `SC-4` đến `SC-23` | `BGM-02` (piano, cello, dây chậm) | 22 dB; 18 dB ở `SC-10`; 24 đến 26 dB ở các khoảng lặng | Hạ xuống chứ không tắt; hòa chéo 1,5 s sang `BGM-03` ở `SC-24` |
| `SC-24` đến `SC-31` | `BGM-03` (cùng họ với `BGM-02`, take khác) | 20 dB; 18 dB ở `SC-27` và `SC-30`; 24 đến 26 dB ở `SC-31` | Hòa chéo 2 s sang `BGM-12` ở `SC-32` |
| `SC-32` | `BGM-12` (nhạc kết thúc, treo không giải) | 18 dB trong thẻ hồ sơ | Kết cùng `SFX-05` và `SFX-07`; kết lơ lửng |

Nhạc không bao giờ **tắt hẳn** quá vài giây (trừ hai khoảng lặng ở mục D); luôn **hạ** trước chữ cần nghe. Mức 18 dB là sàn của gói AMN-8; không đặt dưới 18 dB (nhạc to hơn) nếu chưa có quyết định mới.

## D. Khoảng lặng và hạ âm có chủ đích (giả thuyết, cần thử trên bản dựng nháp)
| Chỗ | Độ dài | Để làm gì | Cách thử |
| :--- | :--- | :--- | :--- |
| Sau câu hỏi đầu (`SC-1`) | 2 s | Để mắt tìm chiếc lọng | Xem người xem có tìm ra lọng trước khi lời tiếp |
| Cú lia dọc cuộn (`SC-10`) | khoảng 18 s ít lời | Sống trải nghiệm mở cuộn | Biểu đồ giữ chân quanh 2:05 đến 2:39 |
| Quanh chữ "không" (`SC-14`) | 2 đến 3 s | Để câu hỏi Thái Sơn đọng | Biểu đồ giữ chân quanh 3:21 |
| Bóng tối và kho (`SC-22`, `SC-23`) | 3 đến 4 s tối; nhạc hạ thấp, không tắt | Nghịch lý "làm công phu mà không ai thấy" | **Chỗ rủi ro retention nhất theo owner**; nếu lõm, bỏ bóng tối |
| Câu hỏi cuối (`SC-31`, `SC-32`) | 3 s | Để câu hỏi vang | Xem người xem còn nhìn khung tối sau khi giọng ngừng |

## E. Chuyển âm và tự động hạ âm
- **Hạ âm theo giọng:** nhạc đã nằm dưới giọng theo mức D-135, không cần hạ thêm mỗi câu; chỉ hạ thêm ở các mốc ở mục B (ví dụ `SC-14`, `SC-21`, `SC-31`).
- **Chuyển cảnh:** âm bắt đầu **trước** hình ở ba chỗ: `SFX-38` ở `SC-4` (lụa mở đi cùng cú kéo lùi), `SFX-35` ở `SC-26` (vó ngựa khi nhát cắt về `VA-03`), `SFX-05` ở `SC-32` (hợp âm khi thẻ hiện). Các chỗ khác âm và hình chuyển cùng lúc.
- **Không dùng** tiếng trống, âm thanh hoàng cung rỗng hay âm quá kịch tính (storyboard: giọng gần gũi, tò mò).
- **Âm lượng tổng:** −14 LUFS, đỉnh −2,0 dBTP (gói AMN-8); đo lại sau khi dựng.

## F. Tài nguyên và giấy phép
Tất cả là tệp **do owner tạo** (ElevenLabs cho `SFX`, nhạc do owner tạo cho `BGM`) và nằm trong thư viện chung [SFX](../../../../../Resources/Audio/SFX/README.md) và [BGM](../../../../../Resources/Audio/BGM/README.md). Quyền sử dụng theo gói của công cụ tạo; **tôi không kiểm lại điều khoản của công cụ trong tài liệu này**: owner xác nhận khi chọn take.

| ID | Tệp (take có) | Dùng ở | Trạng thái |
| :--- | :--- | :--- | :--- |
| `BGM-01` | `BGM-01_minimal-museum-drone.mp3` (bản lặp 75 s) | `SC-1` đến `SC-4` | Sẵn sàng |
| `BGM-02`, `BGM-03` | `BGM-02_piano-cello-history-take1`, `BGM-03_...take2` (bản lặp 75 s) | `SC-4` đến `SC-31` | Sẵn sàng; chưa nghe chọn trong video này |
| `BGM-12` | `BGM-12_unresolved-afterimage.mp3` (30 s) | `SC-32` | Sẵn sàng; chưa nghe chọn (`BGM-13` là bản thay) |
| `SFX-34`, `SFX-35`, `SFX-37`, `SFX-38` | `SFX-34_wall-wind` (+ take 2), `SFX-35_hooves-bridge` (+ take 2, 4), `SFX-37_silk-flutter` (+ take 2, 3), `SFX-38_scroll-unroll` (+ take 4) | `SC-1` đến `SC-4`, `SC-9`, `SC-24` đến `SC-27` | Chưa nghe chọn |
| `SFX-39` đến `SFX-48` | `ink-grind`, `brush-silk`, `storeroom-door`, `mountain-wind`, `bell-far`, `stream-village`, `drone-low`, `route-draw`, `footsteps-path`, `focus-breath` (mỗi cái 2 đến 3 take) | `SC-3`, `SC-6` đến `SC-23`, `SC-27` | Chưa nghe chọn |
| `SFX-05`, `SFX-07` | `SFX-05_card-close.mp3`, `SFX-07_wistful-linger.mp3` | `SC-32` | Sẵn sàng (tiêu chí chung cuối mọi video AMN-8) |

## G. Rủi ro và việc chờ
1. **Chưa nghe chọn take:** mười lăm `SFX` mới và các `BGM` cho video này chưa được nghe; mọi mức ở trên là mức sổ, phải chỉnh bằng tai trên điện thoại.
2. **Mốc chưa đo:** đổi mốc khi có giọng; đừng đổi cue.
3. **Quá nhiều SFX:** bảng có gần năm mươi cue; nghe thử và bỏ bớt những cue làm rối (đề xuất: bỏ `SFX-47`, `SFX-44` trước).
4. **Khoảng lặng:** ba chỗ (`SC-14`, `SC-22`/`SC-23`, `SC-31`/`SC-32`) là giả thuyết; kiểm trên biểu đồ giữ chân.
5. **Hai bản nhạc cùng họ:** `BGM-02` và `BGM-03` đổi ở `SC-24` để đánh dấu chương Càn Long; nếu nghe như hai bài khác nhau thì dùng một bản cho cả hai chương.
6. **Chồng nhạc ở `SC-32`:** `BGM-12`, `SFX-05` (hợp âm giải) và `SFX-07` (nốt không giải) chạy cùng lúc trong khoảng 5 giây; nghe thử, và bỏ `SFX-05` nếu va.
7. **Cần giọng trước khi đóng:** nhạc và SFX chốt sau khi có giọng và rough cut.

## H. Việc tiếp theo
Owner duyệt hai tài liệu (08, 09) → giọng đọc → dựng nháp và nghe lại mọi mốc.
