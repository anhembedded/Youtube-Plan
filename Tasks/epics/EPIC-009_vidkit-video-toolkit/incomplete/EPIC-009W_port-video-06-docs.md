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
Cập nhật 2026-11-13. **Đã có:** dự án video 06 `VP-003_en` và `VP-004_vi` (`scenes.json` tám cảnh dùng chung, chữ Việt qua `$lang`, `phrases.vi`). **Bản tiếng Việt có giọng thật:** owner đẩy tám clip `vi/clips/SC-1.mp3` đến `SC-8.mp3` (một clip cho mỗi cảnh); lệnh mới `video-join-voice` (VK-54) ghép thành `vi/clips/VA-07_voice_vi.wav` (135,5 s), `inputs.voice` của VP-004 trỏ vào đó; `video-subtitles` làm lại phụ đề (53 phụ đề, năm câu đọc nhanh hơn 20 ký tự mỗi giây được nhận sau khi nghe lại theo quy tắc TX-1: tiếng Việt chưa có ngưỡng kiểm chứng); mốc cảnh theo giọng: SC-1 0–15 s, SC-2 15–35, SC-3 35–50, SC-4 50–64, SC-5 64–100, SC-6 100–110, SC-7 110–122, SC-8 122–139 (kể cả thẻ kết 4 s). Xem thử trên bản sao tạm (không vào repo) với bản đồ khai báo chỉ có đường bờ biển: lint sạch; đã chỉnh thẻ SC-2 và SC-3 (thước dọc), mũi tên SC-7. **Chặn, cần owner:** (1) giọng tiếng Anh cho kịch bản 0.5.0 (`clips/VA-07_voice.mp3` còn là của bản 0.4.3); (2) bản đồ `VA-03` hợp D-022 (ảnh hiện vẽ đường ranh giới giữa các nước và nhãn CAMBODIA, VIETNAM: gói ngách chặn SC-6, `MAP-LAYER`); (3) hàng `VA-02` của sổ tài sản; (4) D-083. **Việc kế tiếp:** có bản đồ mới thì khai lại `map` của SC-6 và `video-make` VP-004 (bản Việt), sau đó VP-003 khi có giọng Anh; rồi rà soát độc lập nhóm V, W, sửa guard và gỡ công cụ cũ theo D-083.

**Guard đỏ có chủ đích (4 phát hiện):** hai bản kê dựng cũ của video 06 (`build-manifest.json`, `vi/build-manifest_vi.json`) còn ghi kịch bản 0.4.3, giọng `.mp3` đã bị gỡ và phụ đề cũ. Chúng chỉ hết đỏ khi video 06 được dựng lại bằng bộ công cụ mới (cần bản đồ hợp D-022) hoặc khi owner chọn phương án D-083; không sửa tay bản kê.

**Cập nhật 2026-11-13 (sau D-084):** biên giới quốc gia được phép ở bản tiếng Việt (`map.layers_allowed_in` trong `pack.json`, VK-17); bản quốc tế vẫn cấm. `VA-03` chọn ảnh theo ngôn ngữ (`$lang`: `_en.jpg` cho en, `VA-03_map-angkor-bienhoa.jpg` cho vi). Hàng `VA-02` ghi `dropped`. **VP-004 (bản Việt) đã dựng bằng `video-make`:** kiểm tra sạch, mp4 ở `produce/VP-004_vi/build/` (không vào Git), bản kê `produce/VP-004_vi/build-manifest.json`; còn ba dòng REVIEW cần nghe/xem lại: AU-4 (bảy khoảng lặng ≥0,8 s là khoảng nghỉ giữa cảnh do `video-join-voice`), TX-1 và TX-2 (phụ đề dài/nhanh). **Việc kế tiếp:** (1) xem 12 contact sheet `build/sheets/` và nghe bản dựng, chỉnh thời điểm thẻ SC-5; (2) owner đưa giọng tiếng Anh và bản đồ chỉ có bờ biển cho `en` (VP-003 vẫn bị chặn ở SC-6); (3) D-083; (4) guard còn đỏ ở hai bản kê cũ của video 06 (`build-manifest.json`, `vi/build-manifest_vi.json`): hết khi chuyển guard sang bản kê của vidkit (D-083 B).

**Cập nhật 2026-11-13 (D-083 duyệt):** guard đã chuyển sang bản kê của vidkit; bốn bản kê cũ của video 06 và 07 đã gỡ nên guard xanh. Còn lại của EPIC: dựng VP-003 (bản Anh) khi có giọng Anh và bản đồ chỉ bờ biển; rà soát độc lập nhóm V, W; gỡ công cụ cũ (C) khi vidkit vẽ được bản đồ.
