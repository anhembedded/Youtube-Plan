# Nhật ký Phản hồi của Owner & Retrospective (`mcnamara-electronic-fence-1966-1973` · `VP-047_en`)

- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Mục đích:** Lưu trung thực toàn bộ nhận xét của Owner trong phiên dựng & review ngày `2026-12-21` để làm **Retrospective sau khi đóng video**, chuyển hóa thành quy tắc cơ chế (`mechanism over memory`) cho các tập AMN-13 tiếp theo.

---

## 1. Danh sách Phản hồi Nguyên văn & Hành động Xử lý

### `FB-01` · Hình ảnh vs. lời đọc lệch nặng
- **Phản hồi của Owner:** *"chưa đăng được đâu ní. voice vs hình ảnh chưa liên quan lắm, tui ko cần mọi thứ liên quan hết, nhưng tui cần 1 số cái căn bản nó phải liên quan, hãy rà soát lại."*
- **Nguyên nhân gốc:** Bản dựng `VP-047_en` v1 dùng **`0 / 24`** ảnh hiện vật `VA-*`, chỉ xoay vòng `VF-01..VF-14` bất kể lời đọc; thậm chí chứa cảnh sai chiến tranh (`VF-02` WWII), sai chủ đề (`VF-06` hạt nhân, `VF-07` châu Âu, `VF-09` bãi biển, `VF-13` trạm xá/lễ hội), title card (`VF-03`, `VF-12`), và cảnh nhạy cảm (`VF-10 5–15 s` kéo thi thể).
- **Đã xử lý:**
  - Xem contact sheet từng cuộn `VF-01..VF-19` trước khi đưa vào timeline.
  - Tải thêm `7` đoạn `CC0` NARA/DoD sát chủ đề (*Bugging the Battlefield* `VF-15a..d`, *McNamara* `VF-16`, *Thailand* `VF-17`, *DMZ* `VF-19`).
  - Xóa hoàn toàn các clip lệch & nhạy cảm.
- **Bài học Retrospective:** Bắt buộc có **gate kiểm contact sheet từng file `VF-*` trước khi viết `timeline.json`**; không bao giờ gán footage round-robin theo công thức tự động.

### `FB-02` · Nhạc nền quá tối
- **Phản hồi của Owner:** *"nhạc tốt, nhưng tối quá, cần đánh giá lại nhạc lại."*
- **Nguyên nhân gốc:** `BGM-27` + `BGM-28` chiếm **`98%`** thời lượng (`20:44 / 21:08`) trên một tập mang giọng *Observation-led Discovery × Natural Amused Storyteller*.
- **Đã xử lý:** Đổi sang `BGM-23` (*Curious Historical Adventure*), `BGM-24` (*Light Wit Detective*), `BGM-25` (*Calm Tension*), `BGM-26` (*Airborne Wonder*), `BGM-11` (*Reflective End*); chỉ giữ `BGM-28` cho 3 vùng `[NO-HUMOR ZONE]` (`B09`, `B11`, `B19`).
- **Bài học Retrospective:** Ánh xạ `BGM` phải đọc từ **`03_DIRECTOR_BLUEPRINT` & bảng `NO-HUMOR ZONE`**, không dùng 2 bản tối phủ toàn tập.

### `FB-03` · Thiếu phụ đề đầy đủ
- **Phản hồi của Owner:** *"tạo luôn script mới luôn nhé... ý tui là tạo lại file sub đó."*
- **Nguyên nhân gốc:** `timeline.json` dùng 1 file gộp `B*_voice.mp3` cho mỗi beat với trường `text` tóm tắt ngắn, khiến `vidkit` chỉ xuất **`50` cues** (`3,011 bytes`) thay vì đủ **`239` câu kịch bản**.
- **Đã xử lý:** Sinh `mcnamara-electronic-fence-1966-1973_full_239.srt` (**`314` cues**, đo thời lượng thật từng file MP3 `T01..T239`, ngắt dòng `<= 42` ký tự × `2` dòng).
- **Bài học Retrospective:** Hoặc tách clip `voice` theo từng câu `T01..T239` trong `timeline.json`, hoặc bắt buộc kiểm số cues SRT ≥ số câu `05b §3b` ngay ở `QG-8`.

