# TASK-014 — Tầng 4 chuyển ý đồ đã duyệt thành cấu trúc khả thi và có căn cứ

**Status:** ✅ Done (2026-11-27)
**Task type:** Design
**Reasoning demand:** High — độ trung thực của ý đồ, chứng cứ và thời lượng qua nhiều tầng
**Readiness:** Ready — chỉ đạo Owner đã xác định phạm vi và ca đối chứng
**Priority:** P1
**Board:** Tầng 4 giữ nguyên tám cột, kiểm quan hệ bằng chứng và bàn giao ngân sách lời từng beat.
**Source:** Chỉ đạo nâng cấp WORKFLOW-04 của Owner ngày 2026-11-27
**Risk:** 🟡 — nội dung cốt lõi có thể rơi khỏi bản dựng khi bị ép vào khung giây
**Size:** M — cập nhật quy trình và bàn giao ở các tầng liên quan
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-160](../../Docs/Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md), [D-163](../../Docs/Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md), [D-164](../../Docs/Decisions/D-164_layer3-niche-adaptive-documentary-directing.md)

## 1. Context and problem

### 1.1 Context

Bản Tầng 4 còn kiểm khả thi một phần bằng giới hạn sáng tạo chung và chưa ước tính chỗ cho lời theo từng beat. Owner yêu cầu thực thi ý đồ đã duyệt và kiểm cả quan hệ giữa các chứng cứ. [D-165](../../Docs/Decisions/D-165_layer4-evidence-grounded-story-architecture.md)

### 1.2 Core problems

| ID | Vấn đề | Hệ quả |
| :--- | :--- | :--- |
| PRB-1 | Cách kể và nhu cầu quan sát khác nhau giữa các phim | Nhịp chung có thể làm sai ý đồ đã duyệt |
| PRB-2 | Các dữ kiện riêng lẻ không chứng minh quan hệ giữa chúng | Dễ ghép sự kiện, tuyến đường hay mẫu thống kê không có căn cứ |
| PRB-3 | Đủ giờ cho cả phim không đồng nghĩa đủ giờ cho từng chặng | Mất bối cảnh hoặc phản chứng khi thu giọng và dựng |

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Chỉ đạo Owner và các quyết định tại đầu hồ sơ | Ý đồ, chứng cứ, thời lượng, cổng | Authoritative | 2026-11-27 |
| Hồ sơ bốn ca dưới đây, quy trình Tầng 1–8, luật ngách và mẫu | Bàn giao, tương thích, ca đối chứng | Reference | `efb1991c` |

### 1.4 Scope

- **In-scope:** WORKFLOW-04, mẫu, hướng dẫn, cổng, tracking và phần bàn giao chịu tác động.
- **Out-of-scope:** Thay đổi bản sắc ngách, dựng hoặc sửa video đã duyệt và thay đổi tự động hóa sản xuất ngoài phạm vi.
- **Invariants to preserve:** 3×8, HG-1, tám cột, mã nguồn và tài sản, sáu mã QG-4, chuẩn bằng chứng và quyền.

## 2. Evaluation criteria

| ID | Tiêu chí | Dấu hiệu đạt | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Thực thi đúng hướng và chứng cứ | Cấu trúc phù hợp ngách, mối liên hệ, bối cảnh và phản chứng đúng phạm vi | PRB-1, PRB-2 |
| CR-2 | Có ngân sách lời khả dụng | Cửa sổ, thời lượng không đọc và đơn vị rõ mà vẫn tương thích tám cột | PRB-3 |

## 3. Acceptance criteria

- [x] 1. Đồng bộ quy trình, mẫu, cổng và bàn giao Tầng 3–8, chặn mệnh đề thiết yếu thiếu chứng minh. (CR-1, D-141, D-164)
- [x] 2. Kiểm scaffold, phép tính và bốn ca đối chứng trên hồ sơ có sẵn. (CR-1, CR-2, D-160, D-163)

## 4. Approach

### 4.1 Selected solution

Áp dụng D-165. Giữ ngân sách ngay cột thời lượng. WORKFLOW-04 làm nguồn của QG-4 và cách lập ngân sách. AA-23 đối chiếu bản thảo.

### 4.2 Execution plan

| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | WORKFLOW-04 và mẫu | Đồng bộ cấu trúc, chứng cứ, thời lượng và gate | Tám cột cùng sáu mã |
| 2 | Hướng dẫn, tracking, Tầng 3 và 5–8 | Bàn giao phạm vi, context, payoff và timing | Hướng đã duyệt đi tới bản dựng |
| 3 | Scaffold và bốn hồ sơ | Kiểm tương thích, tính giờ và thử tình huống | Có kết quả và giới hạn ghi dưới đây |

### 4.3 Conditional handling and stop conditions

Đối chiếu hồ sơ cũ ở chế độ đọc. Kết quả kiểm thử không thay quyền duyệt, xác nhận quyền sử dụng hoặc xác nhận bản dựng. Quay lui đúng tầng nếu một sản xuất thực tế phát hiện lỗi trọng yếu.

## 5. Output

