# Pilot 01 · Candidate EPIC-044F

Ngày kiểm 2026-12-10 · 720p30 · Chờ Owner xem trên điện thoại.

## Bản xem

- [MP4 toàn tập, có Opening D và phụ đề EN, 7:28,60](pilot01-044f-candidate-with-opening.mp4). SHA-256 `823541f3b43c5cafe250fb9afd10a06dceb8c9b7a5e2eb5db67a0e8f1748a097`.
- [Clip A/B có tiếng, 28,95 s](pilot01-044f-cues-ab.mp4). A trích v2.14 slow-holds, B trích render VP-027 trên cùng cue. Trong clip thứ tự là TR-10, TR-20, TR-24 và Recall 1–5. SHA-256 `861c893c7add5486c9aba39b6596322e5eaf63d4537bf73036dc42b57666604e`.
- Mẫu kiểm 2 fps [phần truyện](pilot01-044f-2fps-story.jpg) và [Recall](pilot01-044f-2fps-recall.jpg). Thời gian trên hình theo timeline từ S04, cộng khoảng 45,42 s khi xem MP4 toàn tập.

## QC

- `video-check`, `video-build --lint-only`, `video-timeline`, `video-frame --info` và `video-make` trên VP-027 đã chạy thành công. Kiểm giải mã đầy đủ của hai MP4. Mix MP4 toàn tập đo **−14,7 LUFS** và **−1,7 dBTP** sau khi khống chế đỉnh khi đóng gói MP4. Voice–script và xem/nghe trên điện thoại là các lượt kiểm riêng còn chờ.
- Chuẩn hóa tên 67 file theo VA, kiểm lại byte từng file, giữ nguyên cột nguồn và giấy phép của 230 dòng. Register đặt ở gốc Pilot để đường dẫn nằm trong phạm vi video của Vidkit. [Register](../../asset-register-long-en.md)
- Candidate giữ nguyên 83 voice clip, 10 SFX, 10 BGM và tổng thời lượng 403,168 s kể từ S04. TR-20 và TR-24 dùng `placement: panel` trên ảnh nguồn chưa đăng ký canvas, vẫn giữ 3,00 s. Pocket dùng 0,86 / 1,20 / 0,94 s. Đã kiểm crop chân tay và mặt ở các trạng thái đầu/giữa/cuối.
- TR-32 mở cả năm đáp án bằng peel 0,30 s tại onset của từng khung đáp án. Điểm đầu che toàn màn hình đáp án, lấy frame quanh lần mở đầu tiên để kiểm. Notebook còn 2,80 s, Summary 22,00 s và End Screen 12,00 s. [Timeline candidate](../../long/en/timeline.candidate-044f.json)
- TR-10 dùng khung hai người, góc theo mắt xuống tách rồi giữ Gemma khi Cap đáp ngoài khung. Thoại và ranh giới đoạn kế được giữ nguyên.

## Phạm vi đang chờ duyệt

- Bản này tích hợp API theo mốc v2.14 và dùng hai góc café mới của TR-10. Cấu hình mới ở TR-09/TR-23 vẫn theo bản mốc trong VP-027. Các thử nghiệm chuyển môi trường khác tiếp tục đối chiếu qua [reel v2.15](../pacing-pass/environment-v2.15/pilot01-v215-environment-review-reel-r3.mp4).
- Take Leo còn thiếu. Giữ candidate riêng và giữ timeline mốc cho tới khi Owner xem clip A/B và bản toàn tập.
