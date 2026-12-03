# vidkit — Clip demo từng hiệu ứng (FX) kèm tiếng động (SFX)

**Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Danh mục hiệu ứng:** [fx/README.md](../../docs/fx/README.md). **Quyết định:** [D-078](../../../../Docs/Decisions/D-078_vidkit-fx-catalog.md).

## At a glance
- **Việc:** 13 clip mẫu, mỗi hiệu ứng một clip 5 giây (`two-layer-card`: 6 giây), dựng bằng chính bộ công cụ, kèm tiếng động của kênh đặt đúng chỗ; `FX-all_reel.mp4` nối cả 13 clip (66 giây) để xem một mạch.
- **Không làm:** đây không phải video của kênh, không có giọng đọc, không đăng ở đâu cả. Chữ trong clip ("00 cm (demo)", "c. 500 BCE (demo text)") là chữ giữ chỗ, không phải dữ kiện.
- **Giới hạn:** bản chỉnh lần 1 (sau nhận xét của owner: thẻ `info-card` không đè nhãn, tuyến `map-journey` cong và máy theo, thước `scale-bracket` ngang và lớn, lề `split-compare` rộng hơn); bản cài đặt đầu tiên của từng hiệu ứng; chưa có ảnh vàng (VK-13), chưa qua rà soát hình ảnh; khổ 720 × 1280, 30 fps, hồ sơ mã hóa `sample`; ảnh lấy từ video 07 (`dong-son-short-sword-2026`, ảnh bảo tàng đã có trong repo).
- **Xong khi:** owner xem và cho biết hiệu ứng nào giữ, sửa, bỏ; chốt mức tiếng động.
- **Chờ:** ý kiến của owner.
- **Tiếp theo:** sửa theo nhận xét, rồi ảnh vàng cho từng hiệu ứng (VK-13).

## 1. Danh sách clip
| Clip | Hiệu ứng | Nên nhìn gì | Tiếng động (giây) |
| :--- | :--- | :--- | :--- |
| `FX-01_micro-push` | Micro push | Đẩy vào chậm và đều trên cả hiện vật | SFX-01 whoosh (0,2) |
| `FX-02_pan-and-tilt-reveal` | Pan and tilt reveal | Máy lia từ cán sang mũi kiếm | SFX-01 whoosh (0,1), SFX-08 chuông xoay (0,6) |
| `FX-03_spotlight` | Spotlight | Cả khung tối đi, chỉ phần cán xanh sáng | SFX-02 chime (1,0) |
| `FX-04_scale-bracket` | Scale bracket | Thước đo ngang mọc dần từ đầu này sang đầu kia dưới thanh kiếm, có mốc hai đầu và nhãn kích thước lớn | SFX-04 tick (1,0 và 1,7) |
| `FX-05_loupe-inset` | Loupe inset | Vòng nhỏ khoanh đúng vùng nào thì vòng lớn phóng to đúng vùng đó (đã kiểm bằng test so điểm ảnh), có đường nối | SFX-04 tick (1,0) |
| `FX-06_split-compare` | Split compare | Hai hiện vật trên và dưới, mỗi bên một chi tiết có chừa lề (không cắt sát), trượt vào từ hai phía | SFX-01 whoosh (0,1), SFX-02 chime (0,8) |
| `FX-07_info-card` | Info card | Thẻ ngữ cảnh trượt lên, nằm dưới nhãn clip (không còn đè) | SFX-05 card (0,9), SFX-04 tick (1,0) |
| `FX-08_map-journey` | Map journey | Tuyến sáng cong vẽ từ Hà Nội qua Thanh Hóa rồi dọc bờ biển xuống phía nam, máy quay đi theo | SFX-03 sóng (0,2), SFX-04 tick (0,9; 1,7; 2,5; 3,2) |
| `FX-09_question-card` | Question card | Thẻ câu hỏi cao trào, vòng sáng đập nhịp | SFX-08 chuông xoay và SFX-02 chime (1,0) |
| `FX-10_two-layer-card` | Two-layer card | Thẻ đóng: tên hiện vật và nguồn, rồi âm kéo dài | SFX-05 card (1,0), SFX-07 linger (1,6) |
| `FX-11_crossfade` | Crossfade | Hiện vật này tan vào hiện vật kia | SFX-01 whoosh (2,2) |
| `FX-12_soft-open` | Soft open | Ảnh tối xuống mức sàn (không đen hẳn) rồi ảnh sau hiện lên | SFX-01 whoosh (2,0), SFX-02 chime (2,6) |
| `FX-13_wipe` | Wipe | Ảnh sau quét vào từ trái, mép mềm | SFX-01 whoosh (2,1) |

## 2. Về tiếng động
Mức của từng tiếng lấy từ danh sách tiếng động của kênh (so với giọng đọc: whoosh −19 dB, chime −20 dB, sóng −27 dB, tick −22 dB, card −16 dB, linger −16 dB, chuông xoay −22 dB). Vì clip không có giọng, tôi lấy giọng đọc có độ lớn trung bình −22 dB làm mốc rồi **nâng thêm 10 dB** để nghe riêng từng tiếng; khi có giọng đọc thật, mức sẽ thấp hơn 10 dB so với ở đây. Độ lớn trung bình của từng tệp được đo bằng `ffmpeg volumedetect` ngày 2026-11-12 (đó là số chuẩn hóa tạm cho bản demo; chuẩn hóa theo giọng thật là yêu cầu VK-23, chưa làm).

## 3. Dựng lại
```bash
cd tools/vidkit
python3 -m vidkit fx-demos --images "<thư mục ảnh video 07>" --sounds Docs/Resources/Audio/SFX --out <thư mục ra>
```
Lệnh nhận `--width`, `--height`, `--workers` (mặc định số nhân trừ một). Mỗi tệp dưới 50 MiB (D-028); tổng cộng các clip khoảng 3,6 MB.
