# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report · `short/vi`)

<!-- SCHEMA: REVIEW_REPORT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (`short/vi`, chuyển thể từ `short/en` và dùng chung Storyboard `short/06_VISUAL_STORYBOARD.md` theo `VD-13`, `VD-14`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm nội bộ ngoài phạm vi châu Á — [`VD-02`](../../DECISIONS.md))*
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (Hội đồng phản biện độc lập thẩm tra gói tiền kỳ `short/vi` trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->
- **Tính độc lập của phiên phản biện:** Thực hiện qua phiên phản biện riêng biệt chỉ đọc (`read-only`), **độc lập về ngữ cảnh (context), cùng mô hình (not independent in model)**. Đánh giá ở **Giai đoạn Ý tưởng (*Idea Stage*)**: chưa có file giọng đọc AI tiếng Việt (`VA-01_voice_vi.wav`) và chưa dựng `.mp4` cuối (`VP-019_vi`), nên nhịp WPM thực tế, phát âm *Tlingit* / *gwálaa*, cắt mốc phụ đề `y=1460` và `c2pa = 0` giữ ở trạng thái `chờ giọng` / `chờ dựng`.

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Toàn bộ 10 beat `B01`–`B10` trong [`05_SCRIPT.md`](05_SCRIPT.md) (Bản `0.2`, `317 từ` / `319 âm tiết`) giữ đúng 100% nhãn `[F-01]`..`[F-06]`, `[I-01]`..`[I-02]`, `[H-01]`, `[U-01]` đối chiếu với [`02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md). Giữ nguyên rào đón `"vỏ trai ánh xanh"` (`F-02`, không suy sang `"abalone"`), `"giám tuyển cho rằng có thể là cá hồi"` (`H-01`), `"nhiều con dao đã đổi vai. Chúng trở thành biểu tượng địa vị"` (`I-01`, không khẳng định dao mất hẳn vai trò chiến đấu), và `"bảo tàng không khẳng định điều đó cho riêng con dao này"` (`U-01`). Bảng `§3a` đủ 13 hàng theo thang bậc quy chuẩn. Sau khi sửa `DEF-VI-02` và `DEF-VI-03`, dòng chân bản đồ `S10` và trục `timeline` `S13` đồng bộ hoàn toàn với `ERR-04` và `B07`.
- **Điểm rủi ro & Bất định:** `U-01` và `H-01` giữ nguyên trạng thái khuyết danh và giả thuyết giám tuyển, không thổi phồng.
- **Kiểm tra ranh giới tâm lý `[RED-03]`:** **Đạt (`0` vi phạm).**

### Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Bản `0.2` thoát dấu vết văn dịch tiếng Anh (`B05`, `B06`, `B08`), dời cụm năm `1916` (`7` âm tiết) khỏi `B02` sang `B07`, thêm nhịp gãy ngắn (`5` và `7` âm tiết ở `B06`, `B08`). Công cụ `check_narration.py --lang vi` đạt `21` câu, **`Total REVIEW rows: 0`** (`NR-1`..`NR-10 PASS`); Unicode NFC sạch, 100% dấu thanh kiểu cũ, `0` chữ số trong lời đọc.
- **Điểm rủi ro (`chờ giọng`):** Kiểm phát âm `Tlingit` (`/ˈklɪŋ.kɪt/`) và `gwálaa` (`/ˈɡwɑːlɑː/`) qua mẫu thử `20 giây` AI trước khi sinh cả bài (`05b_VOICE_PRODUCTION.md` §2).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Dùng chung [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`HG-1`): mở trực diện *Quiet Pattern Interrupt* `0–3s`, hai khoảng lặng `0.8s` (`B02` / `S04`) và `1.5s` (`B08` / `S16`) giữ room tone `SFX-25` `-36 dB`, giữ `CH-16`/`CH-17` và ranh giới `VD-02` (không nhắc `Objects of Asia`). Công cụ `craft_signals.py` ghi `CR-08 JUSTIFIED` (`OPT-4A`).

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Đối chiếu từng chữ `05_SCRIPT.md` vs `05b_VOICE_PRODUCTION.md` §4 (`B01`–`B09`) khớp 1:1; `strip_voice_tags.py` xác nhận `0` thẻ cấm và `0` mã `[F-n]` lọt vào bản TTS; `check_stock.py` exit `0`. Khởi tạo [`VP-019_vi`](../../produce/VP-019_vi/README.md) giữ nguyên bộ khung camera/hiệu ứng `VP-018_en`, Việt hóa chữ trên hình kèm `border_policy: "dashed"` (`D-084`), chạy `--lint-only` `0` lỗi và kiểm khung hình xem trước (đã sửa lỗi rớt chữ đơn `"20"`/`"vật:"` tại `S12` `info-card`, `S17` `question-card`, `S18` `end-card`).

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Đánh giá tổng quan:** **PASS.** Tuân thủ khóa `VD-02` trên [`Publish-Pack.md`](publish/Publish-Pack.md) và [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md); khai báo minh bạch giọng AI và ảnh chụp bảo tàng thật `CC0` (`0%` `T7`, `c2pa = 0`); giữ `D-156` (`BGM -6 dB`, không SFX ở `end-card`).
- **Tình trạng phân loại tư liệu (T1–T6) `[RED-04]`:** 100% hợp lệ (`VA-01`/`VA-01b` `T1-ARCHIVE`, `VA-02`/`VA-02b` `T2-ILLUSTRATIVE`, `map-journey`/`end-card` `T4-EXPLANATORY`).

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí & Biến thể | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `DEF-VI-01` | `short/vi/05b_VOICE_PRODUCTION.md` d.53 (§3) | Production Viability | Minor | Mục §3 vẫn trích câu chốt cũ của Bản `0.1` (`"…định nghĩa hết một hiện vật."`), lệch với Bản `0.2` (`"…về một hiện vật."`). | Người dựng tìm nhầm cụm chữ khi căn mốc `video-retime` `1.5s`. | Sửa d.53 thành `"…về một hiện vật."`. | Không có. | 🟢 Đã sửa |
| `DEF-VI-02` | `short/vi/05_SCRIPT.md` d.87 (`S10`) & `VP-019_vi/scenes.json` | Fact Auditor & Production Viability | Minor | Dòng chân `S10` chưa đồng bộ `ERR-04` (`07_REVIEW_REPORT.md` d.65) và chưa ghi đủ chữ Việt cho `subtitle` / `zones` của `map-journey`. | Lệch chuẩn đối chứng `ERR-04` trên bản đồ `S10`. | Cập nhật dòng chân `S10` thành `"HÌNH TƯỢNG GIA HUY TLINGIT PHẢN ÁNH ĐỜI SỐNG DUYÊN HẢI & HUYẾT THỐNG"` và ghi đủ `subtitle`/`zones` Việt ở cả `05_SCRIPT.md` và `VP-019_vi/scenes.json`. | Thêm 1 dòng đặc tả cho `S10`. | 🟢 Đã sửa |
| `DEF-VI-03` | `short/vi/05_SCRIPT.md` d.103 (`S13`) & d.149 (`§3a`) | Fact Auditor | Minor | Trục `timeline` ở `d.103` còn ghi `"thợ rèn"` (khác `"người thợ"` ở `B07`/`Publish-Pack`), và ghi chú `§3a` d.149 còn trích câu Bản `0.1`. | Lệch từ vựng giữa thẻ `timeline` và lời đọc `B07`. | Đổi `"thợ rèn"` thành `"người thợ"` và đồng bộ trích dẫn `"giám tuyển cho rằng có thể là cá hồi"` ở `§3a`. | Không có. | 🟢 Đã sửa |

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui (Toàn bộ 3 khuyết tật `Minor` `DEF-VI-01`..`DEF-VI-03` đã sửa cục bộ, tái kiểm đạt `🟢 PASS (QG-7)`).
- [ ] **Quay lui về Tầng 2 (QG-2)**
- [ ] **Quay lui về Tầng 3 (QG-3)**
- [ ] **Quay lui về Tầng 4 (QG-4)**
- [ ] **Quay lui về Tầng 5 (QG-5)**

---

## 4. Quyết định Cổng QG-7

<!-- REQUIRED: BOARD_VERDICT -->
- **Kết luận của Hội đồng:** 🟢 PASS — Đủ điều kiện mở Tầng 8 (`VP-019_vi`, dùng chung Storyboard `short/` của bản Anh và đợi file giọng đọc tiếng Việt của Owner).
- **Đại diện Hội đồng phản biện:** Phiên Phản biện Độc lập 5 Vai (context độc lập, cùng mô hình)
- **Ngày ra quyết định:** 2026-11-25

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt gói tiền kỳ `short/vi` (Kịch bản `05_SCRIPT.md` Bản `0.2`, hồ sơ giọng đọc `05b_VOICE_PRODUCTION.md`, dùng chung Storyboard `short/06_VISUAL_STORYBOARD.md` qua `VP-019_vi`; giữ nguyên khóa nội bộ `VD-02`).
- **Ý kiến chỉ đạo của Owner:** *"sau đó tui duyệt luôn, làm bước tiếp nhé, các sẽ dùng story borad như bản tiếng Anh luon"* (chat `2026-11-25`, [`VD-14`](../../DECISIONS.md)) — trợ lý đã dựng sẵn dự án [`VP-019_vi`](../../produce/VP-019_vi/README.md) và dừng tại bước chờ Owner bàn giao file giọng đọc tiếng Việt (`short/vi/clips/VA-01_voice_vi.wav` hoặc `SC-1.mp3`..`SC-9.mp3`) theo `D-055` / `Tier C`.
- **Ngày duyệt:** 2026-11-25
- **Chữ ký Owner:** Nathan Tran
