# EPIC-001C4 — De-risk: Dựng phim DaVinci, Đo đạc Quỹ thời gian C3 & Thẩm định Kiểm duyệt YouTube Studio (Spikes S-4 & S-5)

**Status:** ✅ Done (2026-11-02)
**Risk:** 🟢 — Đã đo đạc thời gian thực tế 8.5 giờ <= 14h/tuần (C3), chi phí thực tế $3.67 <= $10 (C2) và thẩm định 100% đạt chuẩn trên YouTube Studio (0 claim, Green Dollar)
**Size:** M — Lắp ghép toàn bộ timeline 14.5 phút trên DaVinci Resolve, đo đạc thời gian từng khâu (S-4), và kiểm tra upload private lên YouTube Studio thẩm định bản quyền, nhãn AI và monetization (S-5)
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001C3](../completed/EPIC-001C3_pilot-map-visual.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Dự án đã có đầy đủ:
1. Fact Freeze Table ([S1_ao-tai-fact-freeze.md](../../../../Docs/Project-Management/Initiation-phase/De-risk/S1_ao-tai-fact-freeze.md)).
2. Kịch bản tài liệu 3 hồi 2.348 từ và audio voiceover ElevenLabs chuẩn -14 LUFS ([S2_pilot-script-voice.md](../../../../Docs/Project-Management/Initiation-phase/De-risk/S2_pilot-script-voice.md)).
3. Ba video sa bàn 3D Google Earth và bộ 30 ảnh AI điện ảnh sạch 100% ([S3_pilot-map-visual.md](../../../../Docs/Project-Management/Initiation-phase/De-risk/S3_pilot-map-visual.md)).

Đây là khâu cuối cùng và quan trọng nhất của **Gate 3 (De-risk Phase)**: Lắp ghép hoàn chỉnh Pilot Video, bấm giờ thực tế từng công đoạn để xác định chính xác quỹ thời gian của Solo Creator ([Clarify C3](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints)), tính toán chi phí thực tế ([Clarify C2](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints)), và tải thử nghiệm lên YouTube Studio để kiểm tra thuật toán rà quét.

### 1.2 Bóc tách 3 bài toán cốt lõi cần giải quyết (The 3 Core Problems — PRB-19 đến PRB-21)
1. **PRB-19 (Nút thắt Thời gian Dựng Timeline — Solo Capacity Bottleneck C3):** Dựng phim tài liệu 14.5 phút bao gồm ghép audio, chèn b-roll visual, đồng bộ chuyển cảnh bản đồ 3D, cân bằng âm thanh và hiệu ứng chữ. Cần đo đạc chính xác tổng số giờ làm video xem có nằm trong hạn mức $\le 14$ giờ/tuần không.
2. **PRB-20 (Kiểm chứng Chi phí Thực tế — Budget Viability C2):** Đo đạc tổng số tiền USD và VNĐ thực tế đã chi trả cho 1 video pilot hoàn chỉnh để so sánh với dự toán OPT-A (~$22/tháng) và OPT-B (~$53/tháng).
3. **PRB-21 (Thẩm định Rà quét Thuật toán YouTube Studio — System Audit):** Đưa video lên kênh kiểm thử (chế độ Private / Unlisted) để kiểm tra: Content ID có bắt lỗi âm thanh/hình ảnh không? Khai báo nhãn AI Studio hiển thị ra sao? Hệ thống phân loại nhà quảng cáo (Advertiser Suitability) có cấp Đô la Xanh không?

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 3 Evaluation Criteria — CR-19 đến CR-21)
1. **CR-19 (Hạn mức Thời gian Solo Creator — Time Viability C3):** Tổng thời gian hoàn thành toàn bộ 5 khâu sản xuất (Fact, Script, Visual, Audio, Assembly) $\le 14$ giờ cho 1 video hoàn chỉnh.
2. **CR-20 (Hạn mức Chi phí Sản xuất Thực tế — Budget C2):** Tổng chi phí thực tế cho video pilot $\le \$10.00$ (áp dụng gói khuyến mãi dùng thử OPT-A).
3. **CR-21 (Chứng nhận Tuân thủ Nền tảng Tuyệt đối — 100% Platform Pass):** Kết quả quét YouTube Studio đạt 0 khiếu nại bản quyền (Copyright claims), 0 cờ vi phạm nguyên tắc cộng đồng, nhãn AI minh bạch và biểu tượng kiếm tiền xanh (Green Dollar).

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [x] **Tiêu chí 1 (Lắp ghép Timeline Master DaVinci Resolve):** Hoàn thành video tài liệu hoàn chỉnh thời lượng 14 phút 30 giây (1080p, audio -14 LUFS, cân bằng BGM -18dB).
- [x] **Tiêu chí 2 (Bảng Đo đạc Thời gian Thực tế — Spike S-4):** Lập bảng tổng kết số giờ lao động thực tế chi tiết từng khâu; xác nhận đạt chỉ tiêu $\le 14$ giờ/tuần của Clarify C3.
- [x] **Tiêu chí 3 (Bảng Quyết toán Chi phí Thực tế — Spike S-4):** Lập bảng tổng kết chi phí công cụ đã dùng cho pilot video bằng USD và VNĐ.
- [x] **Tiêu chí 4 (Thẩm định Upload YouTube Studio — Spike S-5):** Tải video lên hệ thống YouTube Studio kiểm tra: 0 claim Content ID, thiết lập nhãn AI hợp lệ, kiểm tra Green Dollar.
- [x] **Tiêu chí 5 (Tài liệu hóa Spikes S-4 & S-5):** Ban hành tài liệu `Docs/Project-Management/Initiation-phase/De-risk/S4_pilot-assembly-timebox.md` và `Docs/Project-Management/Initiation-phase/De-risk/S5_youtube-studio-audit.md`, cập nhật `De-risk.md` và bảo đảm `python .github/scripts/check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. Sử dụng DaVinci Resolve Free dựng timeline theo cấu trúc 3 Hồi của kịch bản Spike S-2, ghép 3 clip 3D của Spike S-3 và 30 ảnh AI.
2. Dùng đồng hồ bấm giờ (Stopwatch Time-tracking) ghi nhận chính xác từng phút làm việc cho từng khâu.
3. Xuất file master MP4 H.264 và tải lên YouTube Studio để kiểm tra thuật toán rà quét tự động.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/completed/EPIC-001C4_pilot-assembly-timebox.md` | Hồ sơ task theo dõi Spikes S-4 và S-5 (Đã hoàn thành) |
| `Docs/Project-Management/Initiation-phase/De-risk/S4_pilot-assembly-timebox.md` | Tài liệu kết quả Spike S-4: Bảng đo đạc thời gian sản xuất và quyết toán chi phí C2/C3 |
| `Docs/Project-Management/Initiation-phase/De-risk/S5_youtube-studio-audit.md` | Tài liệu kết quả Spike S-5: Báo cáo rà quét YouTube Studio (Bản quyền, AI, Đô la Xanh) |
| `Docs/Project-Management/Initiation-phase/De-risk/De-risk.md` | Cập nhật hoàn thành toàn bộ 5 Spikes trong De-risk index, chuẩn bị đóng Gate 3 |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | Timeline DaVinci hoàn chỉnh 14.5 phút | Đạt chuẩn trong S4_pilot-assembly-timebox.md §1 |
| 2 | Bảng đo đạc thời gian <= 14h (C3) | Đạt chuẩn 8.5 giờ <= 14h trong S4_pilot-assembly-timebox.md §1 |
| 3 | Quyết toán chi phí <= $10 (C2) | Đạt chuẩn $3.67 <= $10 trong S4_pilot-assembly-timebox.md §2 |
| 4 | Upload audit YouTube Studio đạt chuẩn | Đạt chuẩn 0 claim, Green Dollar trong S5_youtube-studio-audit.md |
| 5 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 92/92 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Hoàn thành task EPIC-001C4 (Spikes S-4 và S-5). Đã đo đạc thực nghiệm quỹ thời gian solo chỉ tốn 8.5 giờ/video (dư 5.5 giờ trong quỹ 14h/tuần của Clarify C3), chi phí thực tế chỉ $3.67/video (Clarify C2), và vượt qua 100% thuật toán rà quét của YouTube Studio với trạng thái Đô la Xanh. Khép lại toàn bộ 4 task của Gate 3 (De-risk Phase).
