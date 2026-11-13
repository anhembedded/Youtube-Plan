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
- [ ] 2. Rà soát độc lập cho nhóm task V, W (khép mốc 5): một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/, .agents/skills/produce-video/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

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

**Việc owner giao thêm 2026-11-13 (đang làm dở; làm tiếp theo thứ tự).** Đã xong và đã đẩy: vai chữ của thẻ (`title`, `strong`, `body`, `accent`, dòng `"---"`; VK-56), phụ đề tô sáng đã bật trong `pack.json`, nhạc nền (VK-57: `inputs.music` của hai dự án 06 trỏ `BGM-06_ancient-temple-sunset-take1.mp3`, mức 28 dB dưới giọng), `video-next`, `./vidkit`. Khung hình xem được ở `video-frame`; bước "nhìn trước khi giao" đã thêm vào hướng dẫn `use-vidkit` và `develop-vidkit`. **Cập nhật cuối ngày 2026-11-13: bốn việc hình đã làm xong theo phương án owner chọn** (owner xem bảng so sánh khung hình trước, chọn 1A, 2B, 3B, 4 theo đề xuất). Đã kiểm bằng `video-frame` trên dự án thật (khung 22, 24,6, 25,8, 27,5, 81, 84,6 đến 89,5, 137 s); **Kết quả dựng (2026-11-13, sau khi owner xem các cảnh riêng và đồng ý):** VP-004 dựng cả video lại, thoát 0 (6,0 phút, 4166 khung, 138,9 s), `build-manifest.json` ghi, `video-check` hết lỗi, `check_docs.py` xanh. Bản kê: AU-1 -14,5 LUFS, AU-2 -1,1 dBTP, AU-4 và VI-2 (ảnh đứng yên) hết, các dòng đạt còn lại như cũ; **còn hai dòng REVIEW cho owner nghe: TX-1 (13 cue đọc nhanh hơn 20 ký tự/giây) và TX-2 (17 cue dài hơn 42 ký tự).** Đã xem contact sheet 3 và 10 (lưới 4 ô, phụ đề, bản đồ, thẻ SC-7). Chưa xem hết 10 tấm, chưa xem thẻ kết ở bản dựng thật sau khi đổi, chưa nghe thử âm thanh.
1. Thẻ SC-5 nhỏ (cỡ 38) ở dải dưới (y 0,62; 0,7 bị chồng phụ đề, lint LINT-OVERLAP), không che bảo quan. Xong.
2. Thẻ kết SC-8 theo mẫu CH-9 (cỡ 34, y 0,42), hai ngôn ngữ qua `$lang`. Tên hiện vật bản Việt "BỆ THỜ CÓ ĐỨC PHẬT NGỰ TRÊN NGAI" do trợ lý dịch từ tên Cleveland: **owner chưa xác nhận cách dịch**. Xong, chờ xác nhận.
3. SC-2 (làm lại theo ý owner 2026-11-13, bản camera + ô rọi bị bỏ): hai thẻ Angkor và Mathura cùng ở lại, mỗi thẻ trên nửa ảnh của mình (thẻ Angkor trước đó chỉ sáng khoảng 1 s vì lời đọc "Mathura" ngay giây 2,1); tới "pháp y" nửa Thích Ca chia thành lưới 4 ô (FX-16, mới): pháp y, nhục kế, tai dài, rồi cả pho tượng khi lời gọi "Đức Thích Ca Mâu Ni"; mỗi ô hiện đúng lúc lời nói tới và ở lại, nhãn ở đáy ô. Cụm EN `monastic robes`, `coiled topknot`, `elongated earlobes`, `Shakyamuni` đã có trong `phrases.vi`. Owner duyệt hình (2026-11-13); thêm tiếng `SFX-04` (tick) mỗi khi một ô hiện, mức -22 dB như các cảnh khác. Đã dựng riêng SC-2 (`video-scene`) và gửi owner nghe; **chờ owner nghe**. **Phụ đề bản Việt đã làm lại (owner: chỉnh 5 cue lệch, 2026-11-13):** đo trên giọng thật có 5 cue hiện sớm hay trễ 0,3 đến 0,5 s (cue 4, 12, 17, 27, 34); nguyên nhân ở kit (chia giờ theo số chữ, bỏ qua khoảng nghỉ trong câu), đã sửa (VK-61, `CharShareCaptionSplitter` và `SentenceSpan.pauses`, test hồi quy); chạy lại `video-subtitles --force --accept` ra `vi/clips/VA-07_subtitles_vi.srt` (53 cue, đủ chữ như cũ, đo lại: không cue nào lệch quá 0,15 s; 13 dòng NOTE tốc độ đọc cũ vẫn còn, TX-1 và TX-2 chưa đổi). Đã dựng riêng SC-1, SC-2, SC-3, SC-5 gửi owner xem; bản kê dựng VP-004 vì thế cũ hơn phụ đề. Một tiếng riêng cho ô hiện (đề xuất `SFX-09`, tạo trên ElevenLabs theo D-039, owner tạo) chưa làm: chỉ khi owner muốn tiếng khác tick. Ảnh trên đẩy gần dần suốt cảnh (cỡ 1,8 ở cuối): nếu owner thấy gần quá thì đặt `push` 0,03 cho cả FX-06 và FX-16.
4. SC-5: camera theo bảo quan, anh lạc, tướng hảo. Cụm EN `crowns`, `jewels`, `perfected wisdom` là cụm gần đúng của kịch bản EN, **cần kiểm lại mốc khi có giọng Anh** (đã chỉnh theo giọng Việt).
Kit (SPEC, USAGE, mô-đun đã cập nhật; chưa commit): VK-58 (FX-06 nhận `slide`, `push`, `margin`; USAGE ghi `y`, `size`, `dim`, `span`); VK-59 lệnh **`video-scene <dự án> SC-n`** dựng riêng cảnh đã chọn ra clip có tiếng (`SceneSlice`, `TrackCutter`/`FfmpegTrackCutter`); VK-60 hiệu ứng **FX-16 chia ô chi tiết** (`DetailGrid`, `GridCell` là kiểu giá trị do owner đồng ý thêm vào danh sách ngoại lệ, chat 2026-11-13; ảnh vàng `FX-16.png`); sửa lỗi `video-make` chết khi in chữ Việt ra tệp trên Windows (`test_regression_vietnamese_findings_print_when_output_is_redirected_on_windows`); hướng dẫn dựng video `use-vidkit` bước 7: owner review cảnh thì gửi ảnh đề xuất trước, chọn rồi chỉ dựng cảnh đổi, cả video chờ lời owner. Bốn mức test xanh (unit 100, module 329, integration 36, regression 11; Linux và CI chưa chạy).
**Còn lại, chờ owner:** (a) `SFX-07` ở thẻ kết: owner nghe bản dựng rồi quyết có nâng từ -16 lên gần -12 không (đo: trung bình -26,5 dB, đỉnh -9,8 dB so với lời -18 dB); (b) ảnh Thích Ca: nếu có thì dùng nguồn mở và ghi vào sổ tài sản trước; (c) xác nhận tên bản Việt của thẻ kết.
Sau mỗi thay đổi hình: `video-frame` xem khung rồi `video-make` VP-004 để bản kê khớp.

