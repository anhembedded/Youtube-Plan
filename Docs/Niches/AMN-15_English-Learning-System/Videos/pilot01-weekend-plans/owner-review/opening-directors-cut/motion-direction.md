# Opening · Cinematic Atmosphere & Motion Comic

Giữ nguyên mốc cắt, thoại, các cue SFX và tổng thời lượng timeline của bản A. B dùng cùng tranh Owner đã giao. Hai nhịp đầu của thử đồ và nước hoa dùng crop có bảo toàn tỷ lệ từ triptych gốc. Bản A/B dùng chung bản phối của A để so được hình và điểm đồng bộ với âm.

## Audit Vidkit

| Nhóm | Khả năng và quyết định |
| --- | --- |
| Environmental FX | **Có sẵn.** `ParticlesFactory.make` dựng `ParticleField` với preset, seed, count và region. Dùng bụi vùng xa ở phố và hạt thấp vùng vòi xịt. Particle là lớp độc lập theo thời gian, dừng ở khoảng lặng. |
| Cinematic Lighting FX | **Có sẵn, cần cấu hình.** `EffectFactory.make` xếp hiệu ứng lên lớp dưới. `LightSweep.apply` tạo dải sáng quét theo thời gian; glow và vignette hoạt động trên ảnh nền theo strength. `effect` không có nguồn sáng vị trí độc lập. Dùng cường độ thấp và ánh sáng vốn có trong tranh. |
| Comic FX | **Có sẵn.** `ComicPanelFactory` hỗ trợ polygon, inset, split. `comic-fx` có radial, gloom và directional lines; `comic-manpu` và `comic-sfx` hỗ trợ dấu và chữ. Dùng crop bố cục trực tiếp cho một → hai → ba ô để chọn đúng nét mặt. Thêm radial có fade ở nhịp tìm được áo và hero. |
| Camera & Depth FX | **Có sẵn, cần cấu hình.** Mốc `frame` / `move` của track video hỗ trợ push-in. Parallax thật và che lớp cần các lớp ảnh tách; với opening này push-in đã đủ và giữ nguyên master. Focus shift, mưa và hơi nước môi trường là **không cần** trong năm test. |
| Hạt nước hoa riêng | **Gap được tái hiện.** `preset_from` và `ParticlesFactory` có đường nhận cấu hình; nhưng ngách AMN-15 từ chối khóa `particle_presets` trước khi compile timeline, với thông báo “the pack has a key nobody reads”. Dấu vết mã ở `json_niche_pack_loader.py` phần kiểm khóa và `intent_wiring.resolve_particle_presets`. Hạt dust giới hạn vùng trên hai shot dùng để thử nhịp. Renderer hạt hiện làm field theo vùng, không có emitter bám vòi. Nếu mở spec, kiểm tối thiểu một timeline load được preset riêng, `video-frame --info` báo preset và vẫn render được preset mặc định. Chỉ mở spec cho hỗ trợ config hoặc emitter nếu Owner thấy lớp hiện tại chưa kể được gag. |

[USAGE](../../../../../../../tools/vidkit/docs/USAGE.md) · [FX keys](../../../../../../../tools/vidkit/docs/fx/KEYS.md) · [FX catalogue](../../../../../../../tools/vidkit/docs/fx/README.md)

## Chỉ đạo theo shot

