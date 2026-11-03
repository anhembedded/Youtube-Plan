# De-risk — Kế hoạch Thử nghiệm Thực tế (Gate 3)

| Field | Value |
| :--- | :--- |
| Version | 0.6 (In progress) |
| Status | 🟡 Gate 3 đang thực hiện: owner duyệt vụ Bạch Ngân 22/5/2021 (D-005); S-1 v3 là bảng dữ kiện có nguồn (Sourced Draft), chờ owner đối chiếu bản gốc; S-2 đến S-5 đã viết lại cho vụ Bạch Ngân, phải làm lại; không spike nào có vật chứng thật |
| Inputs | [Clarify v1.4](../Clarify/Clarify.md) · [Discover v1.0](../Discover/Discover.md) · [System-Thinking v2.0](../Discover/Frameworks/System-Thinking.md) · [AI-Tools-Benchmark v2.1](../Discover/Research/AI-Tools-Benchmark.md) · [YouTube-Policies-Compliance v1.0](../Discover/Frameworks/YouTube-Policies-Compliance.md) |
| Pilot brief (2026-11-03) | Đã có [Pilot brief](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Pilot-Brief.md) v0.1 gom yêu cầu và đối chiếu S-2, S-3; mâu thuẫn TRF-3 và độ dài đã giải quyết ở D-008 và D-007. Quy trình sản xuất (DL2) viết sau pilot. Việc còn lại ở brief §6 |
| Next step | (1) Owner đã miễn đối chiếu bản gốc (SRC-45); (2) xem video của Fascinating Horror để kiểm tra mức trùng lặp; (3) xem kịch bản S-2 v2 và thiết kế S-3 v2, nghe thử và quyết định có cắt đoạn lặp ý không; (4) owner tạo file thật và bấm giờ cho S-2 đến S-4 |

**Revision history**

| Version | Date | Description |
| :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Khởi tạo tài liệu De-risk Gate 3 sau khi chủ sở hữu dự án phê duyệt nghiệm thu Gate 2 (Discover) |
| 0.3 | 2026-11-02 | Hạ S-1 xuống Inconclusive và S-2, S-3 xuống Blueprint Ready: các "số đo" trước đó là ước lượng của trợ lý AI, chưa có vật chứng. C3 = 14 giờ/tuần được owner xác nhận (SRC-31); chi phí mỗi video là ước lượng cho tới khi C2 được chốt |
| 0.4 | 2026-11-02 | Đối chiếu S-1 với báo chí 2021 (SRC-32..35): bảng dữ kiện mâu thuẫn với nguồn, S-1 chuyển Failed; A4 False; kịch bản S-2 phải viết lại phần sự vụ |
| 0.5 | 2026-11-02 | Owner bỏ vụ Ngao Thái 5/2021 (D-004 thay D-003); đề xuất vụ Bạch Ngân 22/5/2021 có báo cáo điều tra chính thức (S-1 §8), chờ owner duyệt (Q-013) |
| 0.6 | 2026-11-02 | Owner duyệt vụ Bạch Ngân (D-005). Lập S-1 v3: 37 dòng dữ kiện có nguồn (F-15..F-51), kênh YouTube tham khảo; S-1 chuyển Sourced Draft |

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
| [S-1](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md) | **Bảng dữ kiện có nguồn: giải chạy 100 km Hoàng Hà Thạch Lâm, Bạch Ngân, 22/5/2021** (v1–v2 vụ Ngao Thái: [lịch sử](../../../Niches/AMN-1_Extreme-Survival/Videos/ao-tai-2021-dropped/S1_ao-tai-fact-freeze.md)) | R-8, A4, R-1 | Mỗi dòng dữ kiện có nhãn và mã nguồn; số liệu chính khớp giữa báo cáo và ít nhất một nguồn độc lập; mâu thuẫn được liệt kê. | 🟡 Sourced Draft — chờ owner đối chiếu bản gốc |
| [S-2](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md) | **Kịch bản tiếng Anh 3 hồi cho vụ Bạch Ngân (v2) và thông số giọng đọc** | R-1, R-6 | Kịch bản 1.890 từ (ước tính 13,0 phút), có bảng đối chiếu F-nn; chưa có audio, chưa đo LUFS | Blueprint Ready |
| [S-3](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S3_pilot-map-visual.md) | **Ba góc máy bản đồ và sáu cảnh ảnh AI cho vụ Bạch Ngân (v2)** | R-2, C1 | Chưa có clip hay ảnh thật; toạ độ camera còn TODO | Blueprint Ready |
| [S-4](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S4_pilot-assembly-timebox.md) | **Quy trình đo giờ dựng phim và chi phí thật (v2, vụ Bạch Ngân)** | R-3, R-4, C3 | Bảng đo để trống; chưa có số giờ hay số tiền thật | 🟡 Protocol Ready |
| [S-5](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S5_youtube-studio-audit.md) | **Kiểm tra trước khi đăng và rà quét YouTube Studio (v2, vụ Bạch Ngân)** | R-1, R-6, C5 | Kiểm tra từ khóa trên văn bản S-2 v2 đạt (0 từ cấm); kết quả YouTube Studio để trống chờ owner | 🟡 Protocol Ready |

---

## 3. Đề tài Pilot Video: giải chạy 100 km Hoàng Hà Thạch Lâm, Bạch Ngân, 22/5/2021

Owner duyệt vụ này ngày 2026-11-02 ([D-005](../../../Decisions/D-005_approve-baiyin-race-as-pilot.md)), sau khi bỏ vụ Ngao Thái 5/2021 vì tư liệu rời rạc ([D-004](../../../Decisions/D-004_choose-new-pilot-case.md)).
- **Lý do chọn:** có báo cáo điều tra chính thức của tổ điều tra liên hợp tỉnh Cam Túc (Fact, SRC-41, SRC-42, SRC-45), dòng thời gian theo phút, số liệu đo thời tiết và độ cao, và con số 21 người chết thống nhất ở mọi nguồn.
- **Cần lưu ý:** là giải chạy có tổ chức chứ không phải nhóm trekking tự phát; vụ đã có ít nhất bốn video tiếng Anh (S-1 v3 §4), nên cần góc nhìn riêng (R-1, A1).
- **Đầu vào kịch bản:** [S-1 v3](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md), không dùng tên người.

---

## 4. Kế hoạch Triển khai Gate 3 (Next Actions)

1. **S-1 v3:** owner mở bản gốc trên website chính quyền tỉnh (SRC-45) và xác nhận; sau đó S-1 mới là Confirmed.
2. **Kiểm tra trùng lặp:** xem video của Fascinating Horror và ít nhất một kênh khác (S-1 v3 §4), chọn góc nhìn riêng.
3. **S-2:** kịch bản v2 đã viết từ S-1 v3 (Blueprint Ready); owner sinh audio thật, đo LUFS và quyết định có mở rộng kịch bản lên 13 đến 15 phút không.
4. **S-3:** thiết kế v2 đã có (Blueprint Ready); owner đặt toạ độ camera, xuất clip và ảnh thật, bấm giờ.
5. **S-4, S-5:** dựng timeline, bấm giờ thật (so với 14 giờ/tuần của C3), tải bản thử lên YouTube Studio ở chế độ riêng tư.
