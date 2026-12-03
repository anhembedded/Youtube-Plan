# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`-14 LUFS`, `True Peak <= -1.0 dBFS`)
- **Ngày lập:** 2026-12-03
- **Mục tiêu:** Nâng cấp mạnh lớp **Foley SFX đa lớp** theo phản hồi `Spike S-2` của Owner, đồng thời đóng điều kiện `VA-04` (`SRC-557`) trước `HG-2`.

---

## 1. Bảng Danh mục Foley SFX & BGM Cần Tải (`CC0` — `VA-04`, `SRC-557`)

| ID Âm thanh | Beat sử dụng | Mô tả âm thanh | Nguồn tìm kiếm (`CC0` bắt buộc) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| `SFX-01` | `B01a` | Tiếng khóa cửa / bước chân nhẹ chuẩn bị ra ngoài | Freesound `CC0` (`footsteps indoor wood`) | ⚪ Cần tải & ghi URL |
| `SFX-02` | `B01b` | Tiếng *BUZZ + PING* tin nhắn điện thoại sắc nét | Freesound `CC0` (`phone notification chime`) | ⚪ Cần tải & ghi URL |
| `SFX-03` | `B02` | Tiếng gõ phím laptop nhanh + tiếng thở dài | Freesound `CC0` (`keyboard typing fast`) | ⚪ Cần tải & ghi URL |
| `SFX-04` | `B03–B04` | Tiếng mưa rơi ngoài cửa sổ + sấm rền rất nhẹ | Freesound `CC0` (`rain window gentle thunder`) | ⚪ Cần tải & ghi URL |
| `SFX-05` | `B05` | Không khí quán café êm (ly tách chạm nhẹ, chuông cửa) | Freesound `CC0` (`coffee shop ambience`, `ceramic cup`) | ⚪ Cần tải & ghi URL |
| `SFX-06` | `B06` | Không khí phố sáng cuối tuần + bước chân vỉa hè | Freesound `CC0` (`morning street birds footsteps`) | ⚪ Cần tải & ghi URL |
| `SFX-07` | `B07` | Tiếng gõ cửa gỗ 2 nhịp + *ting* hiện câu gợi ý | Freesound `CC0` (`wooden door knock`) | ⚪ Cần tải & ghi URL |
| `BGM-01` | `B01–B07` | Nhạc nền lo-fi acoustic nhẹ, dễ ngắt nhịp (*ducking* `-18 dB` dưới thoại) | YouTube Audio Library / Freesound `CC0` | ⚪ Cần tải & ghi URL |

## 2. Bản đồ Khoảng lặng (*Silence Map*, `CH-6`)
1. **`0:12.0 - 0:12.6` (`0.6s`):** Ngắt `BGM-01` ngay khi `SFX-02` (*PING!*) vang lên ở `B01b`.
2. **`2:34.0 - 2:35.0` (`1.0s`):** Ngắt toàn bộ `BGM-01`, giữ phòng café siêu nhẹ trước câu *"No strict plan. Let's just play it by ear."* (`B05b`).
3. **`3:48.0 - 3:52.0` (`4.0s`):** Khoảng im lặng nền nhẹ để người xem tự bật câu ở pha *Participate / Transfer* (`B07`).
