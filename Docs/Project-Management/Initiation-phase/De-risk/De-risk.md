# De-risk — Kế hoạch Thử nghiệm Thực tế (Gate 3)

| Field | Value |
| :--- | :--- |
| Version | 0.5 (In progress) |
| Status | 🟡 Gate 3 đang thực hiện: S-1 có bảng dữ kiện nháp chưa đối chiếu nguồn (Inconclusive); S-2 đến S-5 mới có blueprint/protocol, chưa có vật chứng thật. Không spike nào được tính là Confirmed cho tới khi có file thật và số đo thật của owner |
| Inputs | [Clarify v1.4](../Clarify/Clarify.md) · [Discover v1.0](../Discover/Discover.md) · [System-Thinking v2.0](../Discover/System-Thinking.md) · [AI-Tools-Benchmark v2.1](../Discover/AI-Tools-Benchmark.md) · [YouTube-Policies-Compliance v1.0](../Discover/YouTube-Policies-Compliance.md) |
| Next step | Phối hợp cùng chủ sở hữu dự án tạo các file vật chứng thực tế (Audio ElevenLabs, Render Earth Studio, Ảnh AI, Timeline DaVinci) và bấm giờ thực tế |

**Revision history**

| Version | Date | Description |
| :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Khởi tạo tài liệu De-risk Gate 3 sau khi chủ sở hữu dự án phê duyệt nghiệm thu Gate 2 (Discover) |
| 0.3 | 2026-11-02 | Hạ S-1 xuống Inconclusive và S-2, S-3 xuống Blueprint Ready: các "số đo" trước đó là ước lượng của trợ lý AI, chưa có vật chứng. C3 = 14 giờ/tuần được owner xác nhận (SRC-31); chi phí mỗi video là ước lượng cho tới khi C2 được chốt |
| 0.4 | 2026-11-02 | Đối chiếu S-1 với báo chí 2021 (SRC-32..35): bảng dữ kiện mâu thuẫn với nguồn, S-1 chuyển Failed; A4 False; kịch bản S-2 phải viết lại phần sự vụ |
| 0.5 | 2026-11-02 | Owner bỏ vụ Ngao Thái 5/2021 (D-004 thay D-003); đề xuất vụ Bạch Ngân 22/5/2021 có báo cáo điều tra chính thức (S-1 §8), chờ owner duyệt (Q-013) |

---

## 1. Mục tiêu Giai đoạn De-risk (Objectives)

Giai đoạn Khám phá (Gate 2) đã xác lập trên lý thuyết toàn bộ kiến trúc hệ thống, ngách nội dung `AMN-1 (Extreme Survival & Uncharted Disasters)`, bộ công cụ sản xuất đa phương thức và 4 trụ cột tuân thủ chính sách YouTube.

Mục tiêu tối thượng của **Gate 3 (De-risk Phase)** là:
1. **Kiểm chứng thực nghiệm (Empirical Validation):** Chuyển từ nghiên cứu lý thuyết sang sản xuất thực tế **01 Pilot Video hoàn chỉnh (thời lượng 12–15 phút)**.
2. **Đo đạc quỹ thời gian Solo Creator (Clarify C3):** Đo đạc chính xác số giờ lao động thực tế của chủ dự án ở từng mắt xích sản xuất xem có nằm trong giới hạn $\le 14$ giờ/tuần hay không.
3. **Đo đạc chi phí công cụ thực tế (Clarify C2):** Ghi lại chi phí thực tế bỏ ra cho 1 video. Con số ~$6 – $10/video chỉ là ước lượng (e.g.); tiêu chí đạt sẽ được đặt khi owner chốt ngân sách C2 (Q-002).
4. **Kiểm tra rà quét của YouTube:** Tải video lên YouTube Studio (chế độ Riêng tư/Không công khai) để kiểm tra thuật toán Content ID, kiểm tra nhãn AI và bảo toàn Đô la Xanh.

---

## 2. Danh mục 5 Thử nghiệm Kỹ thuật (Technical Spikes: S-1 đến S-5)

Toàn bộ các rủi ro ưu tiên cao nhất (`R-1, R-2, R-3, R-4, R-6, R-8`) được phân bổ vào 5 Spikes độc lập để đo đạc:

