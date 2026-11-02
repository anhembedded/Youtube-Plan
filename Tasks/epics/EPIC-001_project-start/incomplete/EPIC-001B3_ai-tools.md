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

### 1.2 Bóc tách 5 vấn đề cốt lõi cần giải quyết (The Core Problems)
Để biến hồ sơ thảm họa thám hiểm thành video tài liệu hoàn chỉnh, chủ dự án đối mặt với 5 rào cản kỹ thuật và vận hành:
1. **Rào cản Bất đồng Ngôn ngữ & Nguy cơ Bịa đặt Số liệu (Translation & Hallucination Problem):**
   - *Vấn đề:* Chủ dự án không biết tiếng Trung ([Clarify Q-006](../../../../Docs/README.md#5-open-question-register)), trong khi tài liệu gốc từ `8264.com` chứa nhiều từ lóng dã ngoại, báo cáo khí tượng phức tạp và địa danh địa phương.
   - *Nguy cơ:* Khán giả Âu Mỹ cực kỳ khắt khe về tính chân thực. Nếu công cụ dịch làm sai lệch hoặc tự bịa (hallucinate) độ cao ngọn núi, tọa độ, nhiệt độ hoặc thuật ngữ y khoa sinh tồn (*Hypothermia, Paradoxical Undressing*), kênh sẽ mất uy tín và thất bại ngay lập tức ([Approach R-8](../../../../Docs/Project-Management/Initiation-phase/Approach.md#7-risk-register), [Clarify A4](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#52-assumptions)).
2. **Yêu cầu Kể chuyện Chuyên nghiệp Phương Tây (Narrative Gap):**
   - *Vấn đề:* Báo cáo điều tra tai nạn gốc chỉ là biên bản kỹ thuật khô khan. Để giữ chân người xem suốt 15–20 phút (đạt AVD $\ge 8$–10 phút), kịch bản phải được tái cấu trúc thành một câu chuyện kịch tính 3 hồi chuẩn văn phong tài liệu phương Tây, có Hook 30 giây đầu đánh vào bản năng sinh tồn.
3. **Bài toán Tái hiện Không gian Hiểm trở & Bẫy Bản quyền Hình ảnh (Visual & Copyright Problem):**
   - *Vấn đề:* Các vụ thảm họa leo núi, lặn hang động hay vượt sa mạc xảy ra ở nơi hiểm trở, không có sẵn video hiện trường. Nếu lấy ảnh chụp báo chí hay ảnh cứu hộ trên mạng, kênh sẽ bị dính khiếu nại bản quyền hoặc bị xóa kênh ([Approach R-2](../../../../Docs/Project-Management/Initiation-phase/Approach.md#7-risk-register), vi phạm [Clarify C1](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints)).
   - *Thách thức:* Phải tìm giải pháp hiển thị địa hình 3D và không khí hiểm nguy một cách trực quan, sinh động mà tuyệt đối an toàn 100% về mặt bản quyền.
4. **Nút thắt Quỹ Thời gian Solo Creator (Solo Capacity Bottleneck):**
   - *Vấn đề:* Chủ dự án chỉ có quỹ thời gian giới hạn $\le 14$ giờ/tuần ([Clarify C3](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints)). Nếu chọn các công cụ quá phức tạp (như tự học dựng 3D Blender/Unreal, tự cắt gọt thủ công hàng trăm giờ), hệ thống sẽ bị vỡ trận vì kiệt sức ([System-Thinking v2.0](../../../../Docs/Project-Management/Initiation-phase/Discover/System-Thinking.md)).
5. **Giới hạn Ngân sách Vận hành Hàng tháng (Budget Constraint):**
   - *Vấn đề:* Kênh mới bắt đầu từ số 0, chưa có doanh thu. Ngân sách công cụ hàng tháng (C2) chưa được thiết lập và không được phép chi tiêu lãng phí vào các phần mềm đắt đỏ vượt quá khả năng tài chính của chủ dự án.

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (Evaluation Criteria)
Mọi giải pháp công nghệ được đưa vào khảo sát bắt buộc phải được cân đo theo 5 tiêu chí nhất quán:
1. **Độ chính xác kỹ thuật (Accuracy & Anti-Hallucination):** Khả năng giữ đúng 100% số liệu thực tế từ hồ sơ gốc.
2. **Chất lượng biểu đạt (Aesthetic & Production Value):** Đạt chuẩn tài liệu quốc tế về âm thanh (-14 LUFS), văn phong tiếng Anh tự nhiên và hình ảnh điện ảnh.
3. **Hiệu suất thời gian solo (Time-to-Produce):** Giúp hoàn thành video trong quỹ thời gian $\le 14$ giờ/tuần.
4. **An toàn bản quyền & Pháp lý (Copyright & Policy Compliance):** Tuân thủ 100% quy định thương mại của YouTube, không vi phạm Reused Content hay bản quyền bên thứ ba.
5. **Chi phí hàng tháng (Cost & ROI):** Tối ưu hóa giữa chi phí bỏ ra và giá trị thu lại, có lộ trình từ tiết kiệm sang nâng cao.

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [ ] **Tiêu chí 1 (Khảo sát rộng phổ giải pháp):** Khảo sát đầy đủ các phương án giải quyết (bao gồm giải pháp truyền thống, thuê ngoài, công cụ miễn phí/mã nguồn mở và công cụ AI thương mại) cho cả 5 mắt xích sản xuất: (1) Trích xuất dữ kiện; (2) Viết kịch bản; (3) Giọng đọc Voiceover; (4) Bản đồ địa hình 3D; (5) Ảnh minh họa & Dựng phim.
- [ ] **Tiêu chí 2 (Đo đạc & Benchmark thực nghiệm):** Tiến hành đo đạc thông số thực tế, đối chiếu ưu/nhược điểm và đánh đổi (trade-offs) của các phương án ứng viên dựa trên bằng chứng và dữ liệu kiểm chứng.
- [ ] **Tiêu chí 3 (Đề xuất giải pháp & Bảng dự toán C2):** Xây dựng các kịch bản công cụ cụ thể (Phương án Tiết kiệm Lean vs Phương án Tiêu chuẩn Pro) kèm tổng chi phí hàng tháng bằng USD và VNĐ có trích dẫn nguồn giá cước chính thức.
- [ ] **Tiêu chí 4 (Tài liệu hóa & Đồng bộ dự án):** Ban hành tài liệu nghiên cứu `Docs/Project-Management/Initiation-phase/Discover/AI-Tools-Benchmark.md`, cập nhật `Discover.md §6`, bổ sung Source register trong `Docs/README.md` và bảo đảm `check_docs.py` đạt 0 lỗi.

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
| 1 | Khảo sát đủ các phương án ứng viên (truyền thống, thủ công, AI) cho 5 mắt xích | Cần hoàn thành |
| 2 | Đánh giá đối chiếu đánh đổi dựa trên số liệu thực tế | Cần hoàn thành |
| 3 | Bảng dự toán chi phí hàng tháng có trích dẫn nguồn giá cước và ngày kiểm tra | Cần hoàn thành |
| 4 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Cần hoàn thành |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Tái cấu trúc task theo đúng nguyên lý phân tách Problem vs Solution. Bóc tách 5 bài toán cốt lõi trước khi khảo sát rộng các giải pháp ứng viên.
