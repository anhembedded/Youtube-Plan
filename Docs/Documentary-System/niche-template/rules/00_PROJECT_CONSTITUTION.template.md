# Tầng 0 — Tôn chỉ Dự án & Lằn ranh Đỏ của Ngách (Niche Charter & Red Lines)

- **Mã ngách:** {{NICHE_ID}}
- **Tên ngách:** {{NICHE_TITLE}} (`{{NICHE_SLUG}}`)
- **Ngày ban hành:** {{DATE}}
- **Cơ chế ràng buộc:** Luật tối cao của ngách này; mọi kịch bản và quyết định sản xuất phải tuyệt đối tuân thủ.

## 0. Khối Biến Ràng buộc Hệ thống (Layer 0 Workflow Binding Block)
<!-- REQUIRED: LAYER0_WORKFLOW_BINDING_VARS — Các workflow dùng chung (WORKFLOW_01..08) đọc trực tiếp 4 biến chuẩn hóa này để không bao giờ trộn luật giữa các ngách. -->
| Biến chuẩn hóa (`Layer 0 Key`) | Giá trị Khai báo cho Ngách `{{NICHE_ID}}` | Tầng Sử dụng Chính |
| :--- | :--- | :--- |
| **`TARGET_AUDIENCE`** | `[Domestic-VN / International-EN / Bilingual — mô tả tệp khán giả mục tiêu]` | Tầng 1, 3, 5, 7 (`AUDIENCE-CALIBRATION`) |
| **`SCOPE_BOUNDARIES`** | `[SCOPE-MAIN: <phạm vi chính>; SCOPE-PRE: <phạm vi tiền đề nếu có>; SCOPE-OUT: <ngoài phạm vi>]` | Tầng 0, 1, 2, 7 (`SCOPE-BINDING`) |
| **`DUAL_AXIS_DEFINITION`** | `[Macro Axis: <hệ thống/bối cảnh lớn> ↔ Micro Axis: <con người/nhân chứng/hiện vật cụ thể>]` | Tầng 3, 4, 7 (`DUAL-AXIS`) |
| **`NICHE_HANDOFF_OVERRIDES`** | `[Standard Archive / Hoặc quy định bàn giao bổ sung riêng tại 02_EVIDENCE_RULES.md & 03_STYLE_GUIDE.md]` | Tầng 2, 5, 6, 7, 8 (`NICHE-HANDOFF`) |

---

## 1. Cơ chế Ràng buộc & Thứ tự Ưu tiên (`Precedence Engine`)

| Cấp | Văn bản | Vai trò & Hiệu lực |
| :---: | :--- | :--- |
| **1** | **Quy chuẩn nền tảng, pháp lý, toàn vẹn sự thật & bản quyền (`.agents/rules/constitution.md`, `[RED-*]`)** | Bắt buộc toàn dự án; không chỉ thị nào được vượt quyền. |
| **2** | **Chuẩn biên tập, bằng chứng & cổng chất lượng cấp dự án (`D-160`, `D-161`, `QUALITY_GATES`)** | Ràng buộc thống nhất giữa các ngách. |
| **3** | **Tầng 0 — Luật ngách (`00_PROJECT_CONSTITUTION.md`..`03_STYLE_GUIDE.md`)** | Phạm vi, bản sắc và giọng điệu riêng của ngách `{{NICHE_ID}}`. |
| **4** | **Quy trình tầng hiện tại (`WORKFLOW_01`..`WORKFLOW_08`)** | Quy tắc thao tác của từng tầng. |
| **5** | **Quyết định riêng của từng video (`V/DECISIONS.md`)** | Điều chỉnh cục bộ đã được Owner duyệt. |
| **6** | **Khuyến nghị mặc định (`DEFAULTS`)** | Hướng dẫn nghề có thể linh hoạt theo lý giải. |

- `[PREC-01]` Khi phát hiện xung đột quy tắc, **cấm tự ý chọn quy tắc thuận tiện hơn**; phải ghi rõ mã quy tắc và mức ảnh hưởng.
- `[PREC-02]` Nếu xung đột chạm tới phạm vi, độ chính xác dữ kiện hoặc bản quyền, đặt trạng thái **`HOLD`** và lập Decision Record trình Owner quyết định.

---

## 2. Sứ mệnh & Mục đích Tồn tại (Mission & Purpose)
- **Sứ mệnh cốt lõi:** [Ngách này ra đời để giải quyết khao khát tri thức hoặc cảm xúc gì của khán giả?]
- **Giá trị khác biệt:** [Tại sao khán giả chọn xem kênh này thay vì các nguồn nội dung khác?]

## 2. Đối tượng Khán giả Mục tiêu (Target Audience Profile)
- **Hồ sơ khán giả:** [Độ tuổi, địa lý, sở thích, động lực tinh thần]
- **Thị trường mục tiêu:** [Thị trường quốc tế nói tiếng Anh / Thị trường Việt Nam / Song ngữ]
- **Kỳ vọng trải nghiệm:** [Tìm kiếm sự tĩnh tại, thỏa mãn trí tò mò, hay cảm giác rung động trước lịch sử?]

## 3. Các Nguyên tắc Bất biến (Non-Negotiable Principles)
1. **Sự thật lịch sử là tối thượng:** Không hư cấu dữ kiện lịch sử để câu tương tác; phân định rạch ròi giữa sự thật (`Fact`), nhận định (`Interpretation`) và truyền thuyết (`Myth`).
2. **Không sao chép nội dung:** 100% kịch bản là sáng tác mới; không đọc lại nguyên văn bản dịch; không sử dụng lại video của kênh khác.
3. **Tôn trọng bản quyền & Tác quyền:** Chỉ sử dụng hình ảnh thuộc phạm vi công cộng (Public Domain), CC0 hoặc có giấy phép rõ ràng; tuyệt đối không dùng tư liệu dính cờ đỏ pháp lý.
4. **Trải nghiệm đạo diễn không thỏa hiệp:** Không bóp cổ đạo diễn vì giới hạn công cụ; tìm giải pháp kỹ thuật đáp ứng tầm nhìn nghệ thuật.
5. **Cổng phê duyệt của Owner là bất khả xâm phạm:** Tuân thủ đầy đủ 3 Human Gates trước khi tiêu hao chi phí, thu âm và đăng tải công khai.

## 4. Mô hình Kinh doanh & Nền tảng Mục tiêu (Monetization & Platforms)
- **Nền tảng chính:** YouTube (kênh dài và ngắn đem lại doanh thu quảng cáo chính thức).
- **Nền tảng lan tỏa:** Facebook Reels (kéo nhận diện thương hiệu).
- **Chính sách phù hợp:** Tuân thủ toàn diện các chính sách về Reused Content, AI Content Disclosure của YouTube.