| Shot và thời gian | Ý đồ và bố cục | Chuyển động, vùng và cường độ | Cue đồng bộ |
| --- | --- | --- | --- |
| CITY 0–3.00 | Mời khán giả vào chiều thứ Sáu | Push-in 1.055 toàn cảnh. 22 hạt bụi 0.10–2.85 s, làn sáng strength 0.34 với sweep nội bộ 0.09 ở 0.15–2.80 s. Không đặt accent comic để giữ sự yên bình trước montage. | Ambience phố từ đầu. |
| BATH 3.00–4.50 | Đưa sự háo hức vào căn phòng | Giữ nguyên góc cửa và ánh sáng. Chuyển vào 0.16 s, để khăn và nét mặt dẫn nhìn. | Cửa và bước chân ở 3.00 s. |
| FIT1 4.50–6.15 | Thấy rõ Gemma đang phân vân | Crop cận mặt và móc áo phủ khung, giữ ổn định để đọc ánh mắt. | Móc áo vào sát đầu khung. |
| FIT2 6.15–7.80 | Thấy cô quăng bỏ áo | Ô đầu thu trái, ô thứ hai lớn hơn và chiếm phải. Đổi bố cục trong 0.12 s. Nét hành động gốc đã đủ dẫn mắt về tay. | Vải vào 6.19 s. |
| FIT3 7.80–10.47 | Trả nhịp tìm được đồ ưng ý | Mở trang ba ô với radial ở ô phải, opacity 0.28 trong 0.57 s. Giữ khuôn mặt và áo đọc rõ sau fade. | Câu “Oh, that’s so me” vào 7.99 s. |
| GLASSES, STAR, LIP, STRAP 10.47–16.27 | Đọc cử chỉ và cá tính qua cận cảnh | Giữ khung tĩnh. Chỉ STAR có 6 nét nhấn, opacity 0.24 trong 0.4 s. Dây túi dùng đúng một trạng thái hiện có, nên đọc là cử chỉ nhấc dây. | Click, tap, son chạm và tiếng dây theo từng cut. |
| SPRAY, SURPRISE 16.27–17.97 | Xịt thử rồi lỡ tay | Lần đầu cận đầy khung. Lần hai ô phản ứng lớn bên phải và ô trước bên trái. Hai lớp vùng vòi 9 và 17 hạt, 0.47 và 0.69 s. Dùng lượng hạt và thời gian để phân biệt hai lần xịt. Không dồn hạt lên mặt. | Hai take xịt độc lập theo panel. |
| HOLD, LAUGH 17.97–22.97 | Giữ một nhịp nhận ra rồi để Gemma tự cười | HOLD giữ hình 1.3 s và tắt hạt. LAUGH mở ô cười, giữ đủ hết câu. Không thêm camera để người xem đọc biểu cảm. | Nhạc ngắt 17.97–19.27 s. Gemma vào 19.39 s. |
| HERO 22.97–26.47 | Một khoảnh khắc tự cổ vũ | Push-in 1.055. Radial opacity 0.24 quanh vùng gương 1.08 s và glow blend 0.27 trong 1.65 s. Rút hiệu ứng để giữ chất mực và hình phản chiếu. | Chime vào 23.09 s. |
| V01 26.47–29.32 | Tập trung vào đồng hồ và đà ra cửa | Giữ bố cục bản A, đồng hồ hiện theo cue hiện có. Ánh sáng ổn định trước cú ping. | Bước chân, nhạc và câu “Ready to go”. |
| V02 29.32–31.96 | Điện thoại chen ngang | Giữ chữ PING ở 29.32–29.77 s, không thêm hạt. Hình gốc còn nụ cười rộng, nên mức gián đoạn ở B đến từ điểm cắt và tiếng động. | Ping 29.318 s, nhạc dừng, câu Gemma bắt đầu 29.818 s. |
| V03 31.96–36.73 | Bước sang căn phòng căng thẳng của Cap | Push-in 1.045, vignette blend 0.46 với amount 0.32. Nét gloom opacity 0.18 trong 0.51 s quanh laptop trước lời Cap, giữ mặt và dòng thoại rõ. | Bàn phím vào 31.756 s, dẫn qua điểm cắt. |
| V04 36.73–39.88 | Đọc đồng thời người xin dời và người nhận | Giữ split hai không gian. Nền và gáy khung đứng yên để xem được phản ứng. | Cap đề nghị giờ mới. |
| V05 39.88–45.39 | Dành khoảng cho Gemma đáp | Giữ toàn khung Gemma sau split. Không phủ hiệu ứng lên mắt và khoảng ngập ngừng. | Gemma vào 40.732 s, rồi giữ hậu nhịp. |


## Bản xem duyệt

Các clip chuyển động dưới `build/motion-review/` của project opening. A ở trái và B ở phải. Cả hai dùng đúng cùng audio của bản A, để các cue cửa, vải, hai lần xịt, chime và bàn phím có cùng mốc khi so. Hai bản opening giữ 45.502 s ở container phát lại.

- `01-friday-street.mp4`
- `02-outfit-chaos.mp4`
- `03-perfume-comedy.mp4`
- `04-hero-mirror.mp4`
- `05-cap-work-issue.mp4`
- `opening-motion-B.mp4` và `opening-motion-B-phone.mp4` cho toàn opening.

