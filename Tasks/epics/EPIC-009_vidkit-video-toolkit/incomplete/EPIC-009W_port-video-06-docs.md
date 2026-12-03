# EPIC-009W — Mốc 5: chuyển video 06, hoàn thiện tài liệu, gỡ `render_lib.py`

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🔴 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009V

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Video 06 dựng lại bằng vidkit, hình không đổi; tài liệu sử dụng; cập nhật hướng dẫn dựng video `produce-video`; gỡ `render_lib.py` khi không còn ai gọi. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi Toàn bộ yêu cầu mức B có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Video 06 dựng lại bằng vidkit, hình không đổi; tài liệu sử dụng; cập nhật hướng dẫn dựng video `produce-video`; gỡ `render_lib.py` khi không còn ai gọi. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [x] 2. Rà soát độc lập cho nhóm task V, W (khép mốc 5): một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/, .agents/skills/produce-video/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Notes
### Rà soát độc lập nhóm V, W, khép mốc 5 (2026-11-13, D-070, D-082)
**Người rà soát:** một agent mới, ngữ cảnh riêng, không phải người viết mã, cùng loại mô hình (owner chấp nhận ở D-082; giới hạn: không độc lập về mô hình). Chỉ đọc, thử đột biến trên bản sao. **Phạm vi:** `niche` (EPIC-009V), mọi thay đổi của `tools/vidkit` từ commit `067f7a1` (VK-54 đến VK-62), tài liệu kit, hướng dẫn `use-vidkit` bước 7, `prepublish.py`.

**Kết luận của người rà soát: không chặn khép mốc 5.** Bốn mức test xanh trên Windows lúc rà soát (unit 100, module 329, integration 36, regression 12). Quy tắc mã kiểm bằng cây cú pháp: không tệp nào trên 380 dòng, hàm dài nhất 35 dòng (giới hạn 40).

| # | Mức | Phát hiện | Xử lý |
| :--- | :--- | :--- | :--- |
| F1 | cần sửa | `CharShareCaptionSplitter`: hai ranh giới cùng dời tới cuối một khoảng nghỉ cho cue 0 giây (mình tái hiện: 35% ca ngẫu nhiên có khoảng nghỉ gần nhau) | **Đã sửa**: cạnh cách nhau ít nhất 0,2 giây; test hồi quy; phụ đề video 06 đã đăng không đổi (so từng byte) |
| F2 | cần sửa | `prepublish.py` PP-9 nới thành PASS khi gói không có mục YouTube (ngưỡng chỉ được siết, bất biến 7) | **Đã sửa**: gói không có mục YouTube thì chú thích của mọi nền tảng phải có đủ ba dòng Ảnh, Kịch bản, Giọng đọc, thiếu là FLAG |
| F3 | cần sửa | `SingleObjectUseCase` không kiểm dòng nguồn trống (VK-16) | **Đã sửa** (`niche/impl/requirements.py` dùng chung); test VK-16 của `video-make` nay bắt lỗi ở use case (sớm hơn lint) |
| F4 | cần sửa | Test `niche` không có ca lỗi | **Đã sửa** (`test_requirements.py`, năm tình huống) |
| F5 | cần sửa | Khóa `since`, `slide`, `push`, `margin` của `detail-grid` trong `scenes.json` không test | **Đã sửa** (`test_layer_keys.py`) |
| F6 | nhỏ | Test chia theo phần giọng chỉ kiểm chữ | **Đã sửa**: kiểm thời điểm cụ thể |
| F7 | nhỏ | Test `video-scene` không kiểm nội dung đoạn tiếng | **Đã sửa**: tầng module kiểm đoạn cắt đúng chỗ, tầng integration kiểm luồng tiếng và mức tiếng khớp đoạn của bản trộn |
| F8 | nhỏ | VK-57: bản kê và kiểm tệp nhạc không test | **Đã sửa** (`TestMusicInputs`) |
| F9 | nhỏ | Số ảnh sai ở `split-compare`, `detail-grid` ném `ValueError` trần | **Đã sửa**: `VidkitError` nêu cảnh |
| F10 | nhỏ | `CardLine` ném `ValueError` | **Đã sửa**: `VidkitError` |
| F11 | nhỏ | Danh sách ngoại lệ lớp dữ liệu: `fx.GridCell` ghi sự đồng ý của owner (chat 2026-11-13); `project.NextStep` và `fx.CardLine` được thêm ở phiên trước, người rà soát không kiểm được sự đồng ý | **Mở**: owner xác nhận hai lớp này |
| F12 | nhỏ | SAD và docstring `niche` nói khác mã; nhật ký rà soát `niche.md` §11 trống | **Đã sửa** SAD, docstring, §11; câu "dựng cảnh 3 giây" mà người rà soát nói không tìm thấy trong `niche.md` |
| F13 | nhỏ | `video-next` dừng cả lượt khi một dự án lỗi; `video-join-voice` ưu tiên `.mp3` khi có cả `.mp3` và `.wav`; dấu cách thừa trong `InfoCard.text` với dòng kẻ | **Mở** (nhỏ, không ảnh hưởng đúng sai chính; người rà soát ghi là nghi ngờ cho dòng cuối) |

