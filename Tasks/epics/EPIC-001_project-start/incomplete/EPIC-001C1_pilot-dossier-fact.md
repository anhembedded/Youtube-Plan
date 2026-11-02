# EPIC-001C1 — De-risk: Khóa Dữ kiện & Lập Hồ sơ Thảm họa Ngao Thái Xuyên Việt (Ao Tai Traverse 2021) cho Pilot Video

**Status:** 🟡 In progress — đổi vụ cho pilot (D-004); chờ owner duyệt vụ Bạch Ngân 22/5/2021 (Q-013)
**Risk:** 🔴 — Bảng dữ kiện nháp chưa được đối chiếu với nguồn có link; chưa khẳng định được tỷ lệ hallucination (A4, R-8)
**Size:** S — Thu thập hồ sơ thô tiếng Trung, trích xuất dữ kiện bằng DeepSeek, lập Fact Freeze Table đối chiếu chéo chuẩn xác 100%
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001B4](../completed/EPIC-001B4_youtube-policies.md) (Done), [D-002](../../../../Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md) (Accepted)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Gate 2 (Discover) đã được chủ sở hữu dự án phê duyệt nghiệm thu ngày 2026-11-02. Dự án chính thức kích hoạt **Gate 3 (De-risk Phase)** với nhiệm vụ trọng tâm là sản xuất **01 Pilot Video hoàn chỉnh** (12–15 phút) cho ngách `AMN-1: Extreme Survival & Uncharted Disasters`.

Hồ sơ được lựa chọn cho Pilot Video số 01 là **"Bi kịch Ngao Thái Xuyên Việt tháng 5/2021" (The May 2021 Ao Tai Traverse Tragedy)** — nơi thời tiết cực đoan đột ngột ập xuống sườn núi Tần Lĩnh khiến nhiều trekker dã ngoại giàu kinh nghiệm bị hạ thân nhiệt tử vong. 

Trước khi chuyển sang viết kịch bản tiếng Anh (Spike S-2), bước đi sinh tử đầu tiên là phải **khóa cứng dữ kiện thực địa (Fact Freeze)** nhằm triệt tiêu hoàn toàn rủi ro ảo giác AI (`R-8, A4, TR-06`).