`video-frame --info` xác nhận lớp particle và ánh sáng ở phố, radial và glow ở hero, vignette ở Cap. `video-motion` báo 0 ở camera cho các lớp này, nên dùng các khung decode liên tiếp của bản render để xác nhận hình thực sự đổi. `video-frame --compare` nhận tệp scenes cũ, còn A và B của opening đều đến từ timeline; phép so trực tiếp ở đây là video hai cột đồng thời và kiểm khung decode. Bản 854×480 dùng để xem bố cục nhỏ. Đã xem ở khổ 854×480. Chưa có ghi nhận Owner test loa hoặc phụ đề trên thiết bị thật.

B cuối có SHA-256 rút gọn `928154bdde18`, A là `87588aa35d02`. Kiểm byte luồng AAC trùng khớp. Vidkit render 1362 frame, 56 clip trên timeline và 0 lỗi. Đã kiểm bố cục một → hai → ba ô ở thử đồ và nước hoa, kiểm khung thoại 37.8 s với subtitle hiển thị ở bản 854×480. Phụ đề nằm dưới mặt và tay. Hạt nước hoa vẫn là nhấn nhẹ và bố cục đảm nhiệm phần lớn độ rõ của gag.

## Owner duyệt hướng chuyển động

**2026-12-06 — B được duyệt.** Owner xác nhận trong chat “B ok nhé” sau khi nhận clip A/B năm cảnh và bản B toàn opening. File được tham chiếu là `opening-motion-B.mp4`, SHA-256 rút gọn `928154bdde18`, 45.502 s. Cổng duyệt hướng chuyển động của opening đã đạt theo mục 6 của spec. Dùng B làm mốc cho hướng chuyển động ở các cảnh truyện còn lại. Việc dùng preset dust ở vùng xịt là cấu hình đã thử; gap preset tùy chỉnh vẫn được lưu với bằng chứng mã.


## Nâng cấp bản sản xuất sau B

Mốc dựng và thoại giữ như B. Các lớp dưới đây nằm trong timeline opening. Nguồn hình người và bối cảnh dùng master đã duyệt.

| Cảnh | Triển khai trên timeline |
| --- | --- |
| Friday Street | Push-in 1.055, 22 hạt bụi trong vùng nắng và light sweep nhẹ. Ambience phố và nhạc vào riêng từ đầu. |
| Bathroom Exit | Camera dịch theo hướng Gemma đi, zoom 1.04 → 1.065. Hơi phòng tắm dùng 12 hạt mờ ở phần cửa bên trái và alpha sáng trong 1.34 s. Cửa và bước chân vào ở 3.00 s. |
| Outfit Chaos | Giữ 1 → 2 → 3 ô đầy khung. Dấu hỏi ở ô đầu, SWISH đi với tay quăng và tiếng vải ở ô hai, radial ngắn ở ô ba khi tìm được đồ. |
| Glasses | Ánh phản xạ alpha ở gọng trong 0.5 s. Sparkle 0.45 s cạnh cue click. |
| Cheek Star | Giữ ảnh cận ngón tay chạm ngôi sao màu hồng trong tranh, với tiếng tap hiện có. Bỏ icon nổi trên má và tia phụ để mắt dừng đúng chỗ chạm. |
| Lipstick | Punch-in 1.052 và tiếng son chạm túi. |
| Bag Strap | Cận nhấc dây bên tủ đi với tiếng kéo vật liệu. Tranh có một trạng thái tay/dây. |
| Perfume | Hai take xịt, 13 và 24 hạt preset opening-spritz, 5 rồi 8 nét phun alpha đặt ngay đầu vòi. Dừng hiệu ứng trong reaction hold 1.3 s. Tiếng cười Jessica dẫn sang payoff. |
| Hero Mirror | Punch-in 1.075 ở đầu rồi settle về 1.025. Radial, sparkle và vùng sáng trên đồ phản chiếu lên theo accent rồi rút. |
| Watch | Điều hướng camera về cổ tay và giữ bảng 5:55 theo cue. Nhịp chuyển động nhỏ nhường chỗ cho Gemma. |
| Phone Ping | Ping 29.318 s, nhạc ngắt. Ánh điện thoại 0.46 s và nét focus 0.44 s tắt trước “Huh? A text?”. |
| Cap Work Issue | Hai vùng sáng alpha ở laptop và đèn bàn. Giữ vignette nền, bụi vùng đèn và bàn phím dẫn trước cut. Nền phòng 4.73 s ở mức thấp. |
| Phone Split | Wipe 0.16 s vào hai khung. Ánh nhẹ ở phía Cap trong lượt xin dời lịch, sau đó rút. |
| Gemma Replies | Bỏ camera move. Giữ 1.15 s từ cuối take Cap đến đầu take Gemma và 1.05 s sau cue Gemma. |