**Đột biến:** 6 trong 12 không bị bắt lúc rà soát (chia theo cả câu, bỏ `since` ở factory, `<` thành `<=` ở `pause_voice_timeline`, bản kê không ghi nhạc, kiểm tra không xét nhạc, đoạn tiếng cắt từ giây 0). Sau khi thêm test, mình chạy lại các đột biến này (trừ `<=` ở `pause_voice_timeline`, tác động thấp, **mở**) cùng đột biến "bỏ kiểm nguồn" và "bỏ khoảng cách cạnh" trên bản sao ở thư mục tạm: cả 7 đều bị bắt, bản chưa đột biến qua. VK-55 ("không sửa tệp" chỉ có trong lời, không có assert chụp lại tệp) để **mở** (nhỏ).

**Sau khi sửa (cây làm việc, Windows):** unit 100, module 333, integration 36, regression 13, đều xanh; guard `check_docs.py` xanh.

**Chưa kiểm chứng (nói thẳng):** Linux và CI (ảnh vàng so từng byte, nhất là ``detail-grid`.png` mới; test tích hợp đọc VP-001 và chạy ffmpeg); chữ ngoài bảng mã bị thay thế chứ không báo lỗi trong `_utf8_output` (chấp nhận được, owner có thể cân nhắc); người rà soát không dựng video thật để xem hình và tiếng; câu "khoảng một phút cho cảnh 20 giây" trong hướng dẫn chưa đo kỹ (đo thực tế: SC-2 20 giây dựng khoảng 50 giây, cả lệnh 2 phút 45 giây gồm nạp dự án và trộn tiếng). Lượt rà soát này chưa xem lại các sửa của mình ở trên bằng một người rà soát thứ hai.

### Việc chưa xong của epic (tiêu chí 1)
Bản Anh của video 06 đã dựng (xem Resume) và chờ owner xem; còn lại: gỡ `render_lib.py` và các tệp cũ (phần C của D-083), chỉ làm khi vidkit vẽ được bản đồ (hiện `maps.py` vẫn là công cụ cũ và gọi `render_lib.py`; VP-001, VP-002 còn trỏ `legacy_segments` vào `amn8-07`); hướng dẫn dựng video `produce-video` bước 6 đến 8 còn mô tả quy trình script cũ cho video chưa chuyển. Nên epic **chưa chuyển sang `completed/`**.

## Resume
**Bàn giao, cập nhật 2026-11-13.** Người nhận đọc theo thứ tự: `CLAUDE.md`, mục này, `tools/vidkit/docs/USAGE.md`, `.agents/skills/use-vidkit/SKILL.md`. Owner nói tiếng Việt: trả lời bằng tiếng Việt, kết luận trước, nói rõ cái gì đã kiểm chứng.