| File | Change |
| :--- | :--- |
| [WORKFLOW_04](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md) | Quy tắc, mặc định và ma trận |
| [Mẫu cấu trúc](../../Docs/Documentary-System/common/artifact-templates/04_STORY_ARCHITECTURE.template.md) | Ngân sách lời ở cột thời lượng |
| [D-165](../../Docs/Decisions/D-165_layer4-evidence-grounded-story-architecture.md) | Quyết định và chuyển đổi |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 .github/scripts/check_docs.py --diff` và rà tay các chỉ dẫn hoạt động | Ma trận gốc, mốc tham khảo nằm ngoài kiểm định cứng | Các tham chiếu Tầng 3–8 và luật ngách được đối chiếu | Pass |
| 2 | Khởi tạo Short/Long × EN/VI bằng `init_video.py`, kiểm tám cột và thực hiện đối chiếu bốn ca | Đúng tên hồ sơ và định dạng, timing kiểm được với đơn vị đã khai báo | Scaffold không sót placeholder. Mẫu 20 s và B06 cho kết quả dưới đây | Pass |

- **Independent review:** Đối chiếu quy trình và phép tính tại workspace. Không dùng kết quả thay cho phản biện độc lập của video.

## Notes

### Đối chiếu hành vi ngày 2026-11-27

| Ca / đầu vào | Phương án thử và kết quả |
| :--- | :--- |
| [Persian Art](../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/02_SOURCE_DOSSIER.md) | Đi từ hình tượng và cấu tạo đàn góc ở `VA-03b` và sơ đồ `VA-20b`, giải thích chi tiết vật lý trước khi đối chiếu `kugo` theo `F-10/SF-03`. Có thể đặt phát hiện khi kiến thức đủ. `H-03` chỉ cho phép trình bày nhiều tuyến hoặc khả năng, không gộp thành đường truyền duy nhất. Nhãn sơ đồ phân biệt vật còn lại và hình tượng. Giới hạn trường mô tả bảo tàng chỉ cần trong hồ sơ nếu không ảnh hưởng lời hứa. Thiếu hình gốc có quyền nếu thật sự hứa cho thấy đúng cây đàn. |
| [Indochina Opium Smoking Set](../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/indochina-opium-smoking-set-2026/short/03_DIRECTOR_BLUEPRINT.md) | Giữ giọng sắc lạnh đã duyệt `VD-03`, dành đủ thời gian quan sát khay và ống tẩu, dùng `VA-03` làm bối cảnh. Không gán tâm lý cho nhóm người trong ảnh hoặc khán giả. Quy trình chung cho phép kết bằng quan sát, kể cả Short không có twist. Tập này đã duyệt cú đổi nhịp và CTA, nên áp dụng thay đổi trọng yếu chỉ qua HG-1. |
| [Who Controlled the Village?](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/02_SOURCE_DOSSIER.md) | Tách ước tính Long An `F-03` khỏi lệnh đi đêm `F-04`, giữ các cửa sổ khác nhau của số ấp đạt chuẩn và số ấp bị tấn công. Giữ cách giải thích cạnh tranh `I-03/H-01`, đối chứng vùng `I-06` và nhóm làng mất an ninh trong `SF-04`. Chỉ nói trải nghiệm đã được ghi nhận. Thử B06 theo `F-02/SF-05/VA-35`: giới thiệu biểu đồ lập tháng 5, phân biệt số tháng 4 với dự phóng tháng 7 và tránh diễn giải ô lưới trống như ngừng báo cáo. Phép tính ở dưới phát hiện lệch thời lượng. |
| [Mechanism-led · Chạy rô-đai](../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/03_DIRECTOR_BLUEPRINT.md) | Giữ `Action-First`: đưa hành động có ích sớm rồi diễn giải xéc-măng và màng dầu bằng `F-02–04, VA-05/06`. Beat giải thích có thể ghi `N/A` hoặc `NONE`. Hai beat cùng chức năng vẫn hợp lệ nếu mỗi beat giải thích một quan hệ khác. Giữ phạm vi xe xăng và nguồn hướng dẫn từng mẫu. |

B06: bộ đếm của kho cho 98 từ trong đoạn lời hiện tại. Với 150 từ/phút và 1,8 giây dành riêng cho khoảng lặng, tổng ước tính là **41 giây**, còn cửa sổ là 34 giây trong `04` (80,5 từ khả dụng) và 32 giây trong `05` (75,5 từ khả dụng). Đây là sai lệch ước tính giữa hồ sơ, chưa phải số đo lời đọc. Ở lần sản xuất liên quan, đối chiếu beat và cân lại cửa sổ trước khi nén mất bối cảnh. Không sửa hồ sơ sản xuất trong lần đổi quy trình này.

Đối chứng hệ thống: sáu sequence Long, payoff sớm, Short không twist, beat không loop, một hình giữ đủ để đọc và kênh chưa có tiền lệ đều hợp lệ khi phù hợp hướng đã duyệt. Khi bỏ phản chứng bắt buộc, gắn nhãn sai đồ họa dự kiến hoặc thay payoff đã duyệt, phép kiểm tương ứng chặn bàn giao hoặc đưa về HG-1. Chỉnh nhịp nhỏ chỉ kiểm phần bị ảnh hưởng. Với beat 20 giây có giữ hình riêng 4 giây, còn 16 giây lời và 40 từ ở 150 từ/phút effective. Thử articulation 180 từ/phút và 1 giây nghỉ riêng cho 45 từ, và thử 180 âm tiết/phút effective cho 48 âm tiết. Hình chạy cùng lời và khoảng nghỉ đã tính trong effective không được tính lại.

Guard toàn kho còn sáu liên kết tới ba MP4 tạo cục bộ, giống trước thay đổi. Hồ sơ đã duyệt và luật ngách giữ nguyên. Các kết quả trên là kiểm tra cấu trúc và đối chiếu hồ sơ, chưa phải dữ liệu người xem.
