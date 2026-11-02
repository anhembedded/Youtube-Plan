# EPIC-001B3 — Discover: Khảo sát, Đánh giá và Lựa chọn Bộ công cụ Sản xuất cho Ngách AMN-1

**Status:** 🟡 In progress
**Risk:** 🔴 — Lựa chọn sai công cụ dẫn đến chi phí hàng tháng vượt ngân sách (C2), thời gian sản xuất vượt trần 14h (C3) hoặc dịch thuật hallucinate sai số liệu kỹ thuật (R-8, A4)
**Size:** M — Khảo sát phổ giải pháp, đo đạc thông số thực tế, đối chiếu đánh đổi và đề xuất bộ công cụ tối ưu cho ngách AMN-1
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover (Gate 2)
**Depends on:** [EPIC-001B2](../completed/EPIC-001B2_system-thinking.md) (Done), [D-002](../../../../Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md) (Accepted)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Sau khi chủ dự án ban hành quyết định [D-002](../../../../Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md) lựa chọn ngách **AMN-1 (Extreme Survival & Uncharted Disasters)** và hoàn thiện mô hình [System-Thinking v2.0](../../../../Docs/Project-Management/Initiation-phase/Discover/System-Thinking.md), dự án đã xác định rõ sản phẩm đầu ra là các video tài liệu dài 15–20 phút (kèm Shorts dẫn phễu) xuất bản bằng tiếng Anh cho thị trường Global Tier 1.

Tuy nhiên, chủ dự án bắt đầu từ con số 0, vận hành một mình (Solo Owner) và chưa từng thiết lập dây chuyền sản xuất video tài liệu này bao giờ. Vùng chưa rõ **G4 (Bộ công cụ sản xuất)** và ràng buộc **C2 (Ngân sách công cụ hàng tháng)** hiện vẫn đang để ngỏ.

