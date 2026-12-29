# AMN-16 — `audio-director` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho thiết kế âm thanh 4 lớp, ma trận nghe–nhìn, ambience, Foley và nhạc nền của `AMN-16`.

- **Quy chuẩn phong cách, kỹ thuật & tham chiếu gốc:** [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) · giới hạn âm lượng kênh [`pack.json`](../pack.json) (`−14.0 LUFS`, `−1.5 dBTP`, `bed_below_db: [10, 30]`) · chỉ đạo giọng & âm thanh kênh [Voice-Acting-and-Sound-Direction.md](../Channel/Voice-Acting-and-Sound-Direction.md) · kho tham chiếu khung hình [visual-references/README.md](../Channel/visual-references/README.md).
- **Thế giới âm thanh `AMN-16`:**
  - Nguồn âm nhìn thấy trên hình (mưa mái/cửa, phố đêm, tàu điện, tiệc cưới, quán cà phê, bước guốc, lật giấy, nhẫn, then cửa) **phải nghe thấy** hoặc ghi rõ lý do chủ ý giữ lặng.
  - Không dùng nhạc nền kiểu bảo tàng/chiến tranh của ngách khác cho bối cảnh văn học Việt Nam.
  - Giữ yên/kín đáo tuyệt đối tại các vùng `[NO-HUMOR ZONE]` mà kịch bản đánh dấu (room tone nhẹ `−42…−46 LUFS`; chỉ im lặng hoàn toàn tại mốc đen cuối phim nếu kịch bản yêu cầu).
  - Đoạn kết hồi tưởng nhịp nhanh kiểu timelapse: tham khảo mẫu nhạc dâng cảm xúc đúng điểm chuyển cảnh (vd: `BGM-39` trong [BGM/README.md](../../../Resources/Audio/BGM/README.md)).
  - **Đa ngôn ngữ (`VI` / `EN` / `JA`):** giữ thiết kế tách `DM&E` stems (`Dialogue / Music / Effects`) để tái dùng nền `M&E` sạch khi lồng tiếng.
- **Tái sử dụng kho chung & chính sách `Outro`:** mọi nhạc/hiệu ứng lấy từ [BGM/README.md](../../../Resources/Audio/BGM/README.md) và [SFX/README.md](../../../Resources/Audio/SFX/README.md), kiểm chứng đủ file thật trước khi chốt `06b_AUDIO_DESIGN.md`. `AMN-16` hiện **chưa** có `OUTRO-nn` riêng trong [Outro/README.md](../../../Resources/Audio/Outro/README.md) — **cấm** dùng nhầm `OUTRO-01` (thuộc `AMN-8`).