Mô-đun thực dùng gồm particles / ParticleField, effect / LightSweep + Glow + Vignette, comic-fx / radial + gloom, comic-manpu, comic-sfx, FX-01 alpha và key opacity, chuyển cảnh FX-11/FX-13, camera frame/move và các track thoại/BGM/SFX. Bố cục dùng crop giữ tỷ lệ và split đã duyệt.

**VK-133** truyền preset từ NichePack qua JsonNichePackLoader, timeline_wiring và SceneFileReader.read_data đến intent_wiring.resolve_particle_presets. Test hồi quy fail ở trình nạp khóa trên bản cũ và pass với preset tùy chỉnh cùng dust mặc định trên bản sửa. Chỉ AMN-15 khai báo hai preset mới. Gap còn lại là emitter tự bám vòi đang di chuyển. Opening dùng field khu trú và nét alpha có thời điểm độc lập.


### Bằng chứng render và kiểm thử

- Opening 1080p/30 có BGM, 7 cue thoại gốc, SFX và 9 cue phụ đề. Timeline 45.385 s, 73 clip, 0 lỗi. MP4 phát lại 45.502 s, SHA-256 rút gọn 874793ae7aea, đo −13.8 LUFS và −1.8 dBTP.
- Bản so sánh toàn đoạn có B đã duyệt bên trái và bản triển khai mới bên phải, dùng mix mới. Bản 480p giữ phụ đề rời để kiểm ở màn hình nhỏ. Các khoảng nghỉ ở SC-V05 trong báo cáo video-sound là khoảng trước câu đáp và đoạn giữ hình kết.
- Kiểm lớp ở các mốc kính, hai lần xịt, ping, laptop và split bằng video-frame --info. Xem ảnh trích từ render, gồm chuỗi 3 fps của các nhịp xịt và khoảng giữ phản ứng. Review độc lập VK-133 chạy 9 test FX và integration, không thấy lỗi chặn. Review ghi nhận nét xịt cần chuyển gần vòi, đã chỉnh và render lại. Suite project chạy 38 unit và 371 module test, đều qua.
- File dưới thư mục build/motion-review của project opening gồm opening-cinematic-production.mp4, opening-production-A-vs-B.mp4 và opening-cinematic-phone.mp4. File tham chiếu trước nâng cấp là production-before-B.mp4, SHA-256 rút gọn 928154bdde18.
- Phần cần Owner đánh giá trên clip là độ rõ của hai lần xịt, nhịp khoảng lặng và khả năng nghe thoại với Foley trên loa điện thoại. Đoạn dây túi diễn như nhấc dây vì artwork chỉ có một trạng thái. Cảnh ping giữ biểu cảm của master đã được giao.


### Chỉnh cảnh chạm sao

Owner chỉ ra dấu lấp lánh bị tách khỏi cử chỉ. Bỏ cả lớp sparkle manpu và tia tỏa ở cảnh này. Giữ nhịp cắt, tiếng tap và ngôi sao gốc.

### Viền giấy của opening

Owner chọn viền giấy liên tục. Bản xuất `opening-cinematic-paper-border.mp4` đặt cùng một lớp alpha viền kem 22 px theo bốn cạnh canvas 1920×1080, có đường mực 3 px ở ngoài. Lớp viền ghép sau khi Vidkit dựng xong chuyển cảnh. Kiểm decode cả 1362 khung cho thấy bốn cạnh đều có viền, kể cả khi crossfade. Bố cục các ô và phụ đề của nguồn được giữ trong file xuất.

Từ thư mục project, đặt tên bản opening đã dựng và vị trí file đích theo bản cần xuất rồi dùng lệnh này:

```powershell
ffmpeg -i build/motion-review/opening-cinematic-clean-cheek.mp4 -i montage/fx-opening-paper-border.png -filter_complex "[0:v][1:v]overlay=0:0[v]" -map "[v]" -map 0:a -map 0:s -c:v libx264 -preset fast -crf 18 -c:a copy -c:s copy -movflags +faststart build/motion-review/opening-cinematic-paper-border.mp4
```
