# vidkit — Hướng dẫn làm một video với dự án mẫu

**Dành cho:** người hoặc AI chưa từng chạy kit và muốn dựng thử một video từ đầu đến cuối trong vài phút. Hướng dẫn đi theo **dự án mẫu** `tools/vidkit/examples/sample-video/` (VP-901): ba cảnh, 23 giây, khung 540 × 960, mọi thứ do `prepare.py` tạo, không cần giọng đọc thật. Tra cứu đầy đủ các lệnh và khóa: [USAGE](USAGE.md). Thuật ngữ: [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc:** chạy sáu bước trên dự án mẫu, đọc kết quả của từng bước, rồi sửa một cảnh để thấy kit phản ứng thế nào.
- **Cần có:** Python 3.12 trở lên, Pillow, ffmpeg và ffprobe trên PATH. Chạy từ thư mục `tools/vidkit`. Font Be Vietnam Pro lấy từ `Docs/Resources/Fonts` của repo.
- **Đã kiểm:** Linux. Mất khoảng 20 giây (render 27 ms mỗi khung trên máy 4 nhân); test tích hợp `test_sample_project.py` chạy đúng các bước này.
- **Giới hạn:** giọng của dự án mẫu là một dãy âm (một âm cho mỗi câu, dài bằng thời gian đọc câu đó): đủ để kit tìm khoảng nghỉ và chia cảnh, nhưng không có lời; nội dung trong mẫu là bịa cho hướng dẫn, không nói điều gì về hiện vật thật.
- **Tiếp theo:** thay mẫu bằng video của bạn theo mục 7.

## 1. Dự án mẫu gồm gì
```
tools/vidkit/examples/sample-video/
  prepare.py                                  tạo ảnh và giọng thay thế (không vào Git)
  Docs/Niches/DEMO_Sample/pack.json           gói ngách: quy tắc và diện mạo của ngách mẫu
  Docs/Niches/DEMO_Sample/Videos/hello-object-2026/
    script.md                                 kịch bản: bảng cảnh (mục 2) và sổ tài sản VA-nn (mục 7)
    produce/VP-901_en/project.json            một lần dựng, một ngôn ngữ
    produce/VP-901_en/scenes.json             ba cảnh khai bằng dữ liệu
    images/, clips/, sounds/                  ảnh, giọng và phụ đề, tiếng động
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
Mỗi hàng `ENV-n` là `PASS`, `FLAG` (thiếu thứ bắt buộc, cách sửa nằm trong hàng) hay `INFO` (thiếu thứ tùy chọn). Sửa mọi `FLAG` rồi mới đi tiếp. Node.js và `node_modules` của Remotion chỉ là `INFO` vì dự án mẫu không có `motions`; một video thật có `motions` thì phải cài chúng (`video-check` báo lỗi `CHECK-MOTION-DEPS` nếu thiếu). Chi tiết: `docs/USAGE.md`.

**Bước 1: tạo đầu vào.**
```bash
python3 examples/sample-video/prepare.py
```
In ra "wrote 2 pictures ... and a voice of 6 sentences". Hai ảnh được vẽ (đĩa đồng, bình gốm) vào `images/`; giọng là sáu âm, mỗi âm một câu của `script.md`, ghi vào `clips/voice.mp3`.

**Bước 2: kiểm đầu vào.**
```bash
python3 -m vidkit video-check $P --repo $R
```
Lần đầu kit báo `input subtitles does not exist`: đúng, phụ đề chưa làm. Lệnh này kiểm mọi đầu vào của `project.json`, sổ tài sản trong mục 7 của `script.md` (mỗi `VA-nn` phải có tệp bắt đầu bằng mã của nó), gói ngách, và (khi đã dựng) manifest.

**Bước 3: làm phụ đề từ giọng và kịch bản.**
```bash
python3 -m vidkit video-subtitles $P --repo $R
python3 -m vidkit video-check $P --repo $R        # nay: complete
```
Kit tách kịch bản thành sáu câu, tìm khoảng nghỉ của giọng, khớp mỗi cuối câu với một khoảng nghỉ rồi chia thành tám phụ đề (`clips/subtitles.srt`). Chữ lấy từ kịch bản, giờ lấy từ âm thanh; không nhận dạng giọng. Có câu nào dài hay ngắn bất thường so với số chữ thì lệnh in `NOTE` và dừng cho tới khi bạn nghe lại và chạy `--accept`.

**Bước 4: xem vài khung, chưa dựng cả video.**
```bash
python3 -m vidkit video-frame $P --at 2 8 16 20 --out /tmp/frames --repo $R
```
Ra bốn ảnh PNG theo giây của video. Đây là cách chỉnh hộp camera và vị trí chữ: sửa `scenes.json`, chạy lại lệnh này (vài giây), không phải dựng cả video.

**Bước 5: lint trước khi dựng.**
```bash
python3 -m vidkit video-build $P --lint-only --repo $R
```
Không in gì và thoát 0 nghĩa là các quy tắc của gói ngách (hình đứng quá 3 giây, thiếu dòng nguồn, chữ chồng nhau, chuyển cảnh quá tối) đều qua. Lỗi lint nêu cảnh và giây.

**Bước 6: dựng, kiểm, ghi manifest.**
```bash
python3 -m vidkit video-make $P --repo $R
```
Năm bước con in ra lần lượt: kiểm đầu vào, phụ đề (còn mới thì "nothing to do"), dựng 351 khung, bảng kiểm video, manifest. Kết quả:
- `$P/build/hello-object-2026.mkv`: video 23,4 giây, −14,0 LUFS (kit chuẩn hóa độ lớn theo `loudness` của gói).
- `$P/build/sheets/`: tờ ghép từng giây để xem lướt cả video.
- `$P/build-manifest.json`: mã băm của kịch bản, giọng, phụ đề, `scenes.json`, `project.json` và số đo của video.
Dự án mẫu khổ dọc nên chữ được in lên hình, và `.mkv` có thêm một track phụ đề tắt sẵn cùng tệp `build/hello-object-2026_CC_youtube.srt`. Bảng kiểm có các hàng `PASS`, `INFO`, `REVIEW` (cần người xem) hoặc `FLAG` (ngoài ngưỡng, lệnh thoát 1); `DL-4`, `DL-5` và `VO-1` luôn là `REVIEW`. Thư mục `sounds` của mẫu không vào Git: tạo nó (để trống) trước khi chạy.

> **Mẹo dựng nháp nhanh khi chỉnh cắt:** truyền `--draft-scale 0.5` cho `video-build`, `video-make` hoặc `video-scene` để vẽ ở nửa khổ (`_draft.mkv`, không ghi `build-manifest.json`). Chỉ dựng đủ khổ (`--draft-scale 1.0`, mặc định) khi rà soát chi tiết cuối hoặc trước khi giao.

## 3. Đọc `scenes.json` của mẫu
Mỗi cảnh một khối; độ dài cảnh lấy từ giọng, không viết tay. Ba cảnh dùng sáu hiệu ứng của danh mục ([fx/README](fx/README.md)):

| Cảnh | Khai báo | Hiệu ứng |
| :--- | :--- | :--- |
| SC-1 | camera `main` trượt từ cả ảnh đến vành đĩa; tiêu đề `LOOK AT THE RIM`; ánh sáng rọi vào vành từ lúc nói "Its pattern" | `pan-and-tilt-reveal`, `spotlight` |
| SC-2 | hai ảnh trên dưới (đĩa, bình), thẻ tên hai vật từ lúc nói "Beside a clay vase" | `split-compare`, `info-card` |
| SC-3 | đẩy chậm vào đĩa; mốc thời gian hai mục và con số `3` lúc nói "made over three generations"; thẻ kết lúc nói "Which one" | `micro-push`, `timeline`, `two-layer-card` |

Ba điều đáng nhớ:
1. **Thời điểm theo lời:** `{"say": "Its pattern"}` là giây cụm đó được đọc, tính từ đầu cảnh; thêm `"plus": 0.5` để lệch nửa giây. Cụm phải có trong lời của đúng cảnh đó.
2. **Hộp tính bằng điểm ảnh của ảnh gốc** (ảnh mẫu 1600 × 1200). Camera khai tâm `x`, `y` và bề rộng nhìn `w`.
3. **Dòng nguồn** (`source`) bắt buộc với gói mẫu (`source_line: true`); phụ đề, tiêu đề và dòng nguồn tự thêm cho mỗi cảnh.

## 4. Thử sửa, để thấy kit phản ứng
| Sửa | Chạy | Thấy |
| :--- | :--- | :--- |
| Xóa `"source"` của SC-2 | `video-build --lint-only` | lỗi `LINT-SOURCE-LINE` nêu cảnh SC-2 và giây ("image layer has an empty source") |
| Đổi `"say": "Its pattern"` thành cụm không có trong lời | `video-build --lint-only` | lỗi "the phrase '...' is not in the scene text" nêu tệp, cảnh SC-1 và cách sửa |
| Sửa một chữ trong `script.md` rồi `video-check` | `video-check` | `MANIFEST-STALE` sau khi đã dựng; chạy lại `video-make` |
| Thêm lỗi chính tả vào khóa `lint` của `pack.json` | bất kỳ lệnh | lỗi "has a key nobody reads" nêu tệp: gõ sai không tắt quy tắc âm thầm |
| Đổi `"highlight": true` thành `false` trong `pack.json` | `video-frame` | phụ đề không còn tô từ đang nói |

## 5. Hai ngôn ngữ một dòng thời gian
Một video có thể có hai dự án (`VP-001_en`, `VP-002_vi`) dùng chung `scenes.json`. Dự án thứ hai có `project.json` riêng với `"lang": "vi"`, kịch bản, giọng và phụ đề tiếng Việt, và `"scenes"` trỏ vào tệp của dự án đầu. Trong `scenes.json`: viết chữ khác nhau bằng `{"$lang": {"en": [...], "vi": [...]}}`, đặt `"lang": "en"` ở đầu tệp, và thêm bảng `"phrases": {"vi": {"Its pattern": "..."}}` để mọi cụm `say` có bản tiếng Việt. Độ dài cảnh theo giọng của ngôn ngữ đó. Ví dụ thật: video 07 (`Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/`, VP-001 và VP-002).

## 5b. Khi cần hơn thế
Sau khi dựng được video mẫu, các khả năng nâng cao đều nằm trong [USAGE](USAGE.md), nêu theo ý định: một chữ bám theo vật đang chuyển động (`track`, lệnh `video-track`), một hình đập theo giọng (`react`), lớp trước/sau (`depth`, `parent`), chỉnh màu hoặc lớp sáng (`fx`, `look`), bớt vệt bậc thang ở nền chuyển màu (`dither`, luật `LINT-BANDING`), xuất một cảnh có nền trong suốt (`video-scene --alpha`) và bản nhỏ của clip dài (`video-proxy`). Chưa cần dùng khi mới bắt đầu.

## 5c. Dựng từ `timeline.json` (video mới, D-211, D-212)
Video mới không viết `scenes.json`: `project.json` có `inputs.timeline` (tệp `timeline.json`) và `inputs.register` (sổ tài sản), mỗi câu thoại là một tệp trên track `voice`, khoảng nghỉ là `start` tính bằng giây. Chạy `video-timeline <dự án>` để xem bảng giây và lỗi `TL-nn`, rồi `video-make <dự án>`. Ví dụ thật: `VP-026_en` của Pilot 01 AMN-15. Chi tiết lệnh: [USAGE](USAGE.md); thiết kế: [timeline.md](modules/timeline.md).

## 6. Thêm tiếng động và nhạc
Đặt tệp `SFX-nn_ten.mp3` vào thư mục `sounds`, rồi trong cảnh thêm `"sfx": [{"id": "SFX-04", "at": {"say": "Its pattern"}}]` và ghi mức vào `"sound_levels": {"SFX-04": -22}` (độ lệch dB so với giọng; kit tự đo mức tệp và mức giọng). Mẫu để trống phần này; AMN-8 dùng bộ tiếng động ở `Docs/Resources/Audio/SFX/`.

## 7. Từ mẫu sang video thật
1. **Gói ngách:** thêm `Docs/Niches/<NGÁCH>_<tên>/pack.json` (mẫu: `DEMO_Sample/pack.json`; thực tế: `AMN-8_Museum-Object-Stories/pack.json`). Một ngách một gói; gói chỉ ghi điều ngách quyết, còn lại lấy mặc định.
2. **Thư mục video:** `Videos/<chủ-đề>-<năm>/` có kịch bản (bảng cảnh và sổ tài sản), `images/` (tên tệp bắt đầu bằng mã `VA-nn`), `clips/` (giọng thật và phụ đề), `sounds` hoặc `repo:` tới thư mục tiếng động.
3. **Dự án:** một lệnh: `python3 -m vidkit video-new <thư mục video>` tạo `produce/VP-nnn_<ngôn-ngữ>/` với `project.json`, `scenes.json` rỗng và `README.md`, lấy số `VP` kế tiếp chưa dùng của kho (số 900 trở lên dành cho mẫu) và thêm hàng vào `Videos/README.md` của ngách. Bản ngôn ngữ thứ hai: `video-new <thư mục video> --lang vi --like <thư mục dự án đầu>` (dùng chung `scenes.json`). Tên tệp giọng, phụ đề và kịch bản theo quy ước; khác thì truyền `--script`, `--voice`, `--subtitles`.
4. **Cảnh:** viết `scenes.json` theo kịch bản; chỉnh bằng `video-frame`; lint bằng `--lint-only`.
5. **Giọng thật:** thay `clips/voice.mp3` bằng giọng đọc kịch bản; `video-subtitles --force` làm lại phụ đề; nghe lại các câu có `NOTE`.
6. **Dựng:** `video-make`; xem tờ ghép và các hàng `REVIEW`; quyết định đăng thuộc về owner.

## 8. Lỗi thường gặp khi mới bắt đầu
| Thấy | Nghĩa là | Làm |
| :--- | :--- | :--- |
| `the niche X has no pack` | `project.json` ghi `niche` chưa có `pack.json` | tạo gói, hoặc truyền `--repo` đúng gốc kho |
| `font BeVietnamPro-Regular.ttf not found` | không tìm thấy font | đặt font vào `Docs/Resources/Fonts` của kho, hoặc đổi `font_family` |
| `found N pauses for M sentences` | giọng không có đủ khoảng nghỉ giữa câu | dùng giọng có nghỉ, hoặc `--min` nhỏ hơn / `--noise` cao hơn |
| `ffmpeg was not found on PATH` | thiếu ffmpeg | cài ffmpeg và ffprobe |
| `the path ... leaves the repository` | đường `repo:` trỏ ra ngoài gốc kho | giữ mọi đầu vào trong kho |
