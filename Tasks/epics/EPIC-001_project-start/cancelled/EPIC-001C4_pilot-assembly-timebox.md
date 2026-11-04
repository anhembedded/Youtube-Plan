> **Cancelled 2026-11-04:** De-risk của AMN-1, ngách đã bỏ ([D-011](../../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)). Tư liệu giữ ở `Docs/Niches/AMN-1_Extreme-Survival/`.

# EPIC-001C4 — De-risk: Dựng phim DaVinci, Đo đạc Quỹ thời gian C3 & Thẩm định Kiểm duyệt YouTube Studio (Spikes S-4 & S-5)

**Status:** ❌ Cancelled (2026-11-04)
**Risk:** 🔴 — Cần chủ sở hữu dự án thực thi lắp ghép trên máy thực tế để đo đạc chính xác số giờ lao động (C3) và hóa đơn công cụ (C2), tránh ngộ nhận số liệu ước tính trên lý thuyết
**Size:** M — Hướng dẫn và phối hợp cùng solo owner lắp ghép video pilot trên DaVinci Resolve, ghi nhận số giờ thật và upload file MP4 lên YouTube Studio kiểm tra
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001C3](EPIC-001C3_pilot-map-visual.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Dự án đã chuẩn bị đầy đủ 3 gói tài nguyên đầu vào:
1. Fact Freeze Table ([S1_baiyin-fact-freeze.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md) (vụ Bạch Ngân, S-1 v3)).
2. Toàn văn kịch bản tài liệu 3 hồi 1.890 từ (S-2 v2) ([S2_pilot-script-voice.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md)).
3. Ba thông số camera Google Earth Studio và 6 catalog prompt visual AI ([S3_pilot-map-visual.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S3_pilot-map-visual.md)).

Tuy nhiên, đây mới là **nguyên liệu và hướng dẫn trên tài liệu (Blueprints)**. Để Gate 3 (De-risk) có giá trị thực nghiệm thật sự chứ không phải là báo cáo giả lập trên giấy, chủ dự án và hệ thống cần phối hợp thực hiện các thao tác vật lý trên máy tính: xuất audio thật, kết xuất ảnh/video 3D thật, đưa vào timeline DaVinci Resolve để bấm giờ thật (C3), và tải file MP4 lên YouTube Studio thật để kiểm tra Content ID.

### 1.2 Bóc tách 3 bài toán cốt lõi cần giải quyết (The 3 Core Problems — PRB-19 đến PRB-21)
1. **PRB-19 (Đo đạc Đồng hồ Bấm giờ Thao tác Thực tế của Owner — C3 Reality Check):** Thời gian dựng timeline thực tế phụ thuộc vào kỹ năng thao tác phần mềm của solo owner trên DaVinci. Phải bấm giờ thực tế xem owner mất bao nhiêu tiếng để hoàn thành 1 video.
2. **PRB-20 (Chi phí Thanh toán Thực tế từ Thẻ của Owner — C2 Expense Audit):** Ghi nhận chính xác số tiền thực tế creator trả cho các công cụ (ElevenLabs, Midjourney) để đối chiếu với hạn mức C2.
3. **PRB-21 (Vật chứng Thuật toán Rà quét YouTube Studio):** Tải file video thực tế lên kênh kiểm thử YouTube để có ảnh chụp màn hình trang kiểm tra bản quyền và trạng thái kiếm tiền.

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 3 Evaluation Criteria — CR-19 đến CR-21)
1. **CR-19 (Hạn mức Thời gian Solo Creator — Time Viability C3):** Số giờ thao tác thực tế của owner trên máy $\le 14$ giờ/video.
2. **CR-20 (Hạn mức Chi phí Thực tế — Budget C2):** Chi phí tiền mặt thực tế bỏ ra cho video pilot $\le \$10.00$.
3. **CR-21 (Vật chứng Kiểm duyệt Nền tảng Thực tế):** Ảnh chụp màn hình YouTube Studio xác nhận: 0 copyright claims, nhãn AI hợp lệ, Green Dollar.

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [ ] **Tiêu chí 1 (Sinh file Vật chứng Đầu vào):** Xuất file audio voiceover thật từ ElevenLabs và kết xuất các file ảnh/3D video thật từ Google Earth Studio và Midjourney.
- [ ] **Tiêu chí 2 (Lắp ghép Timeline Master DaVinci Resolve):** Owner thực hiện kéo ghép các file vào DaVinci Resolve theo kịch bản Spike S-2 và xuất file video MP4 Master.
- [ ] **Tiêu chí 3 (Bảng Đo đạc Thời gian Thao tác Thực tế):** Bấm giờ chính xác từng khâu làm việc của owner trên máy tính để chốt số liệu C3 thực tế.
- [ ] **Tiêu chí 4 (Vật chứng Upload YouTube Studio):** Tải file MP4 lên YouTube Studio (chế độ Unlisted/Private), xác nhận kết quả kiểm tra bản quyền không dính gậy và bảo toàn Đô la Xanh.
- [x] **Tiêu chí 5 (Tài liệu hóa Quy trình Thử nghiệm):** Ban hành tài liệu hướng dẫn `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S4_pilot-assembly-timebox.md` và `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S5_youtube-studio-audit.md`.

---

## 4. Approach (Cách tiếp cận triển khai)
1. AI cung cấp toàn bộ kịch bản, prompt, thông số kỹ thuật đã tinh chỉnh sẵn sàng.
2. Owner thực hiện các bước trên máy tính cá nhân hoặc kết nối công cụ.
3. Ghi nhận số liệu đo đạc thực tế từ trải nghiệm thật của owner để hoàn thiện hồ sơ De-risk.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/cancelled/EPIC-001C4_pilot-assembly-timebox.md` | Hồ sơ task theo dõi Spikes S-4 và S-5 (Đang thực hiện) |
| `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S4_pilot-assembly-timebox.md` | Bản hướng dẫn và khung ghi nhận số giờ thao tác thực tế của owner |
| `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S5_youtube-studio-audit.md` | Quy trình và khung kiểm tra kết quả rà quét YouTube Studio |
| `Docs/Project-Management/Initiation-phase/De-risk/De-risk.md` | Theo dõi tiến độ Gate 3 dựa trên bằng chứng thực nghiệm thật |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | File audio, ảnh AI và clip 3D thật được sinh ra | Chờ thực thi |
| 2 | Timeline DaVinci và file MP4 hoàn chỉnh | Chờ thực thi |
| 3 | Số giờ thật được bấm giờ ghi nhận <= 14h | Chờ thực thi |
| 4 | Kết quả rà quét YouTube Studio có vật chứng xác nhận | Chờ thực thi |
| 5 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 92/92 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Task được điều chỉnh lại đúng bản chất thực nghiệm: Spikes S-1, S-2, S-3 đã tạo xong kịch bản và thông số kỹ thuật; Spikes S-4 và S-5 là giai đoạn hành động thực tế trên máy tính để thu thập vật chứng cụ thể.
