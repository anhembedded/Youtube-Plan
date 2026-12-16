# vidkit — Hướng dẫn làm một video với dự án mẫu

**Dành cho:** người hoặc AI chưa từng chạy kit và muốn dựng thử một video từ đầu đến cuối trong vài phút. Hướng dẫn đi theo **dự án mẫu** `tools/vidkit/examples/sample-video/` (VP-901): ba hình, sáu câu thoại, 21 giây, khung 540 × 960, dựng từ `timeline.json`; ảnh và giọng do `prepare.py` tạo, không cần giọng đọc thật. Tra cứu đầy đủ các lệnh và khóa: [USAGE](USAGE.md). Thuật ngữ: [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc:** chạy sáu bước trên dự án mẫu, đọc kết quả của từng bước, rồi sửa một cảnh để thấy kit phản ứng thế nào.
- **Cần có:** Python 3.12 trở lên, Pillow, ffmpeg và ffprobe trên PATH. Chạy từ thư mục `tools/vidkit`. Font Be Vietnam Pro lấy từ `Docs/Resources/Fonts` của repo.
- **Đã kiểm:** Linux. Mất khoảng 20 giây (render 27 ms mỗi khung trên máy 4 nhân); test tích hợp `test_sample_project.py` chạy đúng các bước này.
- **Giới hạn:** giọng của dự án mẫu là một dãy âm (một âm cho mỗi câu, dài bằng thời gian đọc câu đó): đủ để kit tìm khoảng nghỉ và chia cảnh, nhưng không có lời; nội dung trong mẫu là bịa cho hướng dẫn, không nói điều gì về hiện vật thật.
- **Tiếp theo:** thay mẫu bằng video của bạn theo mục 7.

## 1. Dự án mẫu gồm gì
```
tools/vidkit/examples/sample-video/
  prepare.py                                  vẽ ảnh và tạo giọng thay thế (không vào Git)
  Docs/Niches/DEMO_Sample/pack.json           gói ngách: quy tắc và diện mạo của ngách mẫu
  Docs/Niches/DEMO_Sample/Videos/hello-object-2026/
    script.md                                 kịch bản và sổ tài sản VA-nn (mục 7): mỗi ảnh và mỗi câu thoại một hàng
    produce/VP-901_en/project.json            một lần dựng, một ngôn ngữ
    produce/VP-901_en/timeline.json           cả video: ba hình, bốn thẻ chữ, sáu câu thoại, với giây của từng clip
    images/, voice/, sounds/                  ảnh, mỗi câu thoại một tệp, tiếng động
```
Cấu trúc này là một **kho thu nhỏ**: `--repo examples/sample-video` bảo kit coi thư mục đó là gốc kho, nên tìm `Docs/Niches/DEMO_Sample/pack.json` ở đó. Với video thật, gốc kho là gốc repo Git và không cần `--repo`.

## 2. Bước 0 và sáu bước
Tất cả chạy từ `tools/vidkit`. Đặt hai biến cho gọn:
```bash
R=examples/sample-video
P=$R/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en
```
**Bước 0: kiểm máy.**
```bash
python3 -m vidkit video-doctor
```
Mỗi hàng `ENV-n` là `PASS`, `FLAG` (thiếu thứ bắt buộc, cách sửa nằm trong hàng) hay `INFO` (thiếu thứ tùy chọn). Sửa mọi `FLAG` rồi mới đi tiếp. Node.js và `node_modules` của Remotion chỉ là `INFO` vì dự án mẫu không dùng bản đồ động.

**Bước 1: tạo đầu vào.**
```bash
python3 examples/sample-video/prepare.py
```
In ra "wrote 2 pictures ... and 6 spoken lines". Hai ảnh được vẽ (đĩa đồng, bình gốm) vào `images/`; mỗi câu thoại là một âm dài bằng thời gian đọc câu đó, ghi vào `voice/VA-0k_Lk.wav`. Tên tệp bắt đầu bằng mã `VA-nn` của nó trong sổ tài sản.

**Bước 2: xem dòng thời gian và kiểm đầu vào.**
```bash
python3 -m vidkit video-timeline $P --repo $R
python3 -m vidkit video-check $P --repo $R
```
`video-timeline` in một hàng mỗi clip với giây bắt đầu, giây kết thúc và độ dài (`video: 20.914 s, 13 clips, 0 issues`); lỗi hình học có mã `TL-nn`, nêu clip và cách sửa. `video-check` kiểm mọi đầu vào của `project.json`, sổ tài sản trong mục 7 của `script.md` (mỗi `VA-nn` phải có tệp bắt đầu bằng mã của nó), gói ngách, và (khi đã dựng) manifest.

**Bước 3: xem vài khung, chưa dựng cả video.**
```bash
python3 -m vidkit video-frame $P --at 2 8 16 20 --out /tmp/frames --repo $R
```
Ra bốn ảnh PNG theo giây của video. Đây là cách chỉnh khung hình và vị trí chữ: sửa `timeline.json`, chạy lại lệnh này (vài giây), không phải dựng cả video.

**Bước 4: lint trước khi dựng.**
```bash
python3 -m vidkit video-build $P --lint-only --repo $R
```
Không in gì và thoát 0 nghĩa là các quy tắc của gói ngách (hình đứng quá 3 giây, thiếu dòng nguồn, chữ chồng nhau, chuyển cảnh quá tối) đều qua. Lỗi lint nêu cảnh và giây.

**Bước 5: dựng, kiểm, ghi manifest.**
```bash
python3 -m vidkit video-make $P --repo $R
```
Năm bước con in ra lần lượt: kiểm đầu vào, phụ đề (bước dựng tự viết từ chữ của các câu thoại), dựng 314 khung (khoảng 7 giây trên máy 4 nhân), bảng kiểm video, manifest. Kết quả:
- `$P/build/hello-object-2026.mkv`: video 20,9 giây, −14,0 LUFS (kit chuẩn hóa độ lớn theo `loudness` của gói).
- `$P/build/sheets/`: tờ ghép từng giây để xem lướt cả video.
- `$P/build-manifest.json`: mã băm của `timeline.json`, `project.json`, giọng và số đo của video.
Dự án mẫu khổ dọc nên chữ được in lên hình; `.mkv` không nhúng track phụ đề (tránh lặp chữ khi phát trên trình phát), còn bản rời nằm tại `build/hello-object-2026_CC_youtube.srt`. Bảng kiểm có các hàng `PASS`, `INFO`, `REVIEW` (cần người xem) hoặc `FLAG` (ngoài ngưỡng, lệnh thoát 1); `DL-4`, `DL-5` và `VO-1` luôn là `REVIEW`. Thư mục `sounds` của mẫu không vào Git: tạo nó (để trống) nếu `video-check` báo thiếu.

> **Mẹo dựng nháp nhanh khi chỉnh cắt:** truyền `--draft-scale 0.5` cho `video-build`, `video-make` hoặc `video-scene` để vẽ ở nửa khổ (`_draft.mkv`, không ghi `build-manifest.json`). Chỉ dựng đủ khổ (`--draft-scale 1.0`, mặc định) khi rà soát chi tiết cuối hoặc trước khi giao. Để chỉ kiểm khung hình, chữ và bố cục, dùng `--quality sample --draft-fps 1` (khổ đủ, mỗi giây một khung, `_draft1fps.mkv`, VK-179) và thêm `--safe-zone` để phủ đỏ các dải nền tảng che (`_zones`, hoặc `_draft1fps_zones` khi dùng cùng `--draft-fps`, VK-182); hai cờ này không cho thấy chuyển động, chuyển cảnh hay phụ đề theo từ.

## 3. Đọc `timeline.json` của mẫu
Ba track: `picture` (ba hình nối nhau, khung `zoom` rồi `move`), `cards` (bốn thẻ chữ), `voice` (sáu câu thoại, mỗi câu một tệp). Độ dài video là giây kết thúc của clip cuối; độ dài mỗi câu thoại là độ dài tệp âm thanh của nó, không viết tay.

| Clip | Khai báo | Hiệu ứng |
| :--- | :--- | :--- |
| hình 1 | đĩa đồng, đẩy chậm vào; kết thúc 0,5 giây sau câu L2 | `FX-02` |
| T1 | thẻ `LOOK AT THE RIM` từ giây 0,4 đến hết L2 | `FX-07` |
| hình 2, T2 | bình gốm; thẻ hai tên `BRONZE DISC`, `CLAY VASE` bắt đầu cùng L3 | `FX-02`, `FX-07` |
| hình 3, T3 | đĩa lại, đẩy chậm; mốc thời gian hai mục và con số `3` cùng L5 | `FX-02`, `FX-15` |
| T4 | thẻ kết sau L6 | `FX-10` |

Ba điều đáng nhớ:
1. **Giây tham chiếu clip khác:** `"start": {"with": "L3"}` là cùng giờ bắt đầu của câu L3; `"end": {"after": "L4", "plus": 0.5}` là 0,5 giây sau khi L4 hết. Sửa độ dài một câu thì mọi clip tham chiếu nó tự dời theo; không có hai nơi ghi cùng một giây.
2. **Khung viết bằng tỉ lệ** (`frame`: `box`, `zoom`, `focus`; `move` là khung kết thúc), không bằng điểm ảnh.
3. **Dòng nguồn** (`source`) của clip hình bắt buộc với gói mẫu (`source_line: true`); phụ đề và dòng nguồn tự thêm cho mỗi cảnh. Mỗi clip hình thành một cảnh tên `SC-<id>` (ví dụ `SC-1`).

## 4. Thử sửa, để thấy kit phản ứng
| Sửa | Chạy | Thấy |
| :--- | :--- | :--- |
| Xóa `"source"` của clip `2` | `video-build --lint-only` | lỗi `LINT-SOURCE-LINE` nêu cảnh SC-2 và giây ("image layer has an empty source") |
| Cho clip hình `2` bắt đầu sau clip `1` hết 0,5 giây (`"start": 7.1`) | `video-timeline` | lỗi `TL-02` (hở giữa hai clip hình) kèm cách sửa; chưa vẽ gì |
| Đổi chữ của câu L1 trong `timeline.json` | `video-make` | phụ đề đổi theo, giọng ghép lại; manifest cũ báo `MANIFEST-STALE` trước khi dựng lại |
| Thêm lỗi chính tả vào khóa `lint` của `pack.json` | bất kỳ lệnh | lỗi "has a key nobody reads" nêu tệp: gõ sai không tắt quy tắc âm thầm |
| Đổi `"highlight": true` thành `false` trong `pack.json` | `video-frame` | phụ đề không còn tô từ đang nói |

## 5. Hai ngôn ngữ
Một video có thể có hai dự án (`VP-001_en`, `VP-002_vi`), mỗi dự án một `timeline.json` riêng với giọng và chữ của ngôn ngữ đó (D-211: một dòng thời gian cho mỗi lần dựng). Hình và sổ tài sản dùng chung được qua đường dẫn tương đối trong `timeline.json` và `inputs`.

## 5b. Khi cần hơn thế
Sau khi dựng được video mẫu, các khả năng nâng cao đều nằm trong [USAGE](USAGE.md), nêu theo ý định: một chữ bám theo vật đang chuyển động (`track`, lệnh `video-track`), một hình đập theo giọng (`react`), lớp trước/sau (`depth`, `parent`), chỉnh màu hoặc lớp sáng (`fx`, `look`), bớt vệt bậc thang ở nền chuyển màu (`dither`, luật `LINT-BANDING`), xuất một cảnh có nền trong suốt (`video-scene --alpha`) và bản nhỏ của clip dài (`video-proxy`). Chưa cần dùng khi mới bắt đầu.

## 5c. Dựng từ `timeline.json` (video mới, D-211, D-212)
Mọi video dựng từ `timeline.json` (đường `scenes.json` đã bỏ, D-213): `project.json` có `inputs.timeline` (tệp `timeline.json`) và `inputs.register` (sổ tài sản), mỗi câu thoại là một tệp trên track `voice`, khoảng nghỉ là `start` tính bằng giây. Chạy `video-timeline <dự án>` để xem bảng giây và lỗi `TL-nn`, rồi `video-make <dự án>`. Ví dụ thật: `VP-026_en` của Pilot 01 AMN-15. Chi tiết lệnh: [USAGE](USAGE.md); thiết kế: [timeline.md](modules/timeline.md).

## 6. Thêm tiếng động và nhạc
Đặt tệp `SFX-nn_ten.mp3` vào thư mục `sounds`, rồi thêm một clip vào track `sfx` của `timeline.json`: `{"id": "S1", "sound": "SFX-04_ten.mp3", "start": {"with": "L2"}, "gain_db": -3}` (`sound` là tệp hoặc mã `SFX-nn`; `gain_db` lệch so với mức SFX của gói; kit tự đo mức tệp và mức giọng). Nhạc nền dùng track `bgm`. Mẫu để trống phần này; AMN-8 dùng bộ tiếng động ở `Docs/Resources/Audio/SFX/`.

## 7. Từ mẫu sang video thật
1. **Gói ngách:** thêm `Docs/Niches/<NGÁCH>_<tên>/pack.json` (mẫu: `DEMO_Sample/pack.json`; thực tế: `AMN-8_Museum-Object-Stories/pack.json`). Một ngách một gói; gói chỉ ghi điều ngách quyết, còn lại lấy mặc định.
2. **Thư mục video:** `Videos/<chủ-đề>-<năm>/` có kịch bản và sổ tài sản (mỗi ảnh, mỗi câu thoại, mỗi tiếng động một hàng `VA-nn`), `images/` (tên tệp bắt đầu bằng mã `VA-nn`), `voice/` (mỗi câu thoại một tệp), `sounds` hoặc `repo:` tới thư mục tiếng động.
3. **Dự án:** sao chép `produce/VP-901_en/` của mẫu thành `produce/VP-nnn_<ngôn-ngữ>/` (số `VP` kế tiếp chưa dùng của kho; số 900 trở lên dành cho mẫu), sửa `project.json` (`id`, `name`, `niche`, `lang`) và thêm hàng vào `Videos/README.md` của ngách. Lệnh `video-new` đã bỏ cùng đường `scenes.json`.
4. **Dòng thời gian:** viết `timeline.json` theo kịch bản; xem bảng bằng `video-timeline`, chỉnh bằng `video-frame`, lint bằng `--lint-only`.
5. **Giọng thật:** thay mỗi tệp trong `voice/` bằng giọng đọc câu đó (tên tệp giữ mã `VA-nn`); độ dài mỗi clip tự theo tệp mới.
6. **Dựng:** `video-make`; xem tờ ghép và các hàng `REVIEW`; quyết định đăng thuộc về owner.

## 8. Lỗi thường gặp khi mới bắt đầu
| Thấy | Nghĩa là | Làm |
| :--- | :--- | :--- |
| `the niche X has no pack` | `project.json` ghi `niche` chưa có `pack.json` | tạo gói, hoặc truyền `--repo` đúng gốc kho |
| `font BeVietnamPro-Regular.ttf not found` | không tìm thấy font | đặt font vào `Docs/Resources/Fonts` của kho, hoặc đổi `font_family` |
| `TL-02` (hay `TL-nn` khác) | hai clip hình hở hoặc chồng nhau, hay một clip vượt khung | sửa `start`/`end` theo `fix` của dòng báo; xem bảng bằng `video-timeline` |
| `ffmpeg was not found on PATH` | thiếu ffmpeg | cài ffmpeg và ffprobe |
| `the path ... leaves the repository` | đường `repo:` trỏ ra ngoài gốc kho | giữ mọi đầu vào trong kho |
