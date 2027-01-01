# Hồ sơ Tập Mũi Nhọn #1 (`EP01`) — `SC-03`: *Quần trắng bị gọi là đĩ*

> **Chuẩn áp dụng:** [`CH-10`](../../../../Channel/Series-Packaging-and-End-Screen.md) · [`BP-07`](../../../../Channel/visual-references/README.md) · [`D-252`](../../../../../../Decisions/D-252_amn16-series-packaging-and-literary-cinema-standards.md)  
> **Cập nhật:** `2027-01-01` · **Trạng thái:** **Bản cuối `v3` (`+2.0 dB` nhạc, **`BGM-57` Gen Z + `BGM-47` + `SCR-04` living cinema**) đã được chủ kênh chốt (*"chôt,"*, `2027-01-01`)** — chờ chốt tiêu đề/thumbnail công khai và ngày đăng YouTube.

## 1. Nguyên tắc chia tập của chủ kênh

- **Không chia cứng `7` tập:** chủ kênh tự xem `22` video MKV rời và chốt ranh giới các tập sau theo nhịp cảm xúc thật.
- **Chất lượng ưu tiên trên chi phí tín dụng:** tạo thêm lời dẫn/màn hình mới khi cần để mỗi tập đứng độc lập trọn vẹn.
- **Chiến lược phát hành:** đăng trước **tập mũi nhọn** mạnh cảm xúc và gây ức chế/tò mò nhất để kéo người xem đăng ký kênh, không bắt buộc theo thứ tự chương.

## 2. Thông tin khóa Tập #1 (`SC-03`)

| Hạng mục | Nội dung khóa |
| :--- | :--- |
| Cảnh nguồn trong `VP-907_vi` | **`SC-03`** (`08:47 – 13:01`, `526.96–780.51 s`, dài gốc **`04:14`** / `253.6 s`, `92` cue phụ đề) |
| Tên tập (bản chủ kênh chốt) | **`Quần trắng bị gọi là đĩ`** *(nhãn đăng công khai: **`Tập 3`** — chủ kênh cố ý đăng `SC-03` gắn `Tập 3` trước để tạo thảo luận hỏi “Tập 1, 2 đâu?”; chi tiết tiêu đề/thumbnail ở [`Publish-Pack-EP01.md`](publish/ep01/Publish-Pack-EP01.md))* |
| **Hook kết (nguyên văn)** | *"Từ một cái quần trắng ở nhà ông phán đến nhà thổ trong Phố Đèn Đỏ — rốt cuộc, ai mới là người đẩy Huyền đi xa đến thế?"* |
| **CTA kết (nguyên văn)** | *"Đăng ký kênh — để đừng bỏ lỡ phần tiếp theo, nơi những người lớn đứng ra phán xét… mới thật sự lộ mặt."* |
| Ghi chú chính sách phân phối YouTube | Tiêu đề/thumbnail có từ **"đĩ"** (tác phẩm văn học Vũ Trọng Phụng 1936): cần cân nhắc rủi ro hạn chế đề xuất/quảng cáo hoặc giới hạn độ tuổi khi thiết kế tiêu đề hiển thị & thumbnail công khai trước ngày đăng. *(Nội dung trong phim & màn tựa giữ nguyên tên tác phẩm theo duyệt của chủ kênh.)* |

## 3. Cấu trúc dựng (`~4:45–4:50`, `1920×1080`, `bt709`)