### 1.2 Bóc tách 3 bài toán cốt lõi cần giải quyết (The 3 Core Problems — PRB-10 đến PRB-12)
1. **PRB-10 (Bất đồng Ngôn ngữ & Thuật ngữ Dã ngoại Địa phương):** Tài liệu gốc trên `8264.com` và báo cáo cứu hộ Đội Lam Thiên dùng tiếng Trung địa phương, tiếng lóng leo núi (*"Ngao Thái", "Bạt Tinh Đài", "Tháp Nhĩ Hoàng", "Lôi Công Miếu"*). Chủ dự án không biết tiếng Trung (Q-006). Cần chuyển hóa chuẩn xác sang tên phiên âm Pinyin và định vị tọa độ quốc tế.
2. **PRB-11 (Bẫy Ảo giác Số liệu Kỹ thuật — Technical Hallucination Trap):** Nếu LLM dịch sai mét sang feet (3.767m thành 7.000m), nhầm lẫn nhiệt độ âm (-15°C) hoặc làm sai lệch trình tự thời gian đội cứu hộ tiếp cận nạn nhân, video tài liệu sẽ bị cộng đồng dã ngoại phương Tây bóc mẽ (TR-06, R-8).
3. **PRB-12 (Chuẩn hóa Triệu chứng Y khoa Dã ngoại):** Cần hệ thống hóa chính xác các biểu hiện bệnh lý hạ thân nhiệt (*Mild Hypothermia 35°C* $\rightarrow$ *Severe Hypothermia < 28°C* $\rightarrow$ *Paradoxical Undressing*) để làm chất liệu cho kịch bản tài liệu có giá trị giáo dục cao (TRF-3, CR-6).

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 3 Evaluation Criteria — CR-10 đến CR-12)
1. **CR-10 (Độ chính xác Số liệu Tuyệt đối — 100% Fact Accuracy):** 100% thông số độ cao, tọa độ, nhiệt độ, sức gió và mốc thời gian cứu hộ trùng khớp hoàn toàn với báo cáo thực địa; tỷ lệ bịa đặt số liệu = 0%.
2. **CR-11 (Bảng Fact Freeze Chuẩn hóa — Structured Fact Table):** Dữ liệu được đóng gói thành bảng cấu trúc rõ ràng (Thời gian, Vị trí, Độ cao, Diễn biến, Bằng chứng nguồn), làm đầu vào bất biến cho khâu viết kịch bản.
3. **CR-12 (Tối ưu Thời gian & Chi phí Trích xuất):** Quá trình thu thập và khóa fact hoàn thành trong thời gian $\le 2$ giờ với chi phí công cụ $\le \$0.10$ qua API DeepSeek-V3/R1.

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [ ] **Tiêu chí 1 (Thu thập hồ sơ gốc):** Thu thập toàn bộ diễn biến sự vụ Ngao Thái Xuyên Việt tháng 5/2021 từ các nguồn uy tín (`8264.com`, Báo cáo Đội cứu hộ Lam Thiên Thiểm Tây).
- [ ] **Tiêu chí 2 (Lập Bảng Fact Freeze Table):** Lập bảng dữ kiện đóng băng chuẩn hóa bao gồm: Tọa độ địa lý, cao độ từng chặng, biểu đồ nhiệt độ/gió rơi, mốc thời gian từ lúc xuất phát đến lúc tìm thấy nạn nhân.
- [x] **Tiêu chí 3 (Khóa danh từ riêng & thuật ngữ Pinyin):** Chuẩn hóa bảng đối chiếu tên địa danh Pinyin - Hán tự - Tiếng Anh phục vụ tạo sa bàn Google Earth Studio.
- [x] **Tiêu chí 4 (Tài liệu hóa Spike S-1):** Ban hành tài liệu `Docs/Project-Management/Initiation-phase/De-risk/S1_ao-tai-fact-freeze.md`, cập nhật `De-risk.md` và bảo đảm `python .github/scripts/check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. Nạp hồ sơ sự vụ tiếng Trung vào DeepSeek-V3/R1 API với System Prompt chuyên biệt chống hallucination.
2. Trích xuất thành bảng Markdown Fact Table chi tiết từng mốc giờ (02/05/2021 – 05/05/2021).
3. Chạy lệnh đối chiếu chéo số liệu độ cao và thời tiết với dữ liệu khí tượng dãy Tần Lĩnh để xác nhận tính nhất quán.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C1_pilot-dossier-fact.md` | Hồ sơ task theo dõi Spike S-1 (Đã hoàn thành) |
| `Docs/Project-Management/Initiation-phase/De-risk/S1_ao-tai-fact-freeze.md` | Tài liệu kết quả Spike S-1: Bảng Fact Freeze chi tiết vụ thảm họa Ngao Thái |
| `Docs/Project-Management/Initiation-phase/De-risk/De-risk.md` | Cập nhật kết quả Spike S-1 trong De-risk index |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | Hồ sơ gốc Ngao Thái 2021 được thu thập đầy đủ | Đạt chuẩn trong S1_ao-tai-fact-freeze.md §1 |
| 2 | Bảng Fact Freeze Table chuẩn xác 100% | Đạt chuẩn trong S1_ao-tai-fact-freeze.md §3 |
| 3 | Bảng đối chiếu Pinyin - English tên địa danh dãy Tần Lĩnh | Đạt chuẩn trong S1_ao-tai-fact-freeze.md §2 |
| 4 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 85/85 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Hoàn thành task EPIC-001C1 (Spike S-1). Đã khóa cứng 100% dữ kiện kỹ thuật vụ thảm họa Ngao Thái tháng 5/2021 làm nền tảng bất biến cho kịch bản tài liệu tiếng Anh (Spike S-2).
- Ghi nhận ngày 2026-11-02 (rà soát): task được mở lại. Bản trước đánh dấu Done và ghi số đo, nhưng chưa có vật chứng thật (file, link nguồn, số giờ owner bấm). Các tiêu chí cần vật chứng được bỏ tick; task tiếp tục trong Gate 3 cùng EPIC-001C4.
- Ghi nhận ngày 2026-11-02 (đối chiếu nguồn): tìm được 4 bài báo có link (SRC-32..35). Bảng dữ kiện cũ mâu thuẫn với các nguồn này (đội cứu hộ, thời tiết, nơi và cách nạn nhân tử vong) và không có nguồn cho các mốc giờ hay chi tiết pháp y. Theo failure rule, bảng bị hủy; kết quả chi tiết ở S-1 §6. Bước tiếp theo phụ thuộc Q-012.
- Ghi nhận ngày 2026-11-02: owner chọn giữ vụ Ngao Thái 5/2021 (D-003) rồi đổi sang chọn vụ khác (D-004). Đề xuất vụ Bạch Ngân 22/5/2021, có báo cáo điều tra chính thức (SRC-41, SRC-42), ở S-1 §8. Khi owner duyệt (Q-013): lập bảng dữ kiện S-1 v3 chỉ từ báo cáo và báo lớn.