**1. Đã xong (đã đẩy lên `main` và nhánh `claude/great-albattani-6cukhy`, cùng một commit)**
- vidkit đủ các mốc M1 đến M5; bốn mức test xanh (`python3 tools/vidkit/run_tests.py`: unit 92, module 306, integration 35, regression 9); guard `python3 .github/scripts/check_docs.py` xanh. Chưa chạy trên CI; Windows mới kiểm một phần (owner chạy 267 test module).
- Lệnh có: `video-new`, `video-check`, `video-join-voice` (VK-54), `video-subtitles`, `video-build --lint-only`, `video-make`, `video-frame`, `video-retime`, `video-review`, `fx-demos`. Chạy bằng `PYTHONPATH=tools/vidkit python3 -m vidkit <lệnh> <thư mục dự án>`.
- **Video 06, bản Việt (VP-004) đã dựng:** `produce/VP-004_vi/`, mp4 ở `build/` (không vào Git, D-056). Giọng ghép từ tám clip của owner `vi/clips/SC-1..8.mp3` thành `VA-07_voice_vi.wav`. Kiểm tra sạch, ba dòng REVIEW chờ owner nghe: AU-4 (khoảng nghỉ giữa cảnh), TX-1, TX-2 (phụ đề). Owner đã nhận file video trong chat; chưa trả lời duyệt.
- Quyết định: D-082 (agent cùng mô hình được phép rà soát, phụ đề tô sáng từng chữ duyệt), D-083 (duyệt: guard đọc bản kê của vidkit; bốn bản kê cũ của video 06, 07 đã gỡ), D-084 (biên giới quốc gia chỉ ở bản tiếng Việt, `map.layers_allowed_in` trong `pack.json`).

**2. Chưa xong, theo thứ tự**
1. Owner duyệt hay sửa bản Việt. Nếu sửa: chỉnh `produce/VP-003_en/scenes.json` (dùng chung cho cả hai ngôn ngữ, chữ Việt qua `$lang`, mốc theo lời qua `phrases.vi`), rồi `video-make` lại VP-004 (khoảng 8 phút). Thẻ SC-5 "Báo thân" vừa dời sớm 0,6 s, chưa xem lại khung hình (`video-frame`).
2. **Bản Anh (VP-003) bị chặn bởi owner:** (a) giọng tiếng Anh cho kịch bản 0.5.0 (`clips/VA-07_voice.mp3` còn là của bản 0.4.3); (b) ảnh bản đồ chỉ có bờ biển cho `en` (ảnh `_en` hiện vẽ biên giới nước: SC-6 bị chặn `MAP-LAYER`). Có đủ thì đổi dòng `en` của `VA-03` trong `scenes.json` và `map` của SC-6, rồi `video-make` VP-003.
3. Rà soát độc lập nhóm V, W bằng agent mới (D-070, D-082), ghi nhật ký vào Notes của task; xong thì chuyển EPIC-009W sang `completed/` và cập nhật `Tasks/README.md`.
4. Gói đăng (`publish-video`) khi owner duyệt cả hai bản; đăng công khai chỉ owner làm.
5. Phần C của D-083 (gỡ `render_lib.py`, `build.py`, `make_srt.py`, `retime_voice.py`, `maps.py`, `examples/amn8-01..05`, `amn8-07`): chỉ khi vidkit vẽ được bản đồ; VP-001, VP-002 còn trỏ `legacy_segments` vào `amn8-07`. Chưa làm, đừng xóa sớm.
6. Chờ owner: D-083 đã xong; EN voice, bản đồ en; EPIC-009L đã duyệt.

**3. Quy tắc phải giữ**
- Commit rồi đẩy thẳng `main` và `git push origin main:claude/great-albattani-6cukhy`; không mở PR. Cuối commit ghi hai dòng `Co-Authored-By` và `Claude-Session` theo phiên đang chạy.
- Trước mỗi commit: `python3 .github/scripts/status_page.py` rồi `check_docs.py`, xem mã thoát.
- Không thêm gói bên thứ ba; mọi việc đăng, chi tiền, dùng tư liệu bên thứ ba là của owner. Mã trong `tools/vidkit/` theo `.agents/rules/vidkit-code-rules.md` (tệp tối đa 400 dòng, hàm 40 dòng, mỗi yêu cầu `VK-nn` có test, lỗi đã sửa có `test_regression_*`). Tài liệu dự án không chứa từ về quy trình của AI.
- Mermaid kiểm bằng `npm exec --package=@mermaid-js/mermaid-cli@11.17.0` với `PUPPETEER_SKIP_DOWNLOAD` và `executablePath` của chromium có sẵn.