### `FB-04` · Hook mở đầu bằng ảnh `VA-11` hộp quà đỏ vàng làm mất không khí điện ảnh
- **Phản hồi của Owner (kèm ảnh chụp màn hình):** *"tìm hình hoặc video khác cho nó điện ảnh xem, hình này nó xấu, nó như đồ cúng, thấy cái hình mà mất hook luôn rồi... chọn B."*
- **Nguyên nhân gốc:** `VA-11` là ảnh chụp flat-lay catalog (hộp nhung đỏ + khăn lau vàng sáng + flash gắt), phá hoàn toàn mood *Dark Cinematic* ở giây `0:00`. Không ai kiểm thẩm mỹ ảnh tĩnh ở `1080p` trước khi ghép làm hook.
- **Đã xử lý:** Loại bỏ hoàn toàn `VA-11` khỏi hook; mở `0:00` thẳng bằng **video thật `VF-15b` (trực thăng thả cảm biến)**, và xử lý **`VA-20` (vỏ bạc đen)** sang nền tối `#0E1217` kiểu trưng bày bảo tàng nếu cần chèn đài bán dẫn.
- **Bài học Retrospective:** Ảnh hook `0:00–0:15` bắt buộc kiểm **thẩm mỹ & màu sắc nền tối** (`Dark Cinematic`) trước khi render; cấm đưa ảnh chụp eBay/catalog nền trắng hoặc hộp sặc sỡ lên giây đầu.

### `FB-05` · Đổi cảnh nhưng không đồng bộ lại `SFX` → `SFX` bị lệch
- **Phản hồi của Owner:** *"xử lý luôn các SFX đang lệch luôn, do bạn đổi scene nên SFX cũng lệch."*
- **Nguyên nhân gốc:** `rebuild_v2.py` chỉ thay track `video` và `bgm` + tách `overlay`, nhưng **giữ nguyên `sfx` track cũ**, khiến `sfx-vf-*` nổ sai mốc cắt mới.
- **Đã xử lý:** Viết lại bộ sinh track `sfx` **gắn động 100% theo `start` thực tế của từng clip video mới** trong `rebuild_v2.py`.
- **Bài học Retrospective:** **Mọi script chỉnh điểm cắt video bắt buộc sinh lại hoặc remap `sfx` theo `clip_id`/cut boundary** (không bao giờ sửa `video` độc lập khỏi `sfx`).

### `FB-06` · UI / thẻ thông tin thiếu âm thanh & thiếu animation số liệu
- **Phản hồi của Owner:** *"thêm vấn đề nữa là UI cũng phải có âm thanh chứ. mấy cái UI số liệu phải có animation."*
- **Nguyên nhân gốc:** Các overlay thông tin/biểu đồ (`OV_B01..OV_B18`, `OV_B16a/b`) đang hiện tĩnh hoặc cắt cứng không có `enter` animation và không có tiếng click/paper/ping đồng bộ lúc xuất hiện.
- **Đã xử lý:**
  - Gắn `SFX` UI nhẹ, tinh tế (từ thư viện `Docs/Resources/Audio/SFX/`) đúng thời điểm `enter` của từng thẻ UI/số liệu (`OV_B01..OV_S21`).
  - Gắn **`enter` animation** (slide/reveal/wipe) cho toàn bộ thẻ UI & biểu đồ số liệu (`OV_B16a`, `OV_B16b`, `OV_B05`, `OV_B07`, `OV_B13`, `OV_B14`, ...), sau khi vào vị trí sẽ đứng yên sắc nét (`0 px` drift).
- **Bài học Retrospective:** Đưa kiểm tra **UI entry animation + UI SFX cue** vào checklist chuẩn `QG-6` / `QG-8` của AMN-13.

---