1. **Cold Open (`~3.5–5.0 s`):** trích câu thoại cao trào thật `T033` (người cha mắng Huyền vì chiếc quần trắng) trong `SC-03`, cắt tròn câu, không để lọt hình/tiếng `SC-02`.
2. **`EP01_SCR-01` — Màn tựa tập (`2.8 s`):** dòng chữ `VŨ TRỌNG PHỤNG · 1936` / **`LÀM ĐĨ`** / *`Quần trắng bị gọi là đĩ`*. **Nền `v2` chủ kênh tự chọn (`2027-01-01`):** `SC01-KF02_BLK-v2.png` (giữ nguyên nét Huyền ánh đỏ bên trái, chữ căn cân đối ở vùng tối bên phải). **Âm nhạc (`Cách C`):** `BGM-51` dâng thủ công `+7.7 LU` trên nền `SC-03` (`−26.7 LUFS`), không để sidechain đè.
3. **Thân phim — toàn bộ `SC-03` (`4:14`):** dựng native `1920×1080 @ 24 fps` theo `VP-907_vi`, bộ trộn **`stem-v3`** + trần SFX (`7d38c4cb`) + `Option C` + **`BGM-57`** (`03:00.98–03:29.80`, cắt `12.0–40.82 s` cho đoạn bình luận mạng xã hội Gen Z) + nghỉ `0.54 s` + **`BGM-47`** (`03:30.34–04:19.80`, nở ấm câu *áo trắng/giày cao gót*) + nghỉ `0.41 s` → `SCR-04`. Toàn bus nhạc nâng **`+2.0 dB`** so với `v2` theo nghe thử A/B của chủ kênh. Ghép lớp phủ **`EP01_SCR-02`** trong suốt (`RGBA`, `3.8 s`, đặt `x=108..680, y=796..948` né chén trà & nhân vật).
4. **`EP01_SCR-04` — Màn kết Cliffhanger *living cinema* (`20.0 s` chuẩn YouTube End Screen):** giữ khóa tĩnh tuyệt đối (`≤ 0.22 px`) toàn bộ chữ & vùng an toàn **`615×345` / `Ø 294`**, cách thanh tua đáy `144 px`. **Nền `v2` chủ kênh tự chọn:** `SC30-IN03.webp` (đèn dầu thở êm, gương đẩy nhẹ `dx −8 px`, hạt film `35mm`, bụi vàng thưa, `1` vệt sáng đồng quét gạch chân **`XEM PHẦN TIẾP`** tại `271.0–273.0 s`).
   - `0.00–1.00 s`: nghỉ lấy hơi (`BGM-49` `Cách C`).
   - `1.00–8.92 s`: `EP01_HOOK_NEXT_NGUOI_DAN.wav` (`7.92 s`, `M − D = −15.4 dB` ở `v3`).
   - `8.92–9.92 s`: khoảng lặng `1.0 s` (`BGM-49` dâng `−27.6 LUFS` ở `v3`).
   - `9.92–16.80 s`: `EP01_CTA_NGUOI_DAN.wav` (`6.88 s`, `M − D = −15.9 dB` ở `v3`).
   - `16.80–20.00 s`: `BGM-49` dâng đuôi (`−25.9 LUFS` ở `v3`) rồi hạ mượt về im lặng.

## 4. Tài nguyên thoại mới đã hoàn tất (`2027-01-01`)

Thư mục: [`voice/ep01-flagship-sc03-2027-01-01/`](voice/ep01-flagship-sc03-2027-01-01/manifest.json) (`eleven_v4`, `mp3_44100_192` → convert local `44.1 kHz` mono `pcm_s16le`, `NGƯỜI DẪN` `qLk6yIwQI3GT5JfYLzBU`, `stability=0.50`, `similarity_boost=0.78`, `tempo=1.0`, Request Stitching):

| File | Dài (`s`) | `I` (`LUFS`) | `TP` (`dBTP`) | Đối chiếu STT (`scribe_v2`) | Nghe kiểm `1×` |
| :--- | ---: | ---: | ---: | :--- | :--- |
| [`EP01_HOOK_NEXT_NGUOI_DAN.wav`](voice/ep01-flagship-sc03-2027-01-01/EP01_HOOK_NEXT_NGUOI_DAN.wav) | `7.92` | `−18.01` | `−1.78` | Khớp 100%, không lộ thẻ diễn xuất | Chờ chủ kênh nghe cuối |
| [`EP01_CTA_NGUOI_DAN.wav`](voice/ep01-flagship-sc03-2027-01-01/EP01_CTA_NGUOI_DAN.wav) | `6.88` | `−17.96` | `−1.71` | Khớp 100%, không lộ thẻ diễn xuất | Đã duyệt qua bản ghép (*"tốt"*) |

## 5. Kết quả hoàn tất & bước trước khi đăng

- [x] Chủ kênh tự chọn & duyệt thị giác `EP01_SCR-01_title_card_v2.png` (`SC01-KF02_BLK-v2.png`) + `EP01_SCR-04_cliffhanger_endscreen_CLEAN_v2.png` (`SC30-IN03.webp`).
- [x] Bản cuối **`EP01_SC03_QuanTrangBiGoiLaDi_v3_music_plus2dB_1080p.mkv`** (`sha256_12: 72788a036165`, `150.77 MiB`, `280.231 s`, `1920×1080 @ 24 fps`, `bt709`, **`I = −14.0 LUFS`, `LRA = 5.1 LU`, `TP = −1.7 dBFS`**, `0` clip, `93` cue `subrip vie`, `0` cue trên `SCR-01`/`SCR-04`).
- [x] Kiểm định độc lập **`PASS WITH P2`** trên bản `v2` (`5f7ae63d2638`) + **`PASS` delta âm thanh trên bản cuối `v3`** (`72788a036165`, bitstream video/phụ đề khớp 100% SHA-256, `0` lỗi chặn, `0` lỗi cao, `0` clip/click — chi tiết tại [08_FINAL_QC.md](08_FINAL_QC.md)).
- [x] Chủ kênh nghe so A/B `v2` vs `v3 (+2.0 dB nhạc)` và **chốt `v3`** (*"chôt,"*, `2027-01-01`).
- [ ] Chốt tiêu đề/thumbnail công khai (lưu ý từ **"đĩ"** với phân phối YouTube) và đặt nút YouTube Studio theo `GUIDE_v2` khi tải lên.