| Mã Spike | Tên Thử nghiệm Kỹ thuật (Spike) | Rủi ro liên kết | Mục tiêu đo đạc & Tiêu chuẩn thành công | Trạng thái |
| :---: | :--- | :---: | :--- | :---: |
| [S-1](S1_ao-tai-fact-freeze.md) | **Trích xuất Dữ kiện Hồ sơ Thảm họa Ngao Thái (Ao Tai Traverse 2021)** | R-8, A4 | Trích xuất chuẩn xác 100% tọa độ, độ cao, thời tiết, bệnh lý hạ thân nhiệt; tỷ lệ hallucination = 0%. | 🔴 Failed (vụ cũ); vụ mới đề xuất ở S-1 §8, chờ owner duyệt (Q-013) |
| [S-2](S2_pilot-script-voice.md) | **Biên kịch Kịch bản 3 Hồi & Thuyết minh ElevenLabs** | R-1, R-6 | Tạo kịch bản 2.348 từ chuẩn tài liệu phương Tây (Act 1..3); audio giọng Adam/George đạt chuẩn -14 LUFS. | 🟡 Blueprint Ready — chưa có file audio |
| [S-3](S3_pilot-map-visual.md) | **Dựng Đường bay 3D Google Earth Studio & Visual AI Nghệ thuật** | R-2, C1 | Hoàn thành 3 clip camera bay 3D (dưới 45 phút) + 30 ảnh Midjourney bóng đen/bão tuyết; 0 ảnh báo chí. | 🟡 Blueprint Ready — chưa có clip/ảnh thật |
| [S-4](S4_pilot-assembly-timebox.md) | **Dựng phim DaVinci Resolve & Đo đạc Quỹ thời gian Solo C3** | R-3, R-4, C3 | Khung quy trình 8.5h định mức; chờ owner thao tác trên DaVinci để bấm giờ thực tế. | 🟡 Blueprint Ready |
| [S-5](S5_youtube-studio-audit.md) | **Thẩm định YouTube Studio: Bản quyền, Nhãn AI & Đô la Xanh** | R-1, R-6, C5 | Phác đồ kiểm tra 0 claim, nhãn AI & Green Dollar; chờ file MP4 để upload thu thập vật chứng. | 🟡 Protocol Ready |

---

## 3. Lựa chọn Hồ sơ Thảm họa cho Pilot Video: Vụ án Ngao Thái Xuyên Việt 2021

Để tiến hành thử nghiệm, dự án lựa chọn hồ sơ **"Bi kịch Ngao Thái Xuyên Việt tháng 5/2021" (The May 2021 Ao Tai Traverse Tragedy)** làm đề tài cho Pilot Video số 01:
- **Lý do lựa chọn:**
  1. *Độ kịch tính và bài học sinh tồn kinh điển:* Cung đường tử thần dãy Tần Lĩnh (độ cao 3.767m), bão tuyết ập đến trong vòng 2 giờ vào đầu mùa hè, nhiệt độ rơi từ +15°C xuống -10°C kèm gió giật cấp 9.
  2. *Hiện tượng y khoa dã ngoại điển hình:* Xuất hiện đầy đủ các hiện tượng *Hypothermia (Hạ thân nhiệt)*, *Paradoxical Undressing (Cởi đồ do ảo giác nhiệt)* và *Terminal Burrowing*.
  3. *Tài liệu đối chiếu dồi dào:* Có báo cáo cứu hộ chính thức từ Đội Cứu hộ Lam Thiên (Blue Sky Rescue) và phân tích địa hình chi tiết trên diễn đàn `8264.com` (Fact, SRC-24).
  4. *Độ an toàn bản quyền:* Toàn bộ dữ kiện là sự kiện lịch sử công cộng; toàn bộ hình ảnh tái hiện qua bản đồ vệ tinh dãy Tần Lĩnh và ảnh nghệ thuật bão tuyết.

---

## 4. Kế hoạch Triển khai Gate 3 (Next Actions)

1. **Khởi động Spike S-1:** Lập Bảng Fact Freeze Table đối chiếu chéo số liệu kỹ thuật vụ Ngao Thái 2021 bằng DeepSeek-V3/R1.
2. **Khởi động Spike S-2:** Biên tập kịch bản tiếng Anh 3 hồi bằng Claude 3.5 Sonnet và sinh file âm thanh giọng đọc ElevenLabs.
3. **Khởi động Spike S-3:** Thiết lập template Google Earth Studio và kết xuất bộ ảnh visual Midjourney/Flux.
4. **Khởi động Spike S-4:** Dựng timeline trên DaVinci Resolve và bấm giờ chi tiết từng khâu để chốt số liệu quỹ thời gian `Clarify C3`.

