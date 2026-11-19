# Giọng AI: Short "Two Readings, One Report" (en)

- **Giọng:** Chuck Miller, Deep, Raspy, American (ElevenLabs; thiết lập trong tên tệp gốc `pvc_s50_sim75_v4`), tạo 2026-11-19 bởi Owner Nathan Tran.
- **Nguồn lời đọc:** [`Kit-script_short_en.md`](../Kit-script_short_en.md) cột Voice-over, khớp từng chữ với [`05_SCRIPT.md`](../../../short/en/05_SCRIPT.md) bản 0.3.
- **Thứ tự:** các tệp tải về được gán theo giờ tạo (14:21 đến 14:28), cảnh 1 đến 6; **chưa nghe đối chiếu nội dung**: Owner nghe và báo nếu có tệp sai cảnh.
- **Đã làm (2026-11-19):** `video-join-voice` ghép thành [`voice_en.wav`](voice_en.wav) (87,7 giây, gồm khoảng nghỉ giữa cảnh); `video-subtitles` làm [`subtitles_en.srt`](subtitles_en.srt) (một cảnh báo "caption 31,08 s đọc 28,6 ký tự/giây" đã chấp nhận, nghe lại nếu thấy khó đọc); `project.json` đã trỏ `inputs.voice` và `inputs.subtitles` vào hai tệp này. `video-check`: complete; `video-pacing`: không phát hiện.
- **Việc kế tiếp:** khai âm thanh vào `scenes.json`, dựng thử và duyệt (HG-3).

| Cảnh | Tệp | Tạo lúc | Số từ | Dài thật (s) | Cửa sổ kịch bản (s) | Lệch (s) | Tệp gốc (Downloads) | Lời đọc |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| SC-1 | [`SC-1.mp3`](SC-1.mp3) | 14:21:23 | 15 | 7.1 | 7 | +0.1 | `ElevenLabs_2026-11-19T14_21_23_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | A radio message, caught in the dark. “We sacrificed two comrades but all are brave…” |
| SC-2 | [`SC-2.mp3`](SC-2.mp3) | 14:23:14 | 19 | 12.8 | 12 | +0.8 | `ElevenLabs_2026-11-19T14_23_14_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | Night, August 4. American destroyers are firing at radar contacts. A U.S. listening station intercepts a Vietnamese radio message. |
| SC-3 | [`SC-3.mp3`](SC-3.mp3) | 14:25:00 | 29 | 18.2 | 16 | +2.2 | `ElevenLabs_2026-11-19T14_25_00_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | The station’s report reads “two comrades.” The National Security Agency’s version, which reached Washington, reads “two ships.” Historian Robert Hanyok later suggested that version may have combined separate messages. |
| SC-4 | [`SC-4.mp3`](SC-4.mp3) | 14:26:13 | 29 | 14.5 | 13 | +1.5 | `ElevenLabs_2026-11-19T14_26_13_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | In Washington, officials are weighing doubts about the attack. Hanyok wrote that they treated the NSA version as direct evidence. The next day, American planes strike the Vietnamese coast. |
| SC-5 | [`SC-5.mp3`](SC-5.mp3) | 14:27:23 | 44 | 20.0 | 19 | +1.0 | `ElevenLabs_2026-11-19T14_27_23_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | How the word “comrades” changed is unknown. The Vietnamese original and another possible station translation are not in the NSA’s files. Without them, Hanyok wrote, we are left with conjecture. He believed the message likely referred to casualties from fighting two days earlier. |
| SC-6 | [`SC-6.mp3`](SC-6.mp3) | 14:28:36 | 13 | 8.3 | 6 | +2.3 | `ElevenLabs_2026-11-19T14_28_36_Chuck Miller - Deep, Raspy, American_pvc_s50_sim75_v4.mp3` | Both readings remain. The surviving records cannot tell us exactly how they diverged. |

**Tổng các tệp giọng: 81.0 giây** (chưa tính khoảng lặng giữa cảnh và 2 giây lặng ở SC-3); cửa sổ kịch bản 73 giây, tối đa 75 giây. Đây là số đo thật từ giọng; nếu vượt thì dùng thứ tự cắt ở `05_SCRIPT.md` §5 mục 4 hoặc tạo lại cảnh dài với tốc độ nhanh hơn.

**Sau khi ghép:** các cảnh dài 6,6 / 12,2 / 17,7 / 14,1 / 19,4 / 6,9 giây (tổng 76,9 giây, theo `video-pacing`); với khoảng nghỉ giữa cảnh, tệp ghép dài 87,7 giây. Trần 75 giây đã bỏ (Owner: dưới 3 phút là được).

**Bản thử 2 (2026-11-19, sau review độc lập):** `SC-3.mp3` được chèn thêm 1,06 giây lặng giữa câu 1 và câu 2 để khoảng lặng thật là 2,0 giây (B03); bản gốc giữ ở `original/SC-3.mp3`. Ghép lại với khoảng nghỉ giữa cảnh 0,5 giây (`--scene-gap 0.5 --before-last 0.5 --lead 0.3 --end 1.0`): `voice_en.wav` dài 85,8 giây.
