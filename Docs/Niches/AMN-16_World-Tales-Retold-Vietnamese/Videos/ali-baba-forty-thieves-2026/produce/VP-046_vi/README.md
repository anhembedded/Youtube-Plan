# VP-046_vi · Ali Baba Short Rev 3 Final

[timeline.json](timeline.json) là timeline dựng của [storyboard Rev 3](../../short/vi/06_VISUAL_STORYBOARD.md). Nó chứa 31 trạng thái của 7 trang, gồm toàn khung, ô nối tiếp và montage. Mỗi ô đọc trực tiếp ảnh đã đăng ký trong [05_SCRIPT](../../short/vi/05_SCRIPT.md). Khung AX15 dùng ảnh đã sửa tay Cassim. Các ô xuất hiện dần dùng `comic-panel` trượt trong vùng cắt 8 frame. Một số cảnh có chuyển động khung nhẹ. AX08 đứng yên khi chuyển từ S08 sang S09.

Timeline giữ mốc của 22 câu thoại, 4 SFX, 9 cue không gian và 2 đoạn BGM. VidKit trộn lại các track này và tạo phụ đề từ chữ của clip thoại. Mốc âm thanh đã đối chiếu từng cue với timeline Rev 2.

Từ gốc repo trên Windows, dùng lệnh sau để dựng lại.

```powershell
$p = 'Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/produce/VP-046_vi'
./vidkit.cmd video-timeline $p
./vidkit.cmd video-build $p --lint-only
./vidkit.cmd video-make $p --quality final --workers 4 --encoder cpu
```

VidKit ghi `build/ali-baba-forty-thieves-2026-trailer-cassim-rev3-final.mkv`, phụ đề rời và tờ ghép QC. [Bản duyệt MP4 540 × 960](../../short/vi/preview/rev3/Rev3-art-review-80s.mp4) lưu bước đối chiếu trước khi chuyển sang dựng JSON.

## Kiểm bản dựng trước khi sửa ba điểm ở review 1 fps

- `video-timeline`, `video-build --lint-only` và `video-make --quality final` thoát 0. [Manifest](build-manifest.json) ghi đầu vào và đầu ra. Đã giải mã hết MKV và xem cả 7 tờ khung, gồm 81 mẫu. MKV có 2.421 khung ở 1080 × 1920, 30 fps, timeline dài 80,70 s. SHA-256 `85e1b5f9b33e81beec6cc6d3477fc56c89481c019fe6e350c15ce335c84e23db`.
- Âm lượng tích hợp −14,5 LUFS, đỉnh −1,2 dBTP. So WAV stereo 48 kHz sau trộn với Rev 2, phần sai khác thấp hơn tín hiệu gốc 124,5 dB RMS. `video-sound` báo 6 vùng nhạc dưới ngưỡng gói và khoảng lặng có chủ ý SIL-01 tại 43,8–44,6 s.
- VidKit ghi `REVIEW` cho các nhịp giữ hình VI-2 và 6 dòng trong 33 cue phụ đề rời dài hơn ngưỡng TX-2. DL-4, DL-5, VO-1 và kiểm điện thoại vẫn cần nghiệm thu người xem.

## Kiểm bản Final

- `video-timeline`, `video-build --lint-only`, `video-make --quality final` và giải mã hết MKV đều thoát 0. [Manifest](build-manifest.json) ghi đúng tệp Final 1080 × 1920, 30 fps, 2.421 khung, 80,70 s và 23.909.678 byte. SHA-256 `72cf3290dca4afdc5c777b7f6b32ced649067ffccb4cfe47bcf9080a9c451e98`.
- [Đã kiểm lại các điểm sửa ở 1 fps](../../short/vi/08_REV3_FRAME_REVIEW.md#kiểm-lại-sau-sửa-trên-rev-3-final). Bảng trước/sau nằm tại `build/rev3-final-review/before-after.jpg`. 37 mốc thoại, SFX, âm nền và nhạc giữ nguyên. WAV mix, luồng AAC và phụ đề SRT rời đều trùng từng byte với bản duyệt Rev 3.
- AU-1 và AU-2 đạt với −14,5 LUFS và −1,2 dBTP. VI-1 và VI-3 đạt. VidKit vẫn đánh dấu 7 nhịp giữ hình VI-2, khoảng lặng SIL-01 và 6 dòng SRT rời ở TX-2. DL-4, DL-5, VO-1 và nghiệm thu điện thoại vẫn mở.
