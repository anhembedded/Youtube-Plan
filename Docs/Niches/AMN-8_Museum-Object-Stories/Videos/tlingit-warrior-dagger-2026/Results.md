# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm nội bộ ngoài phạm vi châu Á — `VD-02`)*
- **Ngày phát hành đầu tiên:** *(Chưa phát hành — đang giữ khóa nội bộ `VD-02`, chờ Owner nghiệm thu `HG-3` trên điện thoại)*
- **Tập hợp bản dựng:** `short/en` (`VP-018_en`) & `short/vi` (`VP-019_vi`, chuyển thể từ `short/en` theo `VD-13`/`VD-14`)

---

## 0. Bản dựng Kỹ thuật Hiện có (Local Build Inventory)

| Dự án dựng | Tệp xuất bản (`.mp4` cục bộ, `.gitignore`d) | Ngày dựng | Thông số kỹ thuật & QC | Trạng thái |
| :--- | :--- | :---: | :--- | :--- |
| **`VP-018_en`** (`9:16` EN) | `produce/VP-018_en/build/tlingit-warrior-dagger-2026.mp4` | 2026-11-25 | `107.07 s`, `1080×1920 @ 30fps`, `26,991,758 bytes` (`25.74 MiB`), `-14.1 LUFS`, `-1.9 dBTP`, `LRA: 3.9 LU`, `c2pa = 0`, `sha256_12: 3e43c56f4bca`; `BGM -6 dB` (`D-156`), thẻ kết `FX-21` không SFX (`D-156`), `S07` `FX-05` zoom `~2.4×`, `S10` `FX-08` animated & mute-readable; kiểm đủ 9/9 contact sheets | 🟡 Chờ Owner kiểm trên điện thoại (🔴 `HG-3`) |
| **`VP-019_vi`** (`9:16` VI) | `produce/VP-019_vi/build/tlingit-warrior-dagger-2026-vi.mp4` | 2026-11-25 | `111.80 s` (`3,354 frames`), `1080×1920 @ 30fps`, `42,018,486 bytes` (`40.07 MiB`), `-14.4 LUFS`, `-1.3 dBTP`, `LRA: 4.4 LU`, `c2pa = 0`, `sha256_12: a423b27c1345`; `BGM -6 dB` (`D-156`), thẻ kết `FX-21` không SFX (`D-156`), bản đồ `S10` `FX-08` Option A zoom cận + `dashed` (`D-084`), `.srt` rời đổi sang `*_CC_youtube.srt`; kiểm đủ 10/10 contact sheets (lưu ý `P2` nền xám `FX-15` `SC-7` chờ kiểm điện thoại) | 🟡 Chờ Owner kiểm trên điện thoại (🔴 `HG-3`) |

---

## 1. Danh mục Liên kết Xuất bản Công khai (Public URLs)

| Định dạng & Ngôn ngữ | Nền tảng phát hành | Ngày đăng | URL công khai | Ghi chú xuất bản |
| :--- | :--- | :---: | :--- | :--- |
| **Bản ngắn 9:16 (EN)** | Nội bộ (`VD-02`) | — | — | Khóa không đăng lên `@objectsofasia` (`VD-02`) |

---

## 2. Số đo Hiệu quả theo Từng Biến thể (Variant Analytics Snapshots)

### 2.1 Bản ngắn 9:16 — Tiếng Anh (`short/en`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 3s (%) | Xem hết (%) | Tỉ lệ xem/bỏ qua (Viewed vs Swiped) | Bình luận | Chia sẻ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | *(Chỉ đo nếu được Owner mở khóa đăng sau `HG-3`)* | — | — | — | — | — | — |
| **7 ngày** | — | — | — | — | — | — | — |
| **30 ngày** | — | — | — | — | — | — | — |

---

## 3. Ghi nhận Sản xuất & Cải tiến Đã Rút ra từ Vòng Dựng `VP-018_en` (2026-11-25)

- **Kiểm chuẩn giọng AI ElevenLabs v4:** Xác nhận thực tế model `Eleven v4` không nhận SSML `<break>` hay `[pause x.xs]`; phải dùng dấu câu / Audio Tags hợp lệ (`[short pause]`, `[pause]`) + tách clip và căn khoảng lặng chính xác qua `vidkit video-join-voice --scene-gap` (`GUIDE_VOICEOVER_WRITING.md` §4.3, `SRC-153`).
- **Lỗi zoom `FX-05` (`SC-4`) & Lỗi khoảng tiến `span` trên `FX-08` (`SC-5`):** (1) Đặt `FX-05` `size` & `box` quá lớn khiến kính lúp thu nhỏ `0.93×` thay vì phóng đại — đã chỉnh về `box=[1015,585,1185,695]`, `size=0.46` đạt `~2.4×`; (2) `FX-08` `descend_from` chỉ chạy đúng tiến độ nếu `span[1]` đặt bằng thời lượng thực của cảnh thay vì `99.0` (đã cập nhật `[RULE-06-MAP-SELF-EXPLANATORY]` bắt buộc bản đồ tự giải thích không cần voice và luôn có animation).
- **Chuẩn âm thanh mới toàn kênh (`D-156`):** Nâng `bed_default_db` từ `18.0` lên `6.0` (ngang `AMN-13`) và bỏ hoàn toàn `SFX-05`/`SFX-07` ở thẻ kết cuối `FX-21`.