**Việc owner giao thêm 2026-11-13 (đang làm dở; làm tiếp theo thứ tự).** Đã xong và đã đẩy: vai chữ của thẻ (`title`, `strong`, `body`, `accent`, dòng `"---"`; VK-56), phụ đề tô sáng đã bật trong `pack.json`, nhạc nền (VK-57: `inputs.music` của hai dự án 06 trỏ `BGM-06_ancient-temple-sunset-take1.mp3`, mức 28 dB dưới giọng), `video-next`, `./vidkit`. Khung hình xem được ở `video-frame`; bước "nhìn trước khi giao" đã thêm vào hướng dẫn `use-vidkit` và `develop-vidkit`. **Cập nhật cuối ngày 2026-11-13: bốn việc hình đã làm xong theo phương án owner chọn** (owner xem bảng so sánh khung hình trước, chọn 1A, 2B, 3B, 4 theo đề xuất). Đã kiểm bằng `video-frame` trên dự án thật (khung 22, 24,6, 25,8, 27,5, 81, 84,6 đến 89,5, 137 s); **Kết quả dựng mới nhất (2026-11-13, sau khi owner báo lỗi 1:24 đến 1:25, chọn "1 ok, 2 ok" và bảo làm tới phần đăng):** camera SC-5 từng đi tới đi lui vì hai khóa chồng thời gian (kit sắp xếp lại im lặng); đã sửa khóa (giữ ở bảo quan, sang chuỗi anh lạc đúng lúc đọc, rồi ra toàn thân, trôi nhẹ tới hết cảnh) và thêm kiểm tra ở kit (VK-62: khóa sai thứ tự là lỗi, có test hồi quy); `SFX-07` nâng -16 lên -12 dB (owner đồng ý đề xuất). VP-004 dựng cả video lại, thoát 0 (6 phút), `build-manifest.json` ghi, **sha256 `59421b726abc`, 138,9 s, 30,2 MB, không C2PA**; AU-1 -14,5 LUFS, AU-2 -1,1 dBTP, AU-4, VI-1, VI-2, VI-3, TX-3, TX-4 đạt; **còn hai dòng REVIEW cho owner nghe: TX-1 (13 cue đọc nhanh) và TX-2 (17 cue dài).** Đã xem contact sheet 3, 8 và 10. Chưa xem hết 10 tấm, chưa nghe thử âm thanh.
**Bản Anh (VP-003) đã dựng (2026-11-13, owner gửi giọng Anh dài 127 s, ElevenLabs "Nichalia Schwartz - Bright and Friendly", mono mp3):** giọng đổi tên thành `clips/VA-07_voice.mp3` (thay bản 0.4.3), phụ đề làm lại (53 cue, 23 cue bắt đầu đúng chỗ giọng vào, không cue nào lệch quá 0,15 s); bản đồ SC-6 chỉ đất liền và bờ biển do `maps.py` vẽ từ Natural Earth (owner cho phép tải `ne_10m_land` và `ne_10m_coastline`, ghi ở sổ tài nguyên VA-03), `scenes.json` khai `map.layers` và `names` riêng từng ngôn ngữ (`$lang`); thứ tự ô SC-2, khóa camera SC-5 và chuyển động nhẹ SC-1, SC-4 riêng cho tiếng Anh. Kit sửa thêm: dấu gạch dài tách từ (`topknot—the`), test hồi quy. Dựng cả video: thoát 0, **sha256 `17de10e523b2`, 130,9 s, 28,7 MB, không C2PA**, AU-1 -14,0 LUFS, AU-2 -1,2 dBTP, VI-2 đạt; 2 dòng REVIEW chờ owner nghe (TX-1: 4 cue, TX-2: 16 cue). `Publish-Pack.md` viết lại cho bản 0.5.0 (YouTube Shorts và Facebook Reels), `prepublish.py` PP-1 đến PP-13 đạt, riêng PP-11 REVIEW (chưa đăng). Bản Việt dựng lại để bản kê khớp `scenes.json` dùng chung (sha `daa34e504fcf`, cùng chỉ số; file đã đăng TikTok là `59421b726abc`). **Chờ owner:** xem bản Anh trên điện thoại, tải Private, kiểm, chuyển Public, báo link và số phút. Chưa kiểm độc lập bản Anh bằng agent khác. **Rà soát độc lập nhóm V, W xong (2026-11-13):** không chặn; các lỗi thật đã sửa (xem Notes); tiêu chí 2 đã tích; tiêu chí 1 còn bản Anh, gỡ `render_lib.py` và cập nhật `produce-video` cho video chưa chuyển. **Gói đăng (publish-video):** nền tảng bản Việt = TikTok (owner xác nhận 2026-11-13: *"TikTok vẫn làm, nhưng chỉ tiếng Việt"*, đúng D-048; D-046 chỉ bỏ TikTok khỏi kiểm chứng bản tiếng Anh, nên hai quyết định không mâu thuẫn và không cần quyết định mới; bản tiếng Anh vẫn YouTube Shorts và Facebook Reels). Đã soạn `vi/Publish-Pack_vi.md` (caption, ô chọn, bình luận ghim, bảng đối chiếu F-n), ghi hàng kiểm bản dựng sha `59421b726abc` vào `vi/Results.md` §2b (kiểm máy và xem ảnh của người dựng, chưa có kiểm độc lập), sửa `prepublish.py` (nhận gói `_vi`, không có mục YouTube, in chữ Việt trên Windows). `prepublish.py vi --cut <mp4>`: PP-1 đến PP-13 đạt, riêng PP-11 là REVIEW (trạng thái đăng "chưa đăng"). **Owner báo đã đăng TikTok (chat 2026-11-13; link, giờ và số phút chưa báo, giờ đăng không cần ghi); đã ghi vào `vi/Publish-Pack_vi.md` và `vi/Results.md`; đọc số liệu từ 2026-11-20 (`read-channel-results`); khi owner báo link thì ghi link.** (Phần dưới là việc đã giao cho owner trước khi đăng:) xem bản dựng trên điện thoại và nghe TX-1/TX-2; tạo/dùng tài khoản TikTok tiếng Việt; tải lên ở chế độ Riêng tư, kiểm, rồi mới chuyển Công khai (chỉ owner làm); báo link, giờ đăng (giờ Việt Nam, cùng khung giờ các video trước theo D-038, chưa biết khung giờ cụ thể) và số phút. Chưa chắc: giới hạn độ dài bình luận TikTok (đã ghi chú ở gói đăng). Sau khi đăng: ghi link, giờ, sha, phút vào `vi/Results.md`, đọc số liệu sau 7 ngày (`read-channel-results`).
1. Thẻ SC-5 nhỏ (cỡ 38) ở dải dưới (y 0,62; 0,7 bị chồng phụ đề, lint LINT-OVERLAP), không che bảo quan. Xong.
2. Thẻ kết SC-8 theo mẫu CH-9 (cỡ 34, y 0,42), hai ngôn ngữ qua `$lang`. Tên hiện vật bản Việt "BỆ THỜ CÓ ĐỨC PHẬT NGỰ TRÊN NGAI" do trợ lý dịch từ tên Cleveland: **owner chưa xác nhận cách dịch**. Xong, chờ xác nhận.
3. SC-2 (làm lại theo ý owner 2026-11-13, bản camera + ô rọi bị bỏ): hai thẻ Angkor và Mathura cùng ở lại, mỗi thẻ trên nửa ảnh của mình (thẻ Angkor trước đó chỉ sáng khoảng 1 s vì lời đọc "Mathura" ngay giây 2,1); tới "pháp y" nửa Thích Ca chia thành lưới 4 ô (`detail-grid`, mới): pháp y, nhục kế, tai dài, rồi cả pho tượng khi lời gọi "Đức Thích Ca Mâu Ni"; mỗi ô hiện đúng lúc lời nói tới và ở lại, nhãn ở đáy ô. Cụm EN `monastic robes`, `coiled topknot`, `elongated earlobes`, `Shakyamuni` đã có trong `phrases.vi`. Owner duyệt hình (2026-11-13); thêm tiếng `SFX-04` (tick) mỗi khi một ô hiện, mức -22 dB như các cảnh khác. Đã dựng riêng SC-2 (`video-scene`) và gửi owner nghe; **chờ owner nghe**. **Phụ đề bản Việt đã làm lại (owner: chỉnh 5 cue lệch, 2026-11-13):** đo trên giọng thật có 5 cue hiện sớm hay trễ 0,3 đến 0,5 s (cue 4, 12, 17, 27, 34); nguyên nhân ở kit (chia giờ theo số chữ, bỏ qua khoảng nghỉ trong câu), đã sửa (VK-61, `CharShareCaptionSplitter` và `SentenceSpan.pauses`, test hồi quy); chạy lại `video-subtitles --force --accept` ra `vi/clips/VA-07_subtitles_vi.srt` (53 cue, đủ chữ như cũ, đo lại: không cue nào lệch quá 0,15 s; 13 dòng NOTE tốc độ đọc cũ vẫn còn, TX-1 và TX-2 chưa đổi). Đã dựng riêng SC-1, SC-2, SC-3, SC-5 gửi owner xem; bản kê dựng VP-004 vì thế cũ hơn phụ đề. Một tiếng riêng cho ô hiện (đề xuất `SFX-09`, tạo trên ElevenLabs theo D-039, owner tạo) chưa làm: chỉ khi owner muốn tiếng khác tick. Ảnh trên đẩy gần dần suốt cảnh (cỡ 1,8 ở cuối): nếu owner thấy gần quá thì đặt `push` 0,03 cho cả `split-compare` và `detail-grid`.
4. SC-5: camera theo bảo quan, anh lạc, tướng hảo. Cụm EN `crowns`, `jewels`, `perfected wisdom` là cụm gần đúng của kịch bản EN, **cần kiểm lại mốc khi có giọng Anh** (đã chỉnh theo giọng Việt).
Kit (SPEC, USAGE, mô-đun đã cập nhật; chưa commit): VK-58 (`split-compare` nhận `slide`, `push`, `margin`; USAGE ghi `y`, `size`, `dim`, `span`); VK-59 lệnh **`video-scene <dự án> SC-n`** dựng riêng cảnh đã chọn ra clip có tiếng (`SceneSlice`, `TrackCutter`/`FfmpegTrackCutter`); VK-60 hiệu ứng **`detail-grid` chia ô chi tiết** (`DetailGrid`, `GridCell` là kiểu giá trị do owner đồng ý thêm vào danh sách ngoại lệ, chat 2026-11-13; ảnh vàng ``detail-grid`.png`); sửa lỗi `video-make` chết khi in chữ Việt ra tệp trên Windows (`test_regression_vietnamese_findings_print_when_output_is_redirected_on_windows`); hướng dẫn dựng video `use-vidkit` bước 7: owner review cảnh thì gửi ảnh đề xuất trước, chọn rồi chỉ dựng cảnh đổi, cả video chờ lời owner. Bốn mức test xanh (unit 100, module 329, integration 36, regression 11; Linux và CI chưa chạy).
**Còn lại, chờ owner:** (a) `SFX-07` ở thẻ kết: owner nghe bản dựng rồi quyết có nâng từ -16 lên gần -12 không (đo: trung bình -26,5 dB, đỉnh -9,8 dB so với lời -18 dB); (b) ảnh Thích Ca: nếu có thì dùng nguồn mở và ghi vào sổ tài sản trước; (c) xác nhận tên bản Việt của thẻ kết.
Sau mỗi thay đổi hình: `video-frame` xem khung rồi `video-make` VP-004 để bản kê khớp.

