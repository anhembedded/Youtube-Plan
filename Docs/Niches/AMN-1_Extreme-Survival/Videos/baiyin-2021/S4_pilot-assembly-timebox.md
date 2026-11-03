# S-4 — Dựng phim pilot, đo quỹ thời gian solo (C3) và chi phí thật (C2), vụ Bạch Ngân 2021

> **Phiên bản 2 (2026-11-02).** Bản 1 có bảng "thời gian thực tế" 8 giờ 30 phút và bảng "chi phí đã giải ngân" 3,67 USD cho vụ Ngao Thái. Cả hai là ước lượng của trợ lý, chưa ai dựng phim hay trả tiền, nên đã gỡ. Bản này là **quy trình đo cùng các bảng để trống**; con số duy nhất được phép điền là số owner tự đo hoặc lấy từ hóa đơn.

- **Linked risk:** R-3 (nghẽn thời gian solo), R-4 (ngân sách công cụ), C2 (ngân sách), C3 (14 giờ/tuần), A3 (sản xuất nằm trong quỹ thời gian)
- **Question:** Một video pilot của kênh, từ kịch bản [S-2 v2](S2_pilot-script-voice.md) và tư liệu [S-3 v2](S3_pilot-map-visual.md), mất bao nhiêu giờ làm việc của owner và bao nhiêu tiền thật?
- **Success rule:** tổng giờ owner tự bấm cho mọi khâu ở §2 **không vượt 14 giờ** (một tuần làm việc theo C3), và mọi khoản tiền có hóa đơn (khoản đầu tiên, $1,1 cho ElevenLabs, mới là lời owner). Ngưỡng chi phí do owner đặt ở C2 (Q-002 chưa chốt), nên chưa có ngưỡng đạt/không đạt cho tiền, chỉ có số thật.
- **Failure rule:** nếu tổng giờ vượt 14 → cắt bớt trước khi thêm công cụ: bỏ Interlude và đoạn nối ở Act 4 của S-2 (khoảng 300 từ, chưa thêm dữ kiện nào), giảm số ảnh AI. Ghi lại phần nào bị cắt.
- **Timebox:** không có; thời gian chính là thứ cần đo. Owner dừng đo khi file MP4 hoàn chỉnh đã xuất.
- **Thuộc Task:** [EPIC-001C4](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md) | **Gate:** De-risk (Gate 3)

---

## 1. Điều kiện bắt đầu

Việc mua gói, tạo tài khoản và chọn công cụ là quyết định của owner. Danh sách đầu vào:

| Đầu vào | Ở đâu | Tình trạng (2026-11-02) |
| :--- | :--- | :--- |
| Dữ kiện có nguồn | [S-1 v3](S1_baiyin-fact-freeze.md) | Sourced Draft, owner miễn đối chiếu bản gốc |
| Kịch bản tiếng Anh | [S-2 v2 §2](S2_pilot-script-voice.md) | Blueprint Ready, 1.890 từ |
| Ba clip bản đồ và sáu ảnh | [S-3 v2](S3_pilot-map-visual.md) | Chưa tạo; toạ độ camera còn TODO |
| Giọng đọc | ElevenLabs Starter, owner đã mua ([D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)) | Chưa tạo audio |
| Phần mềm dựng | DaVinci Resolve bản Free | Có bản Free (SRC-30); chưa kiểm chứng đủ cho -14 LUFS |

---

## 2. Cách đo thời gian

1. Owner dùng đồng hồ bấm giờ của điện thoại; **bấm khi bắt đầu thao tác thật, dừng khi nghỉ** (không tính thời gian chờ render nền).
2. Mỗi khâu một lần bấm; ghi **số phút**. Làm lại khâu thì cộng dồn và ghi chú "làm lại".
3. Ghi riêng thời gian chờ máy (render, tạo audio) để biết có thể chạy nền không.
4. Không điền số ước tính vào cột "phút thực tế". Chưa làm thì để trống.

| Khâu | Việc cụ thể | Phút thực tế (owner) | Chờ máy (phút) | Ghi chú |
| :--- | :--- | :---: | :---: | :--- |
| 1 | Đọc lại S-1 v3 và S-2 v2, sửa câu sai nếu có | | | |
| 2 | Tạo giọng đọc (có thể theo từng câu để tránh tạo lại cả bài) | 17 | dưới 1 | Owner tự ước, 2026-11-02: 5 phút tạo cả bài và 12 phút nghe lại toàn bộ để kiểm tra. Chờ máy: dưới 30 giây mỗi lần tạo theo lời owner |
| 3 | Dựng ba clip bản đồ theo S-3 v2 §1 | | | |
| 4 | Tạo và chọn sáu ảnh theo S-3 v2 §2 | | | |
| 5 | Lắp timeline: giọng, bản đồ, ảnh, nhạc nền, phụ đề | | | |
| 6 | Chỉnh âm thanh, đo độ ồn, xuất MP4 | | | |
| 7 | Kiểm tra lần cuối theo [S-5 v2](S5_youtube-studio-audit.md) §1 | | | |
| **Tổng** | | | | So với C3: 14 giờ = 840 phút. Mới có khâu 2 (17 phút); các khâu khác để trống |

Từ tổng này, owner kết luận hai điều: video đầu mất bao lâu, và video thứ hai ước mất bao lâu (sau khi biết khâu nào chậm). Chỉ số của video thứ hai là ước tính của owner, ghi nhãn Assumption.

---

## 3. Chi phí thật

Điền từ hóa đơn hoặc màn hình thanh toán. Giá niêm yết đã kiểm tra nằm ở [Benchmark](../../../../Project-Management/Initiation-phase/Discover/Research/AI-Tools-Benchmark.md) (SRC-27, SRC-29, SRC-30, SRC-48, SRC-49); đó là giá tham chiếu, không phải chi phí đã trả.

| Hạng mục | Gói đã chọn | Số tiền thật (USD) | Chứng từ | Ghi chú |
| :--- | :--- | :---: | :--- | :--- |
| Dịch và trích xuất dữ kiện | | | | |
| Viết hoặc rà soát kịch bản | | | | |
| Giọng đọc | ElevenLabs Starter (D-006) | 1,10 (theo lời owner, SRC-50) | chưa có hóa đơn trong repo | Lần thử đầu: 958 ký tự trừ 958 credit (D-006); số dư còn 39.042, ghi tiếp số dư sau mỗi đoạn |
| Bản đồ 3D (Earth Studio) | | | | |
| Ảnh AI | | | | |
| Phần mềm dựng | | | | |
| **Tổng** | | | | So với C2 khi owner chốt (Q-002) |

---

## 4. Kết quả và đánh giá

- **Đã làm (bản giấy):** quy trình đo, bảng ghi trống, điều kiện bắt đầu, quy tắc cắt khi vượt 14 giờ.
- **Số đo thật:** mới có khâu 2 (giọng đọc): 17 phút theo ước tính của owner (5 tạo + 12 nghe lại). Các khâu khác chưa có. Không có số giờ hay số tiền nào trong tệp này là số đo.
- **Rủi ro biết trước:** chưa chọn và chưa mua công cụ nào; toạ độ camera còn TODO; DaVinci Free chưa thử với yêu cầu âm thanh.
- **Verdict:** **PROTOCOL READY.** Chỉ chuyển sang Confirmed khi owner điền hai bảng ở §2 và §3 bằng số thật và có file MP4 hoàn chỉnh.
