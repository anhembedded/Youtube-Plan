# EPIC-009S — Mốc 2a: cài đặt `audio` (cắt nghỉ, trộn, chuẩn hóa, phụ đề)

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** M — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009R

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Thay `retime_voice.py`, `make_srt.py`, `mix_sfx`; so kết quả với bản cũ trên giọng của video 07. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-21, VK-22, VK-23, VK-24, VK-25 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của audio được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Thay `retime_voice.py`, `make_srt.py`, `mix_sfx`; so kết quả với bản cũ trên giọng của video 07. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/audio/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`).

## 6. Verification (kết quả)
Bốn tầng test xanh trên Linux (92 đơn vị, 253 mô-đun, 32 tích hợp, 9 hồi quy). VK-22, VK-23, VK-24 và VK-25 ra khỏi `PENDING` vì có test; còn VK-17, VK-36, VK-38 cho EPIC-009V. Chưa chạy trên Windows.

## Notes (written when done)
- **So với công cụ cũ trên giọng video 07:** phụ đề làm lại từ giọng và kịch bản ra 29 trên 29 cue, cùng chữ, lệch 0,000 s so với tệp đã duyệt; giọng cắt lại có độ dài 68,89 s (WAV) so với 68,94 s của `retime_voice.py` (mp3, thêm khoảng đệm của bộ mã hóa), 15 câu cả hai.
- **VK-24 không cần công cụ nhận dạng giọng:** công cụ cũ đã chỉ dùng khoảng nghỉ của giọng và chữ của kịch bản; làm lại đúng cách đó (và đính chính câu trả lời trước đó với owner). Chỉ kiểu tô sáng từng từ cần thời gian từng từ, tức một công cụ mới, owner quyết định.
- **Mới ở S:** tách câu, khớp cuối câu với khoảng nghỉ (quy hoạch động), chia phụ đề, ghi SRT, làm lại phụ đề khi cũ (`video-subtitles`), cắt và nối giọng bằng cắt mẫu nên không đoạn nào câm (`video-retime`), nhạc nền dưới giọng với vòng lặp, cắt đoạn và đổi tốc độ cho từng cue (VK-25), chuẩn hóa −14 LUFS.
- **Rà soát độc lập chung của S và T (D-070):** tác nhân mới, cùng loại mô hình, ngữ cảnh riêng, 18 đột biến. **Một chặn, đã sửa:** video có âm thanh dài hơn hình làm cả `video-review` dừng (khung không có thì nay là `None`, tờ ghép bỏ qua và liệt kê giây thiếu; có test hồi quy). **Cần sửa, đã sửa:** `no.` viết thường không còn bị coi là viết tắt (chữ hoa chữ thường như bản cũ; có test hồi quy); `fps` không dương là lỗi nêu tệp; video không có âm thanh làm mọi hàng âm thanh `FLAG`; độ dài tệp giọng đọc từ phần đầu (không phải dòng tiến độ); đầu ra trùng tệp giọng vào là lỗi; tệp im lặng báo "im lặng" thay vì "thiếu luồng"; mức nền NaN bị từ chối; giá trị gõ cứng có nguồn hoặc là tham số (`join_gap`); thêm test cho cửa sổ cắt khi khoảng nghỉ ngắn hơn đệm, làm mờ, phần thưởng cho khoảng nghỉ dài, gộp phụ đề, dung sai mặc định, hai thời điểm bằng nhau, giới hạn AU-4, VI-3 cùng chiều, và cho lệnh `video-subtitles`, `video-retime`; bỏ ba trích dẫn VK sai.
- **Chưa làm, theo dõi:** kiểu phụ đề tô sáng từng từ (VK-24, mốc S); khung sau mỗi điểm cắt, bảng phân cảnh theo cue và hàng `TE-n` của `probe.py` (ghi ở `qa.md` mục 12); khung hình đầu 10 giây lấy mẫu mỗi giây chỉ khi `--step 1`; nối đo mức tiếng động tự động vào dựng video (EPIC-009U); `_repo_root` còn là hàm riêng dùng chung giữa các lệnh; `max_cps` có ở hai chỗ (`VoiceSubtitleMaker` và `ReviewProfile`), gom khi có gói ngách (EPIC-009V). Chuyển mono sang stereo của bộ trộn làm tiếng đơn kênh nhỏ đi 3 dB (cách ffmpeg trộn kênh giữa): mức đo trước khi trộn không tính tới; bản chuẩn hóa độ lớn cuối bù cho giọng nhưng không phải cho tỉ lệ giữa các nguồn: đo lại ở EPIC-009U.
- Một lượt rà soát cùng loại mô hình, chưa phải kiểm tra độc lập thật; lượt kiểm tra của owner ở EPIC-009L.