### 1.2 Bóc tách 5 vấn đề cốt lõi cần giải quyết (The 5 Core Problems — PRB)
Toàn bộ rào cản kỹ thuật và vận hành được định danh từ `PRB-1` đến `PRB-5`:
1. **PRB-1 (Bất đồng Ngôn ngữ & Chống Bịa số liệu):** Chủ dự án không biết tiếng Trung (Q-006). Tài liệu `8264.com` nhiều tiếng lóng dã ngoại, báo cáo khí tượng. Nếu dịch sai hoặc bịa số liệu độ cao, tọa độ, nhiệt độ hoặc triệu chứng sốc nhiệt/hạ thân nhiệt (*Hypothermia, Paradoxical Undressing*), kênh sẽ mất uy tín (R-8, A4).
2. **PRB-2 (Tái cấu trúc Kịch bản Kể chuyện):** Báo cáo điều tra tai nạn chỉ là biên bản sự vụ khô khan. Cần chuyển hóa thành kịch bản tài liệu 15–20 phút (2.200–2.800 từ) có cấu trúc 3 hồi chặt chẽ, nhịp độ dồn dập (pacing 135–150 wpm) và Hook 30s đầu giữ chân người xem đạt AVD $\ge 8$–10 phút (O1, AC1, A1).
3. **PRB-3 (Tái hiện Không gian 3D & Bản quyền Visual):** Thảm họa xảy ra ở nơi hiểm trở, không có video ghi hình. Nếu lấy ảnh báo chí/cứu hộ trên mạng sẽ dính Copyright Strike hoặc vi phạm chính sách hiển thị tai nạn phản cảm (C1, R-2). Phải tái hiện không gian 3D và không khí hiểm trở an toàn bản quyền 100%.
4. **PRB-4 (Âm thanh Thuyết minh Phim Tài liệu):** Phim tài liệu sinh tồn đòi hỏi giọng đọc trang nghiêm, trầm ấm, có khoảng lặng kịch tính, phát âm chuẩn địa danh và đạt chuẩn phát thanh quốc tế (-14 LUFS). Giọng đọc robot thiếu cảm xúc sẽ khiến khán giả thoát video ngay phút đầu (A1, O1).
5. **PRB-5 (Nút thắt Quỹ Thời gian Solo C3 & Ngân sách C2):** Chủ dự án chỉ có tối đa 14 giờ/tuần (C3). Nếu quy trình dựng phim đòi hỏi 25–30 giờ/video, dự án sẽ vỡ trận. Đồng thời, ngân sách hàng tháng (C2) chưa xác lập, không được phép chi tiêu lãng phí trước khi có doanh thu.

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 5 Evaluation Criteria — CR)
Mọi giải pháp công nghệ được đưa vào khảo sát bắt buộc phải được cân đo theo 5 tiêu chí định danh `CR-1` đến `CR-5`:
1. **CR-1 (Độ chính xác kỹ thuật — Accuracy & Anti-Hallucination):** Tỷ lệ % số liệu kỹ thuật (độ cao, tọa độ, nhiệt độ, bệnh lý) trùng khớp hoàn toàn với hồ sơ thực địa; tỷ lệ bịa đặt số liệu = 0%.
2. **CR-2 (Chuẩn mực biểu đạt — Aesthetic & Production Value):** Đạt chuẩn tài liệu quốc tế về âm thanh (-14 LUFS), văn phong tiếng Anh tự nhiên và hình ảnh điện ảnh.
3. **CR-3 (Hiệu suất thời gian solo — Time Efficiency):** Giúp hoàn thành video trong quỹ thời gian $\le 14$ giờ/tuần của chủ dự án.
4. **CR-4 (An toàn bản quyền & Pháp lý — Compliance & Legal):** Tuân thủ 100% quy định thương mại của YouTube, không vi phạm Reused Content hay bản quyền bên thứ ba.
5. **CR-5 (Tính bền vững chi phí — Cost Viability & Budget C2):** Tối ưu hóa giữa chi phí bỏ ra và giá trị thu lại, có lộ trình từ tiết kiệm sang nâng cao.

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [ ] **Tiêu chí 1 (Khảo sát rộng phổ giải pháp):** Khảo sát đầy đủ các phương án giải quyết (bao gồm giải pháp truyền thống, thuê ngoài, công cụ miễn phí/mã nguồn mở và công cụ AI thương mại) cho cả 5 mắt xích sản xuất: (1) Trích xuất dữ kiện; (2) Viết kịch bản; (3) Giọng đọc Voiceover; (4) Bản đồ địa hình 3D; (5) Ảnh minh họa & Dựng phim.
- [ ] **Tiêu chí 2 (Đo đạc & Benchmark thực nghiệm):** Tiến hành đo đạc thông số thực tế, đối chiếu ưu/nhược điểm và đánh đổi (trade-offs) của các phương án ứng viên dựa trên bằng chứng và dữ liệu kiểm chứng.
- [ ] **Tiêu chí 3 (Đề xuất giải pháp & Bảng dự toán C2):** Xây dựng các kịch bản công cụ cụ thể (Phương án Tiết kiệm Lean vs Phương án Tiêu chuẩn Pro) kèm tổng chi phí hàng tháng bằng USD và VNĐ có trích dẫn nguồn giá cước chính thức.
- [ ] **Tiêu chí 4 (Phân tích Kịch bản Thất bại & Phác đồ Phòng ngừa):** Nhận diện cụ thể 6 bẫy chết người (`TR-06` đến `TR-11`) trong quá trình vận hành cỗ máy AMN-1 và thiết lập phác đồ kỹ thuật bắt buộc để phòng ngừa.
- [ ] **Tiêu chí 5 (Tài liệu hóa & Đồng bộ dự án):** Ban hành tài liệu nghiên cứu `Docs/Project-Management/Initiation-phase/Discover/AI-Tools-Benchmark.md`, cập nhật `Discover.md §6`, bổ sung Source register trong `Docs/README.md` và bảo đảm `check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. **Tách biệt Vấn đề và Giải pháp:** Không mặc định chọn bất kỳ công cụ nào trước khi khảo sát toàn diện không gian giải pháp.
2. **Khảo sát đa tầng cho từng bài toán:**
   - *Bài toán 1 (Dịch thuật & Fact):* So sánh Dịch máy cổ điển (Google/DeepL) vs Thuê dịch giả người thật vs LLMs phương Tây (Claude, GPT-4o, Gemini) vs LLMs bản địa Trung Quốc (DeepSeek, Qwen).
   - *Bài toán 2 (Kịch bản):* So sánh Tự viết vs Thuê biên kịch Upwork vs Dùng LLMs tạo kịch bản 3 hồi.
   - *Bài toán 3 (Voiceover):* So sánh Thuê Voice Actor Fiverr vs Giọng máy miễn phí (Edge-TTS, CapCut) vs TTS thương mại (ElevenLabs, PlayHT, Fish Audio).
   - *Bài toán 4 (Visual & 3D):* So sánh Bản đồ tĩnh 2D vs Dựng 3D Blender/Unreal thủ công vs Google Earth Studio vs Cesium.
   - *Bài toán 5 (Minh họa):* So sánh Mua kho ảnh Stock vs Midjourney vs Flux.1 vs DALL-E 3 vs Stable Diffusion tự host.
   - *Bài toán 6 (Dựng phim):* So sánh Premiere Pro vs DaVinci Resolve vs CapCut PC.
3. **Phân tích Đánh đổi & Lập Bảng Dự toán:** Tính toán chi phí thực tế cho 4 video/tháng, trình 2 phương án (Lean vs Pro) để chủ dự án phê duyệt.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001B3_ai-tools.md` | Hồ sơ task theo dõi tiến độ benchmark công cụ AI |
| `Docs/Project-Management/Initiation-phase/Discover/AI-Tools-Benchmark.md` | Tài liệu nghiên cứu chi tiết: bóc tách bài toán, khảo sát phổ giải pháp, phân tích đánh đổi và dự toán chi phí |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Cập nhật §6 và §8 phản ánh kết quả benchmark |
| `Docs/README.md` | Bổ sung các nguồn dữ liệu giá cước vào Source register và cập nhật Document map |
| `Tasks/epics/EPIC-001_project-start/TRACKING.md` | Cập nhật trạng thái Gantt và ma trận task |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | Khảo sát đủ các phương án ứng viên (truyền thống, thủ công, AI) cho 5 mắt xích | Đạt chuẩn trong AI-Tools-Benchmark.md §2 (SL-01 đến SL-25) |
| 2 | Đánh giá đối chiếu đánh đổi dựa trên số liệu thực tế | Đạt chuẩn trong AI-Tools-Benchmark.md §3 đến §8 |
| 3 | Bảng dự toán chi phí hàng tháng có trích dẫn nguồn giá cước và ngày kiểm tra | Đạt chuẩn trong AI-Tools-Benchmark.md §9 (OPT-A và OPT-B) |
| 4 | Phân tích 6 kịch bản thất bại TR-06 đến TR-11 và phác đồ phòng ngừa | Đạt chuẩn trong AI-Tools-Benchmark.md §10 |
| 5 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 80/80 file |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Tái cấu trúc task theo đúng nguyên lý phân tách Problem vs Solution. Bóc tách 5 bài toán cốt lõi trước khi khảo sát rộng các giải pháp ứng viên.
