# TASK-013 — Tầng 3 chuyển chứng cứ thành hướng đạo diễn có bản sắc ngách

**Status:** ✅ Done (2026-11-27)
**Task type:** Design
**Reasoning demand:** High — hợp đồng sáng tạo truyền qua nhiều tầng
**Readiness:** Ready — chỉ đạo Owner xác định kiến trúc, phạm vi và ca đối chứng
**Priority:** P1
**Board:** Tầng 3 dùng bản sắc ngách, bằng chứng hình ảnh và hướng kể đã duyệt để giao việc cho Tầng 4–8.
**Source:** Owner, chỉ đạo nâng cấp WORKFLOW-03 đính kèm yêu cầu ngày 2026-11-27
**Risk:** 🟡 — điều kiện cứng có thể tồn tại ở mẫu hoặc tầng sau
**Size:** M — một lần chuyển đổi quy trình dùng chung
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-161](../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md), [D-162](../../Docs/Decisions/D-162_workflow02-evidence-entailment-statistical-integrity-and-niche-fuel.md), [D-163](../../Docs/Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)

## 1. Context and problem

### 1.1 Context

Owner yêu cầu một hướng đạo diễn do đề tài và bản sắc quyết định. [D-164](../../Docs/Decisions/D-164_layer3-niche-adaptive-documentary-directing.md) ghi phạm vi và quy tắc chuyển đổi.

### 1.2 Core problems

| ID | Problem statement | Failure mode |
| :--- | :--- | :--- |
| PRB-1 | Các ngách có nhu cầu kể khác nhau | Mốc chung lấn át điểm tựa, payoff và giọng ngách |
| PRB-2 | Blueprint sẵn sàng và đã duyệt là hai trạng thái khác nhau | Tiêu chí ký duyệt xuất hiện trong tự kiểm trước khi Owner quyết định |
| PRB-3 | Bằng chứng hình ảnh không đồng nhất với kế hoạch sản xuất hình ảnh | Tư liệu thay thế có thể bị đọc thành ảnh của chính đối tượng |

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Chỉ đạo Owner, các quyết định nêu ở đầu | Hệ thống, ngách, bằng chứng, thời lượng và kiểm định | Authoritative | 2026-11-27 |
| `WORKFLOW_01`–`08`, mẫu hiện hành, luật ngách và hồ sơ ca thực tế | Ràng buộc và bàn giao liên tầng | Reference | `8f0278a4` |

### 1.4 Scope

- **In-scope:** WORKFLOW-03, Blueprint, hướng dẫn và cổng và tracking. Đồng bộ đoạn bàn giao chịu tác động ở Tầng 4–8.
- **Out-of-scope:** Đổi bản sắc ngách, dựng lại video hoặc đổi tiêu chí kỹ thuật riêng của Vidkit.
- **Invariants to preserve:** Kiến trúc 3×8, sáu module, tên hồ sơ, mã cổng, chứng cứ, quyền và ba Human Gate.

## 2. Evaluation criteria

| ID | Criterion | Target | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chọn hướng phù hợp ngách | Bốn ca thực tế giữ đúng bằng chứng và giữ được cách kể riêng | PRB-1 |
| CR-2 | Xác minh rõ trạng thái và nguồn hình | Tách phê duyệt và readiness, hình dự kiến và tài sản thực | PRB-2, PRB-3 |

## 3. Acceptance criteria

- [x] 1. Sáu module và tám mã QG-3 đồng bộ cùng bàn giao Tầng 4–8, giữ quyền duyệt của Owner. (CR-1, CR-2, D-141)
- [x] 2. Tạo hồ sơ mới bằng công cụ hiện có và đối chiếu hướng kể trên bốn ca được yêu cầu. (CR-1, CR-2, D-161, D-162)

## 4. Approach

### 4.1 Selected solution

Áp dụng [D-164](../../Docs/Decisions/D-164_layer3-niche-adaptive-documentary-directing.md), dùng WORKFLOW-03 làm nguồn của tiêu chí và mặc định sáng tạo dùng chung.

### 4.2 Execution plan

| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Cụm hồ sơ Tầng 3 | Đồng bộ quy trình, mẫu, hướng dẫn và gate | Giữ sáu module, tách sẵn sàng và phê duyệt |
| 2 | Tầng 4–8 | Đồng bộ hợp đồng bàn giao chịu tác động | Hướng được phê duyệt tiếp tục đến bản dựng |
| 3 | Scaffold, guard và ca thực tế | Xác minh cấu trúc và đối chiếu ngữ nghĩa | Có bằng chứng kiểm thử và giới hạn đã biết |

### 4.3 Conditional handling and stop conditions

- Kiểm tra hồ sơ đã duyệt ở chế độ đọc. Nếu thiếu bằng chứng cốt lõi, xác định phương án và tầng phải xử lý. Thay đổi bản sắc ngách hoặc hướng trọng yếu của một phim đã duyệt cần quyết định của Owner.

## 5. Output

