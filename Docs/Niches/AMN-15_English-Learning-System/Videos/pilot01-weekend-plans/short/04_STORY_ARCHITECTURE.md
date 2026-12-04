# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0 (HG-1 PASS)` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất:** Trích tương phản `3` nhịp gọn (`28s`, `1080×1920 @ 24 fps`), độc lập `100%` (`AX-6`), tái sử dụng trực tiếp Master Frame của tập dài (`SEQ-01`).
- **Thời lượng:** `28s` (`~45` từ tiếng Anh tự nhiên).

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :--- | :--- | :--- |
| `SEQ-S1` | `0:00 - 0:12 (12s)` | Cú lật kèo `17:55`: `Gemma` sẵn sàng đi chơi thì `Cap` báo sự cố (`CK-03` *Something came up*) | `0–3s` hook thị giác + SFX khóa cửa & chuông tin nhắn (`BUZZ!`) |
| `SEQ-S2` | `0:12 - 0:28 (16s)` | Lời xin dời hẹn (`CK-04` *Can we take a rain check?*) kèm sticker lịch *Sat 10AM* + nụ cười nhẹ nhõm | `0.8s` ngắt nhạc trước câu chốt + SFX thở phào |

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
| Beat # | Phân đoạn | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng & Fuel | Điểm neo Thị giác (`Visual Anchor`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`BS01`** | `SEQ-S1` | `0:00 - 0:06 (6s)` `VO[en; non_vo=2s; available=4s; rate=125 wpm; basis=effective; capacity=8w; draft=7w]` | `Gemma` cầm túi háo hức soi đồng hồ `17:55`; tin nhắn reo (`BUZZ!`) | Hook chống quẹt `0–3s` | `N/A` | `F-03`, `SF-01` | `VA-02` (`T5`, crop `9:16` từ Master Frame `B01`) |
| **`BS02`** | `SEQ-S1` | `0:06 - 0:14 (8s)` `VO[en; non_vo=2s; available=6s; rate=125 wpm; basis=effective; capacity=12w; draft=11w]` | `Cap` bên laptop báo lỗi đỏ giải thích sự cố (`CK-03`) | Tạo đồng cảm, không ác cảm | `N/A` | `F-03` | `VA-02` (`T5`, `DiagonalSplit` `9:16`) |
| **`BS03`** | `SEQ-S2` | `0:14 - 0:28 (14s)` `VO[en; non_vo=3s; available=11s; rate=125 wpm; basis=effective; capacity=23w; draft=20w]` | `0.8s` ngắt nhạc; `Cap` hỏi dời hẹn (`CK-04`) kèm lịch *Sat 10AM*; `Gemma` bật cười đồng ý | Giải tỏa + hiểu ngay `rain check` | `N/A` | `F-01`, `I-01`, `SF-02` | `VA-02` (`T5`, overlay lịch *Sat 10AM*) |

## 3. Kiểm tra tiến triển & cổng QG-4

- **Kết luận:** **🟢 PASS (`QG-4`)** — đủ `Sequence Map` + `3` beats, không chứa lời thoại kịch bản.
