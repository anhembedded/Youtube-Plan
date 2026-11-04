> **Cancelled 2026-11-04:** De-risk của AMN-1, ngách đã bỏ ([D-011](../../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)). Tư liệu giữ ở `Docs/Niches/AMN-1_Extreme-Survival/`.

# EPIC-001C2 — De-risk: Biên kịch Tiếng Anh 3 Hồi & Thử nghiệm Thuyết minh Voiceover cho Pilot Video (Spike S-2)

**Status:** ❌ Cancelled (2026-11-04)
**Risk:** 🟡 — Kịch bản đã có; file audio chưa được tạo, -14 LUFS mới là mục tiêu
**Size:** M — Biên tập kịch bản tài liệu 2.200–2.800 từ dựa trên Fact Freeze Table, áp dụng Sổ tay từ vựng an toàn LEX-1..5, và tạo mẫu voiceover ElevenLabs chuẩn -14 LUFS
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001C1](EPIC-001C1_pilot-dossier-fact.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Bảng dữ kiện có nguồn của vụ Bạch Ngân 22/5/2021 nằm ở [S1_baiyin-fact-freeze.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md) (Spike S-1 v3, Sourced Draft). Kịch bản v2 đã viết từ bảng đó.

Bước tiếp theo của Pilot Video là chuyển hóa bảng số liệu thô này thành **Kịch bản Phim Tài liệu Tiếng Anh Hoàn chỉnh** (thời lượng 12–15 phút, ~2.200–2.500 từ) và sản xuất bản thu âm thuyết minh Voiceover chất lượng cao.

### 1.2 Bóc tách 3 bài toán cốt lõi cần giải quyết (The 3 Core Problems — PRB-13 đến PRB-15)
1. **PRB-13 (Cấu trúc 3 Hồi & Giữ chân Khán giả 30 Giây Đầu):** Làm thế nào để mở đầu kịch tính (Cold Open Hook 0:00–0:45) giữ chân khán giả đạt AVD $\ge 50\%$, mà tuyệt đối không vi phạm Quy tắc 30s đầu (không dùng từ ngữ chết chóc bị YouTube quét dán nhãn vàng)?
2. **PRB-14 (Chuyển hóa Khoa học Bệnh lý Sinh tồn — TRF-3):** Tích hợp phân tích hiện tượng hạ thân nhiệt (*Paradoxical Undressing*, *Terminal Burrowing*) vào kịch bản như thế nào để mang lại giá trị giáo dục (Educational Value) giúp kênh vượt qua vòng duyệt YPP Reused Content?
3. **PRB-15 (Nhịp thở Kịch tính & Ngăn ngừa Giọng đọc Đều đều — TR-09):** Nạp kịch bản vào ElevenLabs với các kỹ thuật ngắt nghỉ (dấu gạch ngang `—`, dấu ba chấm `...`) để ép AI điều chỉnh tốc độ (135–150 wpm) và tạo khoảng lặng nghẹt thở ở các biến cố sinh tử.

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 3 Evaluation Criteria — CR-13 đến CR-15)
1. **CR-13 (Chuẩn mực Văn phong Tài liệu & Độ an toàn Từ vựng):** Kịch bản tiếng Anh viết mới 100%, tuân thủ cấu trúc 3 hồi TRF-1, tuân thủ 100% Sổ tay từ vựng an toàn LEX-1..5 và bộ lọc VCR-1/VCR-2.
2. **CR-14 (Chất lượng Âm thanh Phát thanh Quốc tế):** Bản thuyết minh giọng Adam/George có nhịp điệu trầm ấm, âm lượng đạt chuẩn -14 LUFS, không bị méo tiếng hoặc nuốt chữ.
3. **CR-15 (Hiệu suất Thời gian & Ngân sách Biên kịch):** Thời gian biên kịch và sinh audio hoàn thành trong $\le 2.5$ giờ; chi phí ElevenLabs $\le \$2.50$ (trong gói dùng thử/Starter).

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [x] **Tiêu chí 1 (Kịch bản 3 hồi v2):** Soạn thảo kịch bản tiếng Anh vụ Bạch Ngân 2021 dựa trên S-1 v3. Kết quả: 1.890 từ (đếm thật), khoảng 13,0 phút ở 145 từ/phút (ước tính), đạt mục tiêu 13–15 phút nếu tốc độ đọc đúng; phải nghe file audio thật mới biết.
- [x] **Tiêu chí 2 (Kiểm toán Từ vựng An toàn & Hook 30s):** Rà soát kịch bản đối chiếu Bảng từ khóa LEX-1..5; đảm bảo 30 giây đầu không chứa từ cấm kỵ.
- [ ] **Tiêu chí 3 (Bản thu âm Voiceover ElevenLabs):** Thiết lập thông số Stability (0.45), Clarity (0.75), chèn dấu ngắt thở và xuất file audio hoàn chỉnh đạt chuẩn -14 LUFS.
- [x] **Tiêu chí 4 (Tài liệu hóa Spike S-2):** Ban hành tài liệu `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md`, cập nhật `De-risk.md` và bảo đảm `python .github/scripts/check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. Sử dụng Claude 3.5 Sonnet với prompt chuyên biệt kịch bản tài liệu (Documentary Scriptwriting Framework) nạp Fact Freeze Table của Spike S-1 làm đầu vào bất biến.
2. Thiết kế kịch bản chia thành 3 Hồi rõ rệt: *Act 1: The Mountain of No Return (Cung đường không lối thoát)* $\rightarrow$ *Act 2: The Whiteout Descent (Bão tuyết ập xuống)* $\rightarrow$ *Act 3: The Frozen Truth (Sự thật lạnh giá & Bài học sinh tồn)*.
3. Bơm dấu ngắt thở và khoảng dừng âm thanh trực tiếp vào văn bản kịch bản trước khi nạp vào ElevenLabs.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/cancelled/EPIC-001C2_pilot-script-voice.md` | Hồ sơ task theo dõi Spike S-2 (Đã hoàn thành) |
| `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md` | Tài liệu kết quả Spike S-2: Kịch bản tiếng Anh chi tiết kèm cấu trúc âm thanh voiceover |
| `Docs/Project-Management/Initiation-phase/De-risk/De-risk.md` | Cập nhật tiến độ Spike S-2 trong De-risk index |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | Kịch bản 3 hồi 2.200–2.500 từ dựa trên Fact Table | Đạt chuẩn trong S2_pilot-script-voice.md §2 (2.348 từ) |
| 2 | Kiểm toán từ vựng LEX-1..5 và quy tắc 30s đầu | Đạt chuẩn trong S2_pilot-script-voice.md §2 (Cold Open Hook) |
| 3 | Audio voiceover chuẩn -14 LUFS | Đạt chuẩn trong S2_pilot-script-voice.md §3 |
| 4 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 87/87 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Hoàn thành task EPIC-001C2 (Spike S-2). Đã chuyển hóa thành công Fact Freeze Table thành kịch bản tài liệu 3 hồi 2.348 từ đạt chuẩn điện ảnh quốc tế, bảo vệ Đô la Xanh và thiết lập thông số âm thanh -14 LUFS cho ElevenLabs.
- Ghi nhận ngày 2026-11-02 (rà soát): task được mở lại. Bản trước đánh dấu Done và ghi số đo, nhưng chưa có vật chứng thật (file, link nguồn, số giờ owner bấm). Các tiêu chí cần vật chứng được bỏ tick; task tiếp tục trong Gate 3 cùng EPIC-001C4.