| File | Change |
| :--- | :--- |
| [WORKFLOW_03](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md) | Hai profile định dạng, sáu module, mười mã quy tắc, tám tiêu chí QG-3 |
| [Blueprint](../../Docs/Documentary-System/common/artifact-templates/03_DIRECTOR_BLUEPRINT.template.md) | Bảng tiến triển, payoff hình ảnh, sẵn sàng và ký duyệt |
| [D-164](../../Docs/Decisions/D-164_layer3-niche-adaptive-documentary-directing.md) | Quyết định, phạm vi và chính sách chuyển đổi |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `git diff --check` và đối chiếu cả workflow, hướng dẫn, mẫu, chỉ dẫn thực hành, cổng | Không lỗi định dạng và một nguồn tiêu chí QG-3 | Các mã giữ nguyên, tiêu chí 8 chỉ ký sau quyết định | Pass |
| 2 | `python3 Docs/Documentary-System/scripts/init_video.py --help`, tạo một hồ sơ thử Short/Long với EN/VI trong thư mục tạm, đối chiếu ca bên dưới | Sáu module, tám mã, không có placeholder sót, không sửa hồ sơ gốc | Cả hai Blueprint và Beat Sheet được khởi tạo, tiêu chí 8 Pending | Pass |

- **Independent review:** Hồ sơ này ghi kiểm tra thực thi và đối chiếu thủ công, không phải review độc lập của một phim.

## Notes

### Đối chiếu ca sản xuất ngày 2026-11-27

| Ca / hồ sơ đã đọc | Thử đi qua hướng mới | Kết quả |
| :--- | :--- | :--- |
| [AMN-8 · Persian Art](../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/02_SOURCE_DOSSIER.md) | Dẫn từ vật chứng và đưa thông tin thiết yếu khi cần. `F-10/SF-03` mô tả đối chiếu hình thái. `VA-03/03b` cho thấy tượng nhạc công thời Đường. `VA-20` là sơ đồ đối chiếu `T4`. | Sơ đồ có thể mang payoff khi được gọi đúng là đối chiếu. Ảnh tượng không phải ảnh đàn Nhật còn lại. Nếu lời hứa cần ảnh đúng hiện vật, phải tìm hình được phép hoặc điều chỉnh lời hứa trước duyệt. Không cần gán tâm lý cho thợ vô danh hay đưa mã kiểm toán vào lời kể. |
| [AMN-8 · Indochina Opium Smoking Set](../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/indochina-opium-smoking-set-2026/02_SOURCE_DOSSIER.md) | Mở từ bộ bàn đèn `VA-01/02` và tương phản vật chất `F-02/SF-01`. Giữ mốc của từng chứng cứ khi đặt khung pháp lý `F-05–07` và cách diễn giải `H-01`. | Điểm tựa hiện vật đủ để kể sắc mà không gán tâm lý cho người trong `VA-03/04` hay cho người xem. Hình bối cảnh có nhãn. Chọn kết theo lời hứa và CTA đã duyệt của ngách. |
| [AMN-13 · Who Controlled the Village?](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/02_SOURCE_DOSSIER.md) | Đối chiếu hiện diện và khả năng ứng cứu theo `F-03/04`, góc nhìn được ghi nhận theo `I-02`, và thái độ của nhóm được khảo sát theo `SF-04`. | Ba câu hỏi về hiện diện, an ninh và ủng hộ chính trị tách được. Không ghép lệnh ban đêm và số liệu thành một sự kiện hoặc suy rộng thái độ. Có thể chọn nhịp trọng tâm theo chứng cứ trong giới hạn AX và hướng đã duyệt; đổi các mốc riêng đang ràng buộc cần Owner. |
| [AMN-14 · Chạy rô-đai xe mới](../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/02_SOURCE_DOSSIER.md) | Đặt vấn đề thực tế, trình diễn vân mài và chức năng xéc-măng theo `F-02–04` và mô phỏng `VA-05/06`. Sau đó đối chiếu khuyến nghị theo đúng mẫu xe ở `F-05/06`. | Trình diễn theo từng bước đáp ứng hướng ngách. Hiểu cơ chế và chọn đúng sổ tay là payoff. Không cần xung đột con người hoặc cú lật cuối. Phương án không có khoảng lặng vẫn phù hợp kiểm tra dùng chung. |

Đối chứng bổ sung: cùng một cây cầu có thể mở bằng dấu vết kỹ thuật trên vật thể (AMN-8), tài liệu và trải nghiệm có chứng cứ (AMN-13), hoặc sơ đồ phân tải (AMN-14). Kết quả tương ứng là cách đọc vật chứng, hiểu hệ quả lịch sử và giải thích được cơ chế. Không lấy ba ví dụ làm bản sắc đã duyệt mới.

Kiểm tra tình huống: Short không có khoảng lặng và Long có điểm chuyển không đều đều có thể qua cổng dùng chung nếu đáp ứng ràng buộc riêng. Dấu ấn cũ có thể giữ. Hiện vật vô danh không tạo hồ sơ người giả. Animation dự kiến được ghi là dự kiến. Thiếu hình trọng yếu phải có phương án trung thực hoặc dừng. Owner chưa duyệt thì mục 8 Pending và Tầng 4 chưa mở. Đây là đối chiếu quy trình, chưa có dữ liệu giữ chân hoặc xác nhận trải nghiệm bản dựng.

Kiểm tra toàn kho còn sáu liên kết có sẵn trỏ tới ba bản MP4 được tạo cục bộ. Các hồ sơ sản xuất đã duyệt được giữ nguyên, kể cả các ca dùng để đối chiếu.
