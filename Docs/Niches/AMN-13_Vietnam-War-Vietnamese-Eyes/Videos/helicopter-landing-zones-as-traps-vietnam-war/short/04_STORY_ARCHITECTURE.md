# 04 — Cấu trúc Chuyện kể (Story Architecture)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** How Landing Zones Became Traps for Helicopters in the Vietnam War (`helicopter-landing-zones-as-traps-vietnam-war`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`]
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-17 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0` · `LAST_VALIDATED: 2026-12-17`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất:** [Thứ tự chặng, lý do phù hợp Narrative Engine và trường hợp có phương án khác đáng cân nhắc]
- **Dấu ấn cấu trúc:** [Lựa chọn giữ lại hoặc điều chỉnh theo đề tài]
- **Thời lượng:** [Từ nội dung, nhu cầu quan sát và giọng đọc. Khớp hướng được duyệt và ràng buộc có nguồn.]
- **Phạm vi được phép:** [Phiên bản HG-1, giới hạn QG-2 và điều kiện còn áp dụng.]

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->

<!-- Trường: Phân đoạn · Khung thời gian · Điều người xem hiểu hoặc nhận được · Cầu nối thông tin và hỗ trợ hình/âm nếu cần -->
### [`SEQ-n` hoặc `PHASE-n`]
- **Khung thời gian:** [Bắt đầu – kết thúc]
- **Điều người xem hiểu hoặc nhận được:** [Kiến thức cần trước, điều hiểu thêm, payoff hoặc kết]
- **Cầu nối thông tin và hỗ trợ hình/âm nếu cần:** [Lý do chuyển chặng và cách thể hiện]

## 2. Bảng Phân tích Nhịp Chi tiết 8 Trường mỗi Nhịp (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

<!-- Trường: Beat # · Phân đoạn / Pha · Thời lượng (`Window & s`) · Mô tả Hành động / Nút Thông tin (Không viết lời thoại) · Chức năng Tâm lý · Trạng thái Vòng lặp (`Loop State`) · Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) · Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6/T8`) -->
### `B01`
- **Phân đoạn / Pha:** [ID]
- **Thời lượng (`Window & s`):** `0:00 - 0:20 (20s)` `VO[en; non_vo=4s; available=16s; rate=150 words/min; basis=effective; capacity=40 words; draft=36 words]`
- **Mô tả Hành động / Nút Thông tin:** [Cửa mở và bối cảnh thiết yếu, quan hệ được chứng minh]
- **Chức năng Tâm lý:** [Định hướng / Trình diễn / Đối chiếu]
- **Trạng thái Vòng lặp:** `N/A`
- **Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`):** [Mã nguồn]
- **Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6/T8`):** [ID, loại, mục đích, trạng thái và nhãn nếu cần]

### `B02`
- **Phân đoạn / Pha:** [ID]
- **Thời lượng (`Window & s`):** [Khung giây và VO theo ngôn ngữ, hoặc `VO=N/A`]
- **Mô tả Hành động / Nút Thông tin:** [Điều tiếp theo cần hiểu và phản chứng khi áp dụng]
- **Chức năng Tâm lý:** [Chức năng]
- **Trạng thái Vòng lặp:** [Mã hoặc `N/A`]
- **Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`):** [Mã nguồn]
- **Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6/T8`):** [Nếu dự kiến: spec hoặc `[TECH-REQUEST]`, tầng xác minh, phương án dự phòng]

### Phần còn lại của mục

- **Tốc độ tham chiếu:** [Từng ngôn ngữ/giọng, nguồn đo hoặc nguồn tham chiếu, đơn vị đếm và cơ sở `effective` hoặc `articulation`.]
- **Cách tính:** [Dùng Bước 4 của WORKFLOW_04 cho thời gian không đọc riêng biệt. Lặp nhóm `VO[…]` khi có nhiều ngôn ngữ. Giữ các giá trị ở dạng ước tính trước khi có giọng thật.]

## 3. Kiểm tra tiến triển & cổng QG-4

- **Bàn giao:** [Dẫn beat đưa bối cảnh thiết yếu và phản chứng, phần cần nói ở Tầng 5 và phần cần cho thấy ở Tầng 6. Ghi phụ thuộc, trách nhiệm, điều kiện xác minh và phương án dự phòng vào đây hoặc tại beat tương ứng.]
- **Kết luận:** [Kết quả, phạm vi và điểm cần sửa/chờ nếu có, ghi cùng trạng thái tại `TRACKING.md`.]

Dùng ma trận chuẩn trong `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md`. Ghi kết quả và dẫn chứng cho từng mã.

<!-- Trường: Mã · Kết quả & dẫn chứng -->
- **`[QG4-CRIT-1]`:** [Trình tự, bản sắc, lời hứa và payoff]
- **`[QG4-CRIT-2]`:** [Tám trường, thời lượng và ngân sách lời dẫn]
- **`[QG4-CRIT-3]`:** [Mệnh đề, quan hệ và điểm neo hình ảnh]
- **`[QG4-CRIT-4]`:** [HG-1, kiến thức cần có, bối cảnh và phản chứng]
- **`[QG4-CRIT-5]`:** [Ranh giới giữa cấu trúc, kịch bản và cảnh]
- **`[QG4-CRIT-6]`:** [Lựa chọn cấu trúc, chữ ký và phụ thuộc]