## 2. Gợi ý Hành động Hệ thống (Đã cập nhật `2026-12-21`)
- [x] **Cập nhật chuẩn `QG-6` (bước storyboard):** thêm kiểm soát ngắn gọn — duyệt contact sheet từng `VF-*` trước khi xếp timeline; hook `0:00–0:15` Dark Cinematic (cấm ảnh catalog/hộp sáng); talking-head `≤ 8 s` trong `0:00–2:00`; nhân vật VN trọng tâm có ảnh sạch quyền hoặc thẻ tiểu sử; `dz=0.0` + `enter` + UI SFX cho plate có chữ; map `BGM` theo `[NO-HUMOR ZONE]` (0 lặp trong 1 tập); kiểm audio `VF-*` trước khi strip `-an`.
- [x] **Cập nhật chuẩn `QG-8` (bước kiểm bản dựng):** thêm kiểm soát ngắn gọn — đổi cut bắt buộc remap `SFX`/`overlay` theo `clip_id`; kiểm `len(SRT cues) >= len(05b §3b lines)` trước khi giao bản final; `0` plate chữ có `dz > 0`; credit trên khung hình gọn sạch (không lẫn ghi chú nội bộ).
- [ ] Bổ sung anti-pattern trực quan (`VA-11` vs `VF-15b`) vào `AMN-13/Channel/Best-Practice-Visuals/` sau khi có số liệu retention `7 ngày`.
- [ ] Xử lý `204` finding cũ của `check_docs.py` (`05b_VOICE_PRODUCTION.md` §3b vs §4 drift từ commit `e2a4a532`).

### `FB-07` · Zoom hình làm zoom cả text/UI
- **Phản hồi của Owner:** *"lại bị cái lỗi zoom hình mà lại zoom cả UI, zoom background mà zoom cả các layer khác."*
- **Nguyên nhân gốc:** Các plate có chữ gắn sẵn (`PL_B02_OPENING_TITLE`, `PL_CH02..06`, `S21_sources`, `S22_endscreen`) vẫn đặt `dz > 0`, nên chữ bị phóng theo nền; `ov_CH01_part1` (`PL_CH01`) không trong suốt trên track `overlay` (`LINT-TEXT-MOTION`).
- **Xử lý:** Đặt `dz: 0.0` cho **100% plate/overlay có chữ**, chỉ giữ `dz` nhẹ trên ảnh tĩnh thuần không có text overlay.

### `FB-08` · SFX tại `2:48` (`168.60 s`) nghe sai
- **Phản hồi của Owner:** *"sfx ở 2 phút 48 là gì vậy nó gen sai rồi đó, tiếng trực thăng phải ko, gen lại đi."*
- **Xác minh thực tế:** Mốc `168.60 s` là **`SFX-59_jungle-monsoon-rain.mp3`** (`sfx-rain-B03_03_VF-11_jungle`), ngay sau `SFX-57_distant-helicopter-rotor.mp3` ở đầu `B03` (`136.27 s`) và `SFX-62` ở `152.54 s`.
- **Xử lý:** Kiểm tra và thay thế bằng âm nền sạch có sẵn (hoặc chờ Owner xác nhận gen mới `SFX` ElevenLabs vì MCP ElevenLabs hiện tại không có tool `sound-effects`).

### `FB-09` · Bỏ hẳn hình đài bán dẫn minh họa (`VA-20_DARK`)
- **Phản hồi của Owner:** *"dẹp luôn cái hình radio đi, có ai ko biết radio đâu mà đưa ra."*
- **Xử lý:** Xóa hoàn toàn `VA-20_DARK` khỏi `B01_02`, `B14_01`, `B20_01` — thay bằng **footage tài liệu động thật** (`VF-15c` đồng hồ/máy thu cảm biến, `VF-15b` hộp thu điện đài trong rừng, `VF-19` đồi mây vùng DMZ).

