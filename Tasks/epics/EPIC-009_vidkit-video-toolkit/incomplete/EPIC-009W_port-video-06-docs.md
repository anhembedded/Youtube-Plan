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
