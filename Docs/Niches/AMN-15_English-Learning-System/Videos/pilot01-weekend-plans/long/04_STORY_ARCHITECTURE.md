# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile B: Long 16:9`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0 (HG-1 PASS)` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất:** Tuyến tính `3` hồi theo thời gian thực (`Tối thứ Sáu 17:55` → `Đêm thứ Sáu` → `Sáng thứ Bảy 10:00`) cộng `1` pha tương tác `POV Transfer` cuối tập (`~255s` = `4m15s`). Khớp trực tiếp *Hybrid: Human Conflict + Transformation* và `5` chức năng giáo dục `SL-04`.
- **Dấu ấn cấu trúc:** Tách nhịp nghe–nhìn (`DS-5`), `3` điểm *Silence Map* (`0.6s`, `1.0s deadpan`, `4.0s Transfer`), và tái sử dụng `3` bối cảnh chính (`10–12` Master Frames) để giữ tải giờ dưới `C3`.
- **Thời lượng:** `~255s` (`4 phút 15 giây`) theo nhịp hội thoại `A2→B1` (~`120–135 từ/phút` tốc độ dễ nghe + khoảng lặng Foley/nhịp nghỉ tự nhiên).
- **Phạm vi được phép:** `HG-1` đã duyệt (`2026-12-03`); điều kiện `VA-04` (Foley SFX `CC0`) khóa trước `HG-2`.

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :--- | :--- | :--- |
| `SEQ-01` | `0:00 - 1:15 (75s)` | Trải nghiệm cú vỡ kèo thứ Sáu (`CK-03` *Something came up*, `CK-04` *Can we take a rain check?*), hiểu thiện chí dời lịch của `Cap` qua visual lịch *Sat 10AM* | Mở ngay bằng cảnh `Gemma` sẵn sàng đi + tin nhắn báo lỗi lúc `17:55`; ngắt nhạc `0.6s` |
| `SEQ-02` | `1:15 - 2:45 (90s)` | Gặp `CK-01` (*I ended up...*), `CK-02` (*It was pretty chill.*) & `CK-05` (*Let's play it by ear.*) tại *The Corner Café* sáng thứ Bảy | Chuyển cảnh mưa tối thứ Sáu (`DiagonalSplit`) sang nắng ấm quán café + `1.0s deadpan pause` |
| `SEQ-03` | `2:45 - 3:40 (55s)` | Củng cố (`Reinforce`) tự nhiên cả `5` cụm trong biến thể kế hoạch cuối tuần mới của hai nhân vật | Hai người chốt đi dạo/xem triển lãm linh hoạt, lồng ghép lại cụm từ không lặp máy móc |
| `PHASE-04` | `3:40 - 4:15 (35s)` | Pha `Participate / Transfer` góc nhìn `POV`: tự bật câu dời hẹn lịch sự trong `4.0s` chờ rồi nhận `1` câu gợi ý mẫu | Khung `POV` đồng nghiệp rủ ăn trưa + đồng hồ `4.0s` yên tĩnh nền nhẹ |

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng & Fuel | Điểm neo Thị giác (`Visual Anchor`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`B01`** | `SEQ-01` | `0:00 - 0:20 (20s)` `VO[en; non_vo=6s; available=14s; rate=125 wpm; basis=effective; capacity=29w; draft=24w]` | `Gemma` háo hức cầm túi kiểm tra đồng hồ `17:55`; chuông tin nhắn reo; chuyển sang `Cap` bên laptop báo lỗi đỏ (`Experience`) | Hook xung đột tức thì | `N/A` | `F-03`, `SF-01` | `VA-02` (`T5`, căn hộ Gemma & góc laptop Cap) + `VA-04` (SFX chuông) |
| **`B02`** | `SEQ-01` | `0:20 - 0:50 (30s)` `VO[en; non_vo=6s; available=24s; rate=125 wpm; basis=effective; capacity=50w; draft=42w]` | `Cap` gọi/nhắn giải thích sự cố bất ngờ (`CK-03`) và xin dời hẹn (`CK-04`); `0.6s` ngắt nhạc lúc tin nhắn tới | Hiểu lý do khách quan, tránh hiểu nhầm từ chối | `N/A` | `F-01`, `F-03`, `I-01` | `VA-02` (`T5`, cận cảnh biểu cảm Cap & bubble) |
| **`B03`** | `SEQ-01` | `0:50 - 1:15 (25s)` `VO[en; non_vo=5s; available=20s; rate=125 wpm; basis=effective; capacity=41w; draft=34w]` | Bong bóng tin nhắn kèm sticker lịch nhảy từ *Fri 6PM* → *Sat 10AM*; `Gemma` thở phào gõ đồng ý (`Discover`) | Xóa bẫy hiểu nhầm `rain check` (`SF-02`) | `N/A` | `F-01`, `I-01`, `SF-02` | `VA-02` (`T5`, overlay lịch + tin nhắn) |
| **`B04`** | `SEQ-02` | `1:15 - 1:55 (40s)` `VO[en; non_vo=8s; available=32s; rate=125 wpm; basis=effective; capacity=66w; draft=56w]` | Khung chéo `DiagonalSplit`: ngoài trời mưa to, `Gemma` mặc đồ ngủ ăn mì xem phim tại nhà (`CK-01`, `CK-02`) | Hài hước nhẹ, hiểu nghĩa `end up` & `pretty chill` | `N/A` | `F-04`, `F-05`, `SF-01` | `VA-02` (`T5`, `DiagonalSplitLayer`) + `VA-04` (SFX mưa) |
| **`B05`** | `SEQ-02` | `1:55 - 2:45 (50s)` `VO[en; non_vo=10s; available=40s; rate=125 wpm; basis=effective; capacity=83w; draft=72w]` | Sáng thứ Bảy tại *The Corner Café*: `Cap` kể tối qua thức muộn nhưng vẫn ổn; `1.0s deadpan` trước khi `Cap` đề xuất giữ lịch mở (`CK-05`) | Tương phản ấm áp + *sitcom timing* | `N/A` | `F-02`, `F-06`, `SF-01` | `VA-02` (`T5`, nền café sáng ấm + `DeadpanHold`) + `VA-04` (SFX café) |
| **`B06`** | `SEQ-03` | `2:45 - 3:40 (55s)` `VO[en; non_vo=10s; available=45s; rate=125 wpm; basis=effective; capacity=93w; draft=78w]` | Hai người rời quán café, nhắc lại tự nhiên các cụm vừa dùng trong bối cảnh chiều thứ Bảy (`Reinforce`) | Củng cố trí nhớ không giảng giải | `N/A` | `F-01..F-05` | `VA-02` (`T5`, phố café nắng) + `VA-04` (SFX chuông cửa, bước chân) |
| **`B07`** | `PHASE-04` | `3:40 - 4:15 (35s)` `VO[en; non_vo=11s; available=24s; rate=120 wpm; basis=effective; capacity=48w; draft=38w]` | Góc nhìn `POV`: đồng nghiệp rủ đi ăn trưa ngay nhưng bàn đầy việc; chừa **`4.0s`** im lặng gợi nhớ rồi phát `1` câu đáp mẫu (`Participate / Transfer`) | Chuyển hóa thụ động → chủ động nói | `N/A` | `F-01..F-03`, `U-01` | `VA-02` (`T5`, khung `POV` + đồng hồ `4.0s`) |

- **Tốc độ tham chiếu:** Giọng `Jessica` & `Mark` ở nhịp `~120–125 từ/phút` (`effective`, phù hợp người học `A2→B1`, `SRC-554`). Tổng dự toán `~344` từ trong `~4m15s`.

## 3. Kiểm tra tiến triển & cổng QG-4

- **Bàn giao:** Layer 5 (`write-script`) viết trọn thoại `Jessica` + `Mark` theo `CH-6` (đặt `[tag diễn xuất]` ngay trước cụm tác động, không đặt tên nhân vật trong `[...]`, không viết lời dẫn Việt); Layer 6 (`write-storyboard`) lập prompt *Master Frame* (`<= 12` khung) và chốt nguồn SFX `CC0` (`VA-04`).
- **Kết luận:** **🟢 PASS (`QG-4`)** — đủ `Sequence Map` + `7` beats 8 cột, không chứa lời thoại kịch bản, khớp `HG-1`.