### `FB-10` · Cảnh họp báo McNamara (`VF-16`) giữ quá lâu ở đoạn mở đầu
- **Phản hồi của Owner (kèm ảnh chụp):** *"video này chiếu lúc đầu nhiều quá."*
- **Nguyên nhân gốc:** `VF-16` bị đặt `16 s` ở cuối `B01` + `25.5 s` ở đầu `B02` (**tổng `41.5 s`** talking-head trong 100 giây đầu!).
- **Xử lý:** Rút gọn `VF-16` xuống chỉ **`~6 s` ở `B01` + `~6.5 s` ở `B02`** (tổng **`12.5 s`**, giảm `70%`); phần còn lại chia cho cảnh hành động sát lời đọc (**F-4 bay trên tán rừng `VF-15c`**, **nhân viên máy tính CRT `VF-15c`**, **nạp ống cảm biến F-4 `VF-15b`**).
- **Bài học Retrospective:** Cảnh họp báo / talking-head không nên giữ quá **`6–8 s`** trong 2 phút mở đầu (`hook & setup`).

### `FB-11` · Tận dụng âm thanh gốc của video (không có tiếng người nói)
- **Phản hồi của Owner:** *"Video nào có âm thanh thì dùng âm thanh đó luôn nhé, cho nó lớn hơn, miễn không phải là âm thanh người nói chuyện là được."*
- **Xử lý (`v7/v8`):** Tăng `SFX-67` (âm gốc Khe Sanh `VF-01`) từ `-2 dB` lên **`0 dB`**, và tăng nhẹ các lớp âm thanh nền chiến trường không thoại (`SFX-57/58/60/62` lên **`-16 dB`**). `VF-09..14` câm; `VF-15a..d/16/17/19` tải với `-an` (tránh thuyết minh tiếng Anh NARA).

### `FB-12` · Bản đồ lặp lại ở `17:48` chưa hợp lời đọc
- **Phản hồi của Owner (kèm ảnh chụp):** *"Map ở đoạn này có hợp lý không."*
- **Xử lý (`v7/v8`):** Đã thay `MAP_B04` tại `B17_01` bằng cảnh đoàn quân/kỹ sư trên tuyến đường Trường Sơn (`VF-15d`, `from=96.0`).

### `FB-13` · Đa dạng hóa nhạc nền `BGM` & `FB-15` Tạo thêm nhạc mới cho kho
- **Phản hồi của Owner:** *"tui muốn gen đa dạng hơn BGM, có vài BGM dùng hoài nhàm chán á ní... cách 2, gen thêm nhạc cho kho."*
- **Xử lý (`v8`):** Tạo mới **4 bản nhạc `90 s` (`48 kHz` stereo, `eleven_music_v2_5`, Flow `0X8RHEuAIg6RCP9T5fWf`, `675 credit/bài`)**: **`BGM-29`** (`cold-war-mainframe-pulse`), **`BGM-30`** (`jungle-ingenuity-marimba`), **`BGM-31`** (`archive-ledger-waltz`), **`BGM-32`** (`quiet-human-horizon`). Đưa vào `timeline v8` đạt **14 cue / 14 bài hoàn toàn khác nhau (0 lặp lại suốt 21 phút)**.

### `FB-14` · Chiếu trực thăng Mỹ (`VF-11`) lúc nói về Anh hùng Nguyễn Bá Tòng (`19:28`)
- **Phản hồi của Owner (kèm ảnh chụp):** *"khúc gần cuối nói về bức ảnh Nguyễn Bá Tòng mà sao ko thấy ảnh hay gì đó liên quan?"*
- **Xử lý (`v7/v8`):** Owner xác nhận đã xin phép (`Tier C` cleared `2026-12-21`: *"tải đi tui xin phép r"*). Đã tải ảnh gốc từ `cuuchienbinh.vn` (`VA-27_nguyen-ba-tong-cuuchienbinh.jpg`, `340×210`), dựng thành khung bảo tàng `1920×1080` (`plates/bg_VA-27_nguyen-ba-tong.jpg`, font Times New Roman chuẩn dấu tiếng Việt) và thay thế `VF-11` tại **`B19_01` (`1160.07–1183.45 s`)**.
