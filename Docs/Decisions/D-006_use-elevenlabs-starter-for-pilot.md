# D-006 — Dùng ElevenLabs gói Starter để tạo giọng đọc cho video pilot

- **Scope:** Project ([EPIC-001C4](../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md), Gate 3 De-risk)
- **Date:** 2026-11-02
- **Status:** Accepted
- **Decided by:** The owner (*"tôi đã mua elevenlabs, 1.1usd"*, chat 2026-11-02, SRC-50 — bản dịch: *"I have bought ElevenLabs, 1.1 USD"*)
- **Answers:** một phần Q-002 (chi tiêu đầu tiên cho công cụ). Ngân sách hàng tháng vẫn chưa chốt.

| Nhãn (Label) | Ý nghĩa |
| :--- | :--- |
| ✅ Fact | Dữ kiện đã được kiểm chứng từ nguồn định danh kèm ngày kiểm tra |
| 🟢 Owner decision | Quyết định chính thức của chủ dự án (The owner) |

---

## 1. Context (Bối cảnh)
- [Benchmark](../Project-Management/Initiation-phase/Discover/Research/AI-Tools-Benchmark.md) đề xuất ElevenLabs cho giọng đọc (SL-13), chờ owner duyệt.
- Giá niêm yết kiểm tra 2026-11-02: Starter tháng đầu $1, sau đó $6 mỗi tháng, 30.000 credit (Fact, SRC-27).
- Owner đã tự mua gói và báo trong chat khoản $1,1. Chưa có hóa đơn trong repo. Chênh lệch $0,10 so với giá niêm yết chưa được giải thích (có thể là thuế hoặc phí; owner xác nhận từ hóa đơn).

## 2. Decision (Quyết định)
🟢 Dùng ElevenLabs Starter làm công cụ giọng đọc cho video pilot. Giọng đã chọn: **Adam – Distinct, Deep and Engaging** (owner chọn và thử Đoạn 01 cùng Đoạn 02 ngày 2026-11-02, chat và ảnh chụp màn hình).

## 3. Consequences (Hệ quả)
- Chi phí thật đầu tiên của dự án: $1,1 (theo lời owner), ghi vào [S-4 §3](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S4_pilot-assembly-timebox.md).
- **Việc phải nhớ:** gói tự gia hạn thành $6 mỗi tháng sau tháng đầu nếu không hủy (theo giá niêm yết, SRC-27; chính sách gia hạn chưa kiểm tra). Owner quyết định giữ hay hủy sau pilot.
- Kịch bản [S-2 v2](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md) dài 11.045 ký tự (đếm cả khoảng trắng, đo trên văn bản kịch bản). Gói có 30.000 credit; một credit bằng bao nhiêu ký tự chưa kiểm tra, nên chưa biết gói có đủ cho vài lần thử hay không. Quy tắc: không tạo lại cả bài, chỉ tạo lại câu sai (TR-11).
- **Quan sát đầu tiên (owner, 2026-11-02):** owner dán phần Act 0 của kịch bản (958 ký tự, gồm Đoạn 01 và 02 ở S-2 §6) và bấm tạo một lần; công cụ trả về hai bản mẫu (Generation 1 và 2). Số dư credit lúc đầu là khoảng 40.000 (theo lời owner, nhiều hơn 30.000 trong giá niêm yết, lý do chưa rõ), sau đó còn **39.042** (ảnh chụp màn hình). Phép tính: 40.000 − 39.042 = 958, đúng bằng số ký tự đã dán. Vậy **1 ký tự trừ 1 credit** ở model Eleven v4, và hai bản mẫu chỉ bị trừ một lần. Đây là **một phép đo**, và số dư đầu 40.000 là lời owner nhớ, chưa có ảnh chụp trước khi tạo; cần đo lại ở đoạn sau. Mỗi lần tạo tối đa 10.000 ký tự.
- **Quan sát thứ ba (owner, 2026-11-02):** Act 2 có tag, bộ đếm 3.052 ký tự; số dư giảm từ 37.357 xuống 34.305, chênh đúng **3.052**. Ba lần đo liên tiếp cho cùng kết quả: 1 ký tự (kể cả tag) trừ 1 credit ở model Eleven v4. Còn 34.305 credit.
- **Tag bị loại (owner, 2026-11-02):** `[inhales deeply]`, `[sighs]`, `[annoyed]`, và sau đó `[serious]`. Công cụ gỡ tag nằm ở `.github/scripts/strip_voice_tags.py`, danh sách cấm là mảng `BANNED_TAGS` ở đầu tệp.
- **Đánh giá của owner:** giọng Adam đọc ổn; bản Generation 1 được ưa hơn bản 2.
- **Quan sát thứ hai (owner, 2026-11-02, ảnh chụp màn hình):** phần Act 1 có gắn tag giọng đọc (`[somber]`, `[slowly]`, `[thoughtfully]`, `[short pause]`, `[quietly]`, `[firmly]`) dài 1.685 ký tự theo bộ đếm của công cụ; số dư giảm từ 39.042 xuống 37.357, chênh đúng **1.685**. Vậy **tag cũng bị tính như ký tự** (1 ký tự = 1 credit, đo lần thứ hai). Văn bản Act 1 trong S-2 §6 (Đoạn 03 đến 05) dài 1.601 ký tự cộng 4 chỗ xuống đoạn, nên phần tag thêm đúng 80 ký tự (1.685 − 1.605, đã kiểm tra bằng chương trình). Owner nhận xét giọng ổn và tag có tác dụng; bản có tag lưu ở [S-2 §7](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md). Thời gian tạo theo lời owner: dưới 30 giây cho 1.685 ký tự. Bản §2 của S-2 giữ không tag.
- Công cụ ảnh và các công cụ khác vẫn chưa được duyệt.

- **Tiến độ (owner, 2026-11-02):** owner báo đã tạo xong giọng đọc cả bài. Tệp audio nằm trên máy owner, không có trong repo; số phút thao tác chưa được báo.

## 4. Open questions
Hóa đơn thật của khoản $1,1 và chính sách gia hạn; `TODO → De-risk phase`.
