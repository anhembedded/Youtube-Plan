# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`~220s = 3m40s`, `-14 LUFS`, `True Peak <= -1.0 dBFS`)
- **Ngày lập:** 2026-12-03 (`v2.0` khớp `04 v1.1` & `05 v2.0`)
- **Mục tiêu:** Đảm bảo Foley SFX đa lớp và đóng điều kiện `VA-04` (`SRC-557`) trước `HG-2`.

---

## 1. Bảng Danh mục Foley SFX & BGM Cần Tải (`CC0` — `VA-04`, `SRC-557`)

| ID Âm thanh | Beat sử dụng | Mô tả âm thanh | Nguồn tìm kiếm (`CC0` bắt buộc) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| `SFX-01` | `B01` | Tiếng khóa cửa / bước chân nhẹ chuẩn bị ra ngoài | Freesound `CC0` (`footsteps indoor wood`) | ⚪ Cần tải & ghi URL |
| `SFX-02` | `B01–B02` | Tiếng *BUZZ + PING* tin nhắn điện thoại sắc nét | Freesound `CC0` (`phone notification chime`) | ⚪ Cần tải & ghi URL |
| `SFX-03` | `B01–B02` | Tiếng gõ phím laptop nhanh | Freesound `CC0` (`keyboard typing fast`) | ⚪ Cần tải & ghi URL |
| `SFX-04` | `B03` | Tiếng mưa rơi ngoài cửa sổ (chỉ dùng từ `B03`, **không** bật ở `B02`) | Freesound `CC0` (`rain window gentle`) | ⚪ Cần tải & ghi URL |
| `SFX-05` | `B04–B05` | Không khí quán café êm (ly tách chạm nhẹ) | Freesound `CC0` (`coffee shop ambience`, `ceramic cup`) | ⚪ Cần tải & ghi URL |
| `SFX-06` | `B06–B07` | Không khí phố sáng + chợ nghệ thuật ngoài trời rộn ràng nhẹ | Freesound `CC0` (`outdoor market ambience footsteps`) | ⚪ Cần tải & ghi URL |
| `SFX-07` | `B08` | Tiếng gõ cửa gỗ 2 nhịp + *ting* dịu hiện gợi ý sau `7.0s` | Freesound `CC0` (`wooden door knock`) | ⚪ Cần tải & ghi URL |
| `BGM-01` | `B01–B08` | Nhạc nền lo-fi acoustic nhẹ, dễ ngắt nhịp (*ducking* `-18 dB` dưới thoại) | YouTube Audio Library / Freesound `CC0` | ⚪ Cần tải & ghi URL |

## 2. Bản đồ Khoảng lặng (*Silence Map*, `CH-6`)
1. **`0:12.0 - 0:12.6` (`0.6s`):** Ngắt `BGM-01` ngay khi `SFX-02` (*PING!*) vang lên ở đầu `B02`.
2. **`1:29.0 - 1:30.0` (`1.0s`):** Ngắt toàn bộ `BGM-01`, giữ phòng café siêu nhẹ cho *deadpan pause* khi `Cap` nhìn lịch trình của `Gemma` (`B05`).
3. **`3:12.0 - 3:19.0` (`7.0s`):** Khoảng im lặng nền văn phòng nhẹ cho *Free Response / Transfer* (`B08`) trước khi phát câu đáp mẫu của `Cap (Mark)`.
